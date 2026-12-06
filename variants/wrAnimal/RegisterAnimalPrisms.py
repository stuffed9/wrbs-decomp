# Spellings tried on wrAnimal:RegisterAnimalPrisms, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'test reads field': [('        if (AnimalDefinitions[type].collisionType == 5) {\n',
                       '        if (AnimalDefinitions[animal->type].collisionType == 5) {\n')],
 'assign_in_index': [('        type = animal->type;\n        if (AnimalDefinitions[type].collisionType == 5) {',
                      '        if (AnimalDefinitions[type = animal->type].collisionType == 5) {')],
 'type_before_outer_if': [('    if (animal->collisionType == 5) {\n        type = animal->type;\n',
                           '    type = animal->type;\n    if (animal->collisionType == 5) {\n')],
 'decl_init': [('    s16 type;\n    s16 i;\n\n    if (animal->collisionType == 5) {\n        type = animal->type;\n',
                '    s16 i;\n\n    if (animal->collisionType == 5) {\n        s16 type = animal->type;\n')],
 'u8_coll_cmp_swap': [('        if (AnimalDefinitions[type].collisionType == 5) {',
                       '        if (5 == AnimalDefinitions[type].collisionType) {')],
 'no_type': [('        type = animal->type;\n'
              '        if (AnimalDefinitions[type].collisionType == 5) {\n'
              '            animal->prismOutIdx = NumAnimalPrisms;\n'
              '            animal->numPrisms = AnimalDefinitions[type].numPrisms;\n'
              '            animal->prismList = AnimalDefinitions[type].collisionShapes.prisms;',
              '        if (AnimalDefinitions[animal->type].collisionType == 5) {\n'
              '            animal->prismOutIdx = NumAnimalPrisms;\n'
              '            animal->numPrisms = AnimalDefinitions[animal->type].numPrisms;\n'
              '            animal->prismList = AnimalDefinitions[animal->type].collisionShapes.prisms;')],
 'no_type_s32': [('        type = animal->type;\n'
                  '        if (AnimalDefinitions[type].collisionType == 5) {\n'
                  '            animal->prismOutIdx = NumAnimalPrisms;\n'
                  '            animal->numPrisms = AnimalDefinitions[type].numPrisms;\n'
                  '            animal->prismList = AnimalDefinitions[type].collisionShapes.prisms;',
                  '        if (AnimalDefinitions[(s32)animal->type].collisionType == 5) {\n'
                  '            animal->prismOutIdx = NumAnimalPrisms;\n'
                  '            animal->numPrisms = AnimalDefinitions[(s32)animal->type].numPrisms;\n'
                  '            animal->prismList = AnimalDefinitions[(s32)animal->type].collisionShapes.prisms;')],
 'idx_local_s32': [('    s16 type;\n', '    s32 type;\n'),
                   ('        type = animal->type;\n'
                    '        if (AnimalDefinitions[type].collisionType == 5) {\n'
                    '            animal->prismOutIdx = NumAnimalPrisms;\n'
                    '            animal->numPrisms = AnimalDefinitions[type].numPrisms;\n'
                    '            animal->prismList = AnimalDefinitions[type].collisionShapes.prisms;',
                    '        type = animal->type * 1;\n'
                    '        if (AnimalDefinitions[type].collisionType == 5) {\n'
                    '            animal->prismOutIdx = NumAnimalPrisms;\n'
                    '            animal->numPrisms = AnimalDefinitions[type].numPrisms;\n'
                    '            animal->prismList = AnimalDefinitions[type].collisionShapes.prisms;')],
 'enum_type': [('    s16 type;\n    s16 i;\n\n    if (animal->collisionType == 5)',
                '    AnimalType type;\n    s16 i;\n\n    if (animal->collisionType == 5)')],
 'int_type': [('    s16 type;\n    s16 i;\n\n    if (animal->collisionType == 5)',
               '    int type;\n    s16 i;\n\n    if (animal->collisionType == 5)')],
 'u32_type': [('    s16 type;\n    s16 i;\n\n    if (animal->collisionType == 5)',
               '    u32 type;\n    s16 i;\n\n    if (animal->collisionType == 5)')],
 's8_type': [('    s16 type;\n    s16 i;\n\n    if (animal->collisionType == 5)',
              '    s8 type;\n    s16 i;\n\n    if (animal->collisionType == 5)')],
 'inline_getter': [('void RegisterAnimalPrisms(AnimalStruct* animal) {',
                    'static inline s16 GetAnimalType(AnimalStruct* animal) {\n'
                    '    return animal->type;\n'
                    '}\n'
                    '\n'
                    'void RegisterAnimalPrisms(AnimalStruct* animal) {'),
                   ('        type = animal->type;\n        if (AnimalDefinitions[type].collisionType == 5) {',
                    '        type = GetAnimalType(animal);\n'
                    '        if (AnimalDefinitions[type].collisionType == 5) {')],
 'two_locals': [('    s16 type;\n    s16 i;\n\n    if (animal->collisionType == 5) {\n        type = animal->type;\n',
                 '    s16 type;\n'
                 '    s16 i;\n'
                 '    s16 t;\n'
                 '\n'
                 '    if (animal->collisionType == 5) {\n'
                 '        t = animal->type;\n'
                 '        type = t;\n')],
 'dead read type': [('    s16 i;\n\n    if (animal->collisionType == 5) {\n',
                     '    s16 i;\n    s16 dead;\n\n    if (animal->collisionType == 5) {\n'),
                    ('        type = animal->type;\n', '        type = animal->type;\n        dead = type;\n')],
 'stripped PRINT type': [('        type = animal->type;\n',
                          '        type = animal->type;\n        ("type %d", type);\n')],
 'stripped PRINT animal type': [('        type = animal->type;\n',
                                 '        type = animal->type;\n        ("animal %p type %d", animal, type);\n')],
 'void type': [('        type = animal->type;\n', '        type = animal->type;\n        (void)type;\n')],
 'bare type': [('        type = animal->type;\n', '        type = animal->type;\n        type;\n')]}

TRIED = {'test reads field': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'assign_in_index': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'type_before_outer_if': "2026-12-04: 5/3 against the source's 4/0; seeded from an earlier agent's scratch file",
 'decl_init': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'u8_coll_cmp_swap': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'no_type': "2026-12-04: 10/4 against the source's 4/0; seeded from an earlier agent's scratch file",
 'no_type_s32': "2026-12-04: 10/4 against the source's 4/0; seeded from an earlier agent's scratch file",
 'idx_local_s32': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'enum_type': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'int_type': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'u32_type': "2026-12-04: 4/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 's8_type': "2026-12-04: 5/1 against the source's 4/0; seeded from an earlier agent's scratch file",
 'inline_getter': "2026-12-04: 0/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'two_locals': "2026-12-04: 0/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'dead read type': "2026-12-05: 0/0 against the source's 4/0; fakematch",
 'stripped PRINT type': "2026-12-06: 4/0 against the source's 4/0",
 'stripped PRINT animal type': "2026-12-06: 4/0 against the source's 4/0",
 'void type': "2026-12-06: 4/0 against the source's 4/0",
 'bare type': "2026-12-06: 4/0 against the source's 4/0"}
