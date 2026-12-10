# Spellings tried on waveBG:WaveBGDrawVariantA, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'masks global local': [('    s32 m;\n', '    s32 m;\n    u8* masks;\n'),
                        ('            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);\n'
                         '            for (col = 0, x = 0;',
                         '            masks = WaveBGTitleMasks;\n'
                         '            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);\n'
                         '            for (col = 0, x = 0;'),
                        ('WaveBGTitleMasks[(row << 7) + col]', 'masks[(row << 7) + col]'),
                        ('WaveBGTitleMasks[((row + 1) << 7) + col]', 'masks[((row + 1) << 7) + col]')],
 'masks row': [('    s32 m;\n', '    s32 m;\n    u8* masks;\n'),
               ('            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);\n'
                '            for (col = 0, x = 0;',
                '            masks = &WaveBGTitleMasks[row << 7];\n'
                '            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);\n'
                '            for (col = 0, x = 0;'),
               ('WaveBGTitleMasks[(row << 7) + col]', 'masks[col]'),
               ('WaveBGTitleMasks[((row + 1) << 7) + col]', 'masks[col + RIPPLE_GRID_W]')],
 'y16': [('    s32 y;\n    s32 y1;\n', '    s16 y;\n    s16 y1;\n')],
 'below late': [('            below = cell + RIPPLE_GRID_W;\n'
                 '            y = row << 6;\n'
                 '            y1 = y + 0x40;\n'
                 '            t0 = (f32)y / 6144.0f;\n'
                 '            t1 = (f32)y1 / 6144.0f;\n',
                 '            y = row << 6;\n'
                 '            y1 = y + 0x40;\n'
                 '            t0 = (f32)y / 6144.0f;\n'
                 '            t1 = (f32)y1 / 6144.0f;\n'
                 '            below = cell + RIPPLE_GRID_W;\n')],
 'row*W': [('&WaveBGRippleGrid[row << 7]', '&WaveBGRippleGrid[row * RIPPLE_GRID_W]')],
 'ints A only': [('    s32 m;\n', '    s32 m;\n    s32 hx;\n    s32 hy;\n'),
                 ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                  '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                  '                hx = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                  '                hy = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'),
                 ('                dxA *= k;\n                dyA *= k;\n',
                  '                dxA = hx * k;\n                dyA = hy * k;\n')],
 'fx no cast': [('                fx = (f32)x / 8192.0f;\n', ''),
                ('            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n',
                 '            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n'
                 '                fx = x / 8192.0f;\n')],
 'fx col': [('fx = (f32)x / 8192.0f;', 'fx = (f32)col / 128.0f;')],
 'fx col<<6': [('fx = (f32)x / 8192.0f;', 'fx = (f32)(col << 6) / 8192.0f;')],
 'x=col<<6': [('            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n',
               '            for (col = 0; col < RIPPLE_GRID_W; col++) {\n                x = col << 6;\n')],
 'x=col*64': [('            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n',
               '            for (col = 0; col < RIPPLE_GRID_W; col++) {\n                x = col * 64;\n')],
 'x first': [('            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n',
              '            for (x = 0, col = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n')],
 'x incr first': [('            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n',
                   '            for (col = 0, x = 0; col < RIPPLE_GRID_W; x += 0x40, col++) {\n')],
 'x=0 before': [('            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n',
                 '            x = 0;\n            for (col = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n')],
 'x=0 before GXBegin': [('            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);\n'
                         '            for (col = 0, x = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n',
                         '            x = 0;\n'
                         '            GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, RIPPLE_GRID_W * 2);\n'
                         '            for (col = 0; col < RIPPLE_GRID_W; col++, x += 0x40) {\n')],
 'offset shift i row col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 offset;\n'
                                    '    s32 shift;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'offset i shift row col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 offset;\n'
                                    '    s32 i;\n'
                                    '    s32 shift;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'offset i row shift col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 offset;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 shift;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'offset i row col shift x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 offset;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 shift;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'offset i row col x shift y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 offset;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 shift;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'offset i row col x y shift y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 offset;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 shift;\n'
                                    '    s32 y1;\n')],
 'offset i row col x y y1 shift': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 offset;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n')],
 'shift offset i row col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 shift;\n'
                                    '    s32 offset;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i offset shift row col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 offset;\n'
                                    '    s32 shift;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i offset row shift col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 offset;\n'
                                    '    s32 row;\n'
                                    '    s32 shift;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i offset row col shift x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 offset;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 shift;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i offset row col x shift y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 offset;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 shift;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i offset row col x y shift y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 offset;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 shift;\n'
                                    '    s32 y1;\n')],
 'i offset row col x y y1 shift': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 offset;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n')],
 'shift i offset row col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 shift;\n'
                                    '    s32 i;\n'
                                    '    s32 offset;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i shift offset row col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row offset shift col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 offset;\n'
                                    '    s32 shift;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row offset col shift x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 offset;\n'
                                    '    s32 col;\n'
                                    '    s32 shift;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row offset col x shift y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 offset;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 shift;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row offset col x y shift y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 offset;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 shift;\n'
                                    '    s32 y1;\n')],
 'i row offset col x y y1 shift': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 offset;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n')],
 'shift i row offset col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 shift;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 offset;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i shift row offset col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 shift;\n'
                                    '    s32 row;\n'
                                    '    s32 offset;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row shift offset col x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col offset shift x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 offset;\n'
                                    '    s32 shift;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col offset x shift y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 offset;\n'
                                    '    s32 x;\n'
                                    '    s32 shift;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col offset x y shift y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 offset;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 shift;\n'
                                    '    s32 y1;\n')],
 'i row col offset x y y1 shift': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 offset;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n')],
 'shift i row col offset x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 shift;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 offset;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i shift row col offset x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 shift;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 offset;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row shift col offset x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 shift;\n'
                                    '    s32 col;\n'
                                    '    s32 offset;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col shift offset x y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col x offset shift y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 offset;\n'
                                    '    s32 shift;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col x offset y shift y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 offset;\n'
                                    '    s32 y;\n'
                                    '    s32 shift;\n'
                                    '    s32 y1;\n')],
 'i row col x offset y y1 shift': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 offset;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n')],
 'shift i row col x offset y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 shift;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 offset;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i shift row col x offset y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 shift;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 offset;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row shift col x offset y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 shift;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 offset;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col shift x offset y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 shift;\n'
                                    '    s32 x;\n'
                                    '    s32 offset;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col x shift offset y y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n')],
 'i row col x y offset shift y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 offset;\n'
                                    '    s32 shift;\n'
                                    '    s32 y1;\n')],
 'i row col x y offset y1 shift': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 offset;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n')],
 'shift i row col x y offset y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 shift;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 offset;\n'
                                    '    s32 y1;\n')],
 'i shift row col x y offset y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 shift;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 offset;\n'
                                    '    s32 y1;\n')],
 'i row shift col x y offset y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 shift;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 offset;\n'
                                    '    s32 y1;\n')],
 'i row col shift x y offset y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 shift;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 offset;\n'
                                    '    s32 y1;\n')],
 'i row col x shift y offset y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 shift;\n'
                                    '    s32 y;\n'
                                    '    s32 offset;\n'
                                    '    s32 y1;\n')],
 'i row col x y shift offset y1': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n'
                                    '    s32 y1;\n')],
 'i row col x y y1 offset shift': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 offset;\n'
                                    '    s32 shift;\n')],
 'shift i row col x y y1 offset': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 shift;\n'
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 offset;\n')],
 'i shift row col x y y1 offset': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 shift;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 offset;\n')],
 'i row shift col x y y1 offset': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 shift;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 offset;\n')],
 'i row col shift x y y1 offset': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 shift;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 offset;\n')],
 'i row col x shift y y1 offset': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 shift;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 offset;\n')],
 'i row col x y shift y1 offset': [('    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 y1;\n'
                                    '    s32 shift;\n'
                                    '    s32 offset;\n',
                                    '    s32 i;\n'
                                    '    s32 row;\n'
                                    '    s32 col;\n'
                                    '    s32 x;\n'
                                    '    s32 y;\n'
                                    '    s32 shift;\n'
                                    '    s32 y1;\n'
                                    '    s32 offset;\n')],
 'shift first': [('            offset = WaveBGTitleMaskFade + 16;\n            shift = 0;\n',
                  '            shift = 0;\n            offset = WaveBGTitleMaskFade + 16;\n'),
                 ('            offset = 16 - WaveBGTitleMaskFade;\n            shift = 4;\n',
                  '            shift = 4;\n            offset = 16 - WaveBGTitleMaskFade;\n')],
 'shift first 1': [('            offset = WaveBGTitleMaskFade + 16;\n            shift = 0;\n',
                    '            shift = 0;\n            offset = WaveBGTitleMaskFade + 16;\n')],
 'shift first 2': [('            offset = 16 - WaveBGTitleMaskFade;\n            shift = 4;\n',
                    '            shift = 4;\n            offset = 16 - WaveBGTitleMaskFade;\n')],
 'masks 2nd row+W': [('WaveBGTitleMasks[((row + 1) << 7) + col]',
                      'WaveBGTitleMasks[(row << 7) + RIPPLE_GRID_W + col]')],
 'masks col first': [('WaveBGTitleMasks[(row << 7) + col]', 'WaveBGTitleMasks[col + (row << 7)]'),
                     ('WaveBGTitleMasks[((row + 1) << 7) + col]', 'WaveBGTitleMasks[col + ((row + 1) << 7)]')],
 'm 15-offset': [('m = 15 - (((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset);',
                  'm = 15 - (offset + ((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF));'),
                 ('m = 15 - (((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + offset);',
                  'm = 15 - (offset + ((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF));')],
 'clamp split A': [('                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n',
                    '                a = MAX_ZERO(a);\n                a = 255 - MAX_ZERO(255 - a);\n')],
 'clamp split both': [('                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n',
                       '                a = MAX_ZERO(a);\n                a = 255 - MAX_ZERO(255 - a);\n'),
                      ('                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n',
                       '                a = MAX_ZERO(a);\n                a = 255 - MAX_ZERO(255 - a);\n')],
 'rs1': [('                fx = (f32)x / 8192.0f;\n'
          '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
          '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
          '                fx = (f32)x / 8192.0f;\n'),
         ('    s32 y1;\n    s32 shift;\n    s32 offset;\n', '    s32 offset;\n    s32 shift;\n    s32 y1;\n')],
 'rs1b': [('                fx = (f32)x / 8192.0f;\n'
           '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
           '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
           '                fx = (f32)x / 8192.0f;\n'),
          ('    s32 y1;\n    s32 shift;\n    s32 offset;\n', '    s32 offset;\n    s32 y1;\n    s32 shift;\n')],
 'rs2': [('                fx = (f32)x / 8192.0f;\n'
          '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
          '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
          '                fx = (f32)x / 8192.0f;\n'),
         ('    s32 y1;\n    s32 shift;\n    s32 offset;\n', '    s32 shift;\n    s32 offset;\n    s32 y1;\n')],
 'rs3': [('                fx = (f32)x / 8192.0f;\n'
          '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
          '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
          '                fx = (f32)x / 8192.0f;\n')],
 'h_first': [('    s32 y1;\n    s32 shift;\n    s32 offset;\n', '    s32 offset;\n    s32 shift;\n    s32 y1;\n'),
             ('    s32 t;\n', '    s32 t;\n    s32 h;\n'),
             ('                fx = (f32)x / 8192.0f;\n'
              '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
              '                h = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
              '                fx = (f32)x / 8192.0f;\n'
              '                dxA = h;\n')],
 'h_first_nodecl': [('    s32 t;\n', '    s32 t;\n    s32 h;\n'),
                    ('                fx = (f32)x / 8192.0f;\n'
                     '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                     '                h = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                     '                fx = (f32)x / 8192.0f;\n'
                     '                dxA = h;\n')],
 'fx_after_dy': [('    s32 y1;\n    s32 shift;\n    s32 offset;\n', '    s32 offset;\n    s32 shift;\n    s32 y1;\n'),
                 ('                fx = (f32)x / 8192.0f;\n'
                  '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                  '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'),
                 ('                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                  '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                  '                fx = (f32)x / 8192.0f;\n')],
 'dyA plain': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyA = a;\n',
                '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n')],
 'dyA via m': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyA = a;\n',
                '                m = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyA = m;\n')],
 'dyA = a = chain': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                      '1;\n'
                      '                dyA = a;\n',
                      '                dyA = a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                      '>> 1;\n')],
 'hx in m, hy in a, before fx': [('                fx = (f32)x / 8192.0f;\n'
                                  '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                  '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = a;\n',
                                  '                m = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                  '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                fx = (f32)x / 8192.0f;\n'
                                  '                dxA = m;\n'
                                  '                dyA = a;\n')],
 'mask in one expression': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                             '                m = 15 - (m + offset);\n',
                             '                m = 15 - (((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + '
                             'offset);\n')],
 'ABS in place': [('            u = (WaveBGFrameCounter & 0x1F) - 16;\n            t = ABS(u);\n',
                   '            t = ABS((WaveBGFrameCounter & 0x1F) - 16);\n')],
 'y1 shift offset decl': [('    s32 offset;\n    s32 shift;\n    s32 y1;\n',
                           '    s32 y1;\n    s32 shift;\n    s32 offset;\n')],
 'fx inline in texcoords': [('                fx = (f32)x / 8192.0f;\n', ''),
                            ('    f32 fx;\n', ''),
                            ('(fx - ', '((f32)x / 8192.0f - ')],
 'hx hy ints with (void) reads (diagnosis)': [('    s32 m;\n', '    s32 m;\n    s32 hx;\n    s32 hy;\n'),
                                              ('                fx = (f32)x / 8192.0f;\n'
                                               '                dxA = (cell[col - 1].height - cell[col + 1].height) >> '
                                               '1;\n'
                                               '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                               'RIPPLE_GRID_W].height) >> 1;\n'
                                               '                dyA = a;\n',
                                               '                hx = (cell[col - 1].height - cell[col + 1].height) >> '
                                               '1;\n'
                                               '                hy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                               'RIPPLE_GRID_W].height) >> 1;\n'
                                               '                fx = (f32)x / 8192.0f;\n'
                                               '                dxA = hx;\n'
                                               '                dyA = hy;\n'),
                                              ('                GXPosition3s16(x, 0, y);\n',
                                               '                (void)hx;\n'
                                               '                (void)hy;\n'
                                               '                GXPosition3s16(x, 0, y);\n')],
 'dyA via u': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyA = a;\n',
                '                u = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyA = u;\n')],
 'dyA via t': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyA = a;\n',
                '                t = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyA = t;\n')],
 'dyA via new dy after a': [('    s32 a;\n', '    s32 a;\n    s32 dy;\n'),
                            ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n'
                             '                dyA = a;\n',
                             '                dy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n'
                             '                dyA = dy;\n')],
 'dyA via new dy after m': [('    s32 m;\n', '    s32 m;\n    s32 dy;\n'),
                            ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n'
                             '                dyA = a;\n',
                             '                dy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n'
                             '                dyA = dy;\n')],
 'dyA via new dy after t': [('    s32 t;\n', '    s32 t;\n    s32 dy;\n'),
                            ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n'
                             '                dyA = a;\n',
                             '                dy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n'
                             '                dyA = dy;\n')],
 'dyA via new dy after y1': [('    s32 y1;\n', '    s32 y1;\n    s32 dy;\n'),
                             ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                              'RIPPLE_GRID_W].height) >> 1;\n'
                              '                dyA = a;\n',
                              '                dy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                              'RIPPLE_GRID_W].height) >> 1;\n'
                              '                dyA = dy;\n')],
 'dyA via new dy after offset': [('    s32 offset;\n', '    s32 offset;\n    s32 dy;\n'),
                                 ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = a;\n',
                                  '                dy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = dy;\n')],
 'dyA via block dy': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'
                       '                dyA = a;\n',
                       '                s32 dy;\n'
                       '                dy = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'
                       '                dyA = dy;\n')],
 'm 15-offset-m': [('                m = 15 - (m + offset);\n', '                m = 15 - offset - m;\n')],
 'm 15-m-offset': [('                m = 15 - (m + offset);\n', '                m = 15 - m - offset;\n')],
 'm offset+m': [('                m = 15 - (m + offset);\n', '                m = 15 - (offset + m);\n')],
 'm += offset': [('                m = 15 - (m + offset);\n',
                  '                m += offset;\n                m = 15 - m;\n')],
 'dyB via a': [('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> 1;\n',
                '                a = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyB = a;\n')],
 'dxA via a too': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                    '                a = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                    '                dxA = a;\n')],
 'dxB via a': [('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n',
                '                a = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                '                dxB = a;\n')],
 'dyB dxB via a': [('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n',
                    '                a = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                    '                dxB = a;\n'),
                   ('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> '
                    '1;\n',
                    '                a = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> '
                    '1;\n'
                    '                dyB = a;\n')],
 'dyB via m': [('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> 1;\n',
                '                m = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) >> 1;\n'
                '                dyB = m;\n')],
 'dxA via m': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                '                m = (cell[col - 1].height - cell[col + 1].height) >> 1;\n                dxA = m;\n')],
 'dyA a cast f32': [('                dyA = a;\n', '                dyA = (f32)a;\n')],
 'y y1 s16 (today)': [('    s32 y;\n', '    s16 y;\n'), ('    s32 y1;\n', '    s16 y1;\n')],
 'y s16': [('    s32 y;\n', '    s16 y;\n')],
 'y1 s16': [('    s32 y1;\n', '    s16 y1;\n')],
 'x s16': [('    s32 x;\n', '    s16 x;\n')],
 'masks ptr local before loop': [('    s32 m;\n', '    s32 m;\n    u8* masks;\n'),
                                 ('        for (row = 0; row < RIPPLE_GRID_H - 1; row++) {\n',
                                  '        masks = WaveBGTitleMasks;\n'
                                  '        for (row = 0; row < RIPPLE_GRID_H - 1; row++) {\n'),
                                 ('WaveBGTitleMasks[(row << 7) + col]', 'masks[(row << 7) + col]'),
                                 ('WaveBGTitleMasks[((row + 1) << 7) + col]', 'masks[((row + 1) << 7) + col]')],
 'hx hy both rows, assign then *=k': [('    s32 m;\n', '    s32 m;\n    s32 hx;\n    s32 hy;\n'),
                                      ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                       '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                       'RIPPLE_GRID_W].height) >> 1;\n'
                                       '                dyA = a;\n',
                                       '                hx = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                       '                hy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                       'RIPPLE_GRID_W].height) >> 1;\n'
                                       '                dxA = hx;\n'
                                       '                dyA = hy;\n'),
                                      ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                                       '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                                       'RIPPLE_GRID_W].height) >> 1;\n',
                                       '                hx = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                                       '                hy = (below[col - RIPPLE_GRID_W].height - below[col + '
                                       'RIPPLE_GRID_W].height) >> 1;\n'
                                       '                dxB = hx;\n'
                                       '                dyB = hy;\n'),
                                      ('                dxA *= k;\n                dyA *= k;\n',
                                       '                dxA *= k;\n                dyA *= k;\n'),
                                      ('                dxB *= k;\n                dyB *= k;\n',
                                       '                dxB *= k;\n                dyB *= k;\n')],
 'hx hy both rows, * k': [('    s32 m;\n', '    s32 m;\n    s32 hx;\n    s32 hy;\n'),
                          ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                           '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                           '>> 1;\n'
                           '                dyA = a;\n',
                           '                hx = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                           '                hy = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                           '>> 1;\n'),
                          ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                           '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                           'RIPPLE_GRID_W].height) >> 1;\n',
                           '                hx = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                           '                hy = (below[col - RIPPLE_GRID_W].height - below[col + '
                           'RIPPLE_GRID_W].height) >> 1;\n'),
                          ('                dxA *= k;\n                dyA *= k;\n',
                           '                dxA = hx * k;\n                dyA = hy * k;\n'),
                          ('                dxB *= k;\n                dyB *= k;\n',
                           '                dxB = hx * k;\n                dyB = hy * k;\n')],
 'hx hy both rows after t, assign': [('    s32 t;\n', '    s32 t;\n    s32 hx;\n    s32 hy;\n'),
                                     ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                      '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                      'RIPPLE_GRID_W].height) >> 1;\n'
                                      '                dyA = a;\n',
                                      '                hx = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                      '                hy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                      'RIPPLE_GRID_W].height) >> 1;\n'
                                      '                dxA = hx;\n'
                                      '                dyA = hy;\n'),
                                     ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                                      '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                                      'RIPPLE_GRID_W].height) >> 1;\n',
                                      '                hx = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                                      '                hy = (below[col - RIPPLE_GRID_W].height - below[col + '
                                      'RIPPLE_GRID_W].height) >> 1;\n'
                                      '                dxB = hx;\n'
                                      '                dyB = hy;\n'),
                                     ('                dxA *= k;\n                dyA *= k;\n',
                                      '                dxA *= k;\n                dyA *= k;\n'),
                                     ('                dxB *= k;\n                dyB *= k;\n',
                                      '                dxB *= k;\n                dyB *= k;\n')],
 'hx hy both rows after t, * k': [('    s32 t;\n', '    s32 t;\n    s32 hx;\n    s32 hy;\n'),
                                  ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                   '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                   'RIPPLE_GRID_W].height) >> 1;\n'
                                   '                dyA = a;\n',
                                   '                hx = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                   '                hy = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                   'RIPPLE_GRID_W].height) >> 1;\n'),
                                  ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                                   '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                                   'RIPPLE_GRID_W].height) >> 1;\n',
                                   '                hx = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                                   '                hy = (below[col - RIPPLE_GRID_W].height - below[col + '
                                   'RIPPLE_GRID_W].height) >> 1;\n'),
                                  ('                dxA *= k;\n                dyA *= k;\n',
                                   '                dxA = hx * k;\n                dyA = hy * k;\n'),
                                  ('                dxB *= k;\n                dyB *= k;\n',
                                   '                dxB = hx * k;\n                dyB = hy * k;\n')],
 'hy only both rows': [('    s32 m;\n', '    s32 m;\n    s32 hy;\n'),
                       ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                        '1;\n'
                        '                dyA = a;\n',
                        '                hy = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                        '1;\n'
                        '                dyA = hy;\n'),
                       ('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) '
                        '>> 1;\n',
                        '                hy = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) '
                        '>> 1;\n'
                        '                dyB = hy;\n')],
 'dyA via u, alpha A via u': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                               'RIPPLE_GRID_W].height) >> 1;\n'
                               '                dyA = a;\n',
                               '                u = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                               'RIPPLE_GRID_W].height) >> 1;\n'
                               '                dyA = u;\n'),
                              ('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                               '                GXPosition3s16(x, 0, y);\n',
                               '                u = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                               '                GXPosition3s16(x, 0, y);\n')],
 'dyA via u, alpha both via u': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = a;\n',
                                  '                u = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = u;\n'),
                                 ('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y);\n',
                                  '                u = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                                  '                GXPosition3s16(x, 0, y);\n'),
                                 ('                a = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y1);\n',
                                  '                u = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                                  '                GXPosition3s16(x, 0, y1);\n')],
 'dyA via a, alpha both via u': [('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y);\n',
                                  '                u = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                                  '                GXPosition3s16(x, 0, y);\n'),
                                 ('                a = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y1);\n',
                                  '                u = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                                  '                GXPosition3s16(x, 0, y1);\n')],
 'dyA via a, alpha A via u': [('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                               '                GXPosition3s16(x, 0, y);\n',
                               '                u = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                               '                GXPosition3s16(x, 0, y);\n')],
 'dyA via t, alpha A via t': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                               'RIPPLE_GRID_W].height) >> 1;\n'
                               '                dyA = a;\n',
                               '                t = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                               'RIPPLE_GRID_W].height) >> 1;\n'
                               '                dyA = t;\n'),
                              ('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                               '                GXPosition3s16(x, 0, y);\n',
                               '                t = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                               '                GXPosition3s16(x, 0, y);\n')],
 'dyA via t, alpha both via t': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = a;\n',
                                  '                t = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = t;\n'),
                                 ('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y);\n',
                                  '                t = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                                  '                GXPosition3s16(x, 0, y);\n'),
                                 ('                a = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y1);\n',
                                  '                t = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                                  '                GXPosition3s16(x, 0, y1);\n')],
 'dyA via a, alpha both via t': [('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y);\n',
                                  '                t = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                                  '                GXPosition3s16(x, 0, y);\n'),
                                 ('                a = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y1);\n',
                                  '                t = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                                  '                GXPosition3s16(x, 0, y1);\n')],
 'dyA via a, alpha A via t': [('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                               '                GXPosition3s16(x, 0, y);\n',
                               '                t = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                               '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                               '                GXPosition3s16(x, 0, y);\n')],
 'dyA via u, alpha via t both': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = a;\n',
                                  '                u = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = u;\n'),
                                 ('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y);\n',
                                  '                t = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                                  '                GXPosition3s16(x, 0, y);\n'),
                                 ('                a = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y1);\n',
                                  '                t = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(t));\n'
                                  '                GXPosition3s16(x, 0, y1);\n')],
 'dyA via t, alpha via u both': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = a;\n',
                                  '                t = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                  'RIPPLE_GRID_W].height) >> 1;\n'
                                  '                dyA = t;\n'),
                                 ('                a = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y);\n',
                                  '                u = 255.0f * (dxA + dyA) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                                  '                GXPosition3s16(x, 0, y);\n'),
                                 ('                a = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(a));\n'
                                  '                GXPosition3s16(x, 0, y1);\n',
                                  '                u = 255.0f * (dxB + dyB) / 1024 - 8.0f;\n'
                                  '                a = 255 - MAX_ZERO(255 - MAX_ZERO(u));\n'
                                  '                GXPosition3s16(x, 0, y1);\n')],
 'dyA = a * k': [('                dyA = a;\n', ''), ('                dyA *= k;\n', '                dyA = a * k;\n')],
 'dyA = k * a': [('                dyA = a;\n', ''), ('                dyA *= k;\n', '                dyA = k * a;\n')],
 'dyA = a after m': [('                dyA = a;\n', ''),
                     ('                m += offset;\n', '                dyA = a;\n                m += offset;\n')],
 'dyA = a before k': [('                dyA = a;\n', ''),
                      ('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA *= k;\n',
                       '                dyA = a;\n'
                       '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                       '                dxA *= k;\n')],
 'dyA = a after k': [('                dyA = a;\n', ''),
                     ('                dxA *= k;\n                dyA *= k;\n',
                      '                dyA = a;\n                dxA *= k;\n                dyA *= k;\n')],
 'k float int': [('                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                  '                m = 16 - MAX_ZERO(m);\n                k = m / 16.0f;\n')],
 'dxA via u': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                '                u = (cell[col - 1].height - cell[col + 1].height) >> 1;\n                dxA = u;\n')],
 'mask pluseq/sum': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n'),
                     ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = ((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + offset;\n'
                      '                m = 15 - m;\n')],
 'mask pluseq/one': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n'),
                     ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = 15 - (((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + '
                      'offset);\n')],
 'mask pluseq/minus': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n',
                        '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n'),
                       ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n',
                        '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                        '                m = 15 - m - offset;\n')],
 'mask sum/pluseq': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = ((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset;\n'
                      '                m = 15 - m;\n'),
                     ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n')],
 'mask sum/sum': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = ((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset;\n'
                   '                m = 15 - m;\n'),
                  ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = ((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + offset;\n'
                   '                m = 15 - m;\n')],
 'mask sum/one': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = ((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset;\n'
                   '                m = 15 - m;\n'),
                  ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = 15 - (((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + '
                   'offset);\n')],
 'mask sum/minus': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = ((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset;\n'
                     '                m = 15 - m;\n'),
                    ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                     '                m = 15 - m - offset;\n')],
 'mask summz/summz': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n'
                       '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                       '                m = ((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset;\n'
                       '                k = (16 - MAX_ZERO(15 - m)) / 16.0f;\n'),
                      ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n'
                       '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                       '                m = ((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + offset;\n'
                       '                k = (16 - MAX_ZERO(15 - m)) / 16.0f;\n')],
 'mask one/pluseq': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = 15 - (((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset);\n'),
                     ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n',
                      '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n')],
 'mask one/sum': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = 15 - (((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset);\n'),
                  ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = ((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + offset;\n'
                   '                m = 15 - m;\n')],
 'mask one/one': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = 15 - (((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset);\n'),
                  ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                   '                m += offset;\n'
                   '                m = 15 - m;\n',
                   '                m = 15 - (((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + '
                   'offset);\n')],
 'mask one/minus': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = 15 - (((WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF) + offset);\n'),
                    ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                     '                m = 15 - m - offset;\n')],
 'mask minus/pluseq': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n',
                        '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                        '                m = 15 - m - offset;\n'),
                       ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n',
                        '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n')],
 'mask minus/sum': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                     '                m = 15 - m - offset;\n'),
                    ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = ((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + offset;\n'
                     '                m = 15 - m;\n')],
 'mask minus/one': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                     '                m = 15 - m - offset;\n'),
                    ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                     '                m += offset;\n'
                     '                m = 15 - m;\n',
                     '                m = 15 - (((WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF) + '
                     'offset);\n')],
 'mask minus/minus': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n',
                       '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                       '                m = 15 - m - offset;\n'),
                      ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n',
                       '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                       '                m = 15 - m - offset;\n')],
 'k first A (a)': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                    '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                    '                dyA = a;\n'
                    '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                    '                m += offset;\n'
                    '                m = 15 - m;\n'
                    '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                    '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                    '                m += offset;\n'
                    '                m = 15 - m;\n'
                    '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                    '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                    '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                    '                dyA = a;\n')],
 'k first A plain': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                      '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                      '1;\n'
                      '                dyA = a;\n'
                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n'
                      '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                      '                m += offset;\n'
                      '                m = 15 - m;\n'
                      '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                      '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                      '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                      '1;\n')],
 'k first both plain': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                         '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                         '1;\n'
                         '                dyA = a;\n'
                         '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                         '                m += offset;\n'
                         '                m = 15 - m;\n'
                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                         '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                         '                m += offset;\n'
                         '                m = 15 - m;\n'
                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                         '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                         '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                         '>> 1;\n'),
                        ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                         '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                         'RIPPLE_GRID_W].height) >> 1;\n'
                         '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                         '                m += offset;\n'
                         '                m = 15 - m;\n'
                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                         '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                         '                m += offset;\n'
                         '                m = 15 - m;\n'
                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                         '                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                         '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                         'RIPPLE_GRID_W].height) >> 1;\n')],
 'k first both (a)': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                       '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'
                       '                dyA = a;\n'
                       '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n'
                       '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                       '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n'
                       '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                       '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                       '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'
                       '                dyA = a;\n'),
                      ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                       '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) '
                       '>> 1;\n'
                       '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n'
                       '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                       '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                       '                m += offset;\n'
                       '                m = 15 - m;\n'
                       '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                       '                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                       '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) '
                       '>> 1;\n')],
 'k first, slopes scaled inline A': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                      '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                      'RIPPLE_GRID_W].height) >> 1;\n'
                                      '                dyA = a;\n'
                                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                                      '                m += offset;\n'
                                      '                m = 15 - m;\n'
                                      '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                                      '                dxA *= k;\n'
                                      '                dyA *= k;\n',
                                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                                      '                m += offset;\n'
                                      '                m = 15 - m;\n'
                                      '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                                      '                dxA = ((cell[col - 1].height - cell[col + 1].height) >> 1) * '
                                      'k;\n'
                                      '                dyA = ((cell[col - RIPPLE_GRID_W].height - cell[col + '
                                      'RIPPLE_GRID_W].height) >> 1) * k;\n')],
 'k first, slopes scaled inline both': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                         '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                         'RIPPLE_GRID_W].height) >> 1;\n'
                                         '                dyA = a;\n'
                                         '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                                         '                m += offset;\n'
                                         '                m = 15 - m;\n'
                                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                                         '                dxA *= k;\n'
                                         '                dyA *= k;\n',
                                         '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                                         '                m += offset;\n'
                                         '                m = 15 - m;\n'
                                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                                         '                dxA = ((cell[col - 1].height - cell[col + 1].height) >> 1) * '
                                         'k;\n'
                                         '                dyA = ((cell[col - RIPPLE_GRID_W].height - cell[col + '
                                         'RIPPLE_GRID_W].height) >> 1) * k;\n'),
                                        ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n'
                                         '                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                                         'RIPPLE_GRID_W].height) >> 1;\n'
                                         '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & '
                                         '0xF;\n'
                                         '                m += offset;\n'
                                         '                m = 15 - m;\n'
                                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                                         '                dxB *= k;\n'
                                         '                dyB *= k;\n',
                                         '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & '
                                         '0xF;\n'
                                         '                m += offset;\n'
                                         '                m = 15 - m;\n'
                                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'
                                         '                dxB = ((below[col - 1].height - below[col + 1].height) >> 1) '
                                         '* k;\n'
                                         '                dyB = ((below[col - RIPPLE_GRID_W].height - below[col + '
                                         'RIPPLE_GRID_W].height) >> 1) * k;\n')],
 'mask before slopes, k after (a)': [('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                      '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                      'RIPPLE_GRID_W].height) >> 1;\n'
                                      '                dyA = a;\n'
                                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                                      '                m += offset;\n'
                                      '                m = 15 - m;\n',
                                      '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                                      '                m += offset;\n'
                                      '                m = 15 - m;\n'
                                      '                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n'
                                      '                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                                      'RIPPLE_GRID_W].height) >> 1;\n'
                                      '                dyA = a;\n')],
 'm = MAX_ZERO(m)': [('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA *= k;',
                      '                m = MAX_ZERO(m);\n'
                      '                k = (16 - m) / 16.0f;\n'
                      '                dxA *= k;'),
                     ('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxB *= k;',
                      '                m = MAX_ZERO(m);\n'
                      '                k = (16 - m) / 16.0f;\n'
                      '                dxB *= k;')],
 'm = 16 - MAX_ZERO(m)': [('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA *= k;',
                           '                m = 16 - MAX_ZERO(m);\n'
                           '                k = m / 16.0f;\n'
                           '                dxA *= k;'),
                          ('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxB *= k;',
                           '                m = 16 - MAX_ZERO(m);\n'
                           '                k = m / 16.0f;\n'
                           '                dxB *= k;')],
 'k = int then /=': [('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA *= k;',
                      '                k = 16 - MAX_ZERO(m);\n                k /= 16.0f;\n                dxA *= k;'),
                     ('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxB *= k;',
                      '                k = 16 - MAX_ZERO(m);\n                k /= 16.0f;\n                dxB *= k;')],
 'k cast /16': [('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA *= k;',
                 '                k = (f32)(16 - MAX_ZERO(m)) / 16;\n                dxA *= k;'),
                ('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxB *= k;',
                 '                k = (f32)(16 - MAX_ZERO(m)) / 16;\n                dxB *= k;')],
 'k * (1/16)': [('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA *= k;',
                 '                k = (16 - MAX_ZERO(m)) * (1.0f / 16);\n                dxA *= k;'),
                ('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxB *= k;',
                 '                k = (16 - MAX_ZERO(m)) * (1.0f / 16);\n                dxB *= k;')],
 'a = MAX_ZERO(m) (alpha var)': [('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA *= k;',
                                  '                a = MAX_ZERO(m);\n'
                                  '                k = (16 - a) / 16.0f;\n'
                                  '                dxA *= k;'),
                                 ('                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxB *= k;',
                                  '                a = MAX_ZERO(m);\n'
                                  '                k = (16 - a) / 16.0f;\n'
                                  '                dxB *= k;')],
 'S1 both': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = WaveBGTitleMasks[(row << 7) + col] >> shift;\n'
              '                m &= 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                m = MAX_ZERO(m);\n'
              '                m = 16 - m;\n'
              '                k = m / 16.0f;\n'),
             ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = WaveBGTitleMasks[((row + 1) << 7) + col] >> shift;\n'
              '                m &= 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                m = MAX_ZERO(m);\n'
              '                m = 16 - m;\n'
              '                k = m / 16.0f;\n')],
 'S1 A': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
           '                m = WaveBGTitleMasks[(row << 7) + col] >> shift;\n'
           '                m &= 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                m = MAX_ZERO(m);\n'
           '                m = 16 - m;\n'
           '                k = m / 16.0f;\n')],
 'S2 both': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                m = MAX_ZERO(m);\n'
              '                m = 16 - m;\n'
              '                k = m / 16.0f;\n'),
             ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                m = MAX_ZERO(m);\n'
              '                m = 16 - m;\n'
              '                k = m / 16.0f;\n')],
 'S2 A': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
           '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                m = MAX_ZERO(m);\n'
           '                m = 16 - m;\n'
           '                k = m / 16.0f;\n')],
 'S3 both': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 16 - MAX_ZERO(15 - m);\n'
              '                k = m / 16.0f;\n'),
             ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 16 - MAX_ZERO(15 - m);\n'
              '                k = m / 16.0f;\n')],
 'S3 A': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
           '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 16 - MAX_ZERO(15 - m);\n'
           '                k = m / 16.0f;\n')],
 'S4 both': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = WaveBGTitleMasks[(row << 7) + col];\n'
              '                m = (m >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'),
             ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = WaveBGTitleMasks[((row + 1) << 7) + col];\n'
              '                m = (m >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n')],
 'S4 A': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
           '                m = WaveBGTitleMasks[(row << 7) + col];\n'
           '                m = (m >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n')],
 'S5 both': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = WaveBGTitleMasks[(row << 7) + col] >> shift;\n'
              '                m &= 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n'),
             ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
              '                m = WaveBGTitleMasks[((row + 1) << 7) + col] >> shift;\n'
              '                m &= 0xF;\n'
              '                m += offset;\n'
              '                m = 15 - m;\n'
              '                k = (16 - MAX_ZERO(m)) / 16.0f;\n')],
 'S5 A': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
           '                m = WaveBGTitleMasks[(row << 7) + col] >> shift;\n'
           '                m &= 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n')],
 'S7 A': [('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
           '                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
           '                m += offset;\n'
           '                m = 15 - m;\n'
           '                m = MAX_ZERO(m);\n'
           '                k = (16 - m) / 16.0f;\n')],
 'slope helper all': [('void WaveBGDrawVariantA(void) {\n',
                       'static inline s32 CellSlope(WaveCell* c, s32 d) {\n'
                       '    return (c[-d].height - c[d].height) >> 1;\n'
                       '}\n'
                       '\n'
                       'void WaveBGDrawVariantA(void) {\n'),
                      ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                       '                dxA = CellSlope(&cell[col], 1);\n'),
                      ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'
                       '                dyA = a;\n',
                       '                dyA = CellSlope(&cell[col], RIPPLE_GRID_W);\n'),
                      ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n',
                       '                dxB = CellSlope(&below[col], 1);\n'),
                      ('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + RIPPLE_GRID_W].height) '
                       '>> 1;\n',
                       '                dyB = CellSlope(&below[col], RIPPLE_GRID_W);\n')],
 'slope helper dyA': [('void WaveBGDrawVariantA(void) {\n',
                       'static inline s32 CellSlope(WaveCell* c, s32 d) {\n'
                       '    return (c[-d].height - c[d].height) >> 1;\n'
                       '}\n'
                       '\n'
                       'void WaveBGDrawVariantA(void) {\n'),
                      ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'
                       '                dyA = a;\n',
                       '                dyA = CellSlope(&cell[col], RIPPLE_GRID_W);\n')],
 'slope helper dy both': [('void WaveBGDrawVariantA(void) {\n',
                           'static inline s32 CellSlope(WaveCell* c, s32 d) {\n'
                           '    return (c[-d].height - c[d].height) >> 1;\n'
                           '}\n'
                           '\n'
                           'void WaveBGDrawVariantA(void) {\n'),
                          ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                           '>> 1;\n'
                           '                dyA = a;\n',
                           '                dyA = CellSlope(&cell[col], RIPPLE_GRID_W);\n'),
                          ('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                           'RIPPLE_GRID_W].height) >> 1;\n',
                           '                dyB = CellSlope(&below[col], RIPPLE_GRID_W);\n')],
 'mask k helper': [('void WaveBGDrawVariantA(void) {\n',
                    'static inline f32 TitleMaskScale(s32 bits, s32 shift, s32 offset) {\n'
                    '    s32 m = ((bits >> shift) & 0xF) + offset;\n'
                    '    return (16 - MAX_ZERO(15 - m)) / 16.0f;\n'
                    '}\n'
                    '\n'
                    'void WaveBGDrawVariantA(void) {\n'),
                   ('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                    '                m += offset;\n'
                    '                m = 15 - m;\n'
                    '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                    '                k = TitleMaskScale(WaveBGTitleMasks[(row << 7) + col], shift, offset);\n'),
                   ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                    '                m += offset;\n'
                    '                m = 15 - m;\n'
                    '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                    '                k = TitleMaskScale(WaveBGTitleMasks[((row + 1) << 7) + col], shift, offset);\n')],
 'mask level helper': [('void WaveBGDrawVariantA(void) {\n',
                        'static inline s32 TitleMaskLevel(s32 bits, s32 shift, s32 offset) {\n'
                        '    s32 m = (bits >> shift) & 0xF;\n'
                        '    m += offset;\n'
                        '    m = 15 - m;\n'
                        '    return 16 - MAX_ZERO(m);\n'
                        '}\n'
                        '\n'
                        'void WaveBGDrawVariantA(void) {\n'),
                       ('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n'
                        '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                        '                k = TitleMaskLevel(WaveBGTitleMasks[(row << 7) + col], shift, offset) / '
                        '16.0f;\n'),
                       ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                        '                m += offset;\n'
                        '                m = 15 - m;\n'
                        '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                        '                k = TitleMaskLevel(WaveBGTitleMasks[((row + 1) << 7) + col], shift, offset) / '
                        '16.0f;\n')],
 'slope all + mask k': [('void WaveBGDrawVariantA(void) {\n',
                         'static inline s32 CellSlope(WaveCell* c, s32 d) {\n'
                         '    return (c[-d].height - c[d].height) >> 1;\n'
                         '}\n'
                         '\n'
                         'void WaveBGDrawVariantA(void) {\n'),
                        ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                         '                dxA = CellSlope(&cell[col], 1);\n'),
                        ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                         '1;\n'
                         '                dyA = a;\n',
                         '                dyA = CellSlope(&cell[col], RIPPLE_GRID_W);\n'),
                        ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n',
                         '                dxB = CellSlope(&below[col], 1);\n'),
                        ('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                         'RIPPLE_GRID_W].height) >> 1;\n',
                         '                dyB = CellSlope(&below[col], RIPPLE_GRID_W);\n'),
                        ('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                         '                m += offset;\n'
                         '                m = 15 - m;\n'
                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                         '                k = TitleMaskScale(WaveBGTitleMasks[(row << 7) + col], shift, offset);\n'),
                        ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                         '                m += offset;\n'
                         '                m = 15 - m;\n'
                         '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                         '                k = TitleMaskScale(WaveBGTitleMasks[((row + 1) << 7) + col], shift, '
                         'offset);\n'),
                        ('void WaveBGDrawVariantA(void) {\n',
                         'static inline f32 TitleMaskScale(s32 bits, s32 shift, s32 offset) {\n'
                         '    s32 m = ((bits >> shift) & 0xF) + offset;\n'
                         '    return (16 - MAX_ZERO(15 - m)) / 16.0f;\n'
                         '}\n'
                         '\n'
                         'void WaveBGDrawVariantA(void) {\n')],
 'slope all + mask level': [('void WaveBGDrawVariantA(void) {\n',
                             'static inline s32 CellSlope(WaveCell* c, s32 d) {\n'
                             '    return (c[-d].height - c[d].height) >> 1;\n'
                             '}\n'
                             '\n'
                             'void WaveBGDrawVariantA(void) {\n'),
                            ('                dxA = (cell[col - 1].height - cell[col + 1].height) >> 1;\n',
                             '                dxA = CellSlope(&cell[col], 1);\n'),
                            ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n'
                             '                dyA = a;\n',
                             '                dyA = CellSlope(&cell[col], RIPPLE_GRID_W);\n'),
                            ('                dxB = (below[col - 1].height - below[col + 1].height) >> 1;\n',
                             '                dxB = CellSlope(&below[col], 1);\n'),
                            ('                dyB = (below[col - RIPPLE_GRID_W].height - below[col + '
                             'RIPPLE_GRID_W].height) >> 1;\n',
                             '                dyB = CellSlope(&below[col], RIPPLE_GRID_W);\n'),
                            ('                m = (WaveBGTitleMasks[(row << 7) + col] >> shift) & 0xF;\n'
                             '                m += offset;\n'
                             '                m = 15 - m;\n'
                             '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                             '                k = TitleMaskLevel(WaveBGTitleMasks[(row << 7) + col], shift, offset) / '
                             '16.0f;\n'),
                            ('                m = (WaveBGTitleMasks[((row + 1) << 7) + col] >> shift) & 0xF;\n'
                             '                m += offset;\n'
                             '                m = 15 - m;\n'
                             '                k = (16 - MAX_ZERO(m)) / 16.0f;\n',
                             '                k = TitleMaskLevel(WaveBGTitleMasks[((row + 1) << 7) + col], shift, '
                             'offset) / 16.0f;\n'),
                            ('void WaveBGDrawVariantA(void) {\n',
                             'static inline s32 TitleMaskLevel(s32 bits, s32 shift, s32 offset) {\n'
                             '    s32 m = (bits >> shift) & 0xF;\n'
                             '    m += offset;\n'
                             '    m = 15 - m;\n'
                             '    return 16 - MAX_ZERO(m);\n'
                             '}\n'
                             '\n'
                             'void WaveBGDrawVariantA(void) {\n')],
 'plain + y s16': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                    '                dyA = a;\n',
                    '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                    '1;\n'),
                   ('    s32 y;\n    s32 offset;', '    s16 y;\n    s32 offset;')],
 'plain + y1 s16': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n'
                     '                dyA = a;\n',
                     '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                     '1;\n'),
                    ('    s32 y1;\n    s32 m;', '    s16 y1;\n    s32 m;')],
 'plain + y y1 s16': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'
                       '                dyA = a;\n',
                       '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                       '1;\n'),
                      ('    s32 y;\n    s32 offset;', '    s16 y;\n    s32 offset;'),
                      ('    s32 y1;\n    s32 m;', '    s16 y1;\n    s32 m;')],
 'plain + x y y1 s16': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
                         '1;\n'
                         '                dyA = a;\n',
                         '                dyA = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                         '>> 1;\n'),
                        ('    s32 x;\n    s32 y;', '    s16 x;\n    s32 y;'),
                        ('    s32 y;\n    s32 offset;', '    s16 y;\n    s32 offset;'),
                        ('    s32 y1;\n    s32 m;', '    s16 y1;\n    s32 m;')],
 'x y y1 s16': [('    s32 x;\n    s32 y;', '    s16 x;\n    s32 y;'),
                ('    s32 y;\n    s32 offset;', '    s16 y;\n    s32 offset;'),
                ('    s32 y1;\n    s32 m;', '    s16 y1;\n    s32 m;')],
 'hxm': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height')],
 'hxp': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height')],
 'hym': [('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height')],
 'hyp': [('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height')],
 'mask': [('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]')],
 'maskB': [('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]')],
 'a16': [('                dyA = a;\n', '                dyA = (s16)(s32)a;\n')],
 'dya16': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
            '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> '
            '1);\n')],
 'm16': [('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
          '                m = 15 - m;\n'
          '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
          '                dxA')],
 'x16': [('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'hxm+hxp': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
             ('cell[col + 1].height', '(s16)(s32)cell[col + 1].height')],
 'hxm+hym': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
             ('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height')],
 'hxm+hyp': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
             ('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height')],
 'hxm+mask': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
              ('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]')],
 'hxm+maskB': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
               ('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]')],
 'hxm+a16': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
             ('                dyA = a;\n', '                dyA = (s16)(s32)a;\n')],
 'hxm+dya16': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
               ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                '>> 1);\n')],
 'hxm+m16': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
             ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
              '                m = 15 - m;\n'
              '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
              '                dxA')],
 'hxm+x16': [('cell[col - 1].height', '(s16)(s32)cell[col - 1].height'),
             ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'hxp+hym': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
             ('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height')],
 'hxp+hyp': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
             ('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height')],
 'hxp+mask': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
              ('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]')],
 'hxp+maskB': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
               ('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]')],
 'hxp+a16': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
             ('                dyA = a;\n', '                dyA = (s16)(s32)a;\n')],
 'hxp+dya16': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
               ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                '>> 1);\n')],
 'hxp+m16': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
             ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
              '                m = 15 - m;\n'
              '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
              '                dxA')],
 'hxp+x16': [('cell[col + 1].height', '(s16)(s32)cell[col + 1].height'),
             ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'hym+hyp': [('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height'),
             ('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height')],
 'hym+mask': [('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height'),
              ('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]')],
 'hym+maskB': [('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height'),
               ('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]')],
 'hym+a16': [('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height'),
             ('                dyA = a;\n', '                dyA = (s16)(s32)a;\n')],
 'hym+m16': [('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height'),
             ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
              '                m = 15 - m;\n'
              '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
              '                dxA')],
 'hym+x16': [('cell[col - RIPPLE_GRID_W].height', '(s16)(s32)cell[col - RIPPLE_GRID_W].height'),
             ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'hyp+mask': [('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height'),
              ('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]')],
 'hyp+maskB': [('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height'),
               ('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]')],
 'hyp+a16': [('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height'),
             ('                dyA = a;\n', '                dyA = (s16)(s32)a;\n')],
 'hyp+m16': [('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height'),
             ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
              '                m = 15 - m;\n'
              '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
              '                dxA')],
 'hyp+x16': [('cell[col + RIPPLE_GRID_W].height', '(s16)(s32)cell[col + RIPPLE_GRID_W].height'),
             ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'mask+maskB': [('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]'),
                ('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]')],
 'mask+a16': [('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]'),
              ('                dyA = a;\n', '                dyA = (s16)(s32)a;\n')],
 'mask+dya16': [('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]'),
                ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                 '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                 '>> 1);\n')],
 'mask+m16': [('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]'),
              ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
               '                m = 15 - m;\n'
               '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
               '                dxA')],
 'mask+x16': [('WaveBGTitleMasks[(row << 7) + col]', '(u8)(s32)WaveBGTitleMasks[(row << 7) + col]'),
              ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'maskB+a16': [('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]'),
               ('                dyA = a;\n', '                dyA = (s16)(s32)a;\n')],
 'maskB+dya16': [('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]'),
                 ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                  '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + '
                  'RIPPLE_GRID_W].height) >> 1);\n')],
 'maskB+m16': [('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]'),
               ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
                '                m = 15 - m;\n'
                '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
                '                dxA')],
 'maskB+x16': [('WaveBGTitleMasks[((row + 1) << 7) + col]', '(u8)(s32)WaveBGTitleMasks[((row + 1) << 7) + col]'),
               ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'a16+dya16': [('                dyA = a;\n', '                dyA = (s16)(s32)a;\n'),
               ('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                '>> 1);\n')],
 'a16+m16': [('                dyA = a;\n', '                dyA = (s16)(s32)a;\n'),
             ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
              '                m = 15 - m;\n'
              '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
              '                dxA')],
 'a16+x16': [('                dyA = a;\n', '                dyA = (s16)(s32)a;\n'),
             ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'dya16+m16': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                '>> 1);\n'),
               ('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
                '                m = 15 - m;\n'
                '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
                '                dxA')],
 'dya16+x16': [('                a = (cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) >> 1;\n',
                '                a = (s16)(s32)((cell[col - RIPPLE_GRID_W].height - cell[col + RIPPLE_GRID_W].height) '
                '>> 1);\n'),
               ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')],
 'm16+x16': [('                m = 15 - m;\n                k = (16 - MAX_ZERO(m)) / 16.0f;\n                dxA',
              '                m = 15 - m;\n'
              '                k = (s16)(s32)(16 - MAX_ZERO(m)) / 16.0f;\n'
              '                dxA'),
             ('                GXPosition3s16(x, 0, y);\n', '                GXPosition3s16((s16)(s32)x, 0, y);\n')]}

TRIED = {'masks global local': "2026-12-04: 231/41 against the source's 159/4; seeded from an earlier agent's scratch file",
 'masks row': "2026-12-04: 105/27 against the source's 159/4; seeded from an earlier agent's scratch file",
 'y16': "2026-12-04: 159/6 against the source's 159/4; seeded from an earlier agent's scratch file",
 'below late': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'row*W': "2026-12-04: 194/6 against the source's 159/4; seeded from an earlier agent's scratch file",
 'ints A only': "2026-12-04: 308/183 against the source's 159/4; seeded from an earlier agent's scratch file",
 'fx no cast': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'fx col': "2026-12-04: 185/31 against the source's 159/4; seeded from an earlier agent's scratch file",
 'fx col<<6': "2026-12-04: 224/35 against the source's 159/4; seeded from an earlier agent's scratch file",
 'x=col<<6': "2026-12-04: 285/138 against the source's 159/4; seeded from an earlier agent's scratch file",
 'x=col*64': "2026-12-04: 285/138 against the source's 159/4; seeded from an earlier agent's scratch file",
 'x first': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'x incr first': "2026-12-04: 159/7 against the source's 159/4; seeded from an earlier agent's scratch file",
 'x=0 before': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'x=0 before GXBegin': "2026-12-04: 194/8 against the source's 159/4; seeded from an earlier agent's scratch file",
 'offset shift i row col x y y1': "2026-12-04: 155/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'offset i shift row col x y y1': "2026-12-04: 155/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'offset i row shift col x y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'offset i row col shift x y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'offset i row col x shift y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'offset i row col x y shift y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'offset i row col x y y1 shift': "2026-12-04: 192/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift offset i row col x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i offset shift row col x y y1': "2026-12-04: 155/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i offset row shift col x y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i offset row col shift x y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i offset row col x shift y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i offset row col x y shift y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i offset row col x y y1 shift': "2026-12-04: 192/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift i offset row col x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i shift offset row col x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row offset shift col x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row offset col shift x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row offset col x shift y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row offset col x y shift y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row offset col x y y1 shift': "2026-12-04: 194/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift i row offset col x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i shift row offset col x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row shift offset col x y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col offset shift x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col offset x shift y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col offset x y shift y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col offset x y y1 shift': "2026-12-04: 194/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift i row col offset x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i shift row col offset x y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row shift col offset x y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col shift offset x y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x offset shift y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x offset y shift y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x offset y y1 shift': "2026-12-04: 194/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift i row col x offset y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i shift row col x offset y y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row shift col x offset y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col shift x offset y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x shift offset y y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x y offset shift y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x y offset y1 shift': "2026-12-04: 194/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift i row col x y offset y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i shift row col x y offset y1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row shift col x y offset y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col shift x y offset y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x shift y offset y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x y shift offset y1': "2026-12-04: 157/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x y y1 offset shift': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift i row col x y y1 offset': "2026-12-04: 194/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i shift row col x y y1 offset': "2026-12-04: 194/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row shift col x y y1 offset': "2026-12-04: 192/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col shift x y y1 offset': "2026-12-04: 192/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x shift y y1 offset': "2026-12-04: 192/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'i row col x y shift y1 offset': "2026-12-04: 192/4 against the source's 159/4; seeded from an earlier agent's "
                                  'scratch file',
 'shift first': "2026-12-04: 159/6 against the source's 159/4; seeded from an earlier agent's scratch file",
 'shift first 1': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'shift first 2': "2026-12-04: 159/6 against the source's 159/4; seeded from an earlier agent's scratch file",
 'masks 2nd row+W': "2026-12-04: 162/13 against the source's 159/4; seeded from an earlier agent's scratch file",
 'masks col first': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'm 15-offset': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'clamp split A': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'clamp split both': "2026-12-04: 159/4 against the source's 159/4; seeded from an earlier agent's scratch file",
 'rs1': "2026-12-04: 49/6 against the source's 159/4; seeded from an earlier agent's scratch file",
 'rs1b': "2026-12-04: 59/6 against the source's 159/4; seeded from an earlier agent's scratch file",
 'rs2': "2026-12-04: 54/6 against the source's 159/4; seeded from an earlier agent's scratch file",
 'rs3': "2026-12-05: 24/6 against the source's 13/0",
 'h_first': "2026-12-04: 286/135 against the source's 159/4; seeded from an earlier agent's scratch file",
 'h_first_nodecl': "2026-12-04: 286/135 against the source's 159/4; seeded from an earlier agent's scratch file",
 'fx_after_dy': "2026-12-04: 53/10 against the source's 159/4; seeded from an earlier agent's scratch file",
 'dyA plain': "2026-12-07: 155/4 against the source's 11/0",
 'dyA via m': "2026-12-07: 11/0 against the source's 11/0",
 'dyA = a = chain': "2026-12-05: 13/0 against the source's 13/0",
 'hx in m, hy in a, before fx': "2026-12-05: 19/0 against the source's 13/0",
 'mask in one expression': "2026-12-05: 14/0 against the source's 13/0",
 'ABS in place': "2026-12-05: 17/0 against the source's 13/0",
 'y1 shift offset decl': "2026-12-05: 23/0 against the source's 13/0",
 'fx inline in texcoords': "2026-12-05: did not compile against the source's 13/0",
 'hx hy ints with (void) reads (diagnosis)': "2026-12-05: 19/0 against the source's 13/0; fakematch",
 'dyA via u': "2026-12-07: 155/4 against the source's 11/0",
 'dyA via t': "2026-12-07: 155/4 against the source's 11/0",
 'dyA via new dy after a': "2026-12-06: 282/135 against the source's 13/0",
 'dyA via new dy after m': "2026-12-06: 282/135 against the source's 13/0",
 'dyA via new dy after t': "2026-12-06: 282/135 against the source's 13/0",
 'dyA via new dy after y1': "2026-12-06: 282/135 against the source's 13/0",
 'dyA via new dy after offset': "2026-12-06: 282/135 against the source's 13/0",
 'dyA via block dy': "2026-12-06: did not compile against the source's 13/0",
 'm 15-offset-m': "2026-12-06: 246/51 against the source's 13/0",
 'm 15-m-offset': "2026-12-06: 14/2 against the source's 13/0",
 'm offset+m': "2026-12-06: 14/0 against the source's 13/0",
 'm += offset': "2026-12-06: 13/0 against the source's 13/0",
 'dyB via a': "2026-12-06: 125/2 against the source's 13/0",
 'dxA via a too': "2026-12-06: 24/0 against the source's 13/0",
 'dxB via a': "2026-12-06: 144/6 against the source's 13/0",
 'dyB dxB via a': "2026-12-06: 144/10 against the source's 13/0",
 'dyB via m': "2026-12-06: 125/2 against the source's 13/0",
 'dxA via m': "2026-12-07: 25/0 against the source's 11/0",
 'dyA a cast f32': "2026-12-06: 13/0 against the source's 13/0",
 'y y1 s16 (today)': "2026-12-06: 144/8 against the source's 13/0",
 'y s16': "2026-12-06: 95/4 against the source's 13/0",
 'y1 s16': "2026-12-06: 158/5 against the source's 13/0",
 'x s16': "2026-12-06: 109/52 against the source's 13/0",
 'masks ptr local before loop': "2026-12-06: 140/39 against the source's 13/0",
 'hx hy both rows, assign then *=k': "2026-12-06: 282/135 against the source's 13/0",
 'hx hy both rows, * k': "2026-12-06: 317/191 against the source's 13/0",
 'hx hy both rows after t, assign': "2026-12-06: 282/135 against the source's 13/0",
 'hx hy both rows after t, * k': "2026-12-06: 317/191 against the source's 13/0",
 'hy only both rows': "2026-12-06: 282/135 against the source's 13/0",
 'dyA via u, alpha A via u': "2026-12-06: 13/0 against the source's 13/0",
 'dyA via u, alpha both via u': "2026-12-06: 48/36 against the source's 13/0",
 'dyA via a, alpha both via u': "2026-12-06: 48/36 against the source's 13/0",
 'dyA via a, alpha A via u': "2026-12-06: 13/0 against the source's 13/0",
 'dyA via t, alpha A via t': "2026-12-06: 21/0 against the source's 13/0",
 'dyA via t, alpha both via t': "2026-12-06: 56/36 against the source's 13/0",
 'dyA via a, alpha both via t': "2026-12-06: 56/36 against the source's 13/0",
 'dyA via a, alpha A via t': "2026-12-06: 21/0 against the source's 13/0",
 'dyA via u, alpha via t both': "2026-12-06: 172/38 against the source's 13/0",
 'dyA via t, alpha via u both': "2026-12-06: 172/38 against the source's 13/0",
 'dyA = a * k': "2026-12-07: 30/6 against the source's 11/0",
 'dyA = k * a': "2026-12-07: 30/6 against the source's 11/0",
 'dyA = a after m': "2026-12-07: 11/0 against the source's 11/0",
 'dyA = a before k': "2026-12-07: 11/0 against the source's 11/0",
 'dyA = a after k': "2026-12-07: 30/6 against the source's 11/0",
 'k float int': "2026-12-07: 11/0 against the source's 11/0",
 'dxA via u': "2026-12-07: 11/0 against the source's 11/0",
 'mask pluseq/sum': "2026-12-07: 13/0 against the source's 11/0",
 'mask pluseq/one': "2026-12-07: 13/0 against the source's 11/0",
 'mask pluseq/minus': "2026-12-07: 13/2 against the source's 11/0",
 'mask sum/pluseq': "2026-12-07: 12/0 against the source's 11/0",
 'mask sum/sum': "2026-12-07: 14/0 against the source's 11/0",
 'mask sum/one': "2026-12-07: 14/0 against the source's 11/0",
 'mask sum/minus': "2026-12-07: 14/2 against the source's 11/0",
 'mask summz/summz': "2026-12-07: 14/0 against the source's 11/0",
 'mask one/pluseq': "2026-12-07: 12/0 against the source's 11/0",
 'mask one/sum': "2026-12-07: 14/0 against the source's 11/0",
 'mask one/one': "2026-12-07: 14/0 against the source's 11/0",
 'mask one/minus': "2026-12-07: 14/2 against the source's 11/0",
 'mask minus/pluseq': "2026-12-07: 12/2 against the source's 11/0",
 'mask minus/sum': "2026-12-07: 14/2 against the source's 11/0",
 'mask minus/one': "2026-12-07: 14/2 against the source's 11/0",
 'mask minus/minus': "2026-12-07: 14/4 against the source's 11/0",
 'k first A (a)': "2026-12-10: 180/59 against the source's 11/0",
 'k first A plain': "2026-12-10: 180/59 against the source's 11/0",
 'k first both plain': "2026-12-10: 243/104 against the source's 11/0",
 'k first both (a)': "2026-12-10: 243/104 against the source's 11/0",
 'k first, slopes scaled inline A': "2026-12-10: 180/59 against the source's 11/0",
 'k first, slopes scaled inline both': "2026-12-10: 248/104 against the source's 11/0",
 'mask before slopes, k after (a)': "2026-12-10: 90/34 against the source's 11/0",
 'm = MAX_ZERO(m)': "2026-12-10: 11/0 against the source's 11/0",
 'm = 16 - MAX_ZERO(m)': "2026-12-10: 11/0 against the source's 11/0",
 'k = int then /=': "2026-12-10: 80/9 against the source's 11/0",
 'k cast /16': "2026-12-10: 11/0 against the source's 11/0",
 'k * (1/16)': "2026-12-10: 13/0 against the source's 11/0",
 'a = MAX_ZERO(m) (alpha var)': "2026-12-10: 11/0 against the source's 11/0",
 'S1 both': "2026-12-10: 128/4 against the source's 11/0",
 'S1 A': "2026-12-10: 11/0 against the source's 11/0",
 'S2 both': "2026-12-10: 128/4 against the source's 11/0",
 'S2 A': "2026-12-10: 11/0 against the source's 11/0",
 'S3 both': "2026-12-10: 11/0 against the source's 11/0",
 'S3 A': "2026-12-10: 11/0 against the source's 11/0",
 'S4 both': "2026-12-10: 19/0 against the source's 11/0",
 'S4 A': "2026-12-10: 12/0 against the source's 11/0",
 'S5 both': "2026-12-10: 11/0 against the source's 11/0",
 'S5 A': "2026-12-10: 11/0 against the source's 11/0",
 'S7 A': "2026-12-10: 11/0 against the source's 11/0",
 'slope helper all': "2026-12-10: 328/191 against the source's 11/0",
 'slope helper dyA': "2026-12-10: 329/190 against the source's 11/0",
 'slope helper dy both': "2026-12-10: 376/239 against the source's 11/0",
 'mask k helper': "2026-12-10: 189/171 against the source's 11/0",
 'mask level helper': "2026-12-10: 186/167 against the source's 11/0",
 'slope all + mask k': "2026-12-10: 306/183 against the source's 11/0",
 'slope all + mask level': "2026-12-10: 306/179 against the source's 11/0",
 'plain + y s16': "2026-12-10: 156/7 against the source's 11/0",
 'plain + y1 s16': "2026-12-10: 156/3 against the source's 11/0",
 'plain + y y1 s16': "2026-12-10: 157/6 against the source's 11/0",
 'plain + x y y1 s16': "2026-12-10: 187/60 against the source's 11/0",
 'x y y1 s16': "2026-12-10: 187/60 against the source's 11/0",
 'hxm': "2026-12-10: 150/86 against the source's 11/0; fakematch",
 'hxp': "2026-12-10: 148/82 against the source's 11/0; fakematch",
 'hym': "2026-12-10: 148/93 against the source's 11/0; fakematch",
 'hyp': "2026-12-10: 146/89 against the source's 11/0; fakematch",
 'mask': "2026-12-10: 146/86 against the source's 11/0; fakematch",
 'maskB': "2026-12-10: 115/30 against the source's 11/0; fakematch",
 'a16': "2026-12-10: 130/78 against the source's 11/0; fakematch",
 'dya16': "2026-12-10: 233/82 against the source's 11/0; fakematch",
 'm16': "2026-12-10: 140/87 against the source's 11/0; fakematch",
 'x16': "2026-12-10: 11/0 against the source's 11/0; fakematch",
 'hxm+hxp': "2026-12-10: 124/73 against the source's 11/0; fakematch",
 'hxm+hym': "2026-12-10: 150/104 against the source's 11/0; fakematch",
 'hxm+hyp': "2026-12-10: 150/102 against the source's 11/0; fakematch",
 'hxm+mask': "2026-12-10: 156/107 against the source's 11/0; fakematch",
 'hxm+maskB': "2026-12-10: 153/88 against the source's 11/0; fakematch",
 'hxm+a16': "2026-12-10: 156/90 against the source's 11/0; fakematch",
 'hxm+dya16': "2026-12-10: 260/90 against the source's 11/0; fakematch",
 'hxm+m16': "2026-12-10: 172/93 against the source's 11/0; fakematch",
 'hxm+x16': "2026-12-10: 150/86 against the source's 11/0; fakematch",
 'hxp+hym': "2026-12-10: 150/100 against the source's 11/0; fakematch",
 'hxp+hyp': "2026-12-10: 150/98 against the source's 11/0; fakematch",
 'hxp+mask': "2026-12-10: 154/101 against the source's 11/0; fakematch",
 'hxp+maskB': "2026-12-10: 151/84 against the source's 11/0; fakematch",
 'hxp+a16': "2026-12-10: 154/86 against the source's 11/0; fakematch",
 'hxp+dya16': "2026-12-10: 260/86 against the source's 11/0; fakematch",
 'hxp+m16': "2026-12-10: 170/89 against the source's 11/0; fakematch",
 'hxp+x16': "2026-12-10: 148/82 against the source's 11/0; fakematch",
 'hym+hyp': "2026-12-10: 149/91 against the source's 11/0; fakematch",
 'hym+mask': "2026-12-10: 150/102 against the source's 11/0; fakematch",
 'hym+maskB': "2026-12-10: 151/95 against the source's 11/0; fakematch",
 'hym+a16': "2026-12-10: 148/93 against the source's 11/0; fakematch",
 'hym+m16': "2026-12-10: 148/91 against the source's 11/0; fakematch",
 'hym+x16': "2026-12-10: 148/93 against the source's 11/0; fakematch",
 'hyp+mask': "2026-12-10: 151/101 against the source's 11/0; fakematch",
 'hyp+maskB': "2026-12-10: 149/91 against the source's 11/0; fakematch",
 'hyp+a16': "2026-12-10: 146/89 against the source's 11/0; fakematch",
 'hyp+m16': "2026-12-10: 146/87 against the source's 11/0; fakematch",
 'hyp+x16': "2026-12-10: 146/89 against the source's 11/0; fakematch",
 'mask+maskB': "2026-12-10: 149/88 against the source's 11/0; fakematch",
 'mask+a16': "2026-12-10: 151/92 against the source's 11/0; fakematch",
 'mask+dya16': "2026-12-10: 142/92 against the source's 11/0; fakematch",
 'mask+m16': "2026-12-10: 149/95 against the source's 11/0; fakematch",
 'mask+x16': "2026-12-10: 146/86 against the source's 11/0; fakematch",
 'maskB+a16': "2026-12-10: 133/80 against the source's 11/0; fakematch",
 'maskB+dya16': "2026-12-10: 233/84 against the source's 11/0; fakematch",
 'maskB+m16': "2026-12-10: 143/89 against the source's 11/0; fakematch",
 'maskB+x16': "2026-12-10: 115/30 against the source's 11/0; fakematch",
 'a16+dya16': "2026-12-10: 240/91 against the source's 11/0; fakematch",
 'a16+m16': "2026-12-10: 144/89 against the source's 11/0; fakematch",
 'a16+x16': "2026-12-10: 130/78 against the source's 11/0; fakematch",
 'dya16+m16': "2026-12-10: 241/94 against the source's 11/0; fakematch",
 'dya16+x16': "2026-12-10: 233/82 against the source's 11/0; fakematch",
 'm16+x16': "2026-12-10: 140/87 against the source's 11/0; fakematch"}
