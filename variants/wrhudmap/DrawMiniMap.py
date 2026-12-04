# Spellings tried on wrhudmap:DrawMiniMap, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'lead': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX));\n'
           '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
           'sizeZ));\n',
           '    arrowX = (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX);\n'
           '    arrowY = (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ);\n'
           '    arrowX = x + (HudMapTexWidth / 2.0f + arrowX);\n'
           '    arrowY = y + (HudMapTexHeight / 2.0f + arrowY);\n')],
 'lead_interleave': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                      'sizeX));\n'
                      '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight '
                      '/ sizeZ));\n',
                      '    arrowX = (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX);\n'
                      '    arrowX = x + (HudMapTexWidth / 2.0f + arrowX);\n'
                      '    arrowY = (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ);\n'
                      '    arrowY = y + (HudMapTexHeight / 2.0f + arrowY);\n')],
 'pluseq': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
             'sizeX));\n'
             '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
             'sizeZ));\n',
             '    arrowX = (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX);\n'
             '    arrowY = (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ);\n'
             '    arrowX += HudMapTexWidth / 2.0f;\n'
             '    arrowY += HudMapTexHeight / 2.0f;\n'
             '    arrowX += x;\n'
             '    arrowY += y;\n')],
 'pluseq_il': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                'sizeX));\n'
                '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                'sizeZ));\n',
                '    arrowX = (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX);\n'
                '    arrowX += HudMapTexWidth / 2.0f;\n'
                '    arrowX += x;\n'
                '    arrowY = (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ);\n'
                '    arrowY += HudMapTexHeight / 2.0f;\n'
                '    arrowY += y;\n')],
 'pluseq2': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
              'sizeX));\n'
              '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
              'sizeZ));\n',
              '    arrowX = (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX) + HudMapTexWidth / 2.0f;\n'
              '    arrowY = (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ) + HudMapTexHeight / 2.0f;\n'
              '    arrowX += x;\n'
              '    arrowY += y;\n')],
 'pluseq3': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
              'sizeX));\n'
              '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
              'sizeZ));\n',
              '    arrowX = HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX);\n'
              '    arrowY = HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ);\n'
              '    arrowX += x;\n'
              '    arrowY += y;\n')],
 'x_plus_eq': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                'sizeX));\n'
                '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                'sizeZ));\n',
                '    arrowX = (JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX);\n'
                '    arrowY = (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ);\n'
                '    arrowX = x + (arrowX + HudMapTexWidth / 2.0f);\n'
                '    arrowY = y + (arrowY + HudMapTexHeight / 2.0f);\n')],
 'sum_left': [('    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
               'sizeX));\n'
               '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
               'sizeZ));\n',
               '    arrowX = x + ((JetSkis[0].position.x - centerX) * (HudMapTexWidth / sizeX) + HudMapTexWidth / '
               '2.0f);\n'
               '    arrowY = y + ((JetSkis[0].position.z - centerZ) * (HudMapTexHeight / sizeZ) + HudMapTexHeight / '
               '2.0f);\n')],
 'CX_CZ_AY_AX': [('    centerX = originX + sizeX / 2.0f;\n'
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n',
                  '    centerX = originX + sizeX / 2.0f;\n'
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n')],
 'CX_AX_CZ_AY': [('    centerX = originX + sizeX / 2.0f;\n'
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n',
                  '    centerX = originX + sizeX / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n'
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n')],
 'CZ_CX_AX_AY': [('    centerX = originX + sizeX / 2.0f;\n'
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n',
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    centerX = originX + sizeX / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n')],
 'CZ_CX_AY_AX': [('    centerX = originX + sizeX / 2.0f;\n'
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n',
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    centerX = originX + sizeX / 2.0f;\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n')],
 'CZ_AY_CX_AX': [('    centerX = originX + sizeX / 2.0f;\n'
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n',
                  '    centerZ = originZ + sizeZ / 2.0f;\n'
                  '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
                  'sizeZ));\n'
                  '    centerX = originX + sizeX / 2.0f;\n'
                  '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                  'sizeX));\n')],
 'off_seq': [('    f32 centerX;\n    f32 centerZ;\n', '    f32 offsetX;\n    f32 offsetZ;\n'),
             ('    centerX = originX + sizeX / 2.0f;\n'
              '    centerZ = originZ + sizeZ / 2.0f;\n'
              '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
              'sizeX));\n'
              '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
              'sizeZ));\n',
              '    offsetX = (JetSkis[0].position.x - (originX + sizeX / 2.0f)) * (HudMapTexWidth / sizeX);\n'
              '    offsetZ = (JetSkis[0].position.z - (originZ + sizeZ / 2.0f)) * (HudMapTexHeight / sizeZ);\n'
              '    arrowX = x + (HudMapTexWidth / 2.0f + offsetX);\n'
              '    arrowY = y + (HudMapTexHeight / 2.0f + offsetZ);\n')],
 'off_il': [('    f32 centerX;\n    f32 centerZ;\n', '    f32 offsetX;\n    f32 offsetZ;\n'),
            ('    centerX = originX + sizeX / 2.0f;\n'
             '    centerZ = originZ + sizeZ / 2.0f;\n'
             '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
             'sizeX));\n'
             '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight / '
             'sizeZ));\n',
             '    offsetX = (JetSkis[0].position.x - (originX + sizeX / 2.0f)) * (HudMapTexWidth / sizeX);\n'
             '    arrowX = x + (HudMapTexWidth / 2.0f + offsetX);\n'
             '    offsetZ = (JetSkis[0].position.z - (originZ + sizeZ / 2.0f)) * (HudMapTexHeight / sizeZ);\n'
             '    arrowY = y + (HudMapTexHeight / 2.0f + offsetZ);\n')],
 'off_seq_noparen': [('    f32 centerX;\n    f32 centerZ;\n', '    f32 offsetX;\n    f32 offsetZ;\n'),
                     ('    centerX = originX + sizeX / 2.0f;\n'
                      '    centerZ = originZ + sizeZ / 2.0f;\n'
                      '    arrowX = x + (HudMapTexWidth / 2.0f + (JetSkis[0].position.x - centerX) * (HudMapTexWidth / '
                      'sizeX));\n'
                      '    arrowY = y + (HudMapTexHeight / 2.0f + (JetSkis[0].position.z - centerZ) * (HudMapTexHeight '
                      '/ sizeZ));\n',
                      '    offsetX = (JetSkis[0].position.x - (originX + sizeX / 2.0f)) * (HudMapTexWidth / sizeX);\n'
                      '    offsetZ = (JetSkis[0].position.z - (originZ + sizeZ / 2.0f)) * (HudMapTexHeight / sizeZ);\n'
                      '    arrowX = x + HudMapTexWidth / 2.0f + offsetX;\n'
                      '    arrowY = y + HudMapTexHeight / 2.0f + offsetZ;\n')]}

TRIED = {'lead': "2026-12-04: 14/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'lead_interleave': "2026-12-04: 13/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'pluseq': "2026-12-04: 38/7 against the source's 17/0; seeded from an earlier agent's scratch file",
 'pluseq_il': "2026-12-04: 38/7 against the source's 17/0; seeded from an earlier agent's scratch file",
 'pluseq2': "2026-12-04: 41/7 against the source's 17/0; seeded from an earlier agent's scratch file",
 'pluseq3': "2026-12-04: 41/7 against the source's 17/0; seeded from an earlier agent's scratch file",
 'x_plus_eq': "2026-12-04: 14/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'sum_left': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'CX_CZ_AY_AX': "2026-12-04: 46/9 against the source's 17/0; seeded from an earlier agent's scratch file",
 'CX_AX_CZ_AY': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'CZ_CX_AX_AY': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'CZ_CX_AY_AX': "2026-12-04: 46/9 against the source's 17/0; seeded from an earlier agent's scratch file",
 'CZ_AY_CX_AX': "2026-12-04: 46/9 against the source's 17/0; seeded from an earlier agent's scratch file",
 'off_seq': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'off_il': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'off_seq_noparen': "2026-12-04: 52/22 against the source's 17/0; seeded from an earlier agent's scratch file"}
