# Spellings tried on wrAnim:PinLeftFootToPoseAtLowSpeedMaybe, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'no dx': [('    dx = toe->x - x;\n'
            '    dy = toe->y - y;\n'
            '    dz = toe->z - z;\n'
            '    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
            '    if ((toe->x - x) * up->x + (toe->y - y) * up->y + (toe->z - z) * up->z >= 0.0) {\n')],
 'reach inline': [('    reach = DIMS.footLength;\n', ''),
                  ('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                   '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                   '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
                   '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * DIMS.footLength;\n'
                   '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * DIMS.footLength;\n'
                   '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * DIMS.footLength;\n')],
 'slot bones': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                 '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                 '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
                 '    x = slot->bones[BONE_LEFT_FOOT].pos.x + slot->bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                 '    y = slot->bones[BONE_LEFT_FOOT].pos.y + slot->bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                 '    z = slot->bones[BONE_LEFT_FOOT].pos.z + slot->bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 'pos dir ptrs': [('    Vec* ankle;\n', '    Vec* ankle;\n    Vec* pos;\n    Vec* dir;\n'),
                  ('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                   '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                   '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
                   '    pos = &bones[BONE_LEFT_FOOT].pos;\n'
                   '    dir = &bones[BONE_LEFT_FOOT].dir;\n'
                   '    x = pos->x + dir->x * reach;\n'
                   '    y = pos->y + dir->y * reach;\n'
                   '    z = pos->z + dir->z * reach;\n')],
 'dir ptr': [('    Vec* ankle;\n', '    Vec* ankle;\n    Vec* dir;\n'),
             ('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
              '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
              '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
              '    dir = &bones[BONE_LEFT_FOOT].dir;\n'
              '    x = bones[BONE_LEFT_FOOT].pos.x + dir->x * reach;\n'
              '    y = bones[BONE_LEFT_FOOT].pos.y + dir->y * reach;\n'
              '    z = bones[BONE_LEFT_FOOT].pos.z + dir->z * reach;\n')],
 'pos ptr': [('    Vec* ankle;\n', '    Vec* ankle;\n    Vec* pos;\n'),
             ('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
              '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
              '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
              '    pos = &bones[BONE_LEFT_FOOT].pos;\n'
              '    x = pos->x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
              '    y = pos->y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
              '    z = pos->z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 'dx then x': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                '    dx = toe->x - x;\n'
                '    dy = toe->y - y;\n'
                '    dz = toe->z - z;\n'
                '    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                '    dx = toe->x - x;\n'
                '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                '    dy = toe->y - y;\n'
                '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                '    dz = toe->z - z;\n'
                '    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')],
 'le zero flipped': [('    dx = toe->x - x;\n'
                      '    dy = toe->y - y;\n'
                      '    dz = toe->z - z;\n'
                      '    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                      '    dx = toe->x - x;\n'
                      '    dy = toe->y - y;\n'
                      '    dz = toe->z - z;\n'
                      '    if (0.0 <= dx * up->x + dy * up->y + dz * up->z) {\n')],
 'z swapped': [('    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
                '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 'z reach first': [('    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
                    '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 'y before x': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                 '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                 '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
                 '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                 '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                 '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 'dy before dx': [('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                   '    dy = toe->y - y;\n    dx = toe->x - x;\n    dz = toe->z - z;\n')],
 'store y first': [('    toe->x = x;\n    toe->y = y;\n    toe->z = z;\n',
                    '    toe->y = y;\n    toe->x = x;\n    toe->z = z;\n')],
 'test yxz': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
               '    if (dy * up->y + dx * up->x + dz * up->z >= 0.0) {\n')],
 'test up first': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                    '    if (up->x * dx + up->y * dy + up->z * dz >= 0.0) {\n')],
 '003': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '010': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '011': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '020': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '022': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '030': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '033': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '100': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '101': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '110': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '111': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '112': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '113': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '121': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '122': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '131': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '133': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].dir.x * reach + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '200': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '202': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '211': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '212': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '220': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '221': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '222': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '223': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '232': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '233': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = bones[BONE_LEFT_FOOT].pos.x + reach * bones[BONE_LEFT_FOOT].dir.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '300': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '303': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '311': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '313': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].dir.y * reach + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '322': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '323': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + reach * bones[BONE_LEFT_FOOT].dir.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '330': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 '331': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].dir.z * reach + bones[BONE_LEFT_FOOT].pos.z;\n')],
 '332': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + reach * bones[BONE_LEFT_FOOT].dir.z;\n')],
 '333': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
          '    x = reach * bones[BONE_LEFT_FOOT].dir.x + bones[BONE_LEFT_FOOT].pos.x;\n'
          '    y = reach * bones[BONE_LEFT_FOOT].dir.y + bones[BONE_LEFT_FOOT].pos.y;\n'
          '    z = reach * bones[BONE_LEFT_FOOT].dir.z + bones[BONE_LEFT_FOOT].pos.z;\n')],
 'direct d loads': [('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                     '    dx = jetSki->riderJoints[JOINT_LEFT_TOE].pos.x - x;\n'
                     '    dy = jetSki->riderJoints[JOINT_LEFT_TOE].pos.y - y;\n'
                     '    dz = jetSki->riderJoints[JOINT_LEFT_TOE].pos.z - z;\n')],
 'joint ptr': [('    Vec* toe;\n', '    RiderJoint* toe;\n'),
               ('    toe = &jetSki->riderJoints[JOINT_LEFT_TOE].pos;\n',
                '    toe = &jetSki->riderJoints[JOINT_LEFT_TOE];\n'),
               ('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                '    dx = toe->pos.x - x;\n    dy = toe->pos.y - y;\n    dz = toe->pos.z - z;\n'),
               ('    toe->x = x;\n    toe->y = y;\n    toe->z = z;\n',
                '    toe->pos.x = x;\n    toe->pos.y = y;\n    toe->pos.z = z;\n')],
 'bone up ptr': [('    Vec* up;\n', '    BoneFrame* up;\n'),
                 ('    up = &bones[BONE_JETSKI].up;\n', '    up = &bones[BONE_JETSKI];\n'),
                 ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                  '    if (dx * up->up.x + dy * up->up.y + dz * up->up.z >= 0.0) {\n')],
 'joint ptr + bone up': [('    Vec* toe;\n', '    RiderJoint* toe;\n'),
                         ('    toe = &jetSki->riderJoints[JOINT_LEFT_TOE].pos;\n',
                          '    toe = &jetSki->riderJoints[JOINT_LEFT_TOE];\n'),
                         ('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                          '    dx = toe->pos.x - x;\n    dy = toe->pos.y - y;\n    dz = toe->pos.z - z;\n'),
                         ('    toe->x = x;\n    toe->y = y;\n    toe->z = z;\n',
                          '    toe->pos.x = x;\n    toe->pos.y = y;\n    toe->pos.z = z;\n'),
                         ('    Vec* up;\n', '    BoneFrame* up;\n'),
                         ('    up = &bones[BONE_JETSKI].up;\n', '    up = &bones[BONE_JETSKI];\n'),
                         ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                          '    if (dx * up->up.x + dy * up->up.y + dz * up->up.z >= 0.0) {\n')],
 'dot local': [('    f32 dz;\n', '    f32 dz;\n    f32 dot;\n'),
               ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                '    dot = dx * up->x + dy * up->y + dz * up->z;\n    if (dot >= 0.0) {\n')],
 'dot local first': [('    Vec* up;\n', '    f32 dot;\n    Vec* up;\n'),
                     ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                      '    dot = dx * up->x + dy * up->y + dz * up->z;\n    if (dot >= 0.0) {\n')],
 'dot inline': [('void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n',
                 'static inline f32 DotVec(f32 x, f32 y, f32 z, Vec* v) {\n'
                 '    return x * v->x + y * v->y + z * v->z;\n'
                 '}\n'
                 '\n'
                 'void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n'),
                ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                 '    if (DotVec(dx, dy, dz, up) >= 0.0) {\n')],
 'dot inline2': [('void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n',
                  'static inline f32 DotVec(Vec* v, f32 x, f32 y, f32 z) {\n'
                  '    return x * v->x + y * v->y + z * v->z;\n'
                  '}\n'
                  '\n'
                  'void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n'),
                 ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                  '    if (DotVec(up, dx, dy, dz) >= 0.0) {\n')],
 'toe loads after xyz': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                          '    dx = toe->x - x;\n'
                          '    dy = toe->y - y;\n'
                          '    dz = toe->z - z;\n',
                          '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                          '    dx = toe->x;\n'
                          '    dy = toe->y;\n'
                          '    dz = toe->z;\n'
                          '    dx -= x;\n'
                          '    dy -= y;\n'
                          '    dz -= z;\n')],
 'toe loads before xyz': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                           '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                           '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                           '    dx = toe->x - x;\n'
                           '    dy = toe->y - y;\n'
                           '    dz = toe->z - z;\n',
                           '    dx = toe->x;\n'
                           '    dy = toe->y;\n'
                           '    dz = toe->z;\n'
                           '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                           '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                           '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                           '    dx -= x;\n'
                           '    dy -= y;\n'
                           '    dz -= z;\n')],
 'neg sub': [('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
              '    dx = -x + toe->x;\n    dy = -y + toe->y;\n    dz = -z + toe->z;\n')],
 'x from pos then add': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n',
                          '    x = bones[BONE_LEFT_FOOT].pos.x;\n'
                          '    y = bones[BONE_LEFT_FOOT].pos.y;\n'
                          '    z = bones[BONE_LEFT_FOOT].pos.z;\n'
                          '    x += bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                          '    y += bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                          '    z += bones[BONE_LEFT_FOOT].dir.z * reach;\n')],
 'vec': [('    f32 x;\n    f32 y;\n    f32 z;\n', '    Vec target;\n'),
         ('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
          '    dx = toe->x - x;\n'
          '    dy = toe->y - y;\n'
          '    dz = toe->z - z;\n',
          '    target.x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
          '    target.y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
          '    target.z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
          '    dx = toe->x - target.x;\n'
          '    dy = toe->y - target.y;\n'
          '    dz = toe->z - target.z;\n'),
         ('    toe->x = x;\n    toe->y = y;\n    toe->z = z;\n', '    *toe = target;\n')],
 'vec_set': [('    f32 x;\n    f32 y;\n    f32 z;\n', '    Vec target;\n'),
             ('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
              '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
              '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
              '    dx = toe->x - x;\n'
              '    dy = toe->y - y;\n'
              '    dz = toe->z - z;\n',
              '    target.x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
              '    target.y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
              '    target.z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
              '    dx = toe->x - target.x;\n'
              '    dy = toe->y - target.y;\n'
              '    dz = toe->z - target.z;\n'),
             ('    toe->x = x;\n    toe->y = y;\n    toe->z = z;\n',
              '    toe->x = target.x;\n    toe->y = target.y;\n    toe->z = target.z;\n')],
 'foot_ptr': [('bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x', 'foot->pos.x + foot->dir.x'),
              ('bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y', 'foot->pos.y + foot->dir.y'),
              ('bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z', 'foot->pos.z + foot->dir.z'),
              ('    up = &bones[BONE_JETSKI].up;\n',
               '    up = &bones[BONE_JETSKI].up;\n    foot = &bones[BONE_LEFT_FOOT];\n'),
              ('    Vec* up;\n', '    Vec* up;\n    BoneFrame* foot;\n')],
 'nested': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n'
             '        return;\n'
             '    }\n'
             '    toe->x = x;\n'
             '    toe->y = y;\n'
             '    toe->z = z;\n'
             '    ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
             '    bones = slot->bones;\n'
             '    VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
             '    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
             '    VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n',
             '    if (dx * up->x + dy * up->y + dz * up->z < 0.0) {\n'
             '        toe->x = x;\n'
             '        toe->y = y;\n'
             '        toe->z = z;\n'
             '        ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
             '        bones = slot->bones;\n'
             '        VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
             '        prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
             '        VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n'
             '    }\n')],
 'nested_f': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n'
               '        return;\n'
               '    }\n'
               '    toe->x = x;\n'
               '    toe->y = y;\n'
               '    toe->z = z;\n'
               '    ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
               '    bones = slot->bones;\n'
               '    VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
               '    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
               '    VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n',
               '    if (dx * up->x + dy * up->y + dz * up->z < 0.0f) {\n'
               '        toe->x = x;\n'
               '        toe->y = y;\n'
               '        toe->z = z;\n'
               '        ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
               '        bones = slot->bones;\n'
               '        VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
               '        prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
               '        VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n'
               '    }\n')],
 'ge_f': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n'
           '        return;\n'
           '    }\n'
           '    toe->x = x;\n'
           '    toe->y = y;\n'
           '    toe->z = z;\n'
           '    ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
           '    bones = slot->bones;\n'
           '    VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
           '    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
           '    VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n',
           '    if (dx * up->x + dy * up->y + dz * up->z >= 0.0f) {\n'
           '        return;\n'
           '    }\n'
           '    toe->x = x;\n'
           '    toe->y = y;\n'
           '    toe->z = z;\n'
           '    ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
           '    bones = slot->bones;\n'
           '    VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
           '    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
           '    VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n')],
 'not_lt': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n'
             '        return;\n'
             '    }\n'
             '    toe->x = x;\n'
             '    toe->y = y;\n'
             '    toe->z = z;\n'
             '    ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
             '    bones = slot->bones;\n'
             '    VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
             '    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
             '    VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n',
             '    if (!(dx * up->x + dy * up->y + dz * up->z < 0.0)) {\n'
             '        return;\n'
             '    }\n'
             '    toe->x = x;\n'
             '    toe->y = y;\n'
             '    toe->z = z;\n'
             '    ankle = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;\n'
             '    bones = slot->bones;\n'
             '    VEC3_SET(*ankle, bones[BONE_LEFT_FOOT].pos);\n'
             '    prevBones = jetSki->poseSlots[jetSki->poseSlotPrev].bones;\n'
             '    VEC3_SET(prevBones[BONE_LEFT_FOOT].pos, *ankle);\n')],
 'no_toe': [('    toe = &jetSki->riderJoints[JOINT_LEFT_TOE].pos;\n', ''),
            ('    Vec* toe;\n', ''),
            ('toe->x - x;', 'jetSki->riderJoints[JOINT_LEFT_TOE].pos.x - x;'),
            ('toe->y - y;', 'jetSki->riderJoints[JOINT_LEFT_TOE].pos.y - y;'),
            ('toe->z - z;', 'jetSki->riderJoints[JOINT_LEFT_TOE].pos.z - z;'),
            ('    toe->x = x;', '    jetSki->riderJoints[JOINT_LEFT_TOE].pos.x = x;'),
            ('    toe->y = y;', '    jetSki->riderJoints[JOINT_LEFT_TOE].pos.y = y;'),
            ('    toe->z = z;', '    jetSki->riderJoints[JOINT_LEFT_TOE].pos.z = z;')],
 'xzy': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + dz * up->z + dy * up->y >= 0.0')],
 'xzy_sw': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + up->z * dz + up->y * dy >= 0.0')],
 'yxz_sw': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + up->x * dx + up->z * dz >= 0.0')],
 'yzx': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + dz * up->z + dx * up->x >= 0.0')],
 'yzx_sw': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + up->z * dz + up->x * dx >= 0.0')],
 'zxy': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + dx * up->x + dy * up->y >= 0.0')],
 'zxy_sw': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + up->x * dx + up->y * dy >= 0.0')],
 'zyx': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + dy * up->y + dx * up->x >= 0.0')],
 'zyx_sw': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + up->y * dy + up->x * dx >= 0.0')],
 'R xyz(0, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (dy * up->y + dz * up->z) >= 0.0')],
 'L xyz(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + dy * up->y + up->z * dz >= 0.0')],
 'R xyz(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (dy * up->y + up->z * dz) >= 0.0')],
 'L xyz(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + up->y * dy + dz * up->z >= 0.0')],
 'R xyz(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (up->y * dy + dz * up->z) >= 0.0')],
 'L xyz(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + up->y * dy + up->z * dz >= 0.0')],
 'R xyz(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (up->y * dy + up->z * dz) >= 0.0')],
 'L xyz(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + dy * up->y + dz * up->z >= 0.0')],
 'R xyz(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (dy * up->y + dz * up->z) >= 0.0')],
 'L xyz(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + dy * up->y + up->z * dz >= 0.0')],
 'R xyz(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (dy * up->y + up->z * dz) >= 0.0')],
 'L xyz(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + up->y * dy + dz * up->z >= 0.0')],
 'R xyz(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (up->y * dy + dz * up->z) >= 0.0')],
 'R xyz(1, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (up->y * dy + up->z * dz) >= 0.0')],
 'R xzy(0, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (dz * up->z + dy * up->y) >= 0.0')],
 'L xzy(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + dz * up->z + up->y * dy >= 0.0')],
 'R xzy(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (dz * up->z + up->y * dy) >= 0.0')],
 'L xzy(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + up->z * dz + dy * up->y >= 0.0')],
 'R xzy(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (up->z * dz + dy * up->y) >= 0.0')],
 'L xzy(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + up->z * dz + up->y * dy >= 0.0')],
 'R xzy(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dx * up->x + (up->z * dz + up->y * dy) >= 0.0')],
 'L xzy(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + dz * up->z + dy * up->y >= 0.0')],
 'R xzy(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (dz * up->z + dy * up->y) >= 0.0')],
 'L xzy(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + dz * up->z + up->y * dy >= 0.0')],
 'R xzy(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (dz * up->z + up->y * dy) >= 0.0')],
 'L xzy(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + up->z * dz + dy * up->y >= 0.0')],
 'R xzy(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (up->z * dz + dy * up->y) >= 0.0')],
 'R xzy(1, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->x * dx + (up->z * dz + up->y * dy) >= 0.0')],
 'R yxz(0, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (dx * up->x + dz * up->z) >= 0.0')],
 'L yxz(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + dx * up->x + up->z * dz >= 0.0')],
 'R yxz(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (dx * up->x + up->z * dz) >= 0.0')],
 'L yxz(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + up->x * dx + dz * up->z >= 0.0')],
 'R yxz(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (up->x * dx + dz * up->z) >= 0.0')],
 'L yxz(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + up->x * dx + up->z * dz >= 0.0')],
 'R yxz(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (up->x * dx + up->z * dz) >= 0.0')],
 'L yxz(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + dx * up->x + dz * up->z >= 0.0')],
 'R yxz(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (dx * up->x + dz * up->z) >= 0.0')],
 'L yxz(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + dx * up->x + up->z * dz >= 0.0')],
 'R yxz(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (dx * up->x + up->z * dz) >= 0.0')],
 'L yxz(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + up->x * dx + dz * up->z >= 0.0')],
 'R yxz(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (up->x * dx + dz * up->z) >= 0.0')],
 'R yxz(1, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (up->x * dx + up->z * dz) >= 0.0')],
 'R yzx(0, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (dz * up->z + dx * up->x) >= 0.0')],
 'L yzx(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + dz * up->z + up->x * dx >= 0.0')],
 'R yzx(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (dz * up->z + up->x * dx) >= 0.0')],
 'L yzx(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + up->z * dz + dx * up->x >= 0.0')],
 'R yzx(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (up->z * dz + dx * up->x) >= 0.0')],
 'L yzx(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + up->z * dz + up->x * dx >= 0.0')],
 'R yzx(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dy * up->y + (up->z * dz + up->x * dx) >= 0.0')],
 'L yzx(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + dz * up->z + dx * up->x >= 0.0')],
 'R yzx(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (dz * up->z + dx * up->x) >= 0.0')],
 'L yzx(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + dz * up->z + up->x * dx >= 0.0')],
 'R yzx(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (dz * up->z + up->x * dx) >= 0.0')],
 'L yzx(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + up->z * dz + dx * up->x >= 0.0')],
 'R yzx(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (up->z * dz + dx * up->x) >= 0.0')],
 'R yzx(1, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->y * dy + (up->z * dz + up->x * dx) >= 0.0')],
 'R zxy(0, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (dx * up->x + dy * up->y) >= 0.0')],
 'L zxy(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + dx * up->x + up->y * dy >= 0.0')],
 'R zxy(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (dx * up->x + up->y * dy) >= 0.0')],
 'L zxy(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + up->x * dx + dy * up->y >= 0.0')],
 'R zxy(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (up->x * dx + dy * up->y) >= 0.0')],
 'L zxy(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + up->x * dx + up->y * dy >= 0.0')],
 'R zxy(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (up->x * dx + up->y * dy) >= 0.0')],
 'L zxy(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + dx * up->x + dy * up->y >= 0.0')],
 'R zxy(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (dx * up->x + dy * up->y) >= 0.0')],
 'L zxy(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + dx * up->x + up->y * dy >= 0.0')],
 'R zxy(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (dx * up->x + up->y * dy) >= 0.0')],
 'L zxy(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + up->x * dx + dy * up->y >= 0.0')],
 'R zxy(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (up->x * dx + dy * up->y) >= 0.0')],
 'R zxy(1, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (up->x * dx + up->y * dy) >= 0.0')],
 'R zyx(0, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (dy * up->y + dx * up->x) >= 0.0')],
 'L zyx(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + dy * up->y + up->x * dx >= 0.0')],
 'R zyx(0, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (dy * up->y + up->x * dx) >= 0.0')],
 'L zyx(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + up->y * dy + dx * up->x >= 0.0')],
 'R zyx(0, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (up->y * dy + dx * up->x) >= 0.0')],
 'L zyx(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + up->y * dy + up->x * dx >= 0.0')],
 'R zyx(0, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'dz * up->z + (up->y * dy + up->x * dx) >= 0.0')],
 'L zyx(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + dy * up->y + dx * up->x >= 0.0')],
 'R zyx(1, 0, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (dy * up->y + dx * up->x) >= 0.0')],
 'L zyx(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + dy * up->y + up->x * dx >= 0.0')],
 'R zyx(1, 0, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (dy * up->y + up->x * dx) >= 0.0')],
 'L zyx(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + up->y * dy + dx * up->x >= 0.0')],
 'R zyx(1, 1, 0)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (up->y * dy + dx * up->x) >= 0.0')],
 'R zyx(1, 1, 1)': [('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'up->z * dz + (up->y * dy + up->x * dx) >= 0.0')],
 'vec_d': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    Vec d;\n'),
           ('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
            '    d.x = toe->x - x;\n    d.y = toe->y - y;\n    d.z = toe->z - z;\n'),
           ('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'd.x * up->x + d.y * up->y + d.z * up->z >= 0.0')],
 'vec_d_first': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                 ('    Vec* up;\n', '    Vec* up;\n    Vec d;\n'),
                 ('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                  '    d.x = toe->x - x;\n    d.y = toe->y - y;\n    d.z = toe->z - z;\n'),
                 ('dx * up->x + dy * up->y + dz * up->z >= 0.0', 'd.x * up->x + d.y * up->y + d.z * up->z >= 0.0')],
 'nod': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
         ('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n', ''),
         ('dx * up->x + dy * up->y + dz * up->z >= 0.0',
          '(toe->x - x) * up->x + (toe->y - y) * up->y + (toe->z - z) * up->z >= 0.0')],
 'twice': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
            '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
            '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
            '    dx = toe->x - x;\n'
            '    dy = toe->y - y;\n'
            '    dz = toe->z - z;\n',
            '    dx = toe->x - (bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach);\n'
            '    dy = toe->y - (bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach);\n'
            '    dz = toe->z - (bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach);\n'),
           ('    toe->x = x;\n    toe->y = y;\n    toe->z = z;\n',
            '    toe->x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
            '    toe->y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
            '    toe->z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'),
           ('    f32 x;\n    f32 y;\n    f32 z;\n', '')],
 'twice_xyz_after': [('    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                      '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                      '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                      '    dx = toe->x - x;\n'
                      '    dy = toe->y - y;\n'
                      '    dz = toe->z - z;\n',
                      '    dx = toe->x - (bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach);\n'
                      '    dy = toe->y - (bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach);\n'
                      '    dz = toe->z - (bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach);\n'),
                     ('    toe->x = x;\n    toe->y = y;\n    toe->z = z;\n',
                      '    x = bones[BONE_LEFT_FOOT].pos.x + bones[BONE_LEFT_FOOT].dir.x * reach;\n'
                      '    y = bones[BONE_LEFT_FOOT].pos.y + bones[BONE_LEFT_FOOT].dir.y * reach;\n'
                      '    z = bones[BONE_LEFT_FOOT].pos.z + bones[BONE_LEFT_FOOT].dir.z * reach;\n'
                      '    toe->x = x;\n'
                      '    toe->y = y;\n'
                      '    toe->z = z;\n')],
 'inline dot floats+vec': [('void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n',
                            'static inline f32 DotWithVec(f32 x, f32 y, f32 z, Vec* v) {\n'
                            '    return x * v->x + y * v->y + z * v->z;\n'
                            '}\n'
                            '\n'
                            'void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n'),
                           ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                            '    if (DotWithVec(dx, dy, dz, up) >= 0.0) {\n')],
 'inline dot vec+floats': [('void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n',
                            'static inline f32 DotWithVec(Vec* v, f32 x, f32 y, f32 z) {\n'
                            '    return x * v->x + y * v->y + z * v->z;\n'
                            '}\n'
                            '\n'
                            'void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n'),
                           ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                            '    if (DotWithVec(up, dx, dy, dz) >= 0.0) {\n')],
 'inline dot 6 floats': [('void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n',
                          'static inline f32 Dot3(f32 ax, f32 ay, f32 az, f32 bx, f32 by, f32 bz) {\n'
                          '    return ax * bx + ay * by + az * bz;\n'
                          '}\n'
                          '\n'
                          'void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n'),
                         ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                          '    if (Dot3(dx, dy, dz, up->x, up->y, up->z) >= 0.0) {\n')],
 'inline dot floats exprs': [('void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n',
                              'static inline f32 DotWithVec(f32 x, f32 y, f32 z, Vec* v) {\n'
                              '    return x * v->x + y * v->y + z * v->z;\n'
                              '}\n'
                              '\n'
                              'void PinLeftFootToPoseAtLowSpeedMaybe(JetSki* jetSki) {\n'),
                             ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                              '    if (DotWithVec(toe->x - x, toe->y - y, toe->z - z, up) >= 0.0) {\n')],
 'compound each': [('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                    '    dx = toe->x;\n'
                    '    dx -= x;\n'
                    '    dy = toe->y;\n'
                    '    dy -= y;\n'
                    '    dz = toe->z;\n'
                    '    dz -= z;\n')],
 'neg compound': [('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                   '    dx = -x;\n'
                   '    dy = -y;\n'
                   '    dz = -z;\n'
                   '    dx += toe->x;\n'
                   '    dy += toe->y;\n'
                   '    dz += toe->z;\n')],
 'x then sub': [('    dx = toe->x - x;\n    dy = toe->y - y;\n    dz = toe->z - z;\n',
                 '    dx = x;\n'
                 '    dy = y;\n'
                 '    dz = z;\n'
                 '    dx = toe->x - dx;\n'
                 '    dy = toe->y - dy;\n'
                 '    dz = toe->z - dz;\n')],
 'dead mag': [('    s32 skeleton;\n', '    s32 skeleton;\n    f32 mag;\n'),
              ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
               '    mag = dx * dx + dy * dy + dz * dz;\n    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')],
 'dead dx only': [('    s32 skeleton;\n', '    s32 skeleton;\n    f32 mag;\n'),
                  ('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                   '    mag = dx;\n    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')],
 'stripped PRINT dx': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                        '    ("dx %f", dx);\n    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')],
 'stripped PRINT dx dy dz': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                              '    ("d %f %f %f", dx, dy, dz);\n'
                              '    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')],
 'stripped PRINT dz dx': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
                           '    ("%f %f", dz, dx);\n    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')],
 'void dx': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
              '    (void)dx;\n    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')],
 'bare dx': [('    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n',
              '    dx;\n    if (dx * up->x + dy * up->y + dz * up->z >= 0.0) {\n')]}

TRIED = {'no dx': "2026-12-04: 10/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'reach inline': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'slot bones': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'pos dir ptrs': "2026-12-04: 16/6 against the source's 6/0; seeded from an earlier agent's scratch file",
 'dir ptr': "2026-12-04: 16/6 against the source's 6/0; seeded from an earlier agent's scratch file",
 'pos ptr': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'dx then x': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'le zero flipped': "2026-12-04: 31/1 against the source's 6/0; seeded from an earlier agent's scratch file",
 'z swapped': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'z reach first': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'y before x': "2026-12-04: 15/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'dy before dx': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'store y first': "2026-12-04: 6/4 against the source's 6/0; seeded from an earlier agent's scratch file",
 'test yxz': "2026-12-04: 14/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'test up first': "2026-12-04: 10/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 '003': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '010': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '011': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '020': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '022': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '030': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '033': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '100': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '101': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '110': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '111': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '112': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '113': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '121': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '122': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '131': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '133': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '200': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '202': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '211': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '212': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '220': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '221': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '222': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '223': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '232': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '233': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '300': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '303': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '311': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '313': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '322': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '323': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '330': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '331': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '332': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 '333': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'direct d loads': "2026-12-04: 28/7 against the source's 6/0; seeded from an earlier agent's scratch file",
 'joint ptr': "2026-12-04: 8/4 against the source's 6/0; seeded from an earlier agent's scratch file",
 'bone up ptr': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'joint ptr + bone up': "2026-12-04: 8/4 against the source's 6/0; seeded from an earlier agent's scratch file",
 'dot local': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'dot local first': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'dot inline': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'dot inline2': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'toe loads after xyz': "2026-12-04: 28/7 against the source's 6/0; seeded from an earlier agent's scratch file",
 'toe loads before xyz': "2026-12-04: 28/7 against the source's 6/0; seeded from an earlier agent's scratch file",
 'neg sub': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'x from pos then add': "2026-12-04: 13/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'vec': "2026-12-04: 75/40 against the source's 6/0; seeded from an earlier agent's scratch file",
 'vec_set': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'foot_ptr': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'nested': "2026-12-04: 8/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'nested_f': "2026-12-04: 9/3 against the source's 6/0; seeded from an earlier agent's scratch file",
 'ge_f': "2026-12-04: 7/1 against the source's 6/0; seeded from an earlier agent's scratch file",
 'not_lt': "2026-12-04: 8/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'no_toe': "2026-12-04: 29/11 against the source's 6/0; seeded from an earlier agent's scratch file",
 'xzy': "2026-12-04: 23/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'xzy_sw': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'yxz_sw': "2026-12-04: 16/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'yzx': "2026-12-04: 23/16 against the source's 6/0; seeded from an earlier agent's scratch file",
 'yzx_sw': "2026-12-04: 24/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'zxy': "2026-12-04: 23/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'zxy_sw': "2026-12-04: 24/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'zyx': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'zyx_sw': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(0, 0, 0)': "2026-12-04: 23/16 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xyz(0, 0, 1)': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(0, 0, 1)': "2026-12-04: 23/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xyz(0, 1, 0)': "2026-12-04: 8/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(0, 1, 0)': "2026-12-04: 25/13 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xyz(0, 1, 1)': "2026-12-04: 10/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(0, 1, 1)': "2026-12-04: 23/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xyz(1, 0, 0)': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(1, 0, 0)': "2026-12-04: 26/16 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xyz(1, 0, 1)': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(1, 0, 1)': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xyz(1, 1, 0)': "2026-12-04: 8/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(1, 1, 0)': "2026-12-04: 26/13 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xyz(1, 1, 1)': "2026-12-04: 24/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(0, 0, 0)': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xzy(0, 0, 1)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(0, 0, 1)': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xzy(0, 1, 0)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(0, 1, 0)': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xzy(0, 1, 1)': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(0, 1, 1)': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xzy(1, 0, 0)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(1, 0, 0)': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xzy(1, 0, 1)': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(1, 0, 1)': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L xzy(1, 1, 0)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(1, 1, 0)': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R xzy(1, 1, 1)': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(0, 0, 0)': "2026-12-04: 23/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yxz(0, 0, 1)': "2026-12-04: 18/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(0, 0, 1)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yxz(0, 1, 0)': "2026-12-04: 18/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(0, 1, 0)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yxz(0, 1, 1)': "2026-12-04: 16/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(0, 1, 1)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yxz(1, 0, 0)': "2026-12-04: 14/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(1, 0, 0)': "2026-12-04: 24/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yxz(1, 0, 1)': "2026-12-04: 18/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(1, 0, 1)': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yxz(1, 1, 0)': "2026-12-04: 18/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(1, 1, 0)': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yxz(1, 1, 1)': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(0, 0, 0)': "2026-12-04: 23/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yzx(0, 0, 1)': "2026-12-04: 26/16 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(0, 0, 1)': "2026-12-04: 23/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yzx(0, 1, 0)': "2026-12-04: 23/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(0, 1, 0)': "2026-12-04: 23/13 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yzx(0, 1, 1)': "2026-12-04: 25/14 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(0, 1, 1)': "2026-12-04: 23/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yzx(1, 0, 0)': "2026-12-04: 25/13 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(1, 0, 0)': "2026-12-04: 24/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yzx(1, 0, 1)': "2026-12-04: 26/13 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(1, 0, 1)': "2026-12-04: 24/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L yzx(1, 1, 0)': "2026-12-04: 23/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(1, 1, 0)': "2026-12-04: 24/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R yzx(1, 1, 1)': "2026-12-04: 24/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(0, 0, 0)': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zxy(0, 0, 1)': "2026-12-04: 24/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(0, 0, 1)': "2026-12-04: 8/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zxy(0, 1, 0)': "2026-12-04: 23/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(0, 1, 0)': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zxy(0, 1, 1)': "2026-12-04: 24/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(0, 1, 1)': "2026-12-04: 8/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zxy(1, 0, 0)': "2026-12-04: 23/13 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(1, 0, 0)': "2026-12-04: 8/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zxy(1, 0, 1)': "2026-12-04: 24/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(1, 0, 1)': "2026-12-04: 10/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zxy(1, 1, 0)': "2026-12-04: 23/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(1, 1, 0)': "2026-12-04: 9/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zxy(1, 1, 1)': "2026-12-04: 10/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(0, 0, 0)': "2026-12-04: 14/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zyx(0, 0, 1)': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(0, 0, 1)': "2026-12-04: 18/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zyx(0, 1, 0)': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(0, 1, 0)': "2026-12-04: 14/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zyx(0, 1, 1)': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(0, 1, 1)': "2026-12-04: 18/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zyx(1, 0, 0)': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(1, 0, 0)': "2026-12-04: 18/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zyx(1, 0, 1)': "2026-12-04: 24/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(1, 0, 1)': "2026-12-04: 16/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'L zyx(1, 1, 0)': "2026-12-04: 26/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(1, 1, 0)': "2026-12-04: 18/10 against the source's 6/0; seeded from an earlier agent's scratch file",
 'R zyx(1, 1, 1)': "2026-12-04: 16/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'vec_d': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'vec_d_first': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'nod': "2026-12-04: 10/2 against the source's 6/0; seeded from an earlier agent's scratch file",
 'twice': "2026-12-04: 41/12 against the source's 6/0; seeded from an earlier agent's scratch file",
 'twice_xyz_after': "2026-12-04: 22/8 against the source's 6/0; seeded from an earlier agent's scratch file",
 'inline dot floats+vec': "2026-12-05: 6/0 against the source's 6/0",
 'inline dot vec+floats': "2026-12-05: 6/0 against the source's 6/0",
 'inline dot 6 floats': "2026-12-05: 6/0 against the source's 6/0",
 'inline dot floats exprs': "2026-12-05: 6/0 against the source's 6/0",
 'compound each': "2026-12-05: 28/7 against the source's 6/0",
 'neg compound': "2026-12-05: 28/13 against the source's 6/0",
 'x then sub': "2026-12-05: 6/0 against the source's 6/0",
 'dead mag': "2026-12-05: 0/0 against the source's 6/0; fakematch",
 'dead dx only': "2026-12-05: 0/0 against the source's 6/0; fakematch",
 'stripped PRINT dx': "2026-12-06: 6/0 against the source's 6/0",
 'stripped PRINT dx dy dz': "2026-12-06: 6/0 against the source's 6/0",
 'stripped PRINT dz dx': "2026-12-06: 6/0 against the source's 6/0",
 'void dx': "2026-12-06: 11/0 against the source's 6/0",
 'bare dx': "2026-12-06: 6/0 against the source's 6/0"}
