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
                 'jetSki->riderJoints[JOINT_PELVIS].pos.y))')]}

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
 'rest': "2026-12-04: 555/414 against the source's 244/52; seeded from an earlier agent's scratch file",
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
 'follow inline': "2026-12-08: 489/334 against the source's 239/45",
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
 'dy commute': "2026-12-08: 239/45 against the source's 239/45"}
