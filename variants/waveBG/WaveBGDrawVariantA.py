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
                                               '                GXPosition3s16(x, 0, y);\n')]}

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
 'dyA plain': "2026-12-05: 155/4 against the source's 13/0",
 'dyA via m': "2026-12-05: 13/0 against the source's 13/0",
 'dyA = a = chain': "2026-12-05: 13/0 against the source's 13/0",
 'hx in m, hy in a, before fx': "2026-12-05: 19/0 against the source's 13/0",
 'mask in one expression': "2026-12-05: 14/0 against the source's 13/0",
 'ABS in place': "2026-12-05: 17/0 against the source's 13/0",
 'y1 shift offset decl': "2026-12-05: 23/0 against the source's 13/0",
 'fx inline in texcoords': "2026-12-05: did not compile against the source's 13/0",
 'hx hy ints with (void) reads (diagnosis)': "2026-12-05: 19/0 against the source's 13/0; fakematch"}
