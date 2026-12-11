# Spellings tried on wrRiderPose:BuildRegularPose, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'dz before savedExtraBlend': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                               ('    f32 savedExtraBlend;\n', '    f32 dz;\n    f32 savedExtraBlend;\n')],
 'dz before savedBlend': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                          ('    f32 savedBlend;\n', '    f32 dz;\n    f32 savedBlend;\n')],
 'dz before yawBlend': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                        ('    f32 yawBlend;\n', '    f32 dz;\n    f32 yawBlend;\n')],
 'dz before t': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                 ('    f32 t;\n', '    f32 dz;\n    f32 t;\n')],
 'dz before stiffness': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                         ('    f32 stiffness;\n', '    f32 dz;\n    f32 stiffness;\n')],
 'dz before invStiffness': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                            ('    f32 invStiffness;\n', '    f32 dz;\n    f32 invStiffness;\n')],
 'dz before gain': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                    ('    f32 gain;\n', '    f32 dz;\n    f32 gain;\n')],
 'dz before lookBlend': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                         ('    f32 lookBlend;\n', '    f32 dz;\n    f32 lookBlend;\n')],
 'dz before keep': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                    ('    f32 keep;\n', '    f32 dz;\n    f32 keep;\n')],
 'dz before dotUp': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                     ('    f32 dotUp;\n', '    f32 dz;\n    f32 dotUp;\n')],
 'dz before dotFwd': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                      ('    f32 dotFwd;\n', '    f32 dz;\n    f32 dotFwd;\n')],
 'dz before sx': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 sx;\n', '    f32 dz;\n    f32 sx;\n')],
 'dz before sy': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 sy;\n', '    f32 dz;\n    f32 sy;\n')],
 'dz before sz': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 sz;\n', '    f32 dz;\n    f32 sz;\n')],
 'dz before rx': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 rx;\n', '    f32 dz;\n    f32 rx;\n')],
 'dz before ry': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 ry;\n', '    f32 dz;\n    f32 ry;\n')],
 'dz before rz': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 rz;\n', '    f32 dz;\n    f32 rz;\n')],
 'dz before oy': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 oy;\n', '    f32 dz;\n    f32 oy;\n')],
 'dz before oz': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 oz;\n', '    f32 dz;\n    f32 oz;\n')],
 'dz before cx': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 cx;\n', '    f32 dz;\n    f32 cx;\n')],
 'dz before cy': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 cy;\n', '    f32 dz;\n    f32 cy;\n')],
 'dz before cz': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                  ('    f32 cz;\n', '    f32 dz;\n    f32 cz;\n')],
 'dz before lim': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                   ('    f32 lim;\n', '    f32 dz;\n    f32 lim;\n')],
 'dz before restLen': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                       ('    f32 restLen;\n', '    f32 dz;\n    f32 restLen;\n')],
 'dz before len': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                   ('    f32 len;\n', '    f32 dz;\n    f32 len;\n')],
 'dz before spring': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                      ('    f32 spring;\n', '    f32 dz;\n    f32 spring;\n')],
 'dz before follow': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                      ('    f32 follow;\n', '    f32 dz;\n    f32 follow;\n')],
 'dz before lift': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                    ('    f32 lift;\n', '    f32 dz;\n    f32 lift;\n')],
 'dz before baseX': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                     ('    f32 baseX;\n', '    f32 dz;\n    f32 baseX;\n')],
 'dz before maxLenSq': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                        ('    f32 maxLenSq;\n', '    f32 dz;\n    f32 maxLenSq;\n')],
 'dz before upScale': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                       ('    f32 upScale;\n', '    f32 dz;\n    f32 upScale;\n')],
 'dz before sinA': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                    ('    f32 sinA;\n', '    f32 dz;\n    f32 sinA;\n')],
 'dz before cosA': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                    ('    f32 cosA;\n', '    f32 dz;\n    f32 cosA;\n')],
 'dz before k': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                 ('    f32 k;\n', '    f32 dz;\n    f32 k;\n')],
 'dz after k': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dy;\n'),
                ('    f32 k;\n', '    f32 k;\n    f32 dz;\n')],
 'dx dz dy': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx;\n    f32 dz;\n    f32 dy;\n')],
 'dy dx dz': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dy;\n    f32 dx;\n    f32 dz;\n')],
 'dy dz dx': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dy;\n    f32 dz;\n    f32 dx;\n')],
 'dz dx dy': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dz;\n    f32 dx;\n    f32 dy;\n')],
 'dz dy dx': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dz;\n    f32 dy;\n    f32 dx;\n')],
 'one line': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dx, dy, dz;\n')],
 'one line zxy': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dz, dx, dy;\n')],
 'restLen before rel.y': [('    restLen = sqrtf(rest.x * rest.x + rest.y * rest.y + rest.z * rest.z);\n', ''),
                          ('    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n',
                           '    restLen = sqrtf(rest.x * rest.x + rest.y * rest.y + rest.z * rest.z);\n'
                           '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n')],
 'rest': [('sqrtf(rest.x * rest.x + rest.y * rest.y + rest.z * rest.z)', 'sqrtf(LenSq(rest.x, rest.y, rest.z))')],
 'rel': [('sqrtf(rel.x * rel.x + rel.y * rel.y + rel.z * rel.z)', 'sqrtf(LenSq(rel.x, rel.y, rel.z))')],
 'mid2': [('sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z)', 'sqrtf(LenSq(mid2.x, mid2.y, mid2.z))')],
 'mid1': [('sqrtf(mid1.x * mid1.x + mid1.y * mid1.y + mid1.z * mid1.z)', 'sqrtf(LenSq(mid1.x, mid1.y, mid1.z))')],
 'mid0': [('sqrtf(mid0.x * mid0.x + mid0.y * mid0.y + mid0.z * mid0.z)', 'sqrtf(LenSq(mid0.x, mid0.y, mid0.z))')],
 'allvec': [('sqrtf(rest.x * rest.x + rest.y * rest.y + rest.z * rest.z)', 'sqrtf(LenSq(rest.x, rest.y, rest.z))'),
            ('sqrtf(rel.x * rel.x + rel.y * rel.y + rel.z * rel.z)', 'sqrtf(LenSq(rel.x, rel.y, rel.z))'),
            ('sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z)', 'sqrtf(LenSq(mid2.x, mid2.y, mid2.z))'),
            ('sqrtf(mid1.x * mid1.x + mid1.y * mid1.y + mid1.z * mid1.z)', 'sqrtf(LenSq(mid1.x, mid1.y, mid1.z))'),
            ('sqrtf(mid0.x * mid0.x + mid0.y * mid0.y + mid0.z * mid0.z)', 'sqrtf(LenSq(mid0.x, mid0.y, mid0.z))')],
 'allvec+cx': [('sqrtf(rest.x * rest.x + rest.y * rest.y + rest.z * rest.z)', 'sqrtf(LenSq(rest.x, rest.y, rest.z))'),
               ('sqrtf(rel.x * rel.x + rel.y * rel.y + rel.z * rel.z)', 'sqrtf(LenSq(rel.x, rel.y, rel.z))'),
               ('sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z)', 'sqrtf(LenSq(mid2.x, mid2.y, mid2.z))'),
               ('sqrtf(mid1.x * mid1.x + mid1.y * mid1.y + mid1.z * mid1.z)', 'sqrtf(LenSq(mid1.x, mid1.y, mid1.z))'),
               ('sqrtf(mid0.x * mid0.x + mid0.y * mid0.y + mid0.z * mid0.z)', 'sqrtf(LenSq(mid0.x, mid0.y, mid0.z))'),
               ('sqrtf(cx * cx + cy * cy + cz * cz)', 'sqrtf(LenSq(cx, cy, cz))')],
 'cx': [('sqrtf(cx * cx + cy * cy + cz * cz)', 'sqrtf(LenSq(cx, cy, cz))')],
 'z->sz': [('    dz = (pelvisJoint->z + ', '    sz = (pelvisJoint->z + '),
           ('    rel.z = (prevZ + dz) - 0.5', '    rel.z = (prevZ + sz) - 0.5'),
           ('    dz -= spring * rel.z;\n', '    sz -= spring * rel.z;\n'),
           ('    cz = dz * k;\n', '    cz = sz * k;\n')],
 'y->sy': [('    dy = (pelvisJoint->y + ', '    sy = (pelvisJoint->y + '),
           ('    rel.y = (prevY + dy) - 0.5', '    rel.y = (prevY + sy) - 0.5'),
           ('    dy -= spring * rel.y;\n', '    sy -= spring * rel.y;\n'),
           ('    cy = dy * k;\n', '    cy = sy * k;\n')],
 'x->sx': [('    dx = (pelvisJoint->x + ', '    sx = (pelvisJoint->x + '),
           ('    rel.x = (prevX + dx) - 0.5', '    rel.x = (prevX + sx) - 0.5'),
           ('    dx -= spring * rel.x;\n', '    sx -= spring * rel.x;\n'),
           ('    cx = dx * k;\n', '    cx = sx * k;\n')],
 'xyz->s': [('    dx = (pelvisJoint->x + ', '    sx = (pelvisJoint->x + '),
            ('    rel.x = (prevX + dx) - 0.5', '    rel.x = (prevX + sx) - 0.5'),
            ('    dx -= spring * rel.x;\n', '    sx -= spring * rel.x;\n'),
            ('    cx = dx * k;\n', '    cx = sx * k;\n'),
            ('    dy = (pelvisJoint->y + ', '    sy = (pelvisJoint->y + '),
            ('    rel.y = (prevY + dy) - 0.5', '    rel.y = (prevY + sy) - 0.5'),
            ('    dy -= spring * rel.y;\n', '    sy -= spring * rel.y;\n'),
            ('    cy = dy * k;\n', '    cy = sy * k;\n'),
            ('    dz = (pelvisJoint->z + ', '    sz = (pelvisJoint->z + '),
            ('    rel.z = (prevZ + dz) - 0.5', '    rel.z = (prevZ + sz) - 0.5'),
            ('    dz -= spring * rel.z;\n', '    sz -= spring * rel.z;\n'),
            ('    cz = dz * k;\n', '    cz = sz * k;\n')],
 'yz->s': [('    dy = (pelvisJoint->y + ', '    sy = (pelvisJoint->y + '),
           ('    rel.y = (prevY + dy) - 0.5', '    rel.y = (prevY + sy) - 0.5'),
           ('    dy -= spring * rel.y;\n', '    sy -= spring * rel.y;\n'),
           ('    cy = dy * k;\n', '    cy = sy * k;\n'),
           ('    dz = (pelvisJoint->z + ', '    sz = (pelvisJoint->z + '),
           ('    rel.z = (prevZ + dz) - 0.5', '    rel.z = (prevZ + sz) - 0.5'),
           ('    dz -= spring * rel.z;\n', '    sz -= spring * rel.z;\n'),
           ('    cz = dz * k;\n', '    cz = sz * k;\n')],
 'xz->s': [('    dx = (pelvisJoint->x + ', '    sx = (pelvisJoint->x + '),
           ('    rel.x = (prevX + dx) - 0.5', '    rel.x = (prevX + sx) - 0.5'),
           ('    dx -= spring * rel.x;\n', '    sx -= spring * rel.x;\n'),
           ('    cx = dx * k;\n', '    cx = sx * k;\n'),
           ('    dz = (pelvisJoint->z + ', '    sz = (pelvisJoint->z + '),
           ('    rel.z = (prevZ + dz) - 0.5', '    rel.z = (prevZ + sz) - 0.5'),
           ('    dz -= spring * rel.z;\n', '    sz -= spring * rel.z;\n'),
           ('    cz = dz * k;\n', '    cz = sz * k;\n')],
 'sb': [('    f32 savedBlend;\n', ''), ('    f32 sz;\n', '    f32 sz;\n    f32 savedBlend;\n')],
 'dz+sb': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', '    f32 dz;\n    f32 dx;\n    f32 dy;\n'),
           ('    f32 savedBlend;\n', ''),
           ('    f32 sz;\n', '    f32 sz;\n    f32 savedBlend;\n')],
 'st if': [('    stiffness = lbl_8016F7B0[jetSki->character] < 250.0f ? 5.0f * (25.0f + (250.0f - '
            'lbl_8016F7B0[jetSki->character])) : 125.0f;\n',
            '    if (lbl_8016F7B0[jetSki->character] < 250.0f) {\n'
            '        stiffness = 5.0f * (25.0f + (250.0f - lbl_8016F7B0[jetSki->character]));\n'
            '    } else {\n'
            '        stiffness = 125.0f;\n'
            '    }\n')],
 'sy*=follow after follow': [('    sy = ApplyRiderBobMaybe(playerId, sy);\n'
                              '    follow = pelvisSpring[1][jetSki->character];\n',
                              '    sy = ApplyRiderBobMaybe(playerId, sy);\n'
                              '    follow = pelvisSpring[1][jetSki->character];\n'
                              '    sy *= follow;\n'),
                             ('(sy * follow + (', '(sy + (')],
 'sy*=follow after prev': [('    follow = pelvisSpring[1][jetSki->character];\n'
                            '    prevX = pelvis->pos.x;\n'
                            '    prevY = pelvis->pos.y;\n'
                            '    prevZ = pelvis->pos.z;\n',
                            '    follow = pelvisSpring[1][jetSki->character];\n'
                            '    prevX = pelvis->pos.x;\n'
                            '    prevY = pelvis->pos.y;\n'
                            '    prevZ = pelvis->pos.z;\n'
                            '    sy *= follow;\n'),
                           ('(sy * follow + (', '(sy + (')],
 'follow after prev': [('    follow = pelvisSpring[1][jetSki->character];\n'
                        '    prevX = pelvis->pos.x;\n'
                        '    prevY = pelvis->pos.y;\n'
                        '    prevZ = pelvis->pos.z;\n',
                        '    prevX = pelvis->pos.x;\n'
                        '    prevY = pelvis->pos.y;\n'
                        '    prevZ = pelvis->pos.z;\n'
                        '    follow = pelvisSpring[1][jetSki->character];\n')],
 '1-follow in keep': [('* (1.0f - follow)))', '* keep))'),
                      ('    follow = pelvisSpring[1][jetSki->character];\n',
                       '    follow = pelvisSpring[1][jetSki->character];\n    keep = 1.0f - follow;\n')],
 'hips xyz': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
               '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
               'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
               '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
               'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
               '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
               'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n',
               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
               '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
               '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
               'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
               '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
               'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
               '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
               'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips interleaved xyz': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n'
                           '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.y);\n',
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.y);\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n')],
 'hint1=Vec hint0=d': [('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                        '    dx = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                       ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                        '    dy = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                       ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                        '    dz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                       ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                        '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, dx, dy, dz);\n')],
 'hint1=Vec hint0=o': [('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                        '    ox = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                       ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                        '    oy = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                       ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                        '    oz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                       ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                        '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, ox, oy, oz);\n')],
 'hint1=Vec hint0=r': [('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                        '    rx = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                       ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                        '    ry = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                       ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                        '    rz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                       ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                        '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, rx, ry, rz);\n')],
 'hint1=d hint0=Vec': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                        '    dx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                       ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                        '    dy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                       ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                        '    dz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                       ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                        '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, dx, dy, dz);\n')],
 'hint1=d hint0=o': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                      '    dx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                     ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                      '    dy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                     ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                      '    dz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                     ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                      '    ox = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                     ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                      '    oy = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                     ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                      '    oz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                     ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                      '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, ox, oy, oz);\n'),
                     ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                      '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, dx, dy, dz);\n')],
 'hint1=d hint0=r': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                      '    dx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                     ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                      '    dy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                     ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                      '    dz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                     ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                      '    rx = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                     ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                      '    ry = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                     ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                      '    rz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                     ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                      '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, rx, ry, rz);\n'),
                     ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                      '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, dx, dy, dz);\n')],
 'hint1=o hint0=Vec': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                        '    ox = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                       ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                        '    oy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                       ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                        '    oz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                       ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                        '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, ox, oy, oz);\n')],
 'hint1=o hint0=d': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                      '    ox = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                     ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                      '    oy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                     ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                      '    oz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                     ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                      '    dx = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                     ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                      '    dy = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                     ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                      '    dz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                     ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                      '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, dx, dy, dz);\n'),
                     ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                      '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, ox, oy, oz);\n')],
 'hint1=o hint0=r': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                      '    ox = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                     ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                      '    oy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                     ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                      '    oz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                     ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                      '    rx = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                     ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                      '    ry = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                     ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                      '    rz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                     ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                      '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, rx, ry, rz);\n'),
                     ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                      '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, ox, oy, oz);\n')],
 'hint1=r hint0=Vec': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                        '    rx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                       ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                        '    ry = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                       ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                        '    rz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                        'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                       ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                        '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                        'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, rx, ry, rz);\n')],
 'hint1=r hint0=d': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                      '    rx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                     ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                      '    ry = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                     ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                      '    rz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                     ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                      '    dx = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                     ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                      '    dy = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                     ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                      '    dz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                     ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                      '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, dx, dy, dz);\n'),
                     ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                      '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, rx, ry, rz);\n')],
 'hint1=r hint0=o': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n',
                      '    rx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'),
                     ('    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n',
                      '    ry = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'),
                     ('    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                      '    rz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'),
                     ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n',
                      '    ox = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n'),
                     ('    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n',
                      '    oy = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n'),
                     ('    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                      '    oz = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n'),
                     ('                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n',
                      '                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, '
                      'DIMS.shinLength * DIMS.shinLength, ox, oy, oz);\n'),
                     ('                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);\n',
                      '                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * '
                      'DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, rx, ry, rz);\n')],
 'all inline': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
                 '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
                 '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
                 '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                 'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                 '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                 'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
                 '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
                 'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
                 '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                 '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                 '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                 '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                 '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                 '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n',
                 '    slot->bones[BONE_LEFT_THIGH].pos.x = slot->bones[BONE_PELVIS].pos.x + '
                 'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine + DIMS.hipHalfWidth * '
                 '(slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                 'slot->bones[BONE_PELVIS].dir.y);\n'
                 '    slot->bones[BONE_LEFT_THIGH].pos.y = slot->bones[BONE_PELVIS].pos.y + '
                 'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine + DIMS.hipHalfWidth * '
                 '(slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                 'slot->bones[BONE_PELVIS].dir.z);\n'
                 '    slot->bones[BONE_LEFT_THIGH].pos.z = slot->bones[BONE_PELVIS].pos.z + '
                 'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine + DIMS.hipHalfWidth * '
                 '(slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                 'slot->bones[BONE_PELVIS].dir.x);\n'
                 '    slot->bones[BONE_RIGHT_THIGH].pos.x = slot->bones[BONE_PELVIS].pos.x + '
                 'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine - DIMS.hipHalfWidth * '
                 '(slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                 'slot->bones[BONE_PELVIS].dir.y);\n'
                 '    slot->bones[BONE_RIGHT_THIGH].pos.y = slot->bones[BONE_PELVIS].pos.y + '
                 'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine - DIMS.hipHalfWidth * '
                 '(slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                 'slot->bones[BONE_PELVIS].dir.z);\n'
                 '    slot->bones[BONE_RIGHT_THIGH].pos.z = slot->bones[BONE_PELVIS].pos.z + '
                 'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine - DIMS.hipHalfWidth * '
                 '(slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                 'slot->bones[BONE_PELVIS].dir.x);\n')],
 's inline': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
               '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
               'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
               '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
               'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
               '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
               'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
               '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
               '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
               '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
               '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
               '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
               '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n',
               '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
               '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
               'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
               '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
               'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
               '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
               'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
               '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
               'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
               '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
               'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
               '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
               'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n')],
 'base inline': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                  'DIMS.pelvisToHipLine;\n'
                  '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                  'DIMS.pelvisToHipLine;\n'
                  '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                  'DIMS.pelvisToHipLine;\n'
                  '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                  'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                  '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                  'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
                  '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
                  'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
                  '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                  '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                  '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                  '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                  '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                  '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n',
                  '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                  'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                  '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                  'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
                  '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
                  'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
                  '    slot->bones[BONE_LEFT_THIGH].pos.x = slot->bones[BONE_PELVIS].pos.x + '
                  'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine + sx;\n'
                  '    slot->bones[BONE_LEFT_THIGH].pos.y = slot->bones[BONE_PELVIS].pos.y + '
                  'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine + sy;\n'
                  '    slot->bones[BONE_LEFT_THIGH].pos.z = slot->bones[BONE_PELVIS].pos.z + '
                  'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine + sz;\n'
                  '    slot->bones[BONE_RIGHT_THIGH].pos.x = slot->bones[BONE_PELVIS].pos.x + '
                  'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine - sx;\n'
                  '    slot->bones[BONE_RIGHT_THIGH].pos.y = slot->bones[BONE_PELVIS].pos.y + '
                  'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine - sy;\n'
                  '    slot->bones[BONE_RIGHT_THIGH].pos.z = slot->bones[BONE_PELVIS].pos.z + '
                  'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine - sz;\n')],
 'prev via slot': [('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n',
                    '    prevX = slot->bones[BONE_PELVIS].pos.x;\n'
                    '    prevY = slot->bones[BONE_PELVIS].pos.y;\n'
                    '    prevZ = slot->bones[BONE_PELVIS].pos.z;\n')],
 'follow before call': [('    follow = pelvisSpring[1][jetSki->character];\n', ''),
                        ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                         '    follow = pelvisSpring[1][jetSki->character];\n'
                         '    sy = ApplyRiderBobMaybe(playerId, sy);\n')],
 'pelvis pos via pelvis ptr in dx': [('0.9f * (slot->bones[BONE_PELVIS].pos.x', '0.9f * (pelvis->pos.x'),
                                     ('0.9f * (slot->bones[BONE_PELVIS].pos.z', '0.9f * (pelvis->pos.z'),
                                     ('(slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * '
                                      '(1.0f',
                                      '(pelvis->pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f')],
 'joint via pelvisJoint in dx': [('0.9f * (slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x)',
                                  '0.9f * (slot->bones[BONE_PELVIS].pos.x - pelvisJoint->x)'),
                                 ('0.9f * (slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z)',
                                  '0.9f * (slot->bones[BONE_PELVIS].pos.z - pelvisJoint->z)'),
                                 ('(slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y)',
                                  '(slot->bones[BONE_PELVIS].pos.y - pelvisJoint->y)')],
 'd*=k': [('    cx = dx * k;\n    cy = dy * k;\n    cz = dz * k;\n', '    dx *= k;\n    dy *= k;\n    dz *= k;\n'),
          ('    cx = cx > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : cx < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) '
           ': cx;\n'
           '    cy = cy > lim * pelvisSpring[2][jetSki->character]     ? lim * pelvisSpring[2][jetSki->character]\n'
           '       : cy < -lim * pelvisSpring[2][jetSki->character] ? -lim * pelvisSpring[2][jetSki->character]\n'
           '                                                         : cy;\n'
           '    cz = cz > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : cz < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) '
           ': cz;\n',
           '    cx = dx > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : dx < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) '
           ': dx;\n'
           '    cy = dy > lim * pelvisSpring[2][jetSki->character]     ? lim * pelvisSpring[2][jetSki->character]\n'
           '       : dy < -lim * pelvisSpring[2][jetSki->character] ? -lim * pelvisSpring[2][jetSki->character]\n'
           '                                                         : dy;\n'
           '    cz = dz > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : dz < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) '
           ': dz;\n')],
 'follow inline': [('    follow = pelvisSpring[1][jetSki->character];\n', ''),
                   ('(sy * follow + (slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f '
                    '- follow))',
                    '(sy * pelvisSpring[1][jetSki->character] + (slot->bones[BONE_PELVIS].pos.y - '
                    'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - pelvisSpring[1][jetSki->character]))')],
 'd*=k + follow inline': [('    cx = dx * k;\n    cy = dy * k;\n    cz = dz * k;\n',
                           '    dx *= k;\n    dy *= k;\n    dz *= k;\n'),
                          ('    cx = cx > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : cx < -KMH_TO_UNITS(20.0f) ? '
                           '-KMH_TO_UNITS(20.0f) : cx;\n'
                           '    cy = cy > lim * pelvisSpring[2][jetSki->character]     ? lim * '
                           'pelvisSpring[2][jetSki->character]\n'
                           '       : cy < -lim * pelvisSpring[2][jetSki->character] ? -lim * '
                           'pelvisSpring[2][jetSki->character]\n'
                           '                                                         : cy;\n'
                           '    cz = cz > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : cz < -KMH_TO_UNITS(20.0f) ? '
                           '-KMH_TO_UNITS(20.0f) : cz;\n',
                           '    cx = dx > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : dx < -KMH_TO_UNITS(20.0f) ? '
                           '-KMH_TO_UNITS(20.0f) : dx;\n'
                           '    cy = dy > lim * pelvisSpring[2][jetSki->character]     ? lim * '
                           'pelvisSpring[2][jetSki->character]\n'
                           '       : dy < -lim * pelvisSpring[2][jetSki->character] ? -lim * '
                           'pelvisSpring[2][jetSki->character]\n'
                           '                                                         : dy;\n'
                           '    cz = dz > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : dz < -KMH_TO_UNITS(20.0f) ? '
                           '-KMH_TO_UNITS(20.0f) : dz;\n'),
                          ('    follow = pelvisSpring[1][jetSki->character];\n', ''),
                          ('(sy * follow + (slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) '
                           '* (1.0f - follow))',
                           '(sy * pelvisSpring[1][jetSki->character] + (slot->bones[BONE_PELVIS].pos.y - '
                           'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - pelvisSpring[1][jetSki->character]))')],
 'KneeOffset hint1': [('#define DIMS RiderSkeletonDims.dims[skeleton]\n',
                       '#define DIMS RiderSkeletonDims.dims[skeleton]\n'
                       '\n'
                       "// fabricated, as in wrAnim.c: the knee's offset from the middle of the hip and the ankle\n"
                       'static inline void KneeOffset(Vec* out, Vec* hip, Vec* knee, Vec* ankle) {\n'
                       '    out->x = knee->x - 0.5 * (hip->x + ankle->x);\n'
                       '    out->y = knee->y - 0.5 * (hip->y + ankle->y);\n'
                       '    out->z = knee->z - 0.5 * (hip->z + ankle->z);\n'
                       '}\n'),
                      ('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                       '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                       '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                       '    KneeOffset(&hint1, &slot->bones[BONE_RIGHT_THIGH].pos, &slot->bones[BONE_RIGHT_SHIN].pos, '
                       '&slot->bones[BONE_RIGHT_FOOT].pos);\n')],
 'KneeOffset hint0': [('#define DIMS RiderSkeletonDims.dims[skeleton]\n',
                       '#define DIMS RiderSkeletonDims.dims[skeleton]\n'
                       '\n'
                       "// fabricated, as in wrAnim.c: the knee's offset from the middle of the hip and the ankle\n"
                       'static inline void KneeOffset(Vec* out, Vec* hip, Vec* knee, Vec* ankle) {\n'
                       '    out->x = knee->x - 0.5 * (hip->x + ankle->x);\n'
                       '    out->y = knee->y - 0.5 * (hip->y + ankle->y);\n'
                       '    out->z = knee->z - 0.5 * (hip->z + ankle->z);\n'
                       '}\n'),
                      ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                       'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                       '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                       'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                       '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                       'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                       '    KneeOffset(&hint0, &slot->bones[BONE_LEFT_THIGH].pos, &slot->bones[BONE_LEFT_SHIN].pos, '
                       '&slot->bones[BONE_LEFT_FOOT].pos);\n')],
 'KneeOffset both': [('#define DIMS RiderSkeletonDims.dims[skeleton]\n',
                      '#define DIMS RiderSkeletonDims.dims[skeleton]\n'
                      '\n'
                      "// fabricated, as in wrAnim.c: the knee's offset from the middle of the hip and the ankle\n"
                      'static inline void KneeOffset(Vec* out, Vec* hip, Vec* knee, Vec* ankle) {\n'
                      '    out->x = knee->x - 0.5 * (hip->x + ankle->x);\n'
                      '    out->y = knee->y - 0.5 * (hip->y + ankle->y);\n'
                      '    out->z = knee->z - 0.5 * (hip->z + ankle->z);\n'
                      '}\n'),
                     ('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                      '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                      '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
                      'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
                      '    KneeOffset(&hint1, &slot->bones[BONE_RIGHT_THIGH].pos, &slot->bones[BONE_RIGHT_SHIN].pos, '
                      '&slot->bones[BONE_RIGHT_FOOT].pos);\n'),
                     ('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                      'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                      '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                      'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                      '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                      'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                      '    KneeOffset(&hint0, &slot->bones[BONE_LEFT_THIGH].pos, &slot->bones[BONE_LEFT_SHIN].pos, '
                      '&slot->bones[BONE_LEFT_FOOT].pos);\n')],
 'KneeOffset both, left first': [('#define DIMS RiderSkeletonDims.dims[skeleton]\n',
                                  '#define DIMS RiderSkeletonDims.dims[skeleton]\n'
                                  '\n'
                                  "// fabricated, as in wrAnim.c: the knee's offset from the middle of the hip and the "
                                  'ankle\n'
                                  'static inline void KneeOffset(Vec* out, Vec* hip, Vec* knee, Vec* ankle) {\n'
                                  '    out->x = knee->x - 0.5 * (hip->x + ankle->x);\n'
                                  '    out->y = knee->y - 0.5 * (hip->y + ankle->y);\n'
                                  '    out->z = knee->z - 0.5 * (hip->z + ankle->z);\n'
                                  '}\n'),
                                 ('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                  '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                  '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                  '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                  '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                  '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                  '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                  '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                  '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                  '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                  '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                  '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n',
                                  '    KneeOffset(&hint0, &slot->bones[BONE_LEFT_THIGH].pos, '
                                  '&slot->bones[BONE_LEFT_SHIN].pos, &slot->bones[BONE_LEFT_FOOT].pos);\n'
                                  '    KneeOffset(&hint1, &slot->bones[BONE_RIGHT_THIGH].pos, '
                                  '&slot->bones[BONE_RIGHT_SHIN].pos, &slot->bones[BONE_RIGHT_FOOT].pos);\n')],
 'v before blend': [('    sx = gain * (mid2.x - rest.x) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                     '    sy = gain * (mid2.y - rest.y) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                     '    sz = gain * (mid2.z - rest.z) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                     '    sy = ApplyRiderBobMaybe(playerId, sy);\n'
                     '    follow = pelvisSpring[1][jetSki->character];\n'
                     '    prevX = pelvis->pos.x;\n'
                     '    prevY = pelvis->pos.y;\n'
                     '    prevZ = pelvis->pos.z;\n'
                     '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                     'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                     '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                     'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                     '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                     'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n',
                     '    vx = gain * (mid2.x - rest.x) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                     '    vy = gain * (mid2.y - rest.y) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                     '    vz = gain * (mid2.z - rest.z) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                     '    vy = ApplyRiderBobMaybe(playerId, vy);\n'
                     '    follow = pelvisSpring[1][jetSki->character];\n'
                     '    prevX = pelvis->pos.x;\n'
                     '    prevY = pelvis->pos.y;\n'
                     '    prevZ = pelvis->pos.z;\n'
                     '    dx = (pelvisJoint->x + (0.1f * vx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                     'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                     '    dy = (pelvisJoint->y + (vy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                     'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                     '    dz = (pelvisJoint->z + (0.1f * vz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                     'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n'),
                    ('    f32 blend;\n', '    f32 vx;\n    f32 vy;\n    f32 vz;\n    f32 blend;\n')],
 'v before keep': [('    sx = gain * (mid2.x - rest.x) +\n'
                    '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                    '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                    'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                    '    sy = gain * (mid2.y - rest.y) +\n'
                    '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                    '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                    'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                    '    sz = gain * (mid2.z - rest.z) +\n'
                    '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                    '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                    'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                    '    sy = ApplyRiderBobMaybe(playerId, sy);\n'
                    '    follow = pelvisSpring[1][jetSki->character];\n'
                    '    prevX = pelvis->pos.x;\n'
                    '    prevY = pelvis->pos.y;\n'
                    '    prevZ = pelvis->pos.z;\n'
                    '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                    'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                    '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                    'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                    '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                    'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n',
                    '    vx = gain * (mid2.x - rest.x) +\n'
                    '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                    '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                    'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                    '    vy = gain * (mid2.y - rest.y) +\n'
                    '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                    '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                    'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                    '    vz = gain * (mid2.z - rest.z) +\n'
                    '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                    '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                    'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                    '    vy = ApplyRiderBobMaybe(playerId, vy);\n'
                    '    follow = pelvisSpring[1][jetSki->character];\n'
                    '    prevX = pelvis->pos.x;\n'
                    '    prevY = pelvis->pos.y;\n'
                    '    prevZ = pelvis->pos.z;\n'
                    '    dx = (pelvisJoint->x + (0.1f * vx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                    'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                    '    dy = (pelvisJoint->y + (vy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                    'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                    '    dz = (pelvisJoint->z + (0.1f * vz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                    'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n'),
                   ('    f32 keep;\n', '    f32 vx;\n    f32 vy;\n    f32 vz;\n    f32 keep;\n')],
 'v before sx': [('    sx = gain * (mid2.x - rest.x) +\n'
                  '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                  '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                  'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                  '    sy = gain * (mid2.y - rest.y) +\n'
                  '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                  '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                  'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                  '    sz = gain * (mid2.z - rest.z) +\n'
                  '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                  '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                  'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                  '    sy = ApplyRiderBobMaybe(playerId, sy);\n'
                  '    follow = pelvisSpring[1][jetSki->character];\n'
                  '    prevX = pelvis->pos.x;\n'
                  '    prevY = pelvis->pos.y;\n'
                  '    prevZ = pelvis->pos.z;\n'
                  '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                  'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                  '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                  'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                  '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                  'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n',
                  '    vx = gain * (mid2.x - rest.x) +\n'
                  '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                  '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                  'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                  '    vy = gain * (mid2.y - rest.y) +\n'
                  '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                  '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                  'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                  '    vz = gain * (mid2.z - rest.z) +\n'
                  '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                  '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                  'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                  '    vy = ApplyRiderBobMaybe(playerId, vy);\n'
                  '    follow = pelvisSpring[1][jetSki->character];\n'
                  '    prevX = pelvis->pos.x;\n'
                  '    prevY = pelvis->pos.y;\n'
                  '    prevZ = pelvis->pos.z;\n'
                  '    dx = (pelvisJoint->x + (0.1f * vx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                  'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                  '    dy = (pelvisJoint->y + (vy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                  'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                  '    dz = (pelvisJoint->z + (0.1f * vz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                  'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n'),
                 ('    f32 sx;\n', '    f32 vx;\n    f32 vy;\n    f32 vz;\n    f32 sx;\n')],
 'v last': [('    sx = gain * (mid2.x - rest.x) +\n'
             '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * ((slot->bones[BONE_JETSKI].pos.x - '
             'jetSki->riderJoints[JOINT_JETSKI].pos.x) - jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
             '    sy = gain * (mid2.y - rest.y) +\n'
             '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * ((slot->bones[BONE_JETSKI].pos.y - '
             'jetSki->riderJoints[JOINT_JETSKI].pos.y) - jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
             '    sz = gain * (mid2.z - rest.z) +\n'
             '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * ((slot->bones[BONE_JETSKI].pos.z - '
             'jetSki->riderJoints[JOINT_JETSKI].pos.z) - jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
             '    sy = ApplyRiderBobMaybe(playerId, sy);\n'
             '    follow = pelvisSpring[1][jetSki->character];\n'
             '    prevX = pelvis->pos.x;\n'
             '    prevY = pelvis->pos.y;\n'
             '    prevZ = pelvis->pos.z;\n'
             '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
             'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
             '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
             'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
             '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
             'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n',
             '    vx = gain * (mid2.x - rest.x) +\n'
             '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * ((slot->bones[BONE_JETSKI].pos.x - '
             'jetSki->riderJoints[JOINT_JETSKI].pos.x) - jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
             '    vy = gain * (mid2.y - rest.y) +\n'
             '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * ((slot->bones[BONE_JETSKI].pos.y - '
             'jetSki->riderJoints[JOINT_JETSKI].pos.y) - jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
             '    vz = gain * (mid2.z - rest.z) +\n'
             '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * ((slot->bones[BONE_JETSKI].pos.z - '
             'jetSki->riderJoints[JOINT_JETSKI].pos.z) - jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
             '    vy = ApplyRiderBobMaybe(playerId, vy);\n'
             '    follow = pelvisSpring[1][jetSki->character];\n'
             '    prevX = pelvis->pos.x;\n'
             '    prevY = pelvis->pos.y;\n'
             '    prevZ = pelvis->pos.z;\n'
             '    dx = (pelvisJoint->x + (0.1f * vx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
             'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
             '    dy = (pelvisJoint->y + (vy * follow + (slot->bones[BONE_PELVIS].pos.y - '
             'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
             '    dz = (pelvisJoint->z + (0.1f * vz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
             'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n'),
            ('    f32 k;\n', '    f32 k;\n    f32 vx;\n    f32 vy;\n    f32 vz;\n')],
 'xzy c': [('    cx = dx * k;\n    cy = dy * k;\n    cz = dz * k;\n',
            '    cx = dx * k;\n    cz = dz * k;\n    cy = dy * k;\n')],
 'xzy h0': [('    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
             'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
             '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
             'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
             '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
             'slot->bones[BONE_LEFT_FOOT].pos.z);\n',
             '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
             'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
             '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
             'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
             '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
             'slot->bones[BONE_LEFT_FOOT].pos.y);\n')],
 'xzy h1': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
             'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
             '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
             'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
             '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
             'slot->bones[BONE_RIGHT_FOOT].pos.z);\n',
             '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
             'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
             '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
             'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
             '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
             'slot->bones[BONE_RIGHT_FOOT].pos.y);\n')],
 'xzy s': [('    dx -= spring * rel.x;\n    dy -= spring * rel.y;\n    dz -= spring * rel.z;\n',
            '    dx -= spring * rel.x;\n    dz -= spring * rel.z;\n    dy -= spring * rel.y;\n')],
 'xzy d': [('    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
            'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
            '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
            'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
            '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
            'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n',
            '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
            'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
            '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
            'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n'
            '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
            'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n')],
 'xzy p': [('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n',
            '    prevX = pelvis->pos.x;\n    prevZ = pelvis->pos.z;\n    prevY = pelvis->pos.y;\n')],
 'dx swap': [('(0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x))',
              '(0.9f * (slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x) + 0.1f * sx)')],
 'dz swap': [('(0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z))',
              '(0.9f * (slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z) + 0.1f * sz)')],
 'dy swap': [('(sy * follow + (slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - '
              'follow))',
              '((slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow) + sy * '
              'follow)')],
 'dy commute': [('(sy * follow + (slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - '
                 'follow))',
                 '(follow * sy + (1.0f - follow) * (slot->bones[BONE_PELVIS].pos.y - '
                 'jetSki->riderJoints[JOINT_PELVIS].pos.y))')],
 'gain written out': [('    gain = 20.0f * pelvisSpring[0][jetSki->character] / stiffness;\n', ''),
                      ('sx = gain * (mid2.x - rest.x) +',
                       'sx = 20.0f * pelvisSpring[0][jetSki->character] / stiffness * (mid2.x - rest.x) +'),
                      ('sy = gain * (mid2.y - rest.y) +',
                       'sy = 20.0f * pelvisSpring[0][jetSki->character] / stiffness * (mid2.y - rest.y) +'),
                      ('sz = gain * (mid2.z - rest.z) +',
                       'sz = 20.0f * pelvisSpring[0][jetSki->character] / stiffness * (mid2.z - rest.z) +')],
 'invStiffness written out': [('    invStiffness = 250.0f / stiffness;\n', ''),
                              ('invStiffness * ((slot->bones[BONE_JETSKI].pos.x',
                               '250.0f / stiffness * ((slot->bones[BONE_JETSKI].pos.x'),
                              ('invStiffness * ((slot->bones[BONE_JETSKI].pos.y',
                               '250.0f / stiffness * ((slot->bones[BONE_JETSKI].pos.y'),
                              ('invStiffness * ((slot->bones[BONE_JETSKI].pos.z',
                               '250.0f / stiffness * ((slot->bones[BONE_JETSKI].pos.z')],
 'lift written out': [('    lift = 0.8f * blend * cy;\n', ''),
                      ('slot->bones[BONE_LEFT_FOOT].pos.y += lift;',
                       'slot->bones[BONE_LEFT_FOOT].pos.y += 0.8f * blend * cy;'),
                      ('slot->bones[BONE_RIGHT_FOOT].pos.y += lift;',
                       'slot->bones[BONE_RIGHT_FOOT].pos.y += 0.8f * blend * cy;')],
 'damping written out': [('    t = 1.0f - HandlebarPelvisDamping[jetSki->character];\n', ''),
                         ('(slot->bones[BONE_HANDLEBAR].pos.x + cx * t)',
                          '(slot->bones[BONE_HANDLEBAR].pos.x + cx * (1.0f - '
                          'HandlebarPelvisDamping[jetSki->character]))'),
                         ('(slot->bones[BONE_HANDLEBAR].pos.y + cy * t)',
                          '(slot->bones[BONE_HANDLEBAR].pos.y + cy * (1.0f - '
                          'HandlebarPelvisDamping[jetSki->character]))'),
                         ('(slot->bones[BONE_HANDLEBAR].pos.z + cz * t)',
                          '(slot->bones[BONE_HANDLEBAR].pos.z + cz * (1.0f - '
                          'HandlebarPelvisDamping[jetSki->character]))')],
 'maxLenSq written out': [('    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                           'DIMS.upperArmLength);\n',
                           ''),
                          ('        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM]',
                           '        if (LenSq(dx, dy, dz) > (DIMS.forearmLength + DIMS.upperArmLength) * '
                           '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM]'),
                          ('        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM]',
                           '        if (LenSq(dx, dy, dz) > (DIMS.forearmLength + DIMS.upperArmLength) * '
                           '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM]')],
 'grip t written out': [('    t = DIMS.gripOffset + DIMS.handLength;\n', ''),
                        ('slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x',
                         'slot->bones[BONE_HANDLEBAR].pos.x - (DIMS.gripOffset + DIMS.handLength) * '
                         'slot->bones[BONE_LEFT_HAND].dir.x'),
                        ('slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y',
                         'slot->bones[BONE_HANDLEBAR].pos.y - (DIMS.gripOffset + DIMS.handLength) * '
                         'slot->bones[BONE_LEFT_HAND].dir.y'),
                        ('slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z',
                         'slot->bones[BONE_HANDLEBAR].pos.z - (DIMS.gripOffset + DIMS.handLength) * '
                         'slot->bones[BONE_LEFT_HAND].dir.z')],
 'neck t written out': [('    t = DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck;\n', ''),
                        ('neck->pos.x = chest->pos.x + t * chest->dir.x;',
                         'neck->pos.x = chest->pos.x + (DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck) * '
                         'chest->dir.x;'),
                        ('neck->pos.y = chest->pos.y + t * chest->dir.y;',
                         'neck->pos.y = chest->pos.y + (DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck) * '
                         'chest->dir.y;'),
                        ('neck->pos.z = chest->pos.z + t * chest->dir.z;',
                         'neck->pos.z = chest->pos.z + (DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck) * '
                         'chest->dir.z;')],
 'stretch local': [('    f32 spring;\n', '    f32 spring;\n    f32 stretch;\n'),
                   ('    t = len - restLen;\n    if (t <= 0.0f) {\n        spring = t * (t * (-0.1f',
                    '    stretch = len - restLen;\n'
                    '    if (stretch <= 0.0f) {\n'
                    '        spring = stretch * (stretch * (-0.1f'),
                   ('        spring = t * (t * (0.2f', '        spring = stretch * (stretch * (0.2f')],
 'spring inline stretch': [('    t = len - restLen;\n    if (t <= 0.0f) {\n        spring = t * (t * (-0.1f',
                            '    if (len - restLen <= 0.0f) {\n'
                            '        spring = (len - restLen) * ((len - restLen) * (-0.1f'),
                           ('        spring = t * (t * (0.2f',
                            '        spring = (len - restLen) * ((len - restLen) * (0.2f')],
 'minLen/maxLen locals': [('    f32 spring;\n', '    f32 spring;\n    f32 minLen;\n    f32 maxLen;\n'),
                          ('    t = PelvisMinLengthScale[jetSki->character] * sqrtf(mid1.x * mid1.x + mid1.y * mid1.y '
                           '+ mid1.z * mid1.z);\n'
                           '    if (len < t) {\n'
                           '        k = len / t;',
                           '    minLen = PelvisMinLengthScale[jetSki->character] * sqrtf(mid1.x * mid1.x + mid1.y * '
                           'mid1.y + mid1.z * mid1.z);\n'
                           '    if (len < minLen) {\n'
                           '        k = len / minLen;'),
                          ('        t = 1.2f * sqrtf(mid0.x * mid0.x + mid0.y * mid0.y + mid0.z * mid0.z);\n'
                           '        if (len > t) {\n'
                           '            k = t / len;',
                           '        maxLen = 1.2f * sqrtf(mid0.x * mid0.x + mid0.y * mid0.y + mid0.z * mid0.z);\n'
                           '        if (len > maxLen) {\n'
                           '            k = maxLen / len;')],
 'clen local': [('    f32 spring;\n', '    f32 spring;\n    f32 clen;\n'),
                ('    len = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    if (len > KMH_TO_UNITS(60.0f)) {\n'
                 '        t = KMH_TO_UNITS(60.0f) / len;',
                 '    clen = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    if (clen > KMH_TO_UNITS(60.0f)) {\n'
                 '        t = KMH_TO_UNITS(60.0f) / clen;')],
 'handlebar dir own @k': [('    f32 k;\n', '    f32 k;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n'),
                          ('        t = KMH_TO_UNITS(60.0f) / len;\n'
                           '        cx *= t;\n'
                           '        cy *= t;\n'
                           '        cz *= t;\n'
                           '    }\n'
                           '    pelvis->pos.x = prevX + cx;\n'
                           '    pelvis->pos.y = prevY + cy;\n'
                           '    pelvis->pos.z = prevZ + cz;\n',
                           '        t = KMH_TO_UNITS(60.0f) / len;\n'
                           '        cx *= t;\n'
                           '        cy *= t;\n'
                           '        cz *= t;\n'
                           '    }\n'
                           '    pelvis->pos.x = prevX + cx;\n'
                           '    pelvis->pos.y = prevY + cy;\n'
                           '    pelvis->pos.z = prevZ + cz;\n')],
 'handlebar dir own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n'),
                           ('        t = KMH_TO_UNITS(60.0f) / len;\n'
                            '        cx *= t;\n'
                            '        cy *= t;\n'
                            '        cz *= t;\n'
                            '    }\n'
                            '    pelvis->pos.x = prevX + cx;\n'
                            '    pelvis->pos.y = prevY + cy;\n'
                            '    pelvis->pos.z = prevZ + cz;\n',
                            '        t = KMH_TO_UNITS(60.0f) / len;\n'
                            '        cx *= t;\n'
                            '        cy *= t;\n'
                            '        cz *= t;\n'
                            '    }\n'
                            '    pelvis->pos.x = prevX + cx;\n'
                            '    pelvis->pos.y = prevY + cy;\n'
                            '    pelvis->pos.z = prevZ + cz;\n')],
 'handlebar dir own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n'),
                           ('        t = KMH_TO_UNITS(60.0f) / len;\n'
                            '        cx *= t;\n'
                            '        cy *= t;\n'
                            '        cz *= t;\n'
                            '    }\n'
                            '    pelvis->pos.x = prevX + cx;\n'
                            '    pelvis->pos.y = prevY + cy;\n'
                            '    pelvis->pos.z = prevZ + cz;\n',
                            '        t = KMH_TO_UNITS(60.0f) / len;\n'
                            '        cx *= t;\n'
                            '        cy *= t;\n'
                            '        cz *= t;\n'
                            '    }\n'
                            '    pelvis->pos.x = prevX + cx;\n'
                            '    pelvis->pos.y = prevY + cy;\n'
                            '    pelvis->pos.z = prevZ + cz;\n')],
 'handlebar dir own @t': [('    f32 t;\n', '    f32 t;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n'),
                          ('        t = KMH_TO_UNITS(60.0f) / len;\n'
                           '        cx *= t;\n'
                           '        cy *= t;\n'
                           '        cz *= t;\n'
                           '    }\n'
                           '    pelvis->pos.x = prevX + cx;\n'
                           '    pelvis->pos.y = prevY + cy;\n'
                           '    pelvis->pos.z = prevZ + cz;\n',
                           '        t = KMH_TO_UNITS(60.0f) / len;\n'
                           '        cx *= t;\n'
                           '        cy *= t;\n'
                           '        cz *= t;\n'
                           '    }\n'
                           '    pelvis->pos.x = prevX + cx;\n'
                           '    pelvis->pos.y = prevY + cy;\n'
                           '    pelvis->pos.z = prevZ + cz;\n')],
 'handlebar dir own @savedBlend': [('    f32 savedBlend;\n',
                                    '    f32 savedBlend;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n'),
                                   ('        t = KMH_TO_UNITS(60.0f) / len;\n'
                                    '        cx *= t;\n'
                                    '        cy *= t;\n'
                                    '        cz *= t;\n'
                                    '    }\n'
                                    '    pelvis->pos.x = prevX + cx;\n'
                                    '    pelvis->pos.y = prevY + cy;\n'
                                    '    pelvis->pos.z = prevZ + cz;\n',
                                    '        t = KMH_TO_UNITS(60.0f) / len;\n'
                                    '        cx *= t;\n'
                                    '        cy *= t;\n'
                                    '        cz *= t;\n'
                                    '    }\n'
                                    '    pelvis->pos.x = prevX + cx;\n'
                                    '    pelvis->pos.y = prevY + cy;\n'
                                    '    pelvis->pos.z = prevZ + cz;\n')],
 'turn vec own @k': [('    f32 k;\n', '    f32 k;\n    f32 tx;\n    f32 ty;\n    f32 tz;\n'),
                     ('    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                      '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                      'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n',
                      '    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                      '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                      'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n')],
 'turn vec own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 tx;\n    f32 ty;\n    f32 tz;\n'),
                      ('    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                       '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                       'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n',
                       '    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                       '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                       'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n')],
 'turn vec own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 tx;\n    f32 ty;\n    f32 tz;\n'),
                      ('    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                       '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                       'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n',
                       '    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                       '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                       '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                       'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n')],
 'turn vec own @t': [('    f32 t;\n', '    f32 t;\n    f32 tx;\n    f32 ty;\n    f32 tz;\n'),
                     ('    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                      '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                      'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n',
                      '    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                      '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                      '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, '
                      'slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);\n')],
 'turn vec own @savedBlend': [('    f32 savedBlend;\n', '    f32 savedBlend;\n    f32 tx;\n    f32 ty;\n    f32 tz;\n'),
                              ('    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                               '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                               '    }\n'
                               '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                               '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                               '    }\n'
                               '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                               '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                               '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, '
                               'slot->bones[BONE_STEERING_COLUMN].pos, slot->bones[BONE_STEERING_COLUMN].dir, '
                               'DIMS.steeringColumnLength);\n',
                               '    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {\n'
                               '        slot->bones[BONE_LEFT_FOOT].pos.y += lift;\n'
                               '    }\n'
                               '    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {\n'
                               '        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;\n'
                               '    }\n'
                               '    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);\n'
                               '    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);\n'
                               '    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, '
                               'slot->bones[BONE_STEERING_COLUMN].pos, slot->bones[BONE_STEERING_COLUMN].dir, '
                               'DIMS.steeringColumnLength);\n')],
 'hips offsets own @k': [('    f32 k;\n', '    f32 k;\n    f32 hipX;\n    f32 hipY;\n    f32 hipZ;\n'),
                         ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                          '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                          '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                          '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                          '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                          '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                          '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                          '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                          'DIMS.pelvisToHipLine;\n'
                          '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                          'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.z);\n'
                          '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                          'slot->bones[BONE_PELVIS].dir.x);\n',
                          '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                          '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                          '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                          '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                          '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                          '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                          '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                          '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                          'DIMS.pelvisToHipLine;\n'
                          '    hipY = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                          'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.z);\n'
                          '    hipZ = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                          'slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips offsets own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 hipX;\n    f32 hipY;\n    f32 hipZ;\n'),
                          ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                           '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n',
                           '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                           '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    hipY = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    hipZ = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips offsets own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 hipX;\n    f32 hipY;\n    f32 hipZ;\n'),
                          ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                           '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n',
                           '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                           '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    hipY = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    hipZ = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips offsets own @t': [('    f32 t;\n', '    f32 t;\n    f32 hipX;\n    f32 hipY;\n    f32 hipZ;\n'),
                         ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                          '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                          '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                          '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                          '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                          '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                          '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                          '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                          'DIMS.pelvisToHipLine;\n'
                          '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                          'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.z);\n'
                          '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                          'slot->bones[BONE_PELVIS].dir.x);\n',
                          '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                          '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                          '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                          '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                          '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                          '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                          '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                          '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z '
                          '+ slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                          '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                          'DIMS.pelvisToHipLine;\n'
                          '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                          'DIMS.pelvisToHipLine;\n'
                          '    hipY = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                          'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.z);\n'
                          '    hipZ = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                          'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                          'slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips offsets own @savedBlend': [('    f32 savedBlend;\n',
                                   '    f32 savedBlend;\n    f32 hipX;\n    f32 hipY;\n    f32 hipZ;\n'),
                                  ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                                   '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                   '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                   '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                   '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                   '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                   '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                   '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                   '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                   '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                   '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                                   'DIMS.pelvisToHipLine;\n'
                                   '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                                   'DIMS.pelvisToHipLine;\n'
                                   '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                                   'DIMS.pelvisToHipLine;\n'
                                   '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                   'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                   'slot->bones[BONE_PELVIS].dir.z);\n'
                                   '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                   'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                   'slot->bones[BONE_PELVIS].dir.x);\n',
                                   '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                                   '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                   '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                   '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                   '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                   '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                   '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                   '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                   '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                   '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                   '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                                   'DIMS.pelvisToHipLine;\n'
                                   '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                                   'DIMS.pelvisToHipLine;\n'
                                   '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                                   'DIMS.pelvisToHipLine;\n'
                                   '    hipY = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                   'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                   'slot->bones[BONE_PELVIS].dir.z);\n'
                                   '    hipZ = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                   'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                   'slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips base own @k': [('    f32 k;\n', '    f32 k;\n    f32 hipBaseX;\n    f32 hipBaseY;\n    f32 hipBaseZ;\n'),
                      ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                       '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                       '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                       '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                       '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                       'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                       '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                       'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                       '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                       'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                       '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                       'DIMS.pelvisToHipLine;\n'
                       '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                       'DIMS.pelvisToHipLine;\n'
                       '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                       'DIMS.pelvisToHipLine;\n'
                       '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                       'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                       '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                       'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n',
                       '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                       '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                       '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                       '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                       '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                       'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                       '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                       'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                       '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                       'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                       '    hipBaseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                       'DIMS.pelvisToHipLine;\n'
                       '    hipBaseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                       'DIMS.pelvisToHipLine;\n'
                       '    hipBaseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                       'DIMS.pelvisToHipLine;\n'
                       '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                       'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                       '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                       'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips base own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 hipBaseX;\n    f32 hipBaseY;\n    f32 hipBaseZ;\n'),
                       ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                        '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                        '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                        '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                        '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                        '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                        '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                        '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                        'DIMS.pelvisToHipLine;\n'
                        '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                        'DIMS.pelvisToHipLine;\n'
                        '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                        'DIMS.pelvisToHipLine;\n'
                        '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x '
                        '- slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                        '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y '
                        '- slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n',
                        '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                        '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                        '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                        '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                        '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                        '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                        '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                        '    hipBaseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                        'DIMS.pelvisToHipLine;\n'
                        '    hipBaseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                        'DIMS.pelvisToHipLine;\n'
                        '    hipBaseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                        'DIMS.pelvisToHipLine;\n'
                        '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x '
                        '- slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                        '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y '
                        '- slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips base own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 hipBaseX;\n    f32 hipBaseY;\n    f32 hipBaseZ;\n'),
                       ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                        '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                        '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                        '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                        '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                        '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                        '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                        '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                        'DIMS.pelvisToHipLine;\n'
                        '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                        'DIMS.pelvisToHipLine;\n'
                        '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                        'DIMS.pelvisToHipLine;\n'
                        '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x '
                        '- slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                        '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y '
                        '- slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n',
                        '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                        '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                        '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                        '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                        '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                        '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                        'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                        '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                        'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                        '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                        'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                        '    hipBaseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                        'DIMS.pelvisToHipLine;\n'
                        '    hipBaseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                        'DIMS.pelvisToHipLine;\n'
                        '    hipBaseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                        'DIMS.pelvisToHipLine;\n'
                        '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x '
                        '- slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                        '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y '
                        '- slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips base own @t': [('    f32 t;\n', '    f32 t;\n    f32 hipBaseX;\n    f32 hipBaseY;\n    f32 hipBaseZ;\n'),
                      ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                       '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                       '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                       '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                       '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                       'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                       '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                       'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                       '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                       'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                       '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                       'DIMS.pelvisToHipLine;\n'
                       '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                       'DIMS.pelvisToHipLine;\n'
                       '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                       'DIMS.pelvisToHipLine;\n'
                       '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                       'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                       '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                       'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n',
                       '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                       '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                       '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                       '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z '
                       '+ slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                       '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
                       'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                       '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
                       'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                       '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
                       'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                       '    hipBaseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                       'DIMS.pelvisToHipLine;\n'
                       '    hipBaseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                       'DIMS.pelvisToHipLine;\n'
                       '    hipBaseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                       'DIMS.pelvisToHipLine;\n'
                       '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                       'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                       '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                       'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n')],
 'hips base own @savedBlend': [('    f32 savedBlend;\n',
                                '    f32 savedBlend;\n    f32 hipBaseX;\n    f32 hipBaseY;\n    f32 hipBaseZ;\n'),
                               ('    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                                '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                                'DIMS.pelvisToHipLine;\n'
                                '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                                'DIMS.pelvisToHipLine;\n'
                                '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                                'DIMS.pelvisToHipLine;\n'
                                '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                'slot->bones[BONE_PELVIS].dir.z);\n'
                                '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                'slot->bones[BONE_PELVIS].dir.x);\n',
                                '    // The legs: the hips on each side of the pelvis, then the knees from IK\n'
                                '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                '    hipBaseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                                'DIMS.pelvisToHipLine;\n'
                                '    hipBaseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                                'DIMS.pelvisToHipLine;\n'
                                '    hipBaseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                                'DIMS.pelvisToHipLine;\n'
                                '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                'slot->bones[BONE_PELVIS].dir.z);\n'
                                '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                'slot->bones[BONE_PELVIS].dir.x);\n')],
 'grip own @k': [('    f32 k;\n', '    f32 k;\n    f32 gx;\n    f32 gy;\n    f32 gz;\n'),
                 ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    t = DIMS.gripOffset + DIMS.handLength;\n'
                  '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                  '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                  '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                  '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                  '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                  '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                  '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                  '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                  '    } else {\n'
                  '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                  '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    t = DIMS.gripOffset + DIMS.handLength;\n'
                  '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                  '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                  '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                  '    gx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                  '    gy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                  '    gz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                  '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + gx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + gy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + gz;\n'
                  '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                  '    } else {\n'
                  '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 gx;\n    f32 gy;\n    f32 gz;\n'),
                  ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    t = DIMS.gripOffset + DIMS.handLength;\n'
                   '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                   '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                   '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                   '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                   '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                   '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                   '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                   '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                   '    } else {\n'
                   '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                   '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    t = DIMS.gripOffset + DIMS.handLength;\n'
                   '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                   '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                   '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                   '    gx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                   '    gy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                   '    gz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                   '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + gx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + gy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + gz;\n'
                   '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                   '    } else {\n'
                   '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 gx;\n    f32 gy;\n    f32 gz;\n'),
                  ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    t = DIMS.gripOffset + DIMS.handLength;\n'
                   '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                   '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                   '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                   '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                   '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                   '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                   '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                   '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                   '    } else {\n'
                   '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                   '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                   'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                   '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                   'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                   'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                   '    }\n'
                   '    t = DIMS.gripOffset + DIMS.handLength;\n'
                   '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                   '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                   '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                   '    gx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                   '    gy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                   '    gz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                   '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + gx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + gy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + gz;\n'
                   '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                   '    } else {\n'
                   '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                   '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                   '    }\n'
                   '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip own @t': [('    f32 t;\n', '    f32 t;\n    f32 gx;\n    f32 gy;\n    f32 gz;\n'),
                 ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    t = DIMS.gripOffset + DIMS.handLength;\n'
                  '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                  '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                  '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                  '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                  '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                  '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                  '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                  '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                  '    } else {\n'
                  '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                  '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                  'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                  'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                  'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    }\n'
                  '    t = DIMS.gripOffset + DIMS.handLength;\n'
                  '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                  '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                  '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                  '    gx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                  '    gy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                  '    gz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                  '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + gx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + gy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + gz;\n'
                  '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                  '    } else {\n'
                  '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                  '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                  '    }\n'
                  '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip own @savedBlend': [('    f32 savedBlend;\n', '    f32 savedBlend;\n    f32 gx;\n    f32 gy;\n    f32 gz;\n'),
                          ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    }\n'
                           '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                           '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    }\n'
                           '    t = DIMS.gripOffset + DIMS.handLength;\n'
                           '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                           '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                           '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                           '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                           '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                           '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                           '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                           '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                           '    } else {\n'
                           '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                           '    }\n'
                           '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                           '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    }\n'
                           '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                           '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                           'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                           'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                           'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    }\n'
                           '    t = DIMS.gripOffset + DIMS.handLength;\n'
                           '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                           '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                           '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                           '    gx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                           '    gy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                           '    gz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                           '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + gx;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + gy;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + gz;\n'
                           '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                           '    } else {\n'
                           '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                           '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                           '    }\n'
                           '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip base own @k': [('    f32 k;\n', '    f32 k;\n    f32 gripX;\n    f32 gripY;\n    f32 gripZ;\n'),
                      ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    t = DIMS.gripOffset + DIMS.handLength;\n'
                       '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                       '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                       '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                       '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                       '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                       '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                       '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                       '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                       '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    t = DIMS.gripOffset + DIMS.handLength;\n'
                       '    gripX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                       '    gripY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                       '    gripZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                       '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                       '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                       '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                       '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x = gripX + sx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y = gripY + sy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z = gripZ + sz;\n'
                       '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip base own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 gripX;\n    f32 gripY;\n    f32 gripZ;\n'),
                       ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    t = DIMS.gripOffset + DIMS.handLength;\n'
                        '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                        '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                        '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                        '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                        '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                        '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                        '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                        '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                        '    } else {\n'
                        '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                        '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    t = DIMS.gripOffset + DIMS.handLength;\n'
                        '    gripX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                        '    gripY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                        '    gripZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                        '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                        '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                        '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                        '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x = gripX + sx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y = gripY + sy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z = gripZ + sz;\n'
                        '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                        '    } else {\n'
                        '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip base own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 gripX;\n    f32 gripY;\n    f32 gripZ;\n'),
                       ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    t = DIMS.gripOffset + DIMS.handLength;\n'
                        '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                        '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                        '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                        '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                        '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                        '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                        '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                        '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                        '    } else {\n'
                        '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                        '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                        'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                        'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                        'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    }\n'
                        '    t = DIMS.gripOffset + DIMS.handLength;\n'
                        '    gripX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                        '    gripY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                        '    gripZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                        '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                        '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                        '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                        '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x = gripX + sx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y = gripY + sy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z = gripZ + sz;\n'
                        '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                        '    } else {\n'
                        '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                        '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                        '    }\n'
                        '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip base own @t': [('    f32 t;\n', '    f32 t;\n    f32 gripX;\n    f32 gripY;\n    f32 gripZ;\n'),
                      ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    t = DIMS.gripOffset + DIMS.handLength;\n'
                       '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                       '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                       '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                       '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                       '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                       '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                       '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                       '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                       '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                       'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    }\n'
                       '    t = DIMS.gripOffset + DIMS.handLength;\n'
                       '    gripX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;\n'
                       '    gripY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;\n'
                       '    gripZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;\n'
                       '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                       '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                       '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                       '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x = gripX + sx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y = gripY + sy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z = gripZ + sz;\n'
                       '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'grip base own @savedBlend': [('    f32 savedBlend;\n',
                                '    f32 savedBlend;\n    f32 gripX;\n    f32 gripY;\n    f32 gripZ;\n'),
                               ('        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                '    }\n'
                                '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                                '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                '    }\n'
                                '    t = DIMS.gripOffset + DIMS.handLength;\n'
                                '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * '
                                'slot->bones[BONE_LEFT_HAND].dir.x;\n'
                                '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * '
                                'slot->bones[BONE_LEFT_HAND].dir.y;\n'
                                '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * '
                                'slot->bones[BONE_LEFT_HAND].dir.z;\n'
                                '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                                '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                                '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                                '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                                '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                                '    } else {\n'
                                '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                                '    }\n'
                                '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n',
                                '        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                '        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                '        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                '    }\n'
                                '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                                '        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                '        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * '
                                'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                '        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * '
                                'slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * '
                                'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                '    }\n'
                                '    t = DIMS.gripOffset + DIMS.handLength;\n'
                                '    gripX = slot->bones[BONE_HANDLEBAR].pos.x - t * '
                                'slot->bones[BONE_LEFT_HAND].dir.x;\n'
                                '    gripY = slot->bones[BONE_HANDLEBAR].pos.y - t * '
                                'slot->bones[BONE_LEFT_HAND].dir.y;\n'
                                '    gripZ = slot->bones[BONE_HANDLEBAR].pos.z - t * '
                                'slot->bones[BONE_LEFT_HAND].dir.z;\n'
                                '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                                '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                                '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                                '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.x = gripX + sx;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.y = gripY + sy;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.z = gripZ + sz;\n'
                                '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                                '    } else {\n'
                                '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                                '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                                '    }\n'
                                '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n')],
 'shoulder own @k': [('    f32 k;\n', '    f32 k;\n    f32 shX;\n    f32 shY;\n    f32 shZ;\n'),
                     ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                      '    } else {\n'
                      '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                      'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                      '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                      'DIMS.chestToShoulderLine;\n',
                      '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                      '    } else {\n'
                      '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                      'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                      '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                      'DIMS.chestToShoulderLine;\n')],
 'shoulder own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 shX;\n    f32 shY;\n    f32 shZ;\n'),
                      ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                       'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                       '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                       'DIMS.chestToShoulderLine;\n',
                       '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                       'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                       '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                       'DIMS.chestToShoulderLine;\n')],
 'shoulder own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 shX;\n    f32 shY;\n    f32 shZ;\n'),
                      ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                       'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                       '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                       'DIMS.chestToShoulderLine;\n',
                       '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                       '    } else {\n'
                       '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                       '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                       '    }\n'
                       '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                       '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                       'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                       '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                       'DIMS.chestToShoulderLine;\n'
                       '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                       'DIMS.chestToShoulderLine;\n')],
 'shoulder own @t': [('    f32 t;\n', '    f32 t;\n    f32 shX;\n    f32 shY;\n    f32 shZ;\n'),
                     ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                      '    } else {\n'
                      '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                      'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                      '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                      'DIMS.chestToShoulderLine;\n',
                      '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                      '    } else {\n'
                      '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                      '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                      '    }\n'
                      '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                      '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                      'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                      '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                      'DIMS.chestToShoulderLine;\n'
                      '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                      'DIMS.chestToShoulderLine;\n')],
 'shoulder own @savedBlend': [('    f32 savedBlend;\n',
                               '    f32 savedBlend;\n    f32 shX;\n    f32 shY;\n    f32 shZ;\n'),
                              ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                               '    } else {\n'
                               '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                               '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                               '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                               '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                               '    }\n'
                               '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                               '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                               'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                               '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                               'DIMS.chestToShoulderLine;\n',
                               '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                               '    } else {\n'
                               '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                               '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                               '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                               '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                               '    }\n'
                               '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                               '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                               'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                               '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                               'DIMS.chestToShoulderLine;\n')],
 'shoulder base own @k': [('    f32 k;\n', '    f32 k;\n    f32 shBaseX;\n    f32 shBaseY;\n    f32 shBaseZ;\n'),
                          ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                           '    } else {\n'
                           '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                           '    }\n'
                           '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                           '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                           'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                           '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                           'DIMS.chestToShoulderLine;\n'
                           '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                           'DIMS.chestToShoulderLine;\n'
                           '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                           'DIMS.chestToShoulderLine;\n',
                           '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                           '    } else {\n'
                           '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                           '    }\n'
                           '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                           '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                           'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                           '    shBaseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                           'DIMS.chestToShoulderLine;\n'
                           '    shBaseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                           'DIMS.chestToShoulderLine;\n'
                           '    shBaseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                           'DIMS.chestToShoulderLine;\n')],
 'shoulder base own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 shBaseX;\n    f32 shBaseY;\n    f32 shBaseZ;\n'),
                           ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                            '    } else {\n'
                            '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                            '    }\n'
                            '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                            '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                            'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                            '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                            'DIMS.chestToShoulderLine;\n'
                            '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                            'DIMS.chestToShoulderLine;\n'
                            '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                            'DIMS.chestToShoulderLine;\n',
                            '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                            '    } else {\n'
                            '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                            '    }\n'
                            '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                            '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                            'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                            '    shBaseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                            'DIMS.chestToShoulderLine;\n'
                            '    shBaseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                            'DIMS.chestToShoulderLine;\n'
                            '    shBaseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                            'DIMS.chestToShoulderLine;\n')],
 'shoulder base own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 shBaseX;\n    f32 shBaseY;\n    f32 shBaseZ;\n'),
                           ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                            '    } else {\n'
                            '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                            '    }\n'
                            '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                            '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                            'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                            '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                            'DIMS.chestToShoulderLine;\n'
                            '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                            'DIMS.chestToShoulderLine;\n'
                            '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                            'DIMS.chestToShoulderLine;\n',
                            '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                            '    } else {\n'
                            '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                            '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                            '    }\n'
                            '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                            '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                            'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                            '    shBaseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                            'DIMS.chestToShoulderLine;\n'
                            '    shBaseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                            'DIMS.chestToShoulderLine;\n'
                            '    shBaseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                            'DIMS.chestToShoulderLine;\n')],
 'shoulder base own @t': [('    f32 t;\n', '    f32 t;\n    f32 shBaseX;\n    f32 shBaseY;\n    f32 shBaseZ;\n'),
                          ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                           '    } else {\n'
                           '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                           '    }\n'
                           '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                           '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                           'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                           '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                           'DIMS.chestToShoulderLine;\n'
                           '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                           'DIMS.chestToShoulderLine;\n'
                           '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                           'DIMS.chestToShoulderLine;\n',
                           '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);\n'
                           '    } else {\n'
                           '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                           '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                           '    }\n'
                           '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                           '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                           'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                           '    shBaseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                           'DIMS.chestToShoulderLine;\n'
                           '    shBaseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                           'DIMS.chestToShoulderLine;\n'
                           '    shBaseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                           'DIMS.chestToShoulderLine;\n')],
 'shoulder base own @savedBlend': [('    f32 savedBlend;\n',
                                    '    f32 savedBlend;\n    f32 shBaseX;\n    f32 shBaseY;\n    f32 shBaseZ;\n'),
                                   ('        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, '
                                    'slot->bones[BONE_HANDLEBAR].up);\n'
                                    '    } else {\n'
                                    '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                                    '    }\n'
                                    '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                                    '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                                    'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                                    '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                                    'DIMS.chestToShoulderLine;\n',
                                    '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, '
                                    'slot->bones[BONE_HANDLEBAR].up);\n'
                                    '    } else {\n'
                                    '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                                    '    }\n'
                                    '    BLEND_KEY_POSES_YAW(BONE_CHEST);\n'
                                    '    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, '
                                    'slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);\n'
                                    '    shBaseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    shBaseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    shBaseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                                    'DIMS.chestToShoulderLine;\n')],
 'chest dir own @k': [('    f32 k;\n', '    f32 k;\n    f32 ux;\n    f32 uy;\n    f32 uz;\n'),
                      ('        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + dx;\n'
                       '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + dy;\n'
                       '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + dz;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - dx;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - dy;\n',
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + ux;\n'
                       '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + uy;\n'
                       '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + uz;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - ux;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - uy;\n')],
 'chest dir own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 ux;\n    f32 uy;\n    f32 uz;\n'),
                       ('        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + dx;\n'
                        '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + dy;\n'
                        '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + dz;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - dx;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - dy;\n',
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + ux;\n'
                        '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + uy;\n'
                        '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + uz;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - ux;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - uy;\n')],
 'chest dir own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 ux;\n    f32 uy;\n    f32 uz;\n'),
                       ('        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + dx;\n'
                        '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + dy;\n'
                        '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + dz;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - dx;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - dy;\n',
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + ux;\n'
                        '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + uy;\n'
                        '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                        'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                        '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + uz;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - ux;\n'
                        '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - uy;\n')],
 'chest dir own @t': [('    f32 t;\n', '    f32 t;\n    f32 ux;\n    f32 uy;\n    f32 uz;\n'),
                      ('        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + dx;\n'
                       '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + dy;\n'
                       '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + dz;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - dx;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - dy;\n',
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + ux;\n'
                       '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + uy;\n'
                       '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                       '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + uz;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - ux;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - uy;\n')],
 'chest dir own @savedBlend': [('    f32 savedBlend;\n',
                                '    f32 savedBlend;\n    f32 ux;\n    f32 uy;\n    f32 uz;\n'),
                               ('        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + dx;\n'
                                '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                                'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                                '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + dy;\n'
                                '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                                'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                                '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + dz;\n'
                                '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - dx;\n'
                                '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - dy;\n',
                                '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + ux;\n'
                                '        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + '
                                'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);\n'
                                '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + uy;\n'
                                '        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + '
                                'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);\n'
                                '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + uz;\n'
                                '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - ux;\n'
                                '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - uy;\n')],
 'loop own @k': [('    f32 k;\n', '    f32 k;\n    f32 ax;\n    f32 ay;\n    f32 az;\n'),
                 ('    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                  'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                  '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                  'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                  '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                  'DIMS.upperArmLength);\n'
                  '    for (iter = 0; iter < 3; iter++) {\n'
                  '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                  '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                  '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * dx;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * dy;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * dz;\n'
                  '        }\n'
                  '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                  '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                  '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                  '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * dx;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * dy;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * dz;\n'
                  '        }\n'
                  '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                  '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                  '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                  '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                  '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                  '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                  '        dx *= t;\n'
                  '        dy *= t;\n'
                  '        dz *= t;\n',
                  '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                  'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                  '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                  'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                  '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                  'DIMS.upperArmLength);\n'
                  '    for (iter = 0; iter < 3; iter++) {\n'
                  '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                  '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                  '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * ax;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * ay;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * az;\n'
                  '        }\n'
                  '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                  '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                  '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                  '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * ax;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * ay;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * az;\n'
                  '        }\n'
                  '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                  '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                  '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                  '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                  '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                  '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(ax, ay, az));\n'
                  '        ax *= t;\n'
                  '        ay *= t;\n'
                  '        az *= t;\n')],
 'loop own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 ax;\n    f32 ay;\n    f32 az;\n'),
                  ('    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                   'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                   '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                   'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                   '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                   'DIMS.upperArmLength);\n'
                   '    for (iter = 0; iter < 3; iter++) {\n'
                   '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                   '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                   '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                   '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * dx;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * dy;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * dz;\n'
                   '        }\n'
                   '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                   '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                   '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                   '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * '
                   'dx;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * '
                   'dy;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * '
                   'dz;\n'
                   '        }\n'
                   '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                   '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                   '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                   '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                   '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                   '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                   '        dx *= t;\n'
                   '        dy *= t;\n'
                   '        dz *= t;\n',
                   '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                   'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                   '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                   'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                   '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                   'DIMS.upperArmLength);\n'
                   '    for (iter = 0; iter < 3; iter++) {\n'
                   '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                   '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                   '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                   '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * ax;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * ay;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * az;\n'
                   '        }\n'
                   '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                   '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                   '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                   '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * '
                   'ax;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * '
                   'ay;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * '
                   'az;\n'
                   '        }\n'
                   '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                   '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                   '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                   '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                   '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                   '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(ax, ay, az));\n'
                   '        ax *= t;\n'
                   '        ay *= t;\n'
                   '        az *= t;\n')],
 'loop own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 ax;\n    f32 ay;\n    f32 az;\n'),
                  ('    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                   'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                   '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                   'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                   '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                   'DIMS.upperArmLength);\n'
                   '    for (iter = 0; iter < 3; iter++) {\n'
                   '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                   '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                   '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                   '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * dx;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * dy;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * dz;\n'
                   '        }\n'
                   '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                   '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                   '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                   '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * '
                   'dx;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * '
                   'dy;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * '
                   'dz;\n'
                   '        }\n'
                   '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                   '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                   '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                   '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                   '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                   '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                   '        dx *= t;\n'
                   '        dy *= t;\n'
                   '        dz *= t;\n',
                   '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                   'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                   '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                   'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                   '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                   '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                   '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                   'DIMS.upperArmLength);\n'
                   '    for (iter = 0; iter < 3; iter++) {\n'
                   '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                   '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                   '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                   '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * ax;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * ay;\n'
                   '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * az;\n'
                   '        }\n'
                   '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                   '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                   '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                   '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                   '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * '
                   'ax;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * '
                   'ay;\n'
                   '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * '
                   'az;\n'
                   '        }\n'
                   '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                   '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                   '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                   '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                   '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                   '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                   '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                   '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                   '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                   '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                   '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(ax, ay, az));\n'
                   '        ax *= t;\n'
                   '        ay *= t;\n'
                   '        az *= t;\n')],
 'loop own @t': [('    f32 t;\n', '    f32 t;\n    f32 ax;\n    f32 ay;\n    f32 az;\n'),
                 ('    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                  'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                  '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                  'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                  '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                  'DIMS.upperArmLength);\n'
                  '    for (iter = 0; iter < 3; iter++) {\n'
                  '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                  '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                  '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * dx;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * dy;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * dz;\n'
                  '        }\n'
                  '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                  '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                  '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                  '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * dx;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * dy;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * dz;\n'
                  '        }\n'
                  '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                  '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                  '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                  '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                  '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                  '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                  '        dx *= t;\n'
                  '        dy *= t;\n'
                  '        dz *= t;\n',
                  '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - '
                  'slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);\n'
                  '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - '
                  'slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                  '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                  '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                  'DIMS.upperArmLength);\n'
                  '    for (iter = 0; iter < 3; iter++) {\n'
                  '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                  '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                  '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * ax;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * ay;\n'
                  '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * az;\n'
                  '        }\n'
                  '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                  '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                  '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                  '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                  '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * ax;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * ay;\n'
                  '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * az;\n'
                  '        }\n'
                  '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                  '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                  '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                  '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                  '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                  '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                  '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                  '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                  '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                  '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                  '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(ax, ay, az));\n'
                  '        ax *= t;\n'
                  '        ay *= t;\n'
                  '        az *= t;\n')],
 'loop own @savedBlend': [('    f32 savedBlend;\n', '    f32 savedBlend;\n    f32 ax;\n    f32 ay;\n    f32 az;\n'),
                          ('    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                           'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                           'slot->bones[BONE_CHEST].dir.z);\n'
                           '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                           'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                           'slot->bones[BONE_CHEST].dir.x);\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                           '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                           'DIMS.upperArmLength);\n'
                           '    for (iter = 0; iter < 3; iter++) {\n'
                           '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                           '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                           '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                           '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t '
                           '* dx;\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t '
                           '* dy;\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t '
                           '* dz;\n'
                           '        }\n'
                           '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - '
                           'slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                           '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - '
                           'slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                           '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - '
                           'slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                           '        if (LenSq(dx, dy, dz) > maxLenSq) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + '
                           't * dx;\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + '
                           't * dy;\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + '
                           't * dz;\n'
                           '        }\n'
                           '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                           '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                           '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                           '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                           '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                           '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                           '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                           '        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                           '        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                           '        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                           '        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));\n'
                           '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;\n'
                           '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                           '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                           '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                           'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                           '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                           'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                           '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                           'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                           '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                           '        dx *= t;\n'
                           '        dy *= t;\n'
                           '        dz *= t;\n',
                           '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                           'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                           'slot->bones[BONE_CHEST].dir.z);\n'
                           '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                           'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                           'slot->bones[BONE_CHEST].dir.x);\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n'
                           '    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                           'DIMS.upperArmLength);\n'
                           '    for (iter = 0; iter < 3; iter++) {\n'
                           '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                           '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                           '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;\n'
                           '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t '
                           '* ax;\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t '
                           '* ay;\n'
                           '            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t '
                           '* az;\n'
                           '        }\n'
                           '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - '
                           'slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                           '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - '
                           'slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                           '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - '
                           'slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                           '        if (LenSq(ax, ay, az) > maxLenSq) {\n'
                           '            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(ax, ay, az));\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + '
                           't * ax;\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + '
                           't * ay;\n'
                           '            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + '
                           't * az;\n'
                           '        }\n'
                           '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                           '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                           '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                           '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                           '        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                           '        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                           '        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                           '        ax = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;\n'
                           '        ay = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;\n'
                           '        az = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;\n'
                           '        t = DIMS.chestToShoulder / sqrtf(LenSq(ax, ay, az));\n'
                           '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * ax;\n'
                           '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * ay;\n'
                           '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * az;\n'
                           '        ax = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                           'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                           '        ay = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                           'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                           '        az = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                           'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                           '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(ax, ay, az));\n'
                           '        ax *= t;\n'
                           '        ay *= t;\n'
                           '        az *= t;\n')],
 'loop mid own @k': [('    f32 k;\n', '    f32 k;\n    f32 mx;\n    f32 my;\n    f32 mz;\n'),
                     ('        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                      '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                      '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                      '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                      '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                      '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                      '        dx *= t;\n'
                      '        dy *= t;\n'
                      '        dz *= t;\n',
                      '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                      '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                      '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                      '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                      '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                      '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                      '        dx *= t;\n'
                      '        dy *= t;\n'
                      '        dz *= t;\n')],
 'loop mid own @dz': [('    f32 dz;\n', '    f32 dz;\n    f32 mx;\n    f32 my;\n    f32 mz;\n'),
                      ('        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                       '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                       '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                       '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                       '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                       '        dx *= t;\n'
                       '        dy *= t;\n'
                       '        dz *= t;\n',
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                       '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                       '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                       '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                       '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                       '        dx *= t;\n'
                       '        dy *= t;\n'
                       '        dz *= t;\n')],
 'loop mid own @sz': [('    f32 sz;\n', '    f32 sz;\n    f32 mx;\n    f32 my;\n    f32 mz;\n'),
                      ('        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                       '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                       '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                       '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                       '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                       '        dx *= t;\n'
                       '        dy *= t;\n'
                       '        dz *= t;\n',
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                       '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                       '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                       '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                       '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                       'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                       '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                       '        dx *= t;\n'
                       '        dy *= t;\n'
                       '        dz *= t;\n')],
 'loop mid own @t': [('    f32 t;\n', '    f32 t;\n    f32 mx;\n    f32 my;\n    f32 mz;\n'),
                     ('        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                      '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                      '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                      '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                      '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                      '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                      '        dx *= t;\n'
                      '        dy *= t;\n'
                      '        dz *= t;\n',
                      '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;\n'
                      '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;\n'
                      '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                      '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                      '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                      '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                      '        dx *= t;\n'
                      '        dy *= t;\n'
                      '        dz *= t;\n')],
 'loop mid own @savedBlend': [('    f32 savedBlend;\n', '    f32 savedBlend;\n    f32 mx;\n    f32 my;\n    f32 mz;\n'),
                              ('        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * '
                               'dy;\n'
                               '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * '
                               'dz;\n'
                               '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                               'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                               '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                               'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                               '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                               'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                               '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                               '        dx *= t;\n'
                               '        dy *= t;\n'
                               '        dz *= t;\n',
                               '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * '
                               'dy;\n'
                               '        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * '
                               'dz;\n'
                               '        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                               'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                               '        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                               'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                               '        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                               'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                               '        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));\n'
                               '        dx *= t;\n'
                               '        dy *= t;\n'
                               '        dz *= t;\n')],
 'rel xyz': [('    rel.z = (prevZ + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n'
              '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n',
              '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n'
              '    rel.z = (prevZ + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n')],
 'no prev pelvis += xzy': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                           ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                           ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                            'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - pelvis->pos.x;'),
                           ('rel.x = (prevX + dx)', 'rel.x = (pelvis->pos.x + dx)'),
                           ('    pelvis->pos.x = prevX + cx;\n', '    pelvis->pos.x += cx;\n'),
                           ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                            'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - pelvis->pos.y;'),
                           ('rel.y = (prevY + dy)', 'rel.y = (pelvis->pos.y + dy)'),
                           ('    pelvis->pos.y = prevY + cy;\n', '    pelvis->pos.y += cy;\n'),
                           ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                            'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - pelvis->pos.z;'),
                           ('rel.z = (prevZ + dz)', 'rel.z = (pelvis->pos.z + dz)'),
                           ('    pelvis->pos.z = prevZ + cz;\n', '    pelvis->pos.z += cz;\n')],
 'no prev pelvis += xyz': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                           ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                           ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                            'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - pelvis->pos.x;'),
                           ('rel.x = (prevX + dx)', 'rel.x = (pelvis->pos.x + dx)'),
                           ('    pelvis->pos.x = prevX + cx;\n', '    pelvis->pos.x += cx;\n'),
                           ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                            'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - pelvis->pos.y;'),
                           ('rel.y = (prevY + dy)', 'rel.y = (pelvis->pos.y + dy)'),
                           ('    pelvis->pos.y = prevY + cy;\n', '    pelvis->pos.y += cy;\n'),
                           ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                            'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - pelvis->pos.z;'),
                           ('rel.z = (prevZ + dz)', 'rel.z = (pelvis->pos.z + dz)'),
                           ('    pelvis->pos.z = prevZ + cz;\n', '    pelvis->pos.z += cz;\n'),
                           ('    rel.z = (pelvis->pos.z + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n'
                            '    rel.y = (pelvis->pos.y + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n',
                            '    rel.y = (pelvis->pos.y + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n'
                            '    rel.z = (pelvis->pos.z + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n')],
 'no prev pelvis = xzy': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                          ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                          ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                           'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - pelvis->pos.x;'),
                          ('rel.x = (prevX + dx)', 'rel.x = (pelvis->pos.x + dx)'),
                          ('    pelvis->pos.x = prevX + cx;\n', '    pelvis->pos.x = pelvis->pos.x + cx;\n'),
                          ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                           'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - pelvis->pos.y;'),
                          ('rel.y = (prevY + dy)', 'rel.y = (pelvis->pos.y + dy)'),
                          ('    pelvis->pos.y = prevY + cy;\n', '    pelvis->pos.y = pelvis->pos.y + cy;\n'),
                          ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                           'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - pelvis->pos.z;'),
                          ('rel.z = (prevZ + dz)', 'rel.z = (pelvis->pos.z + dz)'),
                          ('    pelvis->pos.z = prevZ + cz;\n', '    pelvis->pos.z = pelvis->pos.z + cz;\n')],
 'no prev pelvis = xyz': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                          ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                          ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                           'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - pelvis->pos.x;'),
                          ('rel.x = (prevX + dx)', 'rel.x = (pelvis->pos.x + dx)'),
                          ('    pelvis->pos.x = prevX + cx;\n', '    pelvis->pos.x = pelvis->pos.x + cx;\n'),
                          ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                           'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - pelvis->pos.y;'),
                          ('rel.y = (prevY + dy)', 'rel.y = (pelvis->pos.y + dy)'),
                          ('    pelvis->pos.y = prevY + cy;\n', '    pelvis->pos.y = pelvis->pos.y + cy;\n'),
                          ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                           'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - pelvis->pos.z;'),
                          ('rel.z = (prevZ + dz)', 'rel.z = (pelvis->pos.z + dz)'),
                          ('    pelvis->pos.z = prevZ + cz;\n', '    pelvis->pos.z = pelvis->pos.z + cz;\n'),
                          ('    rel.z = (pelvis->pos.z + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n'
                           '    rel.y = (pelvis->pos.y + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n',
                           '    rel.y = (pelvis->pos.y + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n'
                           '    rel.z = (pelvis->pos.z + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n')],
 'no prev slot += xzy': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                         ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                         ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                          'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - slot->bones[BONE_PELVIS].pos.x;'),
                         ('rel.x = (prevX + dx)', 'rel.x = (slot->bones[BONE_PELVIS].pos.x + dx)'),
                         ('    pelvis->pos.x = prevX + cx;\n', '    pelvis->pos.x += cx;\n'),
                         ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                          'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - '
                          'slot->bones[BONE_PELVIS].pos.y;'),
                         ('rel.y = (prevY + dy)', 'rel.y = (slot->bones[BONE_PELVIS].pos.y + dy)'),
                         ('    pelvis->pos.y = prevY + cy;\n', '    pelvis->pos.y += cy;\n'),
                         ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                          'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - slot->bones[BONE_PELVIS].pos.z;'),
                         ('rel.z = (prevZ + dz)', 'rel.z = (slot->bones[BONE_PELVIS].pos.z + dz)'),
                         ('    pelvis->pos.z = prevZ + cz;\n', '    pelvis->pos.z += cz;\n')],
 'no prev slot += xyz': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                         ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                         ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                          'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - slot->bones[BONE_PELVIS].pos.x;'),
                         ('rel.x = (prevX + dx)', 'rel.x = (slot->bones[BONE_PELVIS].pos.x + dx)'),
                         ('    pelvis->pos.x = prevX + cx;\n', '    pelvis->pos.x += cx;\n'),
                         ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                          'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - '
                          'slot->bones[BONE_PELVIS].pos.y;'),
                         ('rel.y = (prevY + dy)', 'rel.y = (slot->bones[BONE_PELVIS].pos.y + dy)'),
                         ('    pelvis->pos.y = prevY + cy;\n', '    pelvis->pos.y += cy;\n'),
                         ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                          'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - slot->bones[BONE_PELVIS].pos.z;'),
                         ('rel.z = (prevZ + dz)', 'rel.z = (slot->bones[BONE_PELVIS].pos.z + dz)'),
                         ('    pelvis->pos.z = prevZ + cz;\n', '    pelvis->pos.z += cz;\n'),
                         ('    rel.z = (slot->bones[BONE_PELVIS].pos.z + dz) - 0.5 * (leftFoot->pos.z + '
                          'rightFoot->pos.z);\n'
                          '    rel.y = (slot->bones[BONE_PELVIS].pos.y + dy) - 0.5 * (leftFoot->pos.y + '
                          'rightFoot->pos.y);\n',
                          '    rel.y = (slot->bones[BONE_PELVIS].pos.y + dy) - 0.5 * (leftFoot->pos.y + '
                          'rightFoot->pos.y);\n'
                          '    rel.z = (slot->bones[BONE_PELVIS].pos.z + dz) - 0.5 * (leftFoot->pos.z + '
                          'rightFoot->pos.z);\n')],
 'no prev slot = xzy': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                        ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                        ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                         'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - slot->bones[BONE_PELVIS].pos.x;'),
                        ('rel.x = (prevX + dx)', 'rel.x = (slot->bones[BONE_PELVIS].pos.x + dx)'),
                        ('    pelvis->pos.x = prevX + cx;\n',
                         '    pelvis->pos.x = slot->bones[BONE_PELVIS].pos.x + cx;\n'),
                        ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                         'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - '
                         'slot->bones[BONE_PELVIS].pos.y;'),
                        ('rel.y = (prevY + dy)', 'rel.y = (slot->bones[BONE_PELVIS].pos.y + dy)'),
                        ('    pelvis->pos.y = prevY + cy;\n',
                         '    pelvis->pos.y = slot->bones[BONE_PELVIS].pos.y + cy;\n'),
                        ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                         'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - slot->bones[BONE_PELVIS].pos.z;'),
                        ('rel.z = (prevZ + dz)', 'rel.z = (slot->bones[BONE_PELVIS].pos.z + dz)'),
                        ('    pelvis->pos.z = prevZ + cz;\n',
                         '    pelvis->pos.z = slot->bones[BONE_PELVIS].pos.z + cz;\n')],
 'no prev slot = xyz': [('    f32 prevX;\n    f32 prevY;\n    f32 prevZ;\n', ''),
                        ('    prevX = pelvis->pos.x;\n    prevY = pelvis->pos.y;\n    prevZ = pelvis->pos.z;\n', ''),
                        ('jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;',
                         'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - slot->bones[BONE_PELVIS].pos.x;'),
                        ('rel.x = (prevX + dx)', 'rel.x = (slot->bones[BONE_PELVIS].pos.x + dx)'),
                        ('    pelvis->pos.x = prevX + cx;\n',
                         '    pelvis->pos.x = slot->bones[BONE_PELVIS].pos.x + cx;\n'),
                        ('jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;',
                         'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - '
                         'slot->bones[BONE_PELVIS].pos.y;'),
                        ('rel.y = (prevY + dy)', 'rel.y = (slot->bones[BONE_PELVIS].pos.y + dy)'),
                        ('    pelvis->pos.y = prevY + cy;\n',
                         '    pelvis->pos.y = slot->bones[BONE_PELVIS].pos.y + cy;\n'),
                        ('jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;',
                         'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - slot->bones[BONE_PELVIS].pos.z;'),
                        ('rel.z = (prevZ + dz)', 'rel.z = (slot->bones[BONE_PELVIS].pos.z + dz)'),
                        ('    pelvis->pos.z = prevZ + cz;\n',
                         '    pelvis->pos.z = slot->bones[BONE_PELVIS].pos.z + cz;\n'),
                        ('    rel.z = (slot->bones[BONE_PELVIS].pos.z + dz) - 0.5 * (leftFoot->pos.z + '
                         'rightFoot->pos.z);\n'
                         '    rel.y = (slot->bones[BONE_PELVIS].pos.y + dy) - 0.5 * (leftFoot->pos.y + '
                         'rightFoot->pos.y);\n',
                         '    rel.y = (slot->bones[BONE_PELVIS].pos.y + dy) - 0.5 * (leftFoot->pos.y + '
                         'rightFoot->pos.y);\n'
                         '    rel.z = (slot->bones[BONE_PELVIS].pos.z + dz) - 0.5 * (leftFoot->pos.z + '
                         'rightFoot->pos.z);\n')],
 'bobY before blend': [('    f32 blend;\n', '    f32 bobY;\n    f32 blend;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before extraBlend': [('    f32 extraBlend;\n', '    f32 bobY;\n    f32 extraBlend;\n'),
                            ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                             '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                            ('(sy * follow +', '(bobY * follow +')],
 'bobY before savedExtraBlend': [('    f32 savedExtraBlend;\n', '    f32 bobY;\n    f32 savedExtraBlend;\n'),
                                 ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                                  '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                                 ('(sy * follow +', '(bobY * follow +')],
 'bobY before savedBlend': [('    f32 savedBlend;\n', '    f32 bobY;\n    f32 savedBlend;\n'),
                            ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                             '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                            ('(sy * follow +', '(bobY * follow +')],
 'bobY before yawBlend': [('    f32 yawBlend;\n', '    f32 bobY;\n    f32 yawBlend;\n'),
                          ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                           '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                          ('(sy * follow +', '(bobY * follow +')],
 'bobY before t': [('    f32 t;\n', '    f32 bobY;\n    f32 t;\n'),
                   ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                   ('(sy * follow +', '(bobY * follow +')],
 'bobY before stiffness': [('    f32 stiffness;\n', '    f32 bobY;\n    f32 stiffness;\n'),
                           ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                            '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                           ('(sy * follow +', '(bobY * follow +')],
 'bobY before invStiffness': [('    f32 invStiffness;\n', '    f32 bobY;\n    f32 invStiffness;\n'),
                              ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                               '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                              ('(sy * follow +', '(bobY * follow +')],
 'bobY before gain': [('    f32 gain;\n', '    f32 bobY;\n    f32 gain;\n'),
                      ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                       '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                      ('(sy * follow +', '(bobY * follow +')],
 'bobY before lookBlend': [('    f32 lookBlend;\n', '    f32 bobY;\n    f32 lookBlend;\n'),
                           ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                            '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                           ('(sy * follow +', '(bobY * follow +')],
 'bobY before keep': [('    f32 keep;\n', '    f32 bobY;\n    f32 keep;\n'),
                      ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                       '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                      ('(sy * follow +', '(bobY * follow +')],
 'bobY before prevX': [('    f32 prevX;\n', '    f32 bobY;\n    f32 prevX;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before prevY': [('    f32 prevY;\n', '    f32 bobY;\n    f32 prevY;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before prevZ': [('    f32 prevZ;\n', '    f32 bobY;\n    f32 prevZ;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before dotUp': [('    f32 dotUp;\n', '    f32 bobY;\n    f32 dotUp;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before dotFwd': [('    f32 dotFwd;\n', '    f32 bobY;\n    f32 dotFwd;\n'),
                        ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                         '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                        ('(sy * follow +', '(bobY * follow +')],
 'bobY before sx': [('    f32 sx;\n', '    f32 bobY;\n    f32 sx;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before sy': [('    f32 sy;\n', '    f32 bobY;\n    f32 sy;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before sz': [('    f32 sz;\n', '    f32 bobY;\n    f32 sz;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before rx': [('    f32 rx;\n', '    f32 bobY;\n    f32 rx;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before ry': [('    f32 ry;\n', '    f32 bobY;\n    f32 ry;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before rz': [('    f32 rz;\n', '    f32 bobY;\n    f32 rz;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before dx': [('    f32 dx;\n', '    f32 bobY;\n    f32 dx;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before dy': [('    f32 dy;\n', '    f32 bobY;\n    f32 dy;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before dz': [('    f32 dz;\n', '    f32 bobY;\n    f32 dz;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before ox': [('    f32 ox;\n', '    f32 bobY;\n    f32 ox;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before oy': [('    f32 oy;\n', '    f32 bobY;\n    f32 oy;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before oz': [('    f32 oz;\n', '    f32 bobY;\n    f32 oz;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before cx': [('    f32 cx;\n', '    f32 bobY;\n    f32 cx;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before cy': [('    f32 cy;\n', '    f32 bobY;\n    f32 cy;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before cz': [('    f32 cz;\n', '    f32 bobY;\n    f32 cz;\n'),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                    ('(sy * follow +', '(bobY * follow +')],
 'bobY before lim': [('    f32 lim;\n', '    f32 bobY;\n    f32 lim;\n'),
                     ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                     ('(sy * follow +', '(bobY * follow +')],
 'bobY before restLen': [('    f32 restLen;\n', '    f32 bobY;\n    f32 restLen;\n'),
                         ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                          '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                         ('(sy * follow +', '(bobY * follow +')],
 'bobY before len': [('    f32 len;\n', '    f32 bobY;\n    f32 len;\n'),
                     ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                     ('(sy * follow +', '(bobY * follow +')],
 'bobY before spring': [('    f32 spring;\n', '    f32 bobY;\n    f32 spring;\n'),
                        ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                         '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                        ('(sy * follow +', '(bobY * follow +')],
 'bobY before follow': [('    f32 follow;\n', '    f32 bobY;\n    f32 follow;\n'),
                        ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                         '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                        ('(sy * follow +', '(bobY * follow +')],
 'bobY before lift': [('    f32 lift;\n', '    f32 bobY;\n    f32 lift;\n'),
                      ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                       '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                      ('(sy * follow +', '(bobY * follow +')],
 'bobY before baseX': [('    f32 baseX;\n', '    f32 bobY;\n    f32 baseX;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before baseY': [('    f32 baseY;\n', '    f32 bobY;\n    f32 baseY;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before baseZ': [('    f32 baseZ;\n', '    f32 bobY;\n    f32 baseZ;\n'),
                       ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                        '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                       ('(sy * follow +', '(bobY * follow +')],
 'bobY before maxLenSq': [('    f32 maxLenSq;\n', '    f32 bobY;\n    f32 maxLenSq;\n'),
                          ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                           '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                          ('(sy * follow +', '(bobY * follow +')],
 'bobY before upScale': [('    f32 upScale;\n', '    f32 bobY;\n    f32 upScale;\n'),
                         ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                          '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                         ('(sy * follow +', '(bobY * follow +')],
 'bobY before sinA': [('    f32 sinA;\n', '    f32 bobY;\n    f32 sinA;\n'),
                      ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                       '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                      ('(sy * follow +', '(bobY * follow +')],
 'bobY before cosA': [('    f32 cosA;\n', '    f32 bobY;\n    f32 cosA;\n'),
                      ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                       '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                      ('(sy * follow +', '(bobY * follow +')],
 'bobY before k': [('    f32 k;\n', '    f32 bobY;\n    f32 k;\n'),
                   ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                   ('(sy * follow +', '(bobY * follow +')],
 'bobY before END': [('    f32 k;\n', '    f32 k;\n    f32 bobY;\n'),
                     ('    sy = ApplyRiderBobMaybe(playerId, sy);\n', '    bobY = ApplyRiderBobMaybe(playerId, sy);\n'),
                     ('(sy * follow +', '(bobY * follow +')],
 'mid2 len into blend': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    blend = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into extraBlend': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                               '    extraBlend = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into savedExtraBlend': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                                    '    savedExtraBlend = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * '
                                    'mid2.z);\n')],
 'mid2 len into savedBlend': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                               '    savedBlend = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into yawBlend': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                             '    yawBlend = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into stiffness': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                              '    stiffness = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into invStiffness': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                                 '    invStiffness = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into gain': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                         '    gain = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into lookBlend': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                              '    lookBlend = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into keep': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                         '    keep = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into prevX': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    prevX = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into prevY': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    prevY = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into prevZ': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    prevZ = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into dotUp': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    dotUp = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into dotFwd': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                           '    dotFwd = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into sx': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    sx = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into sy': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    sy = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into sz': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    sz = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into rx': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    rx = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into ry': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    ry = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into rz': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    rz = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into dx': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    dx = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into dy': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    dy = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into dz': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    dz = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into ox': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    ox = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into oy': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    oy = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into oz': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    oz = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into cx': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    cx = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into cy': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    cy = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into cz': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                       '    cz = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into lim': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                        '    lim = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into restLen': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                            '    restLen = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into len': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                        '    len = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into spring': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                           '    spring = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into follow': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                           '    follow = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into lift': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                         '    lift = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into baseX': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    baseX = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into baseY': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    baseY = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into baseZ': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                          '    baseZ = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into maxLenSq': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                             '    maxLenSq = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into upScale': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                            '    upScale = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into sinA': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                         '    sinA = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into cosA': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                         '    cosA = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'mid2 len into k': [('    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n',
                      '    k = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);\n')],
 'scale local before k': [('    f32 k;\n', '    f32 scale;\n    f32 k;\n'),
                          ('    k = k * k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n',
                           '    scale = k * k * SlipScale(jetSki, 0.4f);\n'
                           '    cx *= scale;\n'
                           '    cy *= scale;\n'
                           '    cz *= scale;\n')],
 'scale local before t': [('    f32 t;\n', '    f32 scale;\n    f32 t;\n'),
                          ('    k = k * k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n',
                           '    scale = k * k * SlipScale(jetSki, 0.4f);\n'
                           '    cx *= scale;\n'
                           '    cy *= scale;\n'
                           '    cz *= scale;\n')],
 'scale local before spring': [('    f32 spring;\n', '    f32 scale;\n    f32 spring;\n'),
                               ('    k = k * k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n',
                                '    scale = k * k * SlipScale(jetSki, 0.4f);\n'
                                '    cx *= scale;\n'
                                '    cy *= scale;\n'
                                '    cz *= scale;\n')],
 'scale local before lim': [('    f32 lim;\n', '    f32 scale;\n    f32 lim;\n'),
                            ('    k = k * k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n',
                             '    scale = k * k * SlipScale(jetSki, 0.4f);\n'
                             '    cx *= scale;\n'
                             '    cy *= scale;\n'
                             '    cz *= scale;\n')],
 'scale local before follow': [('    f32 follow;\n', '    f32 scale;\n    f32 follow;\n'),
                               ('    k = k * k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n',
                                '    scale = k * k * SlipScale(jetSki, 0.4f);\n'
                                '    cx *= scale;\n'
                                '    cy *= scale;\n'
                                '    cz *= scale;\n')],
 'c *= k*k*slip': [('    k = k * k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n',
                    '    cx *= k * k * SlipScale(jetSki, 0.4f);\n'
                    '    cy *= k * k * SlipScale(jetSki, 0.4f);\n'
                    '    cz *= k * k * SlipScale(jetSki, 0.4f);\n')],
 'k *= k*slip': [('    k = k * k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n',
                  '    k *= k * SlipScale(jetSki, 0.4f);\n    cx *= k;\n    cy *= k;\n    cz *= k;\n')],
 'lim in if': [('    lim = jetSki->crouchFrames / 15.0f;\n    if (extraKey == 9) {\n        lim = 1.0f - lim;\n',
                '    if (extraKey == 9) {\n        lim = 1.0f - jetSki->crouchFrames / 15.0f;\n')],
 'crouch local': [('    f32 lim;\n', '    f32 lim;\n    f32 crouch;\n'),
                  ('    lim = jetSki->crouchFrames / 15.0f;\n    if (extraKey == 9) {\n        lim = 1.0f - lim;\n',
                   '    crouch = jetSki->crouchFrames / 15.0f;\n'
                   '    if (extraKey == 9) {\n'
                   '        lim = 1.0f - crouch;\n')],
 'len60 t local': [('        t = KMH_TO_UNITS(60.0f) / len;\n        cx *= t;\n        cy *= t;\n        cz *= t;\n',
                    '        cx *= KMH_TO_UNITS(60.0f) / len;\n'
                    '        cy *= KMH_TO_UNITS(60.0f) / len;\n'
                    '        cz *= KMH_TO_UNITS(60.0f) / len;\n')],
 'c len in t': [('    len = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    if (len > KMH_TO_UNITS(60.0f)) {\n'
                 '        t = KMH_TO_UNITS(60.0f) / len;\n',
                 '    t = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    if (t > KMH_TO_UNITS(60.0f)) {\n'
                 '        t = KMH_TO_UNITS(60.0f) / t;\n')],
 'c len in k': [('    len = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    if (len > KMH_TO_UNITS(60.0f)) {\n'
                 '        t = KMH_TO_UNITS(60.0f) / len;\n',
                 '    k = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    if (k > KMH_TO_UNITS(60.0f)) {\n'
                 '        t = KMH_TO_UNITS(60.0f) / k;\n')],
 'c len in spring': [('    len = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                      '    if (len > KMH_TO_UNITS(60.0f)) {\n'
                      '        t = KMH_TO_UNITS(60.0f) / len;\n',
                      '    spring = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                      '    if (spring > KMH_TO_UNITS(60.0f)) {\n'
                      '        t = KMH_TO_UNITS(60.0f) / spring;\n')],
 'c len in lim': [('    len = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                   '    if (len > KMH_TO_UNITS(60.0f)) {\n'
                   '        t = KMH_TO_UNITS(60.0f) / len;\n',
                   '    lim = sqrtf(cx * cx + cy * cy + cz * cz);\n'
                   '    if (lim > KMH_TO_UNITS(60.0f)) {\n'
                   '        t = KMH_TO_UNITS(60.0f) / lim;\n')],
 'hips s in side': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                     'DIMS.pelvisToHipLine;\n'
                     '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                     'DIMS.pelvisToHipLine;\n'
                     '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                     'DIMS.pelvisToHipLine;\n'
                     '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
                     'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                     '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
                     'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
                     '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
                     'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
                     '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                     '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                     '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                     '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                     '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                     '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n',
                     '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                     'DIMS.pelvisToHipLine;\n'
                     '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                     'DIMS.pelvisToHipLine;\n'
                     '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                     'DIMS.pelvisToHipLine;\n'
                     '    side.y = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x '
                     '- slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                     '    side.z = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y '
                     '- slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
                     '    side.x = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z '
                     '- slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
                     '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + side.x;\n'
                     '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + side.y;\n'
                     '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + side.z;\n'
                     '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - side.x;\n'
                     '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - side.y;\n'
                     '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - side.z;\n')],
 'shoulders s in side': [('    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                          'DIMS.chestToShoulderLine;\n'
                          '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                          'DIMS.chestToShoulderLine;\n'
                          '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                          'DIMS.chestToShoulderLine;\n'
                          '    sx = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.y * '
                          'slot->bones[BONE_CHEST].dir.z - slot->bones[BONE_CHEST].up.z * '
                          'slot->bones[BONE_CHEST].dir.y);\n'
                          '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                          'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                          'slot->bones[BONE_CHEST].dir.z);\n'
                          '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                          'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                          'slot->bones[BONE_CHEST].dir.x);\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n',
                          '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                          'DIMS.chestToShoulderLine;\n'
                          '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                          'DIMS.chestToShoulderLine;\n'
                          '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                          'DIMS.chestToShoulderLine;\n'
                          '    side.x = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.y * '
                          'slot->bones[BONE_CHEST].dir.z - slot->bones[BONE_CHEST].up.z * '
                          'slot->bones[BONE_CHEST].dir.y);\n'
                          '    side.y = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                          'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                          'slot->bones[BONE_CHEST].dir.z);\n'
                          '    side.z = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                          'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                          'slot->bones[BONE_CHEST].dir.x);\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - side.x;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - side.y;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - side.z;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + side.x;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + side.y;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + side.z;\n')],
 'hips+shoulders s in side': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                               'DIMS.pelvisToHipLine;\n'
                               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                               'DIMS.pelvisToHipLine;\n'
                               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                               'DIMS.pelvisToHipLine;\n'
                               '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                               'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                               'slot->bones[BONE_PELVIS].dir.z);\n'
                               '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                               'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                               'slot->bones[BONE_PELVIS].dir.x);\n'
                               '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                               'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                               'slot->bones[BONE_PELVIS].dir.y);\n'
                               '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                               '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                               '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                               '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                               '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                               '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n',
                               '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                               'DIMS.pelvisToHipLine;\n'
                               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                               'DIMS.pelvisToHipLine;\n'
                               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                               'DIMS.pelvisToHipLine;\n'
                               '    side.y = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                               'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                               'slot->bones[BONE_PELVIS].dir.z);\n'
                               '    side.z = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                               'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                               'slot->bones[BONE_PELVIS].dir.x);\n'
                               '    side.x = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                               'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                               'slot->bones[BONE_PELVIS].dir.y);\n'
                               '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + side.x;\n'
                               '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + side.y;\n'
                               '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + side.z;\n'
                               '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - side.x;\n'
                               '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - side.y;\n'
                               '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - side.z;\n'),
                              ('    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                               'DIMS.chestToShoulderLine;\n'
                               '    sx = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.y * '
                               'slot->bones[BONE_CHEST].dir.z - slot->bones[BONE_CHEST].up.z * '
                               'slot->bones[BONE_CHEST].dir.y);\n'
                               '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                               'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                               'slot->bones[BONE_CHEST].dir.z);\n'
                               '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                               'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                               'slot->bones[BONE_CHEST].dir.x);\n'
                               '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                               '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                               '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                               '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                               '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                               '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n',
                               '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                               'DIMS.chestToShoulderLine;\n'
                               '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                               'DIMS.chestToShoulderLine;\n'
                               '    side.x = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.y * '
                               'slot->bones[BONE_CHEST].dir.z - slot->bones[BONE_CHEST].up.z * '
                               'slot->bones[BONE_CHEST].dir.y);\n'
                               '    side.y = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                               'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                               'slot->bones[BONE_CHEST].dir.z);\n'
                               '    side.z = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                               'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                               'slot->bones[BONE_CHEST].dir.x);\n'
                               '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - side.x;\n'
                               '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - side.y;\n'
                               '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - side.z;\n'
                               '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + side.x;\n'
                               '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + side.y;\n'
                               '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + side.z;\n')],
 'hips+shoulders+grip s in side': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                                    'DIMS.pelvisToHipLine;\n'
                                    '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                                    'DIMS.pelvisToHipLine;\n'
                                    '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                                    'DIMS.pelvisToHipLine;\n'
                                    '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                    'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                    'slot->bones[BONE_PELVIS].dir.z);\n'
                                    '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                    'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                    'slot->bones[BONE_PELVIS].dir.x);\n'
                                    '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                                    'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                                    'slot->bones[BONE_PELVIS].dir.y);\n'
                                    '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                                    '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                                    '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                                    '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                                    '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                                    '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n',
                                    '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                                    'DIMS.pelvisToHipLine;\n'
                                    '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                                    'DIMS.pelvisToHipLine;\n'
                                    '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                                    'DIMS.pelvisToHipLine;\n'
                                    '    side.y = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                    'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                    'slot->bones[BONE_PELVIS].dir.z);\n'
                                    '    side.z = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                    'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                    'slot->bones[BONE_PELVIS].dir.x);\n'
                                    '    side.x = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                                    'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                                    'slot->bones[BONE_PELVIS].dir.y);\n'
                                    '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + side.x;\n'
                                    '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + side.y;\n'
                                    '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + side.z;\n'
                                    '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - side.x;\n'
                                    '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - side.y;\n'
                                    '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - side.z;\n'),
                                   ('    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    sx = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.y * '
                                    'slot->bones[BONE_CHEST].dir.z - slot->bones[BONE_CHEST].up.z * '
                                    'slot->bones[BONE_CHEST].dir.y);\n'
                                    '    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                                    'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                                    'slot->bones[BONE_CHEST].dir.z);\n'
                                    '    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                                    'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                                    'slot->bones[BONE_CHEST].dir.x);\n'
                                    '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;\n'
                                    '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;\n'
                                    '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;\n'
                                    '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;\n'
                                    '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;\n'
                                    '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;\n',
                                    '    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * '
                                    'DIMS.chestToShoulderLine;\n'
                                    '    side.x = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.y * '
                                    'slot->bones[BONE_CHEST].dir.z - slot->bones[BONE_CHEST].up.z * '
                                    'slot->bones[BONE_CHEST].dir.y);\n'
                                    '    side.y = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * '
                                    'slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * '
                                    'slot->bones[BONE_CHEST].dir.z);\n'
                                    '    side.z = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * '
                                    'slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * '
                                    'slot->bones[BONE_CHEST].dir.x);\n'
                                    '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - side.x;\n'
                                    '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - side.y;\n'
                                    '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - side.z;\n'
                                    '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + side.x;\n'
                                    '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + side.y;\n'
                                    '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + side.z;\n'),
                                   ('    t = DIMS.gripOffset + DIMS.handLength;\n'
                                    '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * '
                                    'slot->bones[BONE_LEFT_HAND].dir.x;\n'
                                    '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * '
                                    'slot->bones[BONE_LEFT_HAND].dir.y;\n'
                                    '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * '
                                    'slot->bones[BONE_LEFT_HAND].dir.z;\n'
                                    '    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                                    '    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                                    '    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                                    '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;\n'
                                    '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, '
                                    'slot->bones[BONE_HANDLEBAR].up);\n'
                                    '    } else {\n'
                                    '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                                    '    }\n'
                                    '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.x = baseX - sx;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.y = baseY - sy;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.z = baseZ - sz;\n'
                                    '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, '
                                    'slot->bones[BONE_HANDLEBAR].up);\n'
                                    '    } else {\n'
                                    '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                                    '    }\n',
                                    '    t = DIMS.gripOffset + DIMS.handLength;\n'
                                    '    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * '
                                    'slot->bones[BONE_LEFT_HAND].dir.x;\n'
                                    '    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * '
                                    'slot->bones[BONE_LEFT_HAND].dir.y;\n'
                                    '    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * '
                                    'slot->bones[BONE_LEFT_HAND].dir.z;\n'
                                    '    side.x = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;\n'
                                    '    side.y = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;\n'
                                    '    side.z = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;\n'
                                    '    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.x = baseX + side.x;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.y = baseY + side.y;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + side.z;\n'
                                    '        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, '
                                    'slot->bones[BONE_HANDLEBAR].up);\n'
                                    '    } else {\n'
                                    '        BLEND_KEY_POSES(BONE_LEFT_HAND);\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.x += cx;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.y += cy;\n'
                                    '        slot->bones[BONE_LEFT_HAND].pos.z += cz;\n'
                                    '    }\n'
                                    '    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.x = baseX - side.x;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.y = baseY - side.y;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.z = baseZ - side.z;\n'
                                    '        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, '
                                    'slot->bones[BONE_HANDLEBAR].up);\n'
                                    '    } else {\n'
                                    '        BLEND_KEY_POSES(BONE_RIGHT_HAND);\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.x += cx;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.y += cy;\n'
                                    '        slot->bones[BONE_RIGHT_HAND].pos.z += cz;\n'
                                    '    }\n')],
 'hips base in side': [('    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                        'DIMS.pelvisToHipLine;\n'
                        '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                        'DIMS.pelvisToHipLine;\n'
                        '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                        'DIMS.pelvisToHipLine;\n'
                        '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x '
                        '- slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                        '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y '
                        '- slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
                        '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z '
                        '- slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n',
                        '    side.y = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                        'DIMS.pelvisToHipLine;\n'
                        '    side.z = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                        'DIMS.pelvisToHipLine;\n'
                        '    side.x = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                        'DIMS.pelvisToHipLine;\n'
                        '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x '
                        '- slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
                        '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y '
                        '- slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
                        '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z '
                        '- slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.x = side.x + sx;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.y = side.y + sy;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.z = side.z + sz;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.x = side.x - sx;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.y = side.y - sy;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.z = side.z - sz;\n')],
 'spring s in side': [('    sx = gain * (mid2.x - rest.x) +\n'
                       '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                       '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                       'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                       '    sy = gain * (mid2.y - rest.y) +\n'
                       '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                       '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                       'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                       '    sz = gain * (mid2.z - rest.z) +\n'
                       '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                       '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                       'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                       '    sy = ApplyRiderBobMaybe(playerId, sy);\n'
                       '    follow = pelvisSpring[1][jetSki->character];\n'
                       '    prevX = pelvis->pos.x;\n'
                       '    prevY = pelvis->pos.y;\n'
                       '    prevZ = pelvis->pos.z;\n'
                       '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                       'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                       '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                       'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                       '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                       'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n'
                       '    rel.x = (prevX + dx) - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);\n'
                       '    rel.z = (prevZ + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n'
                       '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n',
                       '    side.x = gain * (mid2.x - rest.x) +\n'
                       '         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * '
                       '((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - '
                       'jetSki->riderJoints[JOINT_JETSKI].delta.x));\n'
                       '    side.y = gain * (mid2.y - rest.y) +\n'
                       '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                       '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                       'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                       '    side.z = gain * (mid2.z - rest.z) +\n'
                       '         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * '
                       '((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - '
                       'jetSki->riderJoints[JOINT_JETSKI].delta.z));\n'
                       '    side.y = ApplyRiderBobMaybe(playerId, side.y);\n'
                       '    follow = pelvisSpring[1][jetSki->character];\n'
                       '    prevX = pelvis->pos.x;\n'
                       '    prevY = pelvis->pos.y;\n'
                       '    prevZ = pelvis->pos.z;\n'
                       '    dx = (pelvisJoint->x + (0.1f * side.x + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                       'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                       '    dy = (pelvisJoint->y + (side.y * follow + (slot->bones[BONE_PELVIS].pos.y - '
                       'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                       '    dz = (pelvisJoint->z + (0.1f * side.z + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                       'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n'
                       '    rel.x = (prevX + dx) - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);\n'
                       '    rel.z = (prevZ + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n'
                       '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n')],
 'h0 h1': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
            'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
            '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
            'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
            '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
            'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
            '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
            'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
            '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
            'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
            '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
            'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
            '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
            '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
            '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
            '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
            'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
            '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
            'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
            '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
            'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n',
            '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
            'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
            '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
            'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
            '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
            'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
            '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
            'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
            '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
            'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
            '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
            'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
            '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
            '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
            '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
            '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
            'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
            '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
            'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
            '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
            'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n')],
 'base xyz': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
               'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
               '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
               'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
               '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
               'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
               '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
               'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
               '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
               'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
               '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
               'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
               '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
               '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
               'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
               '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
               'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
               '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
               'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n',
               '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
               'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
               '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
               'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
               '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
               'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
               '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
               'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
               '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
               'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
               '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
               'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
               '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
               '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
               '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
               '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
               'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
               '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
               'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
               '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
               'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n')],
 's xyz': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
            'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
            '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
            'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
            '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
            'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
            '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
            'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
            '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
            'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
            '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
            'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
            '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
            '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
            '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
            '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
            'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
            '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
            'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n'
            '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
            'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n',
            '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + '
            'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
            '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + '
            'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
            '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + '
            'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
            '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + '
            'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
            '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + '
            'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
            '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + '
            'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
            '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
            '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
            '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
            '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - '
            'slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);\n'
            '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - '
            'slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);\n'
            '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - '
            'slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);\n')],
 'h0 h1 base xyz s xyz': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n'
                           '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.y);\n',
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.y);\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n')],
 'h0 h1 s xyz base xyz': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n'
                           '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.y);\n',
                           '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                           '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                           '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                           '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                           '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                           '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                           '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                           '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.y);\n'
                           '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                           'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.z);\n'
                           '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                           'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                           'slot->bones[BONE_PELVIS].dir.x);\n'
                           '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                           'DIMS.pelvisToHipLine;\n'
                           '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                           'DIMS.pelvisToHipLine;\n')],
 'base/s interleaved xyz': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                             '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                             '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                             '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                             '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                             '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                             '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                             '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                             '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                             '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                             '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                             '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                             '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                             'DIMS.pelvisToHipLine;\n'
                             '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                             'DIMS.pelvisToHipLine;\n'
                             '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                             'DIMS.pelvisToHipLine;\n'
                             '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                             'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                             'slot->bones[BONE_PELVIS].dir.z);\n'
                             '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                             'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                             'slot->bones[BONE_PELVIS].dir.x);\n'
                             '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                             'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                             'slot->bones[BONE_PELVIS].dir.y);\n',
                             '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                             '(slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                             '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                             '(slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                             '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                             '(slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                             '    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                             '(slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                             '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                             '(slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                             '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                             '(slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                             '    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * '
                             'DIMS.pelvisToHipLine;\n'
                             '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                             'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                             'slot->bones[BONE_PELVIS].dir.y);\n'
                             '    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * '
                             'DIMS.pelvisToHipLine;\n'
                             '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                             'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                             'slot->bones[BONE_PELVIS].dir.z);\n'
                             '    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * '
                             'DIMS.pelvisToHipLine;\n'
                             '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                             'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                             'slot->bones[BONE_PELVIS].dir.x);\n')],
 'if return': [('    return speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);\n',
                '    if (speed >= KMH_TO_UNITS(20.0f)) {\n'
                '        return 1.0f;\n'
                '    }\n'
                '    return speed / KMH_TO_UNITS(20.0f);\n')],
 'if else return': [('    return speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);\n',
                     '    if (speed >= KMH_TO_UNITS(20.0f)) {\n'
                     '        return 1.0f;\n'
                     '    } else {\n'
                     '        return speed / KMH_TO_UNITS(20.0f);\n'
                     '    }\n')],
 'speed reassigned': [('    return speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);\n',
                       '    if (speed >= KMH_TO_UNITS(20.0f)) {\n'
                       '        speed = 1.0f;\n'
                       '    } else {\n'
                       '        speed = speed / KMH_TO_UNITS(20.0f);\n'
                       '    }\n'
                       '    return speed;\n')],
 'speed /=': [('    return speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);\n',
               '    speed /= KMH_TO_UNITS(20.0f);\n'
               '    if (speed > 1.0f) {\n'
               '        speed = 1.0f;\n'
               '    }\n'
               '    return speed;\n')],
 'ternary into speed': [('    return speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);\n',
                         '    speed = speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);\n'
                         '    return speed;\n')],
 'legs hint1 in floats hx hy hz, declared first': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                                    '(slot->bones[BONE_RIGHT_THIGH].pos.x + '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                                    '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                                    '(slot->bones[BONE_RIGHT_THIGH].pos.y + '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                                    '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                                    '(slot->bones[BONE_RIGHT_THIGH].pos.z + '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                                    '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                                    '(slot->bones[BONE_LEFT_THIGH].pos.x + '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                                    '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                                    '(slot->bones[BONE_LEFT_THIGH].pos.y + '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                                    '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                                    '(slot->bones[BONE_LEFT_THIGH].pos.z + '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                                    '    baseY = slot->bones[BONE_PELVIS].pos.y + '
                                                    'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
                                                    '    baseZ = slot->bones[BONE_PELVIS].pos.z + '
                                                    'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
                                                    '    baseX = slot->bones[BONE_PELVIS].pos.x + '
                                                    'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
                                                    '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                                    'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                                    'slot->bones[BONE_PELVIS].dir.z);\n'
                                                    '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                                    'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                                    'slot->bones[BONE_PELVIS].dir.x);\n'
                                                    '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                                                    'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                                                    'slot->bones[BONE_PELVIS].dir.y);\n'
                                                    '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                                                    '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                                                    '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                                                    '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                                                    '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                                                    '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n'
                                                    '    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, '
                                                    '&slot->bones[BONE_LEFT_SHIN].pos.y, '
                                                    '&slot->bones[BONE_LEFT_SHIN].pos.z, '
                                                    'slot->bones[BONE_LEFT_THIGH].pos.x,\n'
                                                    '                        slot->bones[BONE_LEFT_THIGH].pos.y, '
                                                    'slot->bones[BONE_LEFT_THIGH].pos.z, '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.x, '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.y,\n'
                                                    '                        slot->bones[BONE_LEFT_FOOT].pos.z, '
                                                    'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                    'DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n'
                                                    '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, '
                                                    '&slot->bones[BONE_RIGHT_SHIN].pos.y, '
                                                    '&slot->bones[BONE_RIGHT_SHIN].pos.z, '
                                                    'slot->bones[BONE_RIGHT_THIGH].pos.x,\n'
                                                    '                        slot->bones[BONE_RIGHT_THIGH].pos.y, '
                                                    'slot->bones[BONE_RIGHT_THIGH].pos.z, '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.x, '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.y,\n'
                                                    '                        slot->bones[BONE_RIGHT_FOOT].pos.z, '
                                                    'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                    'DIMS.shinLength, hint1.x, hint1.y, hint1.z);',
                                                    '    hx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                                    '(slot->bones[BONE_RIGHT_THIGH].pos.x + '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                                    '    hy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                                    '(slot->bones[BONE_RIGHT_THIGH].pos.y + '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                                    '    hz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                                    '(slot->bones[BONE_RIGHT_THIGH].pos.z + '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                                    '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                                    '(slot->bones[BONE_LEFT_THIGH].pos.x + '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                                    '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                                    '(slot->bones[BONE_LEFT_THIGH].pos.y + '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                                    '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                                    '(slot->bones[BONE_LEFT_THIGH].pos.z + '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                                    '    baseY = slot->bones[BONE_PELVIS].pos.y + '
                                                    'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
                                                    '    baseZ = slot->bones[BONE_PELVIS].pos.z + '
                                                    'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
                                                    '    baseX = slot->bones[BONE_PELVIS].pos.x + '
                                                    'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
                                                    '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                                    'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                                    'slot->bones[BONE_PELVIS].dir.z);\n'
                                                    '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                                    'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                                    'slot->bones[BONE_PELVIS].dir.x);\n'
                                                    '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                                                    'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                                                    'slot->bones[BONE_PELVIS].dir.y);\n'
                                                    '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                                                    '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                                                    '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                                                    '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                                                    '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                                                    '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n'
                                                    '    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, '
                                                    '&slot->bones[BONE_LEFT_SHIN].pos.y, '
                                                    '&slot->bones[BONE_LEFT_SHIN].pos.z, '
                                                    'slot->bones[BONE_LEFT_THIGH].pos.x,\n'
                                                    '                        slot->bones[BONE_LEFT_THIGH].pos.y, '
                                                    'slot->bones[BONE_LEFT_THIGH].pos.z, '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.x, '
                                                    'slot->bones[BONE_LEFT_FOOT].pos.y,\n'
                                                    '                        slot->bones[BONE_LEFT_FOOT].pos.z, '
                                                    'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                    'DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n'
                                                    '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, '
                                                    '&slot->bones[BONE_RIGHT_SHIN].pos.y, '
                                                    '&slot->bones[BONE_RIGHT_SHIN].pos.z, '
                                                    'slot->bones[BONE_RIGHT_THIGH].pos.x,\n'
                                                    '                        slot->bones[BONE_RIGHT_THIGH].pos.y, '
                                                    'slot->bones[BONE_RIGHT_THIGH].pos.z, '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.x, '
                                                    'slot->bones[BONE_RIGHT_FOOT].pos.y,\n'
                                                    '                        slot->bones[BONE_RIGHT_FOOT].pos.z, '
                                                    'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                    'DIMS.shinLength, hx, hy, hz);'),
                                                   ('    const f32 (*pelvisSpring)[8] = PelvisSpringParams; // the '
                                                    'original sets its address up first\n',
                                                    '    f32 hx;\n'
                                                    '    f32 hy;\n'
                                                    '    f32 hz;\n'
                                                    '    const f32 (*pelvisSpring)[8] = PelvisSpringParams; // the '
                                                    'original sets its address up first\n')],
 'legs hint1 in floats hx hy hz, declared last': [('    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                                   '(slot->bones[BONE_RIGHT_THIGH].pos.x + '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                                   '    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                                   '(slot->bones[BONE_RIGHT_THIGH].pos.y + '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                                   '    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                                   '(slot->bones[BONE_RIGHT_THIGH].pos.z + '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                                   '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                                   '(slot->bones[BONE_LEFT_THIGH].pos.x + '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                                   '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                                   '(slot->bones[BONE_LEFT_THIGH].pos.y + '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                                   '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                                   '(slot->bones[BONE_LEFT_THIGH].pos.z + '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                                   '    baseY = slot->bones[BONE_PELVIS].pos.y + '
                                                   'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
                                                   '    baseZ = slot->bones[BONE_PELVIS].pos.z + '
                                                   'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
                                                   '    baseX = slot->bones[BONE_PELVIS].pos.x + '
                                                   'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
                                                   '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                                   'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                                   'slot->bones[BONE_PELVIS].dir.z);\n'
                                                   '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                                   'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                                   'slot->bones[BONE_PELVIS].dir.x);\n'
                                                   '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                                                   'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                                                   'slot->bones[BONE_PELVIS].dir.y);\n'
                                                   '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                                                   '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                                                   '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                                                   '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                                                   '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                                                   '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n'
                                                   '    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, '
                                                   '&slot->bones[BONE_LEFT_SHIN].pos.y, '
                                                   '&slot->bones[BONE_LEFT_SHIN].pos.z, '
                                                   'slot->bones[BONE_LEFT_THIGH].pos.x,\n'
                                                   '                        slot->bones[BONE_LEFT_THIGH].pos.y, '
                                                   'slot->bones[BONE_LEFT_THIGH].pos.z, '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.x, '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.y,\n'
                                                   '                        slot->bones[BONE_LEFT_FOOT].pos.z, '
                                                   'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                   'DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n'
                                                   '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, '
                                                   '&slot->bones[BONE_RIGHT_SHIN].pos.y, '
                                                   '&slot->bones[BONE_RIGHT_SHIN].pos.z, '
                                                   'slot->bones[BONE_RIGHT_THIGH].pos.x,\n'
                                                   '                        slot->bones[BONE_RIGHT_THIGH].pos.y, '
                                                   'slot->bones[BONE_RIGHT_THIGH].pos.z, '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.x, '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.y,\n'
                                                   '                        slot->bones[BONE_RIGHT_FOOT].pos.z, '
                                                   'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                   'DIMS.shinLength, hint1.x, hint1.y, hint1.z);',
                                                   '    hx = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * '
                                                   '(slot->bones[BONE_RIGHT_THIGH].pos.x + '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.x);\n'
                                                   '    hy = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * '
                                                   '(slot->bones[BONE_RIGHT_THIGH].pos.y + '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.y);\n'
                                                   '    hz = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * '
                                                   '(slot->bones[BONE_RIGHT_THIGH].pos.z + '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.z);\n'
                                                   '    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * '
                                                   '(slot->bones[BONE_LEFT_THIGH].pos.x + '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.x);\n'
                                                   '    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * '
                                                   '(slot->bones[BONE_LEFT_THIGH].pos.y + '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.y);\n'
                                                   '    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * '
                                                   '(slot->bones[BONE_LEFT_THIGH].pos.z + '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.z);\n'
                                                   '    baseY = slot->bones[BONE_PELVIS].pos.y + '
                                                   'slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;\n'
                                                   '    baseZ = slot->bones[BONE_PELVIS].pos.z + '
                                                   'slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;\n'
                                                   '    baseX = slot->bones[BONE_PELVIS].pos.x + '
                                                   'slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;\n'
                                                   '    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * '
                                                   'slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * '
                                                   'slot->bones[BONE_PELVIS].dir.z);\n'
                                                   '    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * '
                                                   'slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * '
                                                   'slot->bones[BONE_PELVIS].dir.x);\n'
                                                   '    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * '
                                                   'slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * '
                                                   'slot->bones[BONE_PELVIS].dir.y);\n'
                                                   '    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;\n'
                                                   '    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;\n'
                                                   '    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;\n'
                                                   '    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;\n'
                                                   '    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;\n'
                                                   '    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;\n'
                                                   '    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, '
                                                   '&slot->bones[BONE_LEFT_SHIN].pos.y, '
                                                   '&slot->bones[BONE_LEFT_SHIN].pos.z, '
                                                   'slot->bones[BONE_LEFT_THIGH].pos.x,\n'
                                                   '                        slot->bones[BONE_LEFT_THIGH].pos.y, '
                                                   'slot->bones[BONE_LEFT_THIGH].pos.z, '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.x, '
                                                   'slot->bones[BONE_LEFT_FOOT].pos.y,\n'
                                                   '                        slot->bones[BONE_LEFT_FOOT].pos.z, '
                                                   'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                   'DIMS.shinLength, hint0.x, hint0.y, hint0.z);\n'
                                                   '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, '
                                                   '&slot->bones[BONE_RIGHT_SHIN].pos.y, '
                                                   '&slot->bones[BONE_RIGHT_SHIN].pos.z, '
                                                   'slot->bones[BONE_RIGHT_THIGH].pos.x,\n'
                                                   '                        slot->bones[BONE_RIGHT_THIGH].pos.y, '
                                                   'slot->bones[BONE_RIGHT_THIGH].pos.z, '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.x, '
                                                   'slot->bones[BONE_RIGHT_FOOT].pos.y,\n'
                                                   '                        slot->bones[BONE_RIGHT_FOOT].pos.z, '
                                                   'DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * '
                                                   'DIMS.shinLength, hx, hy, hz);'),
                                                  ('    f32 k;\n',
                                                   '    f32 k;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 "spring offsets in ox oy oz (the original's operand order of oy * (1.0f - follow))": [('    dx = (pelvisJoint->x + '
                                                                                        '(0.1f * sx + 0.9f * '
                                                                                        '(slot->bones[BONE_PELVIS].pos.x '
                                                                                        '- '
                                                                                        'jetSki->riderJoints[JOINT_PELVIS].pos.x))) '
                                                                                        '- prevX;\n'
                                                                                        '    dy = (pelvisJoint->y + '
                                                                                        '(sy * follow + '
                                                                                        '(slot->bones[BONE_PELVIS].pos.y '
                                                                                        '- '
                                                                                        'jetSki->riderJoints[JOINT_PELVIS].pos.y) '
                                                                                        '* (1.0f - follow))) - prevY;\n'
                                                                                        '    dz = (pelvisJoint->z + '
                                                                                        '(0.1f * sz + 0.9f * '
                                                                                        '(slot->bones[BONE_PELVIS].pos.z '
                                                                                        '- '
                                                                                        'jetSki->riderJoints[JOINT_PELVIS].pos.z))) '
                                                                                        '- prevZ;\n',
                                                                                        '    ox = '
                                                                                        'slot->bones[BONE_PELVIS].pos.x '
                                                                                        '- '
                                                                                        'jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                                                                        '    oy = '
                                                                                        'slot->bones[BONE_PELVIS].pos.y '
                                                                                        '- '
                                                                                        'jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                                                                        '    oz = '
                                                                                        'slot->bones[BONE_PELVIS].pos.z '
                                                                                        '- '
                                                                                        'jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'
                                                                                        '    dx = (pelvisJoint->x + '
                                                                                        '(0.1f * sx + 0.9f * ox)) - '
                                                                                        'prevX;\n'
                                                                                        '    dy = (pelvisJoint->y + '
                                                                                        '(sy * follow + oy * (1.0f - '
                                                                                        'follow))) - prevY;\n'
                                                                                        '    dz = (pelvisJoint->z + '
                                                                                        '(0.1f * sz + 0.9f * oz)) - '
                                                                                        'prevZ;\n')],
 'spring oy only in a local': [('    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                                '    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;\n'
                                '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n',
                                '    oy = slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;\n'
                                '    dy = (pelvisJoint->y + (sy * follow + oy * (1.0f - follow))) - prevY;\n'
                                '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;\n')],
 'rel spring x z y': [('    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n'
                       '    rel.z = (prevZ + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n',
                       '    rel.z = (prevZ + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);\n'
                       '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n')],
 'rel spring y x z after d': [('    rel.x = (prevX + dx) - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);\n'
                               '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n',
                               '    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);\n'
                               '    rel.x = (prevX + dx) - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);\n')],
 'k in one statement': [('    k *= k;\n    k *= SlipScale(jetSki, 0.4f);\n',
                         '    k = k * k * SlipScale(jetSki, 0.4f);\n')],
 'k = k * k; k = k * slip': [('    k *= k;\n    k *= SlipScale(jetSki, 0.4f);\n',
                              '    k = k * k;\n    k = k * SlipScale(jetSki, 0.4f);\n')],
 'pelvis offset in ox oy oz': [('    rel.x = slot->bones[BONE_PELVIS].pos.x - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                '    rel.y = slot->bones[BONE_PELVIS].pos.y - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    rel.z = slot->bones[BONE_PELVIS].pos.z - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.z;\n',
                                '    ox = slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                '    oy = slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    oz = slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'),
                               ('0.9f * rel.x)', '0.9f * ox)'),
                               ('rel.y * (1.0f - follow)', 'oy * (1.0f - follow)'),
                               ('0.9f * rel.z)', '0.9f * oz)')],
 'pelvis offset in cx cy cz': [('    rel.x = slot->bones[BONE_PELVIS].pos.x - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                '    rel.y = slot->bones[BONE_PELVIS].pos.y - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    rel.z = slot->bones[BONE_PELVIS].pos.z - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.z;\n',
                                '    cx = slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                '    cy = slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    cz = slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'),
                               ('0.9f * rel.x)', '0.9f * cx)'),
                               ('rel.y * (1.0f - follow)', 'cy * (1.0f - follow)'),
                               ('0.9f * rel.z)', '0.9f * cz)')],
 'pelvis offset in rx ry rz': [('    rel.x = slot->bones[BONE_PELVIS].pos.x - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                '    rel.y = slot->bones[BONE_PELVIS].pos.y - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    rel.z = slot->bones[BONE_PELVIS].pos.z - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.z;\n',
                                '    rx = slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                '    ry = slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    rz = slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'),
                               ('0.9f * rel.x)', '0.9f * rx)'),
                               ('rel.y * (1.0f - follow)', 'ry * (1.0f - follow)'),
                               ('0.9f * rel.z)', '0.9f * rz)')],
 'pelvis offset written out': [('    rel.x = slot->bones[BONE_PELVIS].pos.x - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                                '    rel.y = slot->bones[BONE_PELVIS].pos.y - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                                '    rel.z = slot->bones[BONE_PELVIS].pos.z - '
                                'jetSki->riderJoints[JOINT_PELVIS].pos.z;\n',
                                ''),
                               ('0.9f * rel.x)',
                                '0.9f * (slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x))'),
                               ('rel.y * (1.0f - follow)',
                                '(slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - '
                                'follow)'),
                               ('0.9f * rel.z)',
                                '0.9f * (slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z))')],
 'grip side declared after grip': [('    f32 gripSideX;\n'
                                    '    f32 gripSideY;\n'
                                    '    f32 gripSideZ;\n'
                                    '    f32 gripX;\n'
                                    '    f32 gripY;\n'
                                    '    f32 gripZ;\n',
                                    '    f32 gripX;\n'
                                    '    f32 gripY;\n'
                                    '    f32 gripZ;\n'
                                    '    f32 gripSideX;\n'
                                    '    f32 gripSideY;\n'
                                    '    f32 gripSideZ;\n')],
 'keep before prevX': [('    f32 keep;\n', ''), ('    f32 prevX;\n', '    f32 keep;\n    f32 prevX;\n')],
 'blends inline (2026-12-09 source)': [('    sx = 0.1f * sx + 0.9f * rel.x;\n'
                                        '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                                        '    dx = (pelvisJoint->x + sx) - prevX;\n'
                                        '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                                        '    dz = (pelvisJoint->z + sz) - prevZ;\n',
                                        '    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * rel.x)) - prevX;\n'
                                        '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                                        '    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * rel.z)) - prevZ;\n')],
 'sy blended in place too': [('    sx = 0.1f * sx + 0.9f * rel.x;\n'
                              '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                              '    dx = (pelvisJoint->x + sx) - prevX;\n'
                              '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                              '    dz = (pelvisJoint->z + sz) - prevZ;\n',
                              '    sx = 0.1f * sx + 0.9f * rel.x;\n'
                              '    sy = sy * follow + rel.y * (1.0f - follow);\n'
                              '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                              '    dx = (pelvisJoint->x + sx) - prevX;\n'
                              '    dy = (pelvisJoint->y + sy) - prevY;\n'
                              '    dz = (pelvisJoint->z + sz) - prevZ;\n')],
 'sy blended in place first': [('    sx = 0.1f * sx + 0.9f * rel.x;\n'
                                '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                                '    dx = (pelvisJoint->x + sx) - prevX;\n'
                                '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                                '    dz = (pelvisJoint->z + sz) - prevZ;\n',
                                '    sy = sy * follow + rel.y * (1.0f - follow);\n'
                                '    sx = 0.1f * sx + 0.9f * rel.x;\n'
                                '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                                '    dx = (pelvisJoint->x + sx) - prevX;\n'
                                '    dy = (pelvisJoint->y + sy) - prevY;\n'
                                '    dz = (pelvisJoint->z + sz) - prevZ;\n')],
 'sy blended in place, y x z': [('    sx = 0.1f * sx + 0.9f * rel.x;\n'
                                 '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                                 '    dx = (pelvisJoint->x + sx) - prevX;\n'
                                 '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                                 '    dz = (pelvisJoint->z + sz) - prevZ;\n',
                                 '    sy = sy * follow + rel.y * (1.0f - follow);\n'
                                 '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                                 '    sx = 0.1f * sx + 0.9f * rel.x;\n'
                                 '    dx = (pelvisJoint->x + sx) - prevX;\n'
                                 '    dy = (pelvisJoint->y + sy) - prevY;\n'
                                 '    dz = (pelvisJoint->z + sz) - prevZ;\n')],
 'blends with rel first': [('    sx = 0.1f * sx + 0.9f * rel.x;\n', '    sx = 0.9f * rel.x + 0.1f * sx;\n'),
                           ('    sz = 0.1f * sz + 0.9f * rel.z;\n', '    sz = 0.9f * rel.z + 0.1f * sz;\n')],
 'sz first': [('    sx = 0.1f * sx + 0.9f * rel.x;\n    sz = 0.1f * sz + 0.9f * rel.z;\n',
               '    sz = 0.1f * sz + 0.9f * rel.z;\n    sx = 0.1f * sx + 0.9f * rel.x;\n')],
 'blends as *= then +=': [('    sx = 0.1f * sx + 0.9f * rel.x;\n', '    sx *= 0.1f;\n    sx += 0.9f * rel.x;\n'),
                          ('    sz = 0.1f * sz + 0.9f * rel.z;\n', '    sz *= 0.1f;\n    sz += 0.9f * rel.z;\n')],
 'blends as = then +=': [('    sx = 0.1f * sx + 0.9f * rel.x;\n', '    sx = 0.1f * sx;\n    sx += 0.9f * rel.x;\n'),
                         ('    sz = 0.1f * sz + 0.9f * rel.z;\n', '    sz = 0.1f * sz;\n    sz += 0.9f * rel.z;\n')],
 'Mix inline for x, y, z': [('// fabricated: the squared length',
                             'static inline f32 Mix(f32 a, f32 b, f32 t) {\n'
                             '    return a * t + b * (1.0f - t);\n'
                             '}\n'
                             '\n'
                             '// fabricated: the squared length'),
                            ('    sx = 0.1f * sx + 0.9f * rel.x;\n'
                             '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                             '    dx = (pelvisJoint->x + sx) - prevX;\n'
                             '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                             '    dz = (pelvisJoint->z + sz) - prevZ;\n',
                             '    dx = (pelvisJoint->x + Mix(sx, rel.x, 0.1f)) - prevX;\n'
                             '    dy = (pelvisJoint->y + Mix(sy, rel.y, follow)) - prevY;\n'
                             '    dz = (pelvisJoint->z + Mix(sz, rel.z, 0.1f)) - prevZ;\n')],
 'target position in s': [('    sx = 0.1f * sx + 0.9f * rel.x;\n'
                           '    sz = 0.1f * sz + 0.9f * rel.z;\n'
                           '    dx = (pelvisJoint->x + sx) - prevX;\n'
                           '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                           '    dz = (pelvisJoint->z + sz) - prevZ;\n',
                           '    sx = pelvisJoint->x + (0.1f * sx + 0.9f * rel.x);\n'
                           '    sz = pelvisJoint->z + (0.1f * sz + 0.9f * rel.z);\n'
                           '    dx = sx - prevX;\n'
                           '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                           '    dz = sz - prevZ;\n')],
 's += joint': [('    dx = (pelvisJoint->x + sx) - prevX;\n'
                 '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                 '    dz = (pelvisJoint->z + sz) - prevZ;\n',
                 '    sx += pelvisJoint->x;\n'
                 '    sz += pelvisJoint->z;\n'
                 '    dx = sx - prevX;\n'
                 '    dy = (pelvisJoint->y + (sy * follow + rel.y * (1.0f - follow))) - prevY;\n'
                 '    dz = sz - prevZ;\n')],
 'offsets in rel': [('    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x;\n',
                     '    rel.x = slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'),
                    ('    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y;\n',
                     '    rel.y = slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'),
                    ('    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z;\n',
                     '    rel.z = slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'),
                    ('    sx = 0.1f * sx + 0.9f * dx;\n', '    sx = 0.1f * sx + 0.9f * rel.x;\n'),
                    ('    sy = sy * follow + dy * (1.0f - follow);\n',
                     '    sy = sy * follow + rel.y * (1.0f - follow);\n'),
                    ('    sz = 0.1f * sz + 0.9f * dz;\n', '    sz = 0.1f * sz + 0.9f * rel.z;\n')],
 'offsets in rel, x and z only': [('    dx = slot->bones[BONE_PELVIS].pos.x - '
                                   'jetSki->riderJoints[JOINT_PELVIS].pos.x;\n',
                                   '    rel.x = slot->bones[BONE_PELVIS].pos.x - '
                                   'jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'),
                                  ('    dz = slot->bones[BONE_PELVIS].pos.z - '
                                   'jetSki->riderJoints[JOINT_PELVIS].pos.z;\n',
                                   '    rel.z = slot->bones[BONE_PELVIS].pos.z - '
                                   'jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'),
                                  ('    sx = 0.1f * sx + 0.9f * dx;\n', '    sx = 0.1f * sx + 0.9f * rel.x;\n'),
                                  ('    sz = 0.1f * sz + 0.9f * dz;\n', '    sz = 0.1f * sz + 0.9f * rel.z;\n')],
 'y blend inside dy': [('    sy = sy * follow + dy * (1.0f - follow);\n', ''),
                       ('    dy = (pelvisJoint->y + sy) - prevY;\n',
                        '    dy = (pelvisJoint->y + (sy * follow + dy * (1.0f - follow))) - prevY;\n')],
 'y blend after z blend': [('    sy = sy * follow + dy * (1.0f - follow);\n    sz = 0.1f * sz + 0.9f * dz;\n',
                            '    sz = 0.1f * sz + 0.9f * dz;\n    sy = sy * follow + dy * (1.0f - follow);\n')],
 'y blend before x blend': [('    sx = 0.1f * sx + 0.9f * dx;\n    sy = sy * follow + dy * (1.0f - follow);\n',
                             '    sy = sy * follow + dy * (1.0f - follow);\n    sx = 0.1f * sx + 0.9f * dx;\n')],
 'blends with 0.9f products first': [('    sx = 0.1f * sx + 0.9f * dx;\n', '    sx = 0.9f * dx + 0.1f * sx;\n'),
                                     ('    sz = 0.1f * sz + 0.9f * dz;\n', '    sz = 0.9f * dz + 0.1f * sz;\n')],
 'y blend (1-f) first': [('    sy = sy * follow + dy * (1.0f - follow);\n',
                          '    sy = (1.0f - follow) * dy + sy * follow;\n')],
 'blends as *= then += (2)': [('    sx = 0.1f * sx + 0.9f * dx;\n', '    sx *= 0.1f;\n    sx += 0.9f * dx;\n'),
                              ('    sy = sy * follow + dy * (1.0f - follow);\n',
                               '    sy *= follow;\n    sy += dy * (1.0f - follow);\n'),
                              ('    sz = 0.1f * sz + 0.9f * dz;\n', '    sz *= 0.1f;\n    sz += 0.9f * dz;\n')],
 'inv before gain': [('    gain = 20.0f * pelvisSpring[0][jetSki->character] / stiffness;\n'
                      '    invStiffness = 250.0f / stiffness;\n',
                      '    invStiffness = 250.0f / stiffness;\n'
                      '    gain = 20.0f * pelvisSpring[0][jetSki->character] / stiffness;\n')],
 'gain inv before pelvisJoint': [('    gain = 20.0f * pelvisSpring[0][jetSki->character] / stiffness;\n'
                                  '    invStiffness = 250.0f / stiffness;\n',
                                  ''),
                                 ('    pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;\n',
                                  '    gain = 20.0f * pelvisSpring[0][jetSki->character] / stiffness;\n'
                                  '    invStiffness = 250.0f / stiffness;\n'
                                  '    pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;\n')],
 'inv before pelvisJoint': [('    invStiffness = 250.0f / stiffness;\n', ''),
                            ('    pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;\n',
                             '    invStiffness = 250.0f / stiffness;\n'
                             '    pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;\n')],
 'inv between pelvisJoint and rest': [('    invStiffness = 250.0f / stiffness;\n', ''),
                                      ('    pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;\n',
                                       '    pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;\n'
                                       '    invStiffness = 250.0f / stiffness;\n')],
 'inv written out': [('    invStiffness = 250.0f / stiffness;\n', ''), ('invStiffness * (', '250.0f / stiffness * (')],
 'gain written out (2)': [('    gain = 20.0f * pelvisSpring[0][jetSki->character] / stiffness;\n', ''),
                          ('gain * (mid2', '20.0f * pelvisSpring[0][jetSki->character] / stiffness * (mid2')],
 'sy expression as the call argument': [('    sy = gain * (mid2.y - rest.y) +\n'
                                         '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                                         '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) '
                                         '- jetSki->riderJoints[JOINT_JETSKI].delta.y));\n',
                                         ''),
                                        ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                                         '    sy = ApplyRiderBobMaybe(playerId, gain * (mid2.y - rest.y) +\n'
                                         '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                                         '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) '
                                         '- jetSki->riderJoints[JOINT_JETSKI].delta.y)));\n')],
 'spring sy last': [('    sy = gain * (mid2.y - rest.y) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n',
                     ''),
                    ('    sy = ApplyRiderBobMaybe(playerId, sy);\n',
                     '    sy = gain * (mid2.y - rest.y) +\n'
                     '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                     '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                     'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                     '    sy = ApplyRiderBobMaybe(playerId, sy);\n')],
 'spring sy first': [('    sy = gain * (mid2.y - rest.y) +\n'
                      '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                      '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                      'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n',
                      ''),
                     ('    sx = gain * (mid2.x',
                      '    sy = gain * (mid2.y - rest.y) +\n'
                      '         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * '
                      '((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - '
                      'jetSki->riderJoints[JOINT_JETSKI].delta.y));\n'
                      '    sx = gain * (mid2.x')]}

TRIED = {'dz before savedExtraBlend': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch "
                              'file',
 'dz before savedBlend': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before yawBlend': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before t': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before stiffness': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before invStiffness': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch "
                           'file',
 'dz before gain': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before lookBlend': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before keep': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before dotUp': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before dotFwd': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before sx': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before sy': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before sz': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before rx': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before ry': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before rz': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before oy': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before oz': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before cx': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before cy': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before cz': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before lim': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before restLen': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before len': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before spring': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before follow': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before lift': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before baseX': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before maxLenSq': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before upScale': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before sinA': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before cosA': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz before k': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz after k': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dx dz dy': "2026-12-04: 235/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dy dx dz': "2026-12-04: 240/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dy dz dx': "2026-12-04: 240/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz dx dy': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz dy dx': "2026-12-04: 239/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'one line': "2026-12-04: 244/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'one line zxy': "2026-12-04: 233/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'restLen before rel.y': "2026-12-04: 356/88 against the source's 244/52; seeded from an earlier agent's scratch file",
 'rest': "2026-12-09: 394/401 against the source's 63/42; 2026-12-09, on the 63-line source",
 'rel': "2026-12-04: 584/419 against the source's 244/52; seeded from an earlier agent's scratch file",
 'mid2': "2026-12-04: 570/415 against the source's 244/52; seeded from an earlier agent's scratch file",
 'mid1': "2026-12-04: 521/417 against the source's 244/52; seeded from an earlier agent's scratch file",
 'mid0': "2026-12-04: 521/419 against the source's 244/52; seeded from an earlier agent's scratch file",
 'allvec': "2026-12-04: 666/381 against the source's 244/52; seeded from an earlier agent's scratch file",
 'allvec+cx': "2026-12-04: 680/386 against the source's 244/52; seeded from an earlier agent's scratch file",
 'cx': "2026-12-04: 259/57 against the source's 244/52; seeded from an earlier agent's scratch file",
 'z->sz': "2026-12-04: 258/70 against the source's 244/52; seeded from an earlier agent's scratch file",
 'y->sy': "2026-12-04: 348/50 against the source's 244/52; seeded from an earlier agent's scratch file",
 'x->sx': "2026-12-04: 389/55 against the source's 244/52; seeded from an earlier agent's scratch file",
 'xyz->s': "2026-12-04: 311/62 against the source's 244/52; seeded from an earlier agent's scratch file",
 'yz->s': "2026-12-04: 337/59 against the source's 244/52; seeded from an earlier agent's scratch file",
 'xz->s': "2026-12-04: 410/65 against the source's 244/52; seeded from an earlier agent's scratch file",
 'sb': "2026-12-04: 241/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'dz+sb': "2026-12-04: 230/52 against the source's 244/52; seeded from an earlier agent's scratch file",
 'st if': "2026-12-04: 478/291 against the source's 244/52; seeded from an earlier agent's scratch file",
 'sy*=follow after follow': "2026-12-06: 238/55 against the source's 244/52",
 'sy*=follow after prev': "2026-12-06: 238/55 against the source's 244/52",
 'follow after prev': "2026-12-06: 244/52 against the source's 244/52",
 '1-follow in keep': "2026-12-06: 244/52 against the source's 244/52",
 'hips xyz': "2026-12-06: 248/80 against the source's 244/52",
 'hips interleaved xyz': "2026-12-06: 263/86 against the source's 244/52",
 'hint1=Vec hint0=d': "2026-12-06: 244/52 against the source's 244/52",
 'hint1=Vec hint0=o': "2026-12-06: 244/52 against the source's 244/52",
 'hint1=Vec hint0=r': "2026-12-06: 244/52 against the source's 244/52",
 'hint1=d hint0=Vec': "2026-12-06: 243/55 against the source's 244/52",
 'hint1=d hint0=o': "2026-12-06: 243/55 against the source's 244/52",
 'hint1=d hint0=r': "2026-12-06: 243/55 against the source's 244/52",
 'hint1=o hint0=Vec': "2026-12-06: 243/55 against the source's 244/52",
 'hint1=o hint0=d': "2026-12-06: 243/55 against the source's 244/52",
 'hint1=o hint0=r': "2026-12-06: 243/55 against the source's 244/52",
 'hint1=r hint0=Vec': "2026-12-06: 247/55 against the source's 244/52",
 'hint1=r hint0=d': "2026-12-06: 247/55 against the source's 244/52",
 'hint1=r hint0=o': "2026-12-06: 247/55 against the source's 244/52",
 'all inline': "2026-12-06: 347/198 against the source's 244/52",
 's inline': "2026-12-06: 328/152 against the source's 244/52",
 'base inline': "2026-12-06: 320/162 against the source's 244/52",
 'prev via slot': "2026-12-06: 361/58 against the source's 244/52",
 'follow before call': "2026-12-06: 405/116 against the source's 244/52",
 'pelvis pos via pelvis ptr in dx': "2026-12-06: 359/69 against the source's 244/52",
 'joint via pelvisJoint in dx': "2026-12-06: 393/58 against the source's 244/52",
 'd*=k': "2026-12-08: 244/48 against the source's 239/45",
 'follow inline': "2026-12-08: 417/334 against the source's 166/45",
 'd*=k + follow inline': "2026-12-08: 511/337 against the source's 239/45",
 'KneeOffset hint1': "2026-12-08: 278/114 against the source's 239/45",
 'KneeOffset hint0': "2026-12-08: 563/429 against the source's 239/45",
 'KneeOffset both': "2026-12-08: 555/426 against the source's 239/45",
 'KneeOffset both, left first': "2026-12-08: 271/97 against the source's 239/45",
 'v before blend': "2026-12-08: 267/53 against the source's 239/45",
 'v before keep': "2026-12-08: 253/53 against the source's 239/45",
 'v before sx': "2026-12-08: 257/53 against the source's 239/45",
 'v last': "2026-12-08: 267/60 against the source's 239/45",
 'xzy c': "2026-12-08: 257/45 against the source's 239/45",
 'xzy h0': "2026-12-08: 242/55 against the source's 239/45",
 'xzy h1': "2026-12-08: 242/49 against the source's 239/45",
 'xzy s': "2026-12-08: 237/45 against the source's 239/45",
 'xzy d': "2026-12-08: 319/57 against the source's 239/45",
 'xzy p': "2026-12-08: 239/45 against the source's 239/45",
 'dx swap': "2026-12-08: 239/45 against the source's 239/45",
 'dz swap': "2026-12-08: 239/45 against the source's 239/45",
 'dy swap': "2026-12-08: 243/66 against the source's 239/45",
 'dy commute': "2026-12-08: 239/45 against the source's 239/45",
 'gain written out': "2026-12-08: 466/365 against the source's 166/45",
 'invStiffness written out': "2026-12-08: 415/334 against the source's 166/45",
 'lift written out': "2026-12-08: 430/345 against the source's 166/45",
 'damping written out': "2026-12-08: 166/45 against the source's 166/45",
 'maxLenSq written out': "2026-12-08: 888/415 against the source's 166/45",
 'grip t written out': "2026-12-08: 171/45 against the source's 166/45",
 'neck t written out': "2026-12-08: 209/57 against the source's 166/45",
 'stretch local': "2026-12-08: 166/45 against the source's 166/45",
 'spring inline stretch': "2026-12-08: 166/45 against the source's 166/45",
 'minLen/maxLen locals': "2026-12-08: 166/45 against the source's 166/45",
 'clen local': "2026-12-08: 415/334 against the source's 166/45",
 'handlebar dir own @k': "2026-12-08: 414/279 against the source's 166/45",
 'handlebar dir own @dz': "2026-12-08: 414/279 against the source's 166/45",
 'handlebar dir own @sz': "2026-12-08: 414/279 against the source's 166/45",
 'handlebar dir own @t': "2026-12-08: 414/279 against the source's 166/45",
 'handlebar dir own @savedBlend': "2026-12-08: 414/279 against the source's 166/45",
 'turn vec own @k': "2026-12-08: 414/279 against the source's 166/45",
 'turn vec own @dz': "2026-12-08: 414/279 against the source's 166/45",
 'turn vec own @sz': "2026-12-08: 414/279 against the source's 166/45",
 'turn vec own @t': "2026-12-08: 414/279 against the source's 166/45",
 'turn vec own @savedBlend': "2026-12-08: 414/279 against the source's 166/45",
 'hips offsets own @k': "2026-12-08: 665/365 against the source's 166/45",
 'hips offsets own @dz': "2026-12-08: 665/365 against the source's 166/45",
 'hips offsets own @sz': "2026-12-08: 665/365 against the source's 166/45",
 'hips offsets own @t': "2026-12-08: 665/365 against the source's 166/45",
 'hips offsets own @savedBlend': "2026-12-08: 665/365 against the source's 166/45",
 'hips base own @k': "2026-12-08: 767/401 against the source's 166/45",
 'hips base own @dz': "2026-12-08: 767/401 against the source's 166/45",
 'hips base own @sz': "2026-12-08: 767/401 against the source's 166/45",
 'hips base own @t': "2026-12-08: 767/401 against the source's 166/45",
 'hips base own @savedBlend': "2026-12-08: 767/401 against the source's 166/45",
 'grip own @k': "2026-12-08: 195/47 against the source's 166/45",
 'grip own @dz': "2026-12-08: 195/47 against the source's 166/45",
 'grip own @sz': "2026-12-08: 195/47 against the source's 166/45",
 'grip own @t': "2026-12-08: 195/47 against the source's 166/45",
 'grip own @savedBlend': "2026-12-08: 195/47 against the source's 166/45",
 'grip base own @k': "2026-12-08: 176/58 against the source's 166/45",
 'grip base own @dz': "2026-12-08: 176/58 against the source's 166/45",
 'grip base own @sz': "2026-12-08: 176/58 against the source's 166/45",
 'grip base own @t': "2026-12-08: 176/58 against the source's 166/45",
 'grip base own @savedBlend': "2026-12-08: 176/58 against the source's 166/45",
 'shoulder own @k': "2026-12-08: 414/279 against the source's 166/45",
 'shoulder own @dz': "2026-12-08: 414/279 against the source's 166/45",
 'shoulder own @sz': "2026-12-08: 414/279 against the source's 166/45",
 'shoulder own @t': "2026-12-08: 414/279 against the source's 166/45",
 'shoulder own @savedBlend': "2026-12-08: 414/279 against the source's 166/45",
 'shoulder base own @k': "2026-12-08: 614/317 against the source's 166/45",
 'shoulder base own @dz': "2026-12-08: 614/317 against the source's 166/45",
 'shoulder base own @sz': "2026-12-08: 614/317 against the source's 166/45",
 'shoulder base own @t': "2026-12-08: 614/317 against the source's 166/45",
 'shoulder base own @savedBlend': "2026-12-08: 614/317 against the source's 166/45",
 'chest dir own @k': "2026-12-08: 726/177 against the source's 166/45",
 'chest dir own @dz': "2026-12-08: 726/177 against the source's 166/45",
 'chest dir own @sz': "2026-12-08: 726/177 against the source's 166/45",
 'chest dir own @t': "2026-12-08: 726/177 against the source's 166/45",
 'chest dir own @savedBlend': "2026-12-08: 726/177 against the source's 166/45",
 'loop own @k': "2026-12-08: 671/463 against the source's 166/45",
 'loop own @dz': "2026-12-08: 671/463 against the source's 166/45",
 'loop own @sz': "2026-12-08: 671/463 against the source's 166/45",
 'loop own @t': "2026-12-08: 671/463 against the source's 166/45",
 'loop own @savedBlend': "2026-12-08: 671/463 against the source's 166/45",
 'loop mid own @k': "2026-12-08: 414/279 against the source's 166/45",
 'loop mid own @dz': "2026-12-08: 414/279 against the source's 166/45",
 'loop mid own @sz': "2026-12-08: 414/279 against the source's 166/45",
 'loop mid own @t': "2026-12-08: 414/279 against the source's 166/45",
 'loop mid own @savedBlend': "2026-12-08: 414/279 against the source's 166/45",
 'rel xyz': "2026-12-08: 149/55 against the source's 159/48",
 'no prev pelvis += xzy': "2026-12-08: 466/59 against the source's 166/45",
 'no prev pelvis += xyz': "2026-12-08: 466/64 against the source's 166/45",
 'no prev pelvis = xzy': "2026-12-08: 466/59 against the source's 166/45",
 'no prev pelvis = xyz': "2026-12-08: 466/64 against the source's 166/45",
 'no prev slot += xzy': "2026-12-08: 534/57 against the source's 166/45",
 'no prev slot += xyz': "2026-12-08: 534/65 against the source's 166/45",
 'no prev slot = xzy': "2026-12-08: 558/60 against the source's 166/45",
 'no prev slot = xyz': "2026-12-08: 558/68 against the source's 166/45",
 'bobY before blend': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before extraBlend': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before savedExtraBlend': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before savedBlend': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before yawBlend': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before t': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before stiffness': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before invStiffness': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before gain': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before lookBlend': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before keep': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before prevX': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before prevY': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before prevZ': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before dotUp': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before dotFwd': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before sx': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before sy': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before sz': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before rx': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before ry': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before rz': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before dx': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before dy': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before dz': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before ox': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before oy': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before oz': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before cx': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before cy': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before cz': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before lim': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before restLen': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before len': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before spring': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before follow': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before lift': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before baseX': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before baseY': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before baseZ': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before maxLenSq': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before upScale': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before sinA': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before cosA': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before k': "2026-12-08: 166/45 against the source's 166/45",
 'bobY before END': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into blend': "2026-12-08: 575/287 against the source's 166/45",
 'mid2 len into extraBlend': "2026-12-08: 575/287 against the source's 166/45",
 'mid2 len into savedExtraBlend': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into savedBlend': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into yawBlend': "2026-12-08: 589/353 against the source's 166/45",
 'mid2 len into stiffness': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into invStiffness': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into gain': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into lookBlend': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into keep': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into prevX': "2026-12-08: 622/294 against the source's 166/45",
 'mid2 len into prevY': "2026-12-08: 622/290 against the source's 166/45",
 'mid2 len into prevZ': "2026-12-08: 622/292 against the source's 166/45",
 'mid2 len into dotUp': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into dotFwd': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into sx': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into sy': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into sz': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into rx': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into ry': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into rz': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into dx': "2026-12-08: 615/309 against the source's 166/45",
 'mid2 len into dy': "2026-12-08: 630/302 against the source's 166/45",
 'mid2 len into dz': "2026-12-08: 585/308 against the source's 166/45",
 'mid2 len into ox': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into oy': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into oz': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into cx': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into cy': "2026-12-08: 193/45 against the source's 166/45",
 'mid2 len into cz': "2026-12-08: 203/45 against the source's 166/45",
 'mid2 len into lim': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into restLen': "2026-12-08: 254/54 against the source's 166/45",
 'mid2 len into len': "2026-12-08: 297/47 against the source's 166/45",
 'mid2 len into spring': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into follow': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into lift': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into baseX': "2026-12-08: 168/45 against the source's 166/45",
 'mid2 len into baseY': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into baseZ': "2026-12-08: 168/45 against the source's 166/45",
 'mid2 len into maxLenSq': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into upScale': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into sinA': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into cosA': "2026-12-08: 166/45 against the source's 166/45",
 'mid2 len into k': "2026-12-08: 166/45 against the source's 166/45",
 'scale local before k': "2026-12-08: 166/45 against the source's 166/45",
 'scale local before t': "2026-12-08: 166/45 against the source's 166/45",
 'scale local before spring': "2026-12-08: 166/45 against the source's 166/45",
 'scale local before lim': "2026-12-08: 166/45 against the source's 166/45",
 'scale local before follow': "2026-12-08: 166/45 against the source's 166/45",
 'c *= k*k*slip': "2026-12-08: 488/365 against the source's 166/45",
 'k *= k*slip': "2026-12-08: 173/52 against the source's 166/45",
 'lim in if': "2026-12-08: 200/68 against the source's 166/45",
 'crouch local': "2026-12-08: 166/45 against the source's 166/45",
 'len60 t local': "2026-12-08: 166/45 against the source's 166/45",
 'c len in t': "2026-12-08: 166/45 against the source's 166/45",
 'c len in k': "2026-12-08: 166/45 against the source's 166/45",
 'c len in spring': "2026-12-08: 166/45 against the source's 166/45",
 'c len in lim': "2026-12-08: 166/45 against the source's 166/45",
 'hips s in side': "2026-12-08: 184/50 against the source's 166/45",
 'shoulders s in side': "2026-12-08: 166/45 against the source's 166/45",
 'hips+shoulders s in side': "2026-12-08: 201/58 against the source's 166/45",
 'hips+shoulders+grip s in side': "2026-12-08: 202/58 against the source's 166/45",
 'hips base in side': "2026-12-08: 200/70 against the source's 166/45",
 'spring s in side': "2026-12-08: 195/53 against the source's 166/45",
 'h0 h1': "2026-12-08: 175/112 against the source's 159/48",
 'base xyz': "2026-12-08: 159/55 against the source's 159/48",
 's xyz': "2026-12-08: 172/67 against the source's 159/48",
 'h0 h1 base xyz s xyz': "2026-12-08: 166/103 against the source's 159/48",
 'h0 h1 s xyz base xyz': "2026-12-08: 190/112 against the source's 159/48",
 'base/s interleaved xyz': "2026-12-08: 187/105 against the source's 159/48",
 'if return': "2026-12-08: 374/283 against the source's 159/48",
 'if else return': "2026-12-08: 374/283 against the source's 159/48",
 'speed reassigned': "2026-12-08: 164/48 against the source's 159/48",
 'speed /=': "2026-12-08: 660/603 against the source's 159/48",
 'ternary into speed': "2026-12-08: 159/48 against the source's 159/48",
 'legs hint1 in floats hx hy hz, declared first': "2026-12-08: 158/51 against the source's 159/48",
 'legs hint1 in floats hx hy hz, declared last': "2026-12-08: 175/76 against the source's 159/48",
 "spring offsets in ox oy oz (the original's operand order of oy * (1.0f - follow))": '2026-12-08: 159/48 against the '
                                                                                      "source's 154/45",
 'spring oy only in a local': "2026-12-08: 159/48 against the source's 154/45",
 'rel spring x z y': "2026-12-09: 73/37 against the source's 63/42; 2026-12-09, on the 63-line source",
 'rel spring y x z after d': "2026-12-09: 68/35 against the source's 63/42; 2026-12-09, on the 63-line source",
 'k in one statement': "2026-12-09: 72/42 against the source's 63/42; 2026-12-09, on the 63-line source",
 'k = k * k; k = k * slip': "2026-12-09: 68/42 against the source's 63/42; 2026-12-09, on the 63-line source",
 'pelvis offset in ox oy oz': "2026-12-09: 63/42 against the source's 63/42; 2026-12-09, on the 63-line source",
 'pelvis offset in cx cy cz': "2026-12-09: 63/42 against the source's 63/42; 2026-12-09, on the 63-line source",
 'pelvis offset in rx ry rz': "2026-12-09: 63/42 against the source's 63/42; 2026-12-09, on the 63-line source",
 'pelvis offset written out': "2026-12-09: 65/39 against the source's 63/42; 2026-12-09, on the 63-line source",
 'grip side declared after grip': "2026-12-09: 75/42 against the source's 63/42; 2026-12-09, on the 63-line source",
 'keep before prevX': "2026-12-09: 67/42 against the source's 63/42; 2026-12-09, on the 63-line source",
 'blends inline (2026-12-09 source)': "2026-12-10: 63/42 against the source's 53/22; 2026-12-10, on the 53-line source "
                                      '(x and z blended into sx, sz)',
 'sy blended in place too': "2026-12-10: 59/34 against the source's 53/22; 2026-12-10, on the 53-line source (x and z "
                            'blended into sx, sz)',
 'sy blended in place first': "2026-12-10: 48/47 against the source's 53/22; 2026-12-10, on the 53-line source (x and "
                              'z blended into sx, sz)',
 'sy blended in place, y x z': "2026-12-10: 46/40 against the source's 53/22; 2026-12-10, on the 53-line source (x and "
                               'z blended into sx, sz)',
 'blends with rel first': "2026-12-10: 58/35 against the source's 53/22; 2026-12-10, on the 53-line source (x and z "
                          'blended into sx, sz)',
 'sz first': "2026-12-10: 61/36 against the source's 53/22; 2026-12-10, on the 53-line source (x and z blended into "
             'sx, sz)',
 'blends as *= then +=': "2026-12-10: 53/36 against the source's 53/22; 2026-12-10, on the 53-line source (x and z "
                         'blended into sx, sz)',
 'blends as = then +=': "2026-12-10: 61/46 against the source's 53/22; 2026-12-10, on the 53-line source (x and z "
                        'blended into sx, sz)',
 'Mix inline for x, y, z': "2026-12-10: 463/373 against the source's 53/22; 2026-12-10, on the 53-line source (x and z "
                           'blended into sx, sz)',
 'target position in s': "2026-12-10: 66/46 against the source's 53/22; 2026-12-10, on the 53-line source (x and z "
                         'blended into sx, sz)',
 's += joint': "2026-12-10: 62/40 against the source's 53/22; 2026-12-10, on the 53-line source (x and z blended into "
               'sx, sz)',
 'offsets in rel': "2026-12-11: 59/34 against the source's 1/1",
 'offsets in rel, x and z only': "2026-12-11: 148/41 against the source's 1/1",
 'y blend inside dy': "2026-12-11: 159/52 against the source's 1/1",
 'y blend after z blend': "2026-12-11: 59/38 against the source's 1/1",
 'y blend before x blend': "2026-12-11: 60/41 against the source's 1/1",
 'blends with 0.9f products first': "2026-12-11: 28/18 against the source's 1/1",
 'y blend (1-f) first': "2026-12-11: 28/15 against the source's 1/1",
 'blends as *= then += (2)': "2026-12-11: 56/34 against the source's 1/1",
 'inv before gain': "2026-12-11: 1/1 against the source's 1/1",
 'gain inv before pelvisJoint': "2026-12-11: 52/32 against the source's 1/1",
 'inv before pelvisJoint': "2026-12-11: 1/1 against the source's 1/1",
 'inv between pelvisJoint and rest': "2026-12-11: 1/1 against the source's 1/1",
 'inv written out': "2026-12-11: 173/54 against the source's 1/1",
 'gain written out (2)': "2026-12-11: 161/41 against the source's 1/1",
 'sy expression as the call argument': "2026-12-11: 106/60 against the source's 1/1",
 'spring sy last': "2026-12-11: 69/53 against the source's 1/1",
 'spring sy first': "2026-12-11: 79/55 against the source's 1/1"}
