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
              '            if (dx * bx + dy * by + dz * bz < 0.0f) {\n')]}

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
 'len var': "2026-12-04: 72/7 against the source's 72/7; seeded from an earlier agent's scratch file"}
