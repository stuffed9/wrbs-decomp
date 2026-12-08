# Spellings tried on wrRider:SolveHandlebarPoleJointsMaybe, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'inline m': [('    f32 mz;\n    f32 my;\n    f32 mx;\n', ''),
              ('        mx = by * nz - bz * ny;\n'
               '        my = bz * nx - bx * nz;\n'
               '        mz = bx * ny - by * nx;\n'
               '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
               '        if (dx * (by * nz - bz * ny) + dy * (bz * nx - bx * nz) + dz * (bx * ny - by * nx) < 0.0f) '
               '{\n')],
 'inline m + pad4': [('    f32 mz;\n    f32 my;\n    f32 mx;\n', ''),
                     ('    f32 ax;\n\n', '    f32 ax;\n    PAD_STACK(4);\n\n'),
                     ('        mx = by * nz - bz * ny;\n'
                      '        my = bz * nx - bx * nz;\n'
                      '        mz = bx * ny - by * nx;\n'
                      '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                      '        if (dx * (by * nz - bz * ny) + dy * (bz * nx - bx * nz) + dz * (bx * ny - by * nx) < '
                      '0.0f) {\n')],
 'mz local only': [('    f32 mz;\n    f32 my;\n    f32 mx;\n', '    f32 mz;\n'),
                   ('        mx = by * nz - bz * ny;\n'
                    '        my = bz * nx - bx * nz;\n'
                    '        mz = bx * ny - by * nx;\n'
                    '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        mz = bx * ny - by * nx;\n'
                    '        if (dx * (by * nz - bz * ny) + dy * (bz * nx - bx * nz) + dz * mz < 0.0f) {\n')],
 'mx local only': [('    f32 mz;\n    f32 my;\n    f32 mx;\n', '    f32 mx;\n'),
                   ('        mx = by * nz - bz * ny;\n'
                    '        my = bz * nx - bx * nz;\n'
                    '        mz = bx * ny - by * nx;\n'
                    '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        mx = by * nz - bz * ny;\n'
                    '        if (dx * mx + dy * (bz * nx - bx * nz) + dz * (bx * ny - by * nx) < 0.0f) {\n')],
 'dot local': [('    f32 mz;\n    f32 my;\n    f32 mx;\n', '    f32 mz;\n    f32 my;\n    f32 mx;\n    f32 side;\n'),
               ('        mx = by * nz - bz * ny;\n'
                '        my = bz * nx - bx * nz;\n'
                '        mz = bx * ny - by * nx;\n'
                '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                '        mx = by * nz - bz * ny;\n'
                '        my = bz * nx - bx * nz;\n'
                '        mz = bx * ny - by * nx;\n'
                '        side = dx * mx + dy * my + dz * mz;\n'
                '        if (side < 0.0f) {\n')],
 'dot local inline m': [('    f32 mz;\n    f32 my;\n    f32 mx;\n', '    f32 side;\n'),
                        ('        mx = by * nz - bz * ny;\n'
                         '        my = bz * nx - bx * nz;\n'
                         '        mz = bx * ny - by * nx;\n'
                         '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                         '        side = dx * (by * nz - bz * ny) + dy * (bz * nx - bx * nz) + dz * (bx * ny - by * '
                         'nx);\n'
                         '        if (side < 0.0f) {\n')],
 'c0 n_xyz': [('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 ny;\n    f32 nz;\n')],
 'c0 n_xzy': [('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 nz;\n    f32 ny;\n')],
 'c0 n_zxy': [('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nz;\n    f32 nx;\n    f32 ny;\n')],
 'c_m_first n_yxz': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                      '        if (mx * dx + my * dy + mz * dz < 0.0f) {\n')],
 'c_m_first n_xyz': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                      '        if (mx * dx + my * dy + mz * dz < 0.0f) {\n'),
                     ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 ny;\n    f32 nz;\n')],
 'c_m_first n_xzy': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                      '        if (mx * dx + my * dy + mz * dz < 0.0f) {\n'),
                     ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 nz;\n    f32 ny;\n')],
 'c_m_first n_zxy': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                      '        if (mx * dx + my * dy + mz * dz < 0.0f) {\n'),
                     ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nz;\n    f32 nx;\n    f32 ny;\n')],
 'c_rev n_yxz': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                  '        if (dz * mz + dy * my + dx * mx < 0.0f) {\n')],
 'c_rev n_xyz': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                  '        if (dz * mz + dy * my + dx * mx < 0.0f) {\n'),
                 ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 ny;\n    f32 nz;\n')],
 'c_rev n_xzy': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                  '        if (dz * mz + dy * my + dx * mx < 0.0f) {\n'),
                 ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 nz;\n    f32 ny;\n')],
 'c_rev n_zxy': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                  '        if (dz * mz + dy * my + dx * mx < 0.0f) {\n'),
                 ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nz;\n    f32 nx;\n    f32 ny;\n')],
 'c_paren n_yxz': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        if (dx * mx + (dy * my + dz * mz) < 0.0f) {\n')],
 'c_paren n_xyz': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        if (dx * mx + (dy * my + dz * mz) < 0.0f) {\n'),
                   ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 ny;\n    f32 nz;\n')],
 'c_paren n_xzy': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        if (dx * mx + (dy * my + dz * mz) < 0.0f) {\n'),
                   ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nx;\n    f32 nz;\n    f32 ny;\n')],
 'c_paren n_zxy': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        if (dx * mx + (dy * my + dz * mz) < 0.0f) {\n'),
                   ('    f32 ny;\n    f32 nx;\n    f32 nz;\n', '    f32 nz;\n    f32 nx;\n    f32 ny;\n')],
 'dot var': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n'
              '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n',
              '        dot = dx * mx + dy * my + dz * mz;\n'
              '        if (dot < 0.0f) {\n'
              '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n')],
 'dot var both': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n'
                   '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n',
                   '        dot = dx * mx + dy * my + dz * mz;\n'
                   '        if (dot < 0.0f) {\n'
                   '            dot = dx * bx + dy * by + dz * bz;\n'
                   '            if (dot < 0.0f) {\n')],
 'k var': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n'
            '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n',
            '        k = dx * mx + dy * my + dz * mz;\n'
            '        if (k < 0.0f) {\n'
            '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n')],
 'len var': [('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n'
              '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n',
              '        len = dx * mx + dy * my + dz * mz;\n'
              '        if (len < 0.0f) {\n'
              '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n')],
 'dead dx': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = dx;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead dy': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = dy;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead dz': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = dz;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead ax': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = ax;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead ay': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = ay;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead az': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = az;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead bx': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = bx;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead by': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = by;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead bz': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = bz;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead nx': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = nx;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead ny': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = ny;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead nz': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = nz;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead mx': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = mx;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead my': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = my;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead mz': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
              '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
             ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
              '        dead = mz;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead dy dz': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
                 '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
                ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                 '        dead = dy + dz;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead dx dy dz': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
                    '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
                   ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        dead = dx + dy + dz;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead mx my mz': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
                    '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
                   ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                    '        dead = mx + my + mz;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'dead dx dy': [('    f32 ax;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos',
                 '    f32 ax;\n    f32 dead;\n\n    jetSki->riderJoints[JOINT_JETSKI].pos'),
                ('        if (dx * mx + dy * my + dz * mz < 0.0f) {\n',
                 '        dead = dx + dy;\n        if (dx * mx + dy * my + dz * mz < 0.0f) {\n')],
 'd at top of both branches': [('            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                                '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                                '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                                '                0.0f) {\n',
                                '            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                                '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                                '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                                '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n')],
 'n decl ny nx nz': [('    f32 nx;\n    f32 ny;\n    f32 nz;\n', '    f32 ny;\n    f32 nx;\n    f32 nz;\n')],
 'n decl nz ny nx': [('    f32 nx;\n    f32 ny;\n    f32 nz;\n', '    f32 nz;\n    f32 ny;\n    f32 nx;\n')],
 'assign d in cond': [('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                       '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                       '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                       '            0.0f) {\n'
                       '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                       '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                       '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                       '                0.0f) {\n',
                       '        if ((dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) + (dy = '
                       'jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) '
                       '* (bz * nx - bx * nz) + (dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) < 0.0f) {\n'
                       '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n'),
                      ('        } else {\n'
                       '            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                       '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                       '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n',
                       '        } else {\n')],
 'm locals before if': [('    f32 ax;\n\n', '    f32 ax;\n    f32 mx;\n    f32 my;\n    f32 mz;\n\n'),
                        ('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                         '            0.0f) {\n'
                         '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                         '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                         '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                         '                0.0f) {\n',
                         '        mx = by * nz - bz * ny;\n'
                         '        my = bz * nx - bx * nz;\n'
                         '        mz = bx * ny - by * nx;\n'
                         '        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * mx + '
                         '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * my + '
                         '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * mz < 0.0f) {\n'
                         '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx + '
                         '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by + '
                         '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz < 0.0f) {\n')],
 'd locals before if': [('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                         '            0.0f) {\n'
                         '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                         '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                         '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                         '                0.0f) {\n',
                         '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                         '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                         '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                         '        if (dx * (by * nz - bz * ny) + dy * (bz * nx - bx * nz) + dz * (bx * ny - by * nx) < '
                         '0.0f) {\n'
                         '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n'),
                        ('        } else {\n'
                         '            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                         '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                         '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                         '            len = 1.0f',
                         '        } else {\n            len = 1.0f')],
 'm then d locals': [('    f32 ax;\n\n', '    f32 ax;\n    f32 mx;\n    f32 my;\n    f32 mz;\n\n'),
                     ('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                      '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                      '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                      '            0.0f) {\n'
                      '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                      '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                      '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                      '                0.0f) {\n',
                      '        mx = by * nz - bz * ny;\n'
                      '        my = bz * nx - bx * nz;\n'
                      '        mz = bx * ny - by * nx;\n'
                      '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                      '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                      '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                      '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n'
                      '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n'),
                     ('        } else {\n'
                      '            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                      '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                      '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                      '            len = 1.0f',
                      '        } else {\n            len = 1.0f')],
 'd then m locals': [('    f32 ax;\n\n', '    f32 ax;\n    f32 mx;\n    f32 my;\n    f32 mz;\n\n'),
                     ('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                      '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                      '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                      '            0.0f) {\n'
                      '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                      '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                      '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                      '                0.0f) {\n',
                      '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                      '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                      '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                      '        mx = by * nz - bz * ny;\n'
                      '        my = bz * nx - bx * nz;\n'
                      '        mz = bx * ny - by * nx;\n'
                      '        if (dx * mx + dy * my + dz * mz < 0.0f) {\n'
                      '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n'),
                     ('        } else {\n'
                      '            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                      '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                      '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                      'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                      '            len = 1.0f',
                      '        } else {\n            len = 1.0f')],
 'm then d locals, m first in products': [('    f32 ax;\n\n', '    f32 ax;\n    f32 mx;\n    f32 my;\n    f32 mz;\n\n'),
                                          ('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                                           '            0.0f) {\n'
                                           '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                                           '                0.0f) {\n',
                                           '        mx = by * nz - bz * ny;\n'
                                           '        my = bz * nx - bx * nz;\n'
                                           '        mz = bx * ny - by * nx;\n'
                                           '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                                           '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                                           '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                                           '        if (mx * dx + my * dy + mz * dz < 0.0f) {\n'
                                           '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n'),
                                          ('        } else {\n'
                                           '            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                                           '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                                           '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                                           '            len = 1.0f',
                                           '        } else {\n            len = 1.0f')],
 'm locals, m first in products': [('    f32 ax;\n\n', '    f32 ax;\n    f32 mx;\n    f32 my;\n    f32 mz;\n\n'),
                                   ('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                                    '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                                    '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                                    '            0.0f) {\n'
                                    '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                                    '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                                    '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                                    '                0.0f) {\n',
                                    '        mx = by * nz - bz * ny;\n'
                                    '        my = bz * nx - bx * nz;\n'
                                    '        mz = bx * ny - by * nx;\n'
                                    '        if (mx * (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) + my * '
                                    '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) + mz * '
                                    '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) < 0.0f) {\n'
                                    '            if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx + '
                                    '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by + '
                                    '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                                    'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz < 0.0f) {\n')],
 'terms dm zyx': [('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                   '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                   '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                   '            0.0f) {\n',
                   '        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) + '
                   '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * '
                   '(bz * nx - bx * nz) + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) < 0.0f) {\n')],
 'terms dm yzx': [('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                   '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                   '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                   '            0.0f) {\n',
                   '        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) + '
                   '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * '
                   '(bx * ny - by * nx) + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) < 0.0f) {\n')],
 'terms dm xzy paren': [('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                         '            0.0f) {\n',
                         '        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) + '
                         '((jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) + '
                         '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz)) < 0.0f) {\n')],
 'terms dm yxz': [('        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                   '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                   '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                   '            0.0f) {\n',
                   '        if ((jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) + '
                   '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * '
                   '(by * nz - bz * ny) + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                   'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) < 0.0f) {\n')],
 'inline locals dm': [('// TODO: 66 lines left with symbols masked',
                       'static inline f32 HandlebarDot(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                       '    f32 dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                       '    f32 dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                       '    f32 dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                       '\n'
                       '    return dx * x + dy * y + dz * z;\n'
                       '}\n'
                       '\n'
                       '// TODO: 66 lines left with symbols masked'),
                      ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                       '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                       '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                       '            0.0f',
                       'HandlebarDot(jetSki, by * nz - bz * ny, bz * nx - bx * nz, bx * ny - by * nx) < 0.0f'),
                      ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                       '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                       '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                       '                0.0f',
                       'HandlebarDot(jetSki, bx, by, bz) < 0.0f')],
 'inline locals md': [('// TODO: 66 lines left with symbols masked',
                       'static inline f32 HandlebarDot(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                       '    f32 dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                       '    f32 dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                       '    f32 dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                       '\n'
                       '    return x * dx + y * dy + z * dz;\n'
                       '}\n'
                       '\n'
                       '// TODO: 66 lines left with symbols masked'),
                      ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                       '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                       '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                       '            0.0f',
                       'HandlebarDot(jetSki, by * nz - bz * ny, bz * nx - bx * nz, bx * ny - by * nx) < 0.0f'),
                      ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                       '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                       '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                       'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                       '                0.0f',
                       'HandlebarDot(jetSki, bx, by, bz) < 0.0f')],
 'inline assign params': [('// TODO: 66 lines left with symbols masked',
                           'static inline f32 HandlebarDot(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                           '    x *= jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                           '    y *= jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                           '    z *= jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                           '    return x + y + z;\n'
                           '}\n'
                           '\n'
                           '// TODO: 66 lines left with symbols masked'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                           '            0.0f',
                           'HandlebarDot(jetSki, by * nz - bz * ny, bz * nx - bx * nz, bx * ny - by * nx) < 0.0f'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                           '                0.0f',
                           'HandlebarDot(jetSki, bx, by, bz) < 0.0f')],
 'inline assign params2': [('// TODO: 66 lines left with symbols masked',
                            'static inline f32 HandlebarDot(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                            '    x = (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * x;\n'
                            '    y = (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * y;\n'
                            '    z = (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * z;\n'
                            '    return x + y + z;\n'
                            '}\n'
                            '\n'
                            '// TODO: 66 lines left with symbols masked'),
                           ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                            '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                            '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                            '            0.0f',
                            'HandlebarDot(jetSki, by * nz - bz * ny, bz * nx - bx * nz, bx * ny - by * nx) < 0.0f'),
                           ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                            '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                            '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                            'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                            '                0.0f',
                            'HandlebarDot(jetSki, bx, by, bz) < 0.0f')],
 'inline expr': [('// TODO: 66 lines left with symbols masked',
                  'static inline f32 HandlebarDot(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                  '    return (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                  'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y '
                  '- jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * y + '
                  '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * '
                  'z;\n'
                  '}\n'
                  '\n'
                  '// TODO: 66 lines left with symbols masked'),
                 ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * '
                  '(by * nz - bz * ny) +\n'
                  '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                  'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                  '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                  'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                  '            0.0f',
                  'HandlebarDot(jetSki, by * nz - bz * ny, bz * nx - bx * nz, bx * ny - by * nx) < 0.0f'),
                 ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * '
                  'bx +\n'
                  '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                  'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                  '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                  'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                  '                0.0f',
                  'HandlebarDot(jetSki, bx, by, bz) < 0.0f')],
 'inline vec locals dm': [('// TODO: 66 lines left with symbols masked',
                           'static inline f32 HandlebarDot(Vec* p, Vec* q, f32 x, f32 y, f32 z) {\n'
                           '    f32 dx = p->x - q->x;\n'
                           '    f32 dy = p->y - q->y;\n'
                           '    f32 dz = p->z - q->z;\n'
                           '\n'
                           '    return dx * x + dy * y + dz * z;\n'
                           '}\n'
                           '\n'
                           '// TODO: 66 lines left with symbols masked'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                           '            0.0f',
                           'HandlebarDot(&jetSki->riderJoints[JOINT_HANDLEBAR].pos, '
                           '&jetSki->riderJoints[JOINT_STEERING_COLUMN].pos, by * nz - bz * ny, bz * nx - bx * nz, bx '
                           '* ny - by * nx) < 0.0f'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                           '                0.0f',
                           'HandlebarDot(&jetSki->riderJoints[JOINT_HANDLEBAR].pos, '
                           '&jetSki->riderJoints[JOINT_STEERING_COLUMN].pos, bx, by, bz) < 0.0f')],
 'inline vec assign params': [('// TODO: 66 lines left with symbols masked',
                               'static inline f32 HandlebarDot(Vec* p, Vec* q, f32 x, f32 y, f32 z) {\n'
                               '    x *= p->x - q->x;\n'
                               '    y *= p->y - q->y;\n'
                               '    z *= p->z - q->z;\n'
                               '    return x + y + z;\n'
                               '}\n'
                               '\n'
                               '// TODO: 66 lines left with symbols masked'),
                              ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                               'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                               '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                               'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                               '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                               'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                               '            0.0f',
                               'HandlebarDot(&jetSki->riderJoints[JOINT_HANDLEBAR].pos, '
                               '&jetSki->riderJoints[JOINT_STEERING_COLUMN].pos, by * nz - bz * ny, bz * nx - bx * nz, '
                               'bx * ny - by * nx) < 0.0f'),
                              ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                               'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                               '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                               'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                               '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                               'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                               '                0.0f',
                               'HandlebarDot(&jetSki->riderJoints[JOINT_HANDLEBAR].pos, '
                               '&jetSki->riderJoints[JOINT_STEERING_COLUMN].pos, bx, by, bz) < 0.0f')],
 'dot3 12 dfirst': [('// TODO: 66 lines left with symbols masked',
                     'static inline f32 Dot3(f32 x1, f32 y1, f32 z1, f32 x2, f32 y2, f32 z2) {\n'
                     '    return x1 * x2 + y1 * y2 + z1 * z2;\n'
                     '}\n'
                     '\n'
                     '// TODO: 66 lines left with symbols masked'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* (by * nz - bz * ny) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                     '            0.0f',
                     'Dot3(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z, by * nz - bz * ny, bz * nx - bx * nz, bx * ny '
                     '- by * nx) < 0.0f'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* bx +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                     '                0.0f',
                     'Dot3(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z, bx, by, bz) < 0.0f')],
 'dot3 12 mfirst': [('// TODO: 66 lines left with symbols masked',
                     'static inline f32 Dot3(f32 x1, f32 y1, f32 z1, f32 x2, f32 y2, f32 z2) {\n'
                     '    return x1 * x2 + y1 * y2 + z1 * z2;\n'
                     '}\n'
                     '\n'
                     '// TODO: 66 lines left with symbols masked'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* (by * nz - bz * ny) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                     '            0.0f',
                     'Dot3(by * nz - bz * ny, bz * nx - bx * nz, bx * ny - by * nx, '
                     'jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, '
                     'jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, '
                     'jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) < '
                     '0.0f'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* bx +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                     '                0.0f',
                     'Dot3(bx, by, bz, jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) < 0.0f')],
 'dot3 21 dfirst': [('// TODO: 66 lines left with symbols masked',
                     'static inline f32 Dot3(f32 x1, f32 y1, f32 z1, f32 x2, f32 y2, f32 z2) {\n'
                     '    return x2 * x1 + y2 * y1 + z2 * z1;\n'
                     '}\n'
                     '\n'
                     '// TODO: 66 lines left with symbols masked'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* (by * nz - bz * ny) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                     '            0.0f',
                     'Dot3(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z, by * nz - bz * ny, bz * nx - bx * nz, bx * ny '
                     '- by * nx) < 0.0f'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* bx +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                     '                0.0f',
                     'Dot3(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z, bx, by, bz) < 0.0f')],
 'dot3 21 mfirst': [('// TODO: 66 lines left with symbols masked',
                     'static inline f32 Dot3(f32 x1, f32 y1, f32 z1, f32 x2, f32 y2, f32 z2) {\n'
                     '    return x2 * x1 + y2 * y1 + z2 * z1;\n'
                     '}\n'
                     '\n'
                     '// TODO: 66 lines left with symbols masked'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* (by * nz - bz * ny) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                     '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                     '            0.0f',
                     'Dot3(by * nz - bz * ny, bz * nx - bx * nz, bx * ny - by * nx, '
                     'jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, '
                     'jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, '
                     'jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) < '
                     '0.0f'),
                    ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) '
                     '* bx +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                     '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                     '                0.0f',
                     'Dot3(bx, by, bz, jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x, jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y, jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                     'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) < 0.0f')],
 'm in a xyz, d locals': [('        nz = ax * by - ay * bx;\n',
                           '        nz = ax * by - ay * bx;\n'
                           '        ax = by * nz - bz * ny;\n'
                           '        ay = bz * nx - bx * nz;\n'
                           '        az = bx * ny - by * nx;\n'
                           '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                           '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                           '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                           '            0.0f',
                           'dx * ax + dy * ay + dz * az < 0.0f'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                           '                0.0f',
                           'dx * bx + dy * by + dz * bz < 0.0f'),
                          ('            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                           '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                           '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                           '            len = 1.0f',
                           '            len = 1.0f')],
 'm in a xyz, d expr': [('        nz = ax * by - ay * bx;\n',
                         '        nz = ax * by - ay * bx;\n'
                         '        ax = by * nz - bz * ny;\n'
                         '        ay = bz * nx - bx * nz;\n'
                         '        az = bx * ny - by * nx;\n'),
                        ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                         '            0.0f',
                         '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * ax +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * ay +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * az <\n'
                         '            0.0f')],
 'm in a xyz, d locals md': [('        nz = ax * by - ay * bx;\n',
                              '        nz = ax * by - ay * bx;\n'
                              '        ax = by * nz - bz * ny;\n'
                              '        ay = bz * nx - bx * nz;\n'
                              '        az = bx * ny - by * nx;\n'
                              '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                              '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                              '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'),
                             ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                              '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                              '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                              '            0.0f',
                              'ax * dx + ay * dy + az * dz < 0.0f'),
                             ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                              '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                              '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                              '                0.0f',
                              'dx * bx + dy * by + dz * bz < 0.0f'),
                             ('            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                              '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                              '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                              '            len = 1.0f',
                              '            len = 1.0f')],
 'm in a yxz, d locals': [('        nz = ax * by - ay * bx;\n',
                           '        nz = ax * by - ay * bx;\n'
                           '        ay = bz * nx - bx * nz;\n'
                           '        ax = by * nz - bz * ny;\n'
                           '        az = bx * ny - by * nx;\n'
                           '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                           '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                           '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                           '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                           '            0.0f',
                           'dx * ax + dy * ay + dz * az < 0.0f'),
                          ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                           '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                           '                0.0f',
                           'dx * bx + dy * by + dz * bz < 0.0f'),
                          ('            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                           '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                           '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                           'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                           '            len = 1.0f',
                           '            len = 1.0f')],
 'm in a yxz, d expr': [('        nz = ax * by - ay * bx;\n',
                         '        nz = ax * by - ay * bx;\n'
                         '        ay = bz * nx - bx * nz;\n'
                         '        ax = by * nz - bz * ny;\n'
                         '        az = bx * ny - by * nx;\n'),
                        ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                         '            0.0f',
                         '(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * ax +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * ay +\n'
                         '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                         'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * az <\n'
                         '            0.0f')],
 'm in a yxz, d locals md': [('        nz = ax * by - ay * bx;\n',
                              '        nz = ax * by - ay * bx;\n'
                              '        ay = bz * nx - bx * nz;\n'
                              '        ax = by * nz - bz * ny;\n'
                              '        az = bx * ny - by * nx;\n'
                              '        dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                              '        dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                              '        dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'),
                             ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * (by * nz - bz * ny) +\n'
                              '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * (bz * nx - bx * nz) +\n'
                              '                (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * (bx * ny - by * nx) <\n'
                              '            0.0f',
                              'ax * dx + ay * dy + az * dz < 0.0f'),
                             ('(jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x) * bx +\n'
                              '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y) * by +\n'
                              '                    (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z) * bz <\n'
                              '                0.0f',
                              'dx * bx + dy * by + dz * bz < 0.0f'),
                             ('            dx = jetSki->riderJoints[JOINT_HANDLEBAR].pos.x - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.x;\n'
                              '            dy = jetSki->riderJoints[JOINT_HANDLEBAR].pos.y - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.y;\n'
                              '            dz = jetSki->riderJoints[JOINT_HANDLEBAR].pos.z - '
                              'jetSki->riderJoints[JOINT_STEERING_COLUMN].pos.z;\n'
                              '            len = 1.0f',
                              '            len = 1.0f')]}

TRIED = {'inline m': "2026-12-04: 82/11 against the source's 72/7; seeded from an earlier agent's scratch file",
 'inline m + pad4': "2026-12-04: 82/11 against the source's 72/7; seeded from an earlier agent's scratch file",
 'mz local only': "2026-12-04: 82/11 against the source's 72/7; seeded from an earlier agent's scratch file",
 'mx local only': "2026-12-04: 84/16 against the source's 72/7; seeded from an earlier agent's scratch file",
 'dot local': "2026-12-04: 82/17 against the source's 72/7; seeded from an earlier agent's scratch file",
 'dot local inline m': "2026-12-04: 82/11 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c0 n_xyz': "2026-12-04: 72/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c0 n_xzy': "2026-12-04: 77/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c0 n_zxy': "2026-12-04: 78/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_m_first n_yxz': "2026-12-04: 73/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_m_first n_xyz': "2026-12-04: 73/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_m_first n_xzy': "2026-12-04: 78/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_m_first n_zxy': "2026-12-04: 79/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_rev n_yxz': "2026-12-04: 73/10 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_rev n_xyz': "2026-12-04: 80/16 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_rev n_xzy': "2026-12-04: 84/16 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_rev n_zxy': "2026-12-04: 85/16 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_paren n_yxz': "2026-12-04: 73/10 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_paren n_xyz': "2026-12-04: 80/16 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_paren n_xzy': "2026-12-04: 85/16 against the source's 72/7; seeded from an earlier agent's scratch file",
 'c_paren n_zxy': "2026-12-04: 85/16 against the source's 72/7; seeded from an earlier agent's scratch file",
 'dot var': "2026-12-04: 72/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'dot var both': "2026-12-04: 72/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'k var': "2026-12-04: 72/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'len var': "2026-12-04: 72/7 against the source's 72/7; seeded from an earlier agent's scratch file",
 'dead dx': "2026-12-05: 83/17 against the source's 72/7; fakematch",
 'dead dy': "2026-12-05: 81/17 against the source's 72/7; fakematch",
 'dead dz': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead ax': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead ay': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead az': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead bx': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead by': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead bz': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead nx': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead ny': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead nz': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead mx': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead my': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead mz': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead dy dz': "2026-12-05: 76/17 against the source's 72/7; fakematch",
 'dead dx dy dz': "2026-12-05: 76/17 against the source's 72/7; fakematch",
 'dead mx my mz': "2026-12-05: 82/17 against the source's 72/7; fakematch",
 'dead dx dy': "2026-12-05: 84/17 against the source's 72/7; fakematch",
 'd at top of both branches': "2026-12-07: 66/0 against the source's 66/0",
 'n decl ny nx nz': "2026-12-07: 69/0 against the source's 66/0",
 'n decl nz ny nx': "2026-12-07: 71/0 against the source's 66/0",
 'assign d in cond': "2026-12-07: 59/0 against the source's 66/0; fakematch",
 'm locals before if': "2026-12-07: 79/10 against the source's 66/0",
 'd locals before if': "2026-12-07: 83/13 against the source's 66/0",
 'm then d locals': "2026-12-07: 83/13 against the source's 66/0",
 'd then m locals': "2026-12-07: 83/13 against the source's 66/0",
 'm then d locals, m first in products': "2026-12-07: 84/13 against the source's 66/0",
 'm locals, m first in products': "2026-12-07: 79/10 against the source's 66/0",
 'terms dm zyx': "2026-12-07: 63/2 against the source's 66/0",
 'terms dm yzx': "2026-12-07: 63/3 against the source's 66/0",
 'terms dm xzy paren': "2026-12-07: 63/2 against the source's 66/0",
 'terms dm yxz': "2026-12-07: 66/2 against the source's 66/0",
 'inline locals dm': "2026-12-08: 82/19 against the source's 66/0; 2026-12-08: inline helpers (m generated first but 6 "
                     'parameter slots, frame 0x58) and m stored in the a vector',
 'inline locals md': "2026-12-08: 83/19 against the source's 66/0; 2026-12-08: inline helpers (m generated first but 6 "
                     'parameter slots, frame 0x58) and m stored in the a vector',
 'inline assign params': "2026-12-08: 80/17 against the source's 66/0; 2026-12-08: inline helpers (m generated first "
                         'but 6 parameter slots, frame 0x58) and m stored in the a vector',
 'inline assign params2': "2026-12-08: 80/17 against the source's 66/0; 2026-12-08: inline helpers (m generated first "
                          'but 6 parameter slots, frame 0x58) and m stored in the a vector',
 'inline expr': "2026-12-08: 83/14 against the source's 66/0; 2026-12-08: inline helpers (m generated first but 6 "
                'parameter slots, frame 0x58) and m stored in the a vector',
 'inline vec locals dm': "2026-12-08: 82/19 against the source's 66/0; 2026-12-08: inline helpers (m generated first "
                         'but 6 parameter slots, frame 0x58) and m stored in the a vector',
 'inline vec assign params': "2026-12-08: 80/17 against the source's 66/0; 2026-12-08: inline helpers (m generated "
                             'first but 6 parameter slots, frame 0x58) and m stored in the a vector',
 'dot3 12 dfirst': "2026-12-08: 76/18 against the source's 66/0; 2026-12-08: inline helpers (m generated first but 6 "
                   'parameter slots, frame 0x58) and m stored in the a vector',
 'dot3 12 mfirst': "2026-12-08: 84/18 against the source's 66/0; 2026-12-08: inline helpers (m generated first but 6 "
                   'parameter slots, frame 0x58) and m stored in the a vector',
 'dot3 21 dfirst': "2026-12-08: 84/18 against the source's 66/0; 2026-12-08: inline helpers (m generated first but 6 "
                   'parameter slots, frame 0x58) and m stored in the a vector',
 'dot3 21 mfirst': "2026-12-08: 76/18 against the source's 66/0; 2026-12-08: inline helpers (m generated first but 6 "
                   'parameter slots, frame 0x58) and m stored in the a vector',
 'm in a xyz, d locals': "2026-12-08: 83/13 against the source's 66/0; 2026-12-08: inline helpers (m generated first "
                         'but 6 parameter slots, frame 0x58) and m stored in the a vector',
 'm in a xyz, d expr': "2026-12-08: 67/0 against the source's 66/0; 2026-12-08: inline helpers (m generated first but "
                       '6 parameter slots, frame 0x58) and m stored in the a vector',
 'm in a xyz, d locals md': "2026-12-08: 84/13 against the source's 66/0; 2026-12-08: inline helpers (m generated "
                            'first but 6 parameter slots, frame 0x58) and m stored in the a vector',
 'm in a yxz, d locals': "2026-12-08: 83/13 against the source's 66/0; 2026-12-08: inline helpers (m generated first "
                         'but 6 parameter slots, frame 0x58) and m stored in the a vector',
 'm in a yxz, d expr': "2026-12-08: 67/0 against the source's 66/0; 2026-12-08: inline helpers (m generated first but "
                       '6 parameter slots, frame 0x58) and m stored in the a vector',
 'm in a yxz, d locals md': "2026-12-08: 84/13 against the source's 66/0; 2026-12-08: inline helpers (m generated "
                            'first but 6 parameter slots, frame 0x58) and m stored in the a vector'}
