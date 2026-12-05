# Spellings tried on wrRiderStuntPose:BendLegForLeanMaybe, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'ex_dxk': [('e.x = k * dx;', 'e.x = dx * k;')],
 'all_dxk': [('e.x = k * dx;', 'e.x = dx * k;'),
             ('e.y = k * dy;', 'e.y = dy * k;'),
             ('e.z = k * dz;', 'e.z = dz * k;')],
 'newEnd_rev': [('newEnd.x = toEnd.x + e.x;', 'newEnd.x = e.x + toEnd.x;'),
                ('newEnd.y = toEnd.y + e.y;', 'newEnd.y = e.y + toEnd.y;'),
                ('newEnd.z = toEnd.z + e.z;', 'newEnd.z = e.z + toEnd.z;')],
 'len_first': [('dx = (root->pos.x + newDir.x * len) - mid->pos.x;',
                'dx = (root->pos.x + len * newDir.x) - mid->pos.x;'),
               ('dy = (root->pos.y + newDir.y * len) - mid->pos.y;',
                'dy = (root->pos.y + len * newDir.y) - mid->pos.y;'),
               ('dz = (root->pos.z + newDir.z * len) - mid->pos.z;',
                'dz = (root->pos.z + len * newDir.z) - mid->pos.z;')],
 'ifblock': [('    if (PSVECSquareMag(&newEnd) > PSVECSquareMag(&toEnd)) {\n        return;\n    }\n',
              '    if (PSVECSquareMag(&newEnd) <= PSVECSquareMag(&toEnd)) {\n'),
             ('    end->pos.z += e.z;\n}', '    end->pos.z += e.z;\n    }\n}')],
 'lt': [('if (PSVECSquareMag(&newEnd) > PSVECSquareMag(&toEnd)) {\n        return;',
         'if (!(PSVECSquareMag(&newEnd) <= PSVECSquareMag(&toEnd))) {\n        return;')],
 'end_first': [('    mid->pos.x += dx;\n'
                '    mid->pos.y += dy;\n'
                '    mid->pos.z += dz;\n'
                '    end->pos.x += e.x;\n'
                '    end->pos.y += e.y;\n'
                '    end->pos.z += e.z;',
                '    end->pos.x += e.x;\n'
                '    end->pos.y += e.y;\n'
                '    end->pos.z += e.z;\n'
                '    mid->pos.x += dx;\n'
                '    mid->pos.y += dy;\n'
                '    mid->pos.z += dz;')],
 'interleave': [('    mid->pos.x += dx;\n'
                 '    mid->pos.y += dy;\n'
                 '    mid->pos.z += dz;\n'
                 '    end->pos.x += e.x;\n'
                 '    end->pos.y += e.y;\n'
                 '    end->pos.z += e.z;',
                 '    mid->pos.x += dx;\n'
                 '    end->pos.x += e.x;\n'
                 '    mid->pos.y += dy;\n'
                 '    end->pos.y += e.y;\n'
                 '    mid->pos.z += dz;\n'
                 '    end->pos.z += e.z;')],
 'mid_assign': [('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;',
                 '    mid->pos.x = mid->pos.x + dx;\n'
                 '    mid->pos.y = mid->pos.y + dy;\n'
                 '    mid->pos.z = mid->pos.z + dz;')],
 'e_interleave': [('    e.x = k * dx;\n'
                   '    e.y = k * dy;\n'
                   '    e.z = k * dz;\n'
                   '    newEnd.x = toEnd.x + e.x;\n'
                   '    newEnd.y = toEnd.y + e.y;\n'
                   '    newEnd.z = toEnd.z + e.z;',
                   '    e.x = k * dx;\n'
                   '    newEnd.x = toEnd.x + e.x;\n'
                   '    e.y = k * dy;\n'
                   '    newEnd.y = toEnd.y + e.y;\n'
                   '    e.z = k * dz;\n'
                   '    newEnd.z = toEnd.z + e.z;')],
 'dx_e_interleave': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                      '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                      '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n'
                      '    e.x = k * dx;\n'
                      '    e.y = k * dy;\n'
                      '    e.z = k * dz;',
                      '    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                      '    e.x = k * dx;\n'
                      '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                      '    e.y = k * dy;\n'
                      '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n'
                      '    e.z = k * dz;')],
 'noe_all': [('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n', ''),
             ('    newEnd.x = toEnd.x + e.x;\n    newEnd.y = toEnd.y + e.y;\n    newEnd.z = toEnd.z + e.z;\n',
              '    newEnd.x = toEnd.x + k * dx;\n    newEnd.y = toEnd.y + k * dy;\n    newEnd.z = toEnd.z + k * dz;\n'),
             ('    end->pos.x += e.x;\n    end->pos.y += e.y;\n    end->pos.z += e.z;\n',
              '    end->pos.x += k * dx;\n    end->pos.y += k * dy;\n    end->pos.z += k * dz;\n')],
 'noe_x': [('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n', '    e.y = k * dy;\n    e.z = k * dz;\n'),
           ('newEnd.x = toEnd.x + e.x;', 'newEnd.x = toEnd.x + k * dx;'),
           ('end->pos.x += e.x;', 'end->pos.x += k * dx;')],
 'dxk_noe': [('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n', ''),
             ('    newEnd.x = toEnd.x + e.x;\n    newEnd.y = toEnd.y + e.y;\n    newEnd.z = toEnd.z + e.z;\n',
              '    newEnd.x = toEnd.x + dx * k;\n    newEnd.y = toEnd.y + dy * k;\n    newEnd.z = toEnd.z + dz * k;\n'),
             ('    end->pos.x += e.x;\n    end->pos.y += e.y;\n    end->pos.z += e.z;\n',
              '    end->pos.x += dx * k;\n    end->pos.y += dy * k;\n    end->pos.z += dz * k;\n')],
 'newMid': [('    Vec newDir;\n', '    Vec newDir;\n    Vec newMid;\n'),
            ('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
             '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
             '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
             '    newMid.x = root->pos.x + newDir.x * len;\n'
             '    newMid.y = root->pos.y + newDir.y * len;\n'
             '    newMid.z = root->pos.z + newDir.z * len;\n'
             '    dx = newMid.x - mid->pos.x;\n'
             '    dy = newMid.y - mid->pos.y;\n'
             '    dz = newMid.z - mid->pos.z;\n')],
 'newMid_first': [('    Vec newEnd;\n', '    Vec newMid;\n    Vec newEnd;\n'),
                  ('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                   '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                   '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                   '    newMid.x = root->pos.x + newDir.x * len;\n'
                   '    newMid.y = root->pos.y + newDir.y * len;\n'
                   '    newMid.z = root->pos.z + newDir.z * len;\n'
                   '    dx = newMid.x - mid->pos.x;\n'
                   '    dy = newMid.y - mid->pos.y;\n'
                   '    dz = newMid.z - mid->pos.z;\n')],
 'scale_inplace': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                    '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                    '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                    '    newDir.x *= len;\n'
                    '    newDir.y *= len;\n'
                    '    newDir.z *= len;\n'
                    '    dx = (root->pos.x + newDir.x) - mid->pos.x;\n'
                    '    dy = (root->pos.y + newDir.y) - mid->pos.y;\n'
                    '    dz = (root->pos.z + newDir.z) - mid->pos.z;\n')],
 'len_inline': [('    len = RiderSkeletonDims.dims[skeleton].thighLength;\n', ''),
                ('* len)', '* RiderSkeletonDims.dims[skeleton].thighLength)')],
 'd_before_0': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec newEnd;\n', '    Vec d;\n    Vec newEnd;\n')],
 'd_before_1': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec toEnd;\n', '    Vec d;\n    Vec toEnd;\n')],
 'd_before_2': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec toMid;\n', '    Vec d;\n    Vec toMid;\n')],
 'd_before_3': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec e;\n', '    Vec d;\n    Vec e;\n')],
 'd_before_4': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec side;\n', '    Vec d;\n    Vec side;\n')],
 'd_before_5': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec up;\n', '    Vec d;\n    Vec up;\n')],
 'd_before_6': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec dir;\n', '    Vec d;\n    Vec dir;\n')],
 'd_before_7': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
                 '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
                 '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
                 '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
                ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
                 '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
                ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                 '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    PAD_STACK(4);\n'),
                ('    Vec newDir;\n', '    Vec d;\n    Vec newDir;\n')],
 'd_last': [('    dx = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
             '    dy = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
             '    dz = (root->pos.z + newDir.z * len) - mid->pos.z;\n',
             '    d.x = (root->pos.x + newDir.x * len) - mid->pos.x;\n'
             '    d.y = (root->pos.y + newDir.y * len) - mid->pos.y;\n'
             '    d.z = (root->pos.z + newDir.z * len) - mid->pos.z;\n'),
            ('    e.x = k * dx;\n    e.y = k * dy;\n    e.z = k * dz;\n',
             '    e.x = k * d.x;\n    e.y = k * d.y;\n    e.z = k * d.z;\n'),
            ('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
             '    mid->pos.x += d.x;\n    mid->pos.y += d.y;\n    mid->pos.z += d.z;\n'),
            ('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(16);\n', '    Vec d;\n    PAD_STACK(4);\n')],
 'no len': [('    len = RiderSkeletonDims.dims[skeleton].thighLength;\n', ''),
            ('newDir.x * len)', 'newDir.x * RiderSkeletonDims.dims[skeleton].thighLength)'),
            ('newDir.y * len)', 'newDir.y * RiderSkeletonDims.dims[skeleton].thighLength)'),
            ('newDir.z * len)', 'newDir.z * RiderSkeletonDims.dims[skeleton].thighLength)')],
 'noparen': [('dx = (root->pos.x + newDir.x * len) - mid->pos.x;', 'dx = root->pos.x + newDir.x * len - mid->pos.x;'),
             ('dy = (root->pos.y + newDir.y * len) - mid->pos.y;', 'dy = root->pos.y + newDir.y * len - mid->pos.y;'),
             ('dz = (root->pos.z + newDir.z * len) - mid->pos.z;', 'dz = root->pos.z + newDir.z * len - mid->pos.z;')],
 'k f32 once': [('    k = PSVECDotProduct(&toMid, &toEnd);\n    k = t * PSVECSquareMag(&toEnd) / k;\n',
                 '    k = t * PSVECSquareMag(&toEnd) / PSVECDotProduct(&toMid, &toEnd);\n')],
 'skeleton inline': [('    len = RiderSkeletonDims.dims[skeleton].thighLength;\n',
                      '    len = RiderSkeletonDims.dims[jetSki->e00_riderOrSkeletonIndexMaybe].thighLength;\n'),
                     ('    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n', '')],
 'dxyz before k': [('    f32 k;\n', ''), ('    f32 dz;\n    PAD_STACK', '    f32 dz;\n    f32 k;\n    PAD_STACK')],
 'dead read dx before e': [('    f32 dz;\n    PAD_STACK(16);\n', '    f32 dz;\n    f32 dead;\n    PAD_STACK(16);\n'),
                           ('    e.x = k * dx;\n', '    dead = dx;\n    e.x = k * dx;\n')],
 'dead read dy before e': [('    f32 dz;\n    PAD_STACK(16);\n', '    f32 dz;\n    f32 dead;\n    PAD_STACK(16);\n'),
                           ('    e.x = k * dx;\n', '    dead = dy;\n    e.x = k * dx;\n')],
 'dead read dz before e': [('    f32 dz;\n    PAD_STACK(16);\n', '    f32 dz;\n    f32 dead;\n    PAD_STACK(16);\n'),
                           ('    e.x = k * dx;\n', '    dead = dz;\n    e.x = k * dx;\n')],
 'dead read dxdydz before e': [('    f32 dz;\n    PAD_STACK(16);\n',
                                '    f32 dz;\n    f32 dead;\n    PAD_STACK(16);\n'),
                               ('    e.x = k * dx;\n', '    dead = dx + dy + dz;\n    e.x = k * dx;\n')],
 'dead read dxdy before e': [('    f32 dz;\n    PAD_STACK(16);\n', '    f32 dz;\n    f32 dead;\n    PAD_STACK(16);\n'),
                             ('    e.x = k * dx;\n', '    dead = dx + dy;\n    e.x = k * dx;\n')],
 'dead read dxdz before e': [('    f32 dz;\n    PAD_STACK(16);\n', '    f32 dz;\n    f32 dead;\n    PAD_STACK(16);\n'),
                             ('    e.x = k * dx;\n', '    dead = dx + dz;\n    e.x = k * dx;\n')],
 'dead read ex before newEnd': [('    f32 dz;\n    PAD_STACK(16);\n',
                                 '    f32 dz;\n    f32 dead;\n    PAD_STACK(16);\n'),
                                ('    newEnd.x = toEnd.x + e.x;\n',
                                 '    dead = e.x;\n    newEnd.x = toEnd.x + e.x;\n')],
 'dead read dx before e pad8': [('    f32 dz;\n    PAD_STACK(16);\n',
                                 '    f32 dz;\n    f32 dead;\n    PAD_STACK(8);\n'),
                                ('    e.x = k * dx;\n', '    dead = dx;\n    e.x = k * dx;\n')],
 'dead read dy before e pad8': [('    f32 dz;\n    PAD_STACK(16);\n',
                                 '    f32 dz;\n    f32 dead;\n    PAD_STACK(8);\n'),
                                ('    e.x = k * dx;\n', '    dead = dy;\n    e.x = k * dx;\n')],
 'dead read dz before e pad8': [('    f32 dz;\n    PAD_STACK(16);\n',
                                 '    f32 dz;\n    f32 dead;\n    PAD_STACK(8);\n'),
                                ('    e.x = k * dx;\n', '    dead = dz;\n    e.x = k * dx;\n')],
 'dead read dxdydz before e pad8': [('    f32 dz;\n    PAD_STACK(16);\n',
                                     '    f32 dz;\n    f32 dead;\n    PAD_STACK(8);\n'),
                                    ('    e.x = k * dx;\n', '    dead = dx + dy + dz;\n    e.x = k * dx;\n')],
 'dead read dxdy before e pad8': [('    f32 dz;\n    PAD_STACK(16);\n',
                                   '    f32 dz;\n    f32 dead;\n    PAD_STACK(8);\n'),
                                  ('    e.x = k * dx;\n', '    dead = dx + dy;\n    e.x = k * dx;\n')],
 'dead read dxdz before e pad8': [('    f32 dz;\n    PAD_STACK(16);\n',
                                   '    f32 dz;\n    f32 dead;\n    PAD_STACK(8);\n'),
                                  ('    e.x = k * dx;\n', '    dead = dx + dz;\n    e.x = k * dx;\n')],
 'dead read ex before newEnd pad8': [('    f32 dz;\n    PAD_STACK(16);\n',
                                      '    f32 dz;\n    f32 dead;\n    PAD_STACK(8);\n'),
                                     ('    newEnd.x = toEnd.x + e.x;\n',
                                      '    dead = e.x;\n    newEnd.x = toEnd.x + e.x;\n')],
 'mid_from_root': [('    mid->pos.x += dx;\n    mid->pos.y += dy;\n    mid->pos.z += dz;\n',
                    '    mid->pos.x = root->pos.x + newDir.x * len;\n'
                    '    mid->pos.y = root->pos.y + newDir.y * len;\n'
                    '    mid->pos.z = root->pos.z + newDir.z * len;\n')],
 'ifblock_end_first': [('    if (PSVECSquareMag(&newEnd) > PSVECSquareMag(&toEnd)) {\n'
                        '        return;\n'
                        '    }\n'
                        '    mid->pos.x += dx;\n'
                        '    mid->pos.y += dy;\n'
                        '    mid->pos.z += dz;\n'
                        '    end->pos.x += e.x;\n'
                        '    end->pos.y += e.y;\n'
                        '    end->pos.z += e.z;\n',
                        '    if (PSVECSquareMag(&newEnd) <= PSVECSquareMag(&toEnd)) {\n'
                        '    end->pos.x += e.x;\n'
                        '    end->pos.y += e.y;\n'
                        '    end->pos.z += e.z;\n'
                        '    mid->pos.x += dx;\n'
                        '    mid->pos.y += dy;\n'
                        '    mid->pos.z += dz;\n'
                        '    }\n')]}

TRIED = {'ex_dxk': "2026-12-04: 5/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'all_dxk': "2026-12-04: 7/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'newEnd_rev': "2026-12-04: 7/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'len_first': "2026-12-04: 8/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'ifblock': "2026-12-04: 7/2 against the source's 5/0; seeded from an earlier agent's scratch file",
 'lt': "2026-12-04: 7/2 against the source's 5/0; seeded from an earlier agent's scratch file",
 'end_first': "2026-12-04: 38/2 against the source's 5/0; seeded from an earlier agent's scratch file",
 'interleave': "2026-12-04: 16/12 against the source's 5/0; seeded from an earlier agent's scratch file",
 'mid_assign': "2026-12-04: 5/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'e_interleave': "2026-12-04: 20/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'dx_e_interleave': "2026-12-04: 5/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'noe_all': "2026-12-04: 18/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'noe_x': "2026-12-04: 0/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'dxk_noe': "2026-12-04: 18/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'newMid': "2026-12-04: 70/67 against the source's 5/0; seeded from an earlier agent's scratch file",
 'newMid_first': "2026-12-04: 70/87 against the source's 5/0; seeded from an earlier agent's scratch file",
 'scale_inplace': "2026-12-04: 61/33 against the source's 5/0; seeded from an earlier agent's scratch file",
 'len_inline': "2026-12-04: 50/38 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_0': "2026-12-04: 53/68 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_1': "2026-12-04: 49/64 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_2': "2026-12-04: 40/36 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_3': "2026-12-04: 36/32 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_4': "2026-12-04: 36/32 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_5': "2026-12-04: 31/27 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_6': "2026-12-04: 19/14 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_before_7': "2026-12-04: 12/7 against the source's 5/0; seeded from an earlier agent's scratch file",
 'd_last': "2026-12-04: 5/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'no len': "2026-12-04: 72/62 against the source's 5/0; seeded from an earlier agent's scratch file",
 'noparen': "2026-12-04: 5/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'k f32 once': "2026-12-04: 17/2 against the source's 5/0; seeded from an earlier agent's scratch file",
 'skeleton inline': "2026-12-04: 77/25 against the source's 5/0; seeded from an earlier agent's scratch file",
 'dxyz before k': "2026-12-04: 5/0 against the source's 5/0; seeded from an earlier agent's scratch file",
 'dead read dx before e': "2026-12-05: 76/62 against the source's 5/0; fakematch",
 'dead read dy before e': "2026-12-05: 79/62 against the source's 5/0; fakematch",
 'dead read dz before e': "2026-12-05: 89/62 against the source's 5/0; fakematch",
 'dead read dxdydz before e': "2026-12-05: 88/62 against the source's 5/0; fakematch",
 'dead read dxdy before e': "2026-12-05: 77/62 against the source's 5/0; fakematch",
 'dead read dxdz before e': "2026-12-05: 89/62 against the source's 5/0; fakematch",
 'dead read ex before newEnd': "2026-12-05: 72/62 against the source's 5/0; fakematch",
 'dead read dx before e pad8': "2026-12-05: 58/48 against the source's 5/0; fakematch",
 'dead read dy before e pad8': "2026-12-05: 61/48 against the source's 5/0; fakematch",
 'dead read dz before e pad8': "2026-12-05: 78/50 against the source's 5/0; fakematch",
 'dead read dxdydz before e pad8': "2026-12-05: 76/50 against the source's 5/0; fakematch",
 'dead read dxdy before e pad8': "2026-12-05: 59/48 against the source's 5/0; fakematch",
 'dead read dxdz before e pad8': "2026-12-05: 78/50 against the source's 5/0; fakematch",
 'dead read ex before newEnd pad8': "2026-12-05: 54/48 against the source's 5/0; fakematch",
 'mid_from_root': "2026-12-05: 95/80 against the source's 5/0",
 'ifblock_end_first': "2026-12-05: 40/4 against the source's 5/0"}
