# Spellings tried on wrWeather:DrawSunLensFlare, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'inner dist outer scl,alpha': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* scl;\n    u8 alpha;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n        f32* dist;\n')],
 'inner dist,scl outer alpha': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    u8 alpha;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                                 '        f32* dist;\n'
                                 '        f32* scl;\n')],
 'inner dist,scl,alpha': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', ''),
                          ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                           '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                           '        f32* dist;\n'
                           '        f32* scl;\n'
                           '        u8 alpha;\n')],
 'inner dist,alpha outer scl': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* scl;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                                 '        f32* dist;\n'
                                 '        u8 alpha;\n')],
 'inner dist,alpha,scl': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', ''),
                          ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                           '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                           '        f32* dist;\n'
                           '        u8 alpha;\n'
                           '        f32* scl;\n')],
 'inner scl outer dist,alpha': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* dist;\n    u8 alpha;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n        f32* scl;\n')],
 'inner scl,dist outer alpha': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    u8 alpha;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                                 '        f32* scl;\n'
                                 '        f32* dist;\n')],
 'inner scl,dist,alpha': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', ''),
                          ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                           '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                           '        f32* scl;\n'
                           '        f32* dist;\n'
                           '        u8 alpha;\n')],
 'inner scl,alpha outer dist': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* dist;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                                 '        f32* scl;\n'
                                 '        u8 alpha;\n')],
 'inner scl,alpha,dist': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', ''),
                          ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                           '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                           '        f32* scl;\n'
                           '        u8 alpha;\n'
                           '        f32* dist;\n')],
 'inner alpha outer dist,scl': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* dist;\n    f32* scl;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n        u8 alpha;\n')],
 'inner alpha,dist outer scl': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* scl;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                                 '        u8 alpha;\n'
                                 '        f32* dist;\n')],
 'inner alpha,dist,scl': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', ''),
                          ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                           '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                           '        u8 alpha;\n'
                           '        f32* dist;\n'
                           '        f32* scl;\n')],
 'inner alpha,scl outer dist': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* dist;\n'),
                                ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                                 '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                                 '        u8 alpha;\n'
                                 '        f32* scl;\n')],
 'inner alpha,scl,dist': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', ''),
                          ('    if (SunVisible[PlayerWindowToRender] != 0) {\n',
                           '    if (SunVisible[PlayerWindowToRender] != 0) {\n'
                           '        u8 alpha;\n'
                           '        f32* scl;\n'
                           '        f32* dist;\n')],
 'step scl++, dist++, i++': [('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; scl++, dist++, i++) {')],
 'step i++, scl++, dist++': [('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; i++, scl++, dist++) {')],
 'step dist++, i++, scl++': [('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; dist++, i++, scl++) {')],
 'step scl++, i++, dist++': [('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; scl++, i++, dist++) {')],
 'color both': [('    u8 alpha;\n', '    u8 alpha;\n    GXColor* color;\n'),
                ('        scl = SunFlareScales;\n', '        scl = SunFlareScales;\n        color = SunFlareColors;\n'),
                ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; dist++, scl++, color++, i++) {'),
                ('            SunFlareColors[i].a = alpha;\n', '            color->a = alpha;\n'),
                ('        for (i = 0; i < 6; i++) {\n            GXLoadTexObj',
                 '        color = SunFlareColors;\n'
                 '        for (i = 0; i < 6; color++, i++) {\n'
                 '            GXLoadTexObj'),
                ('GXColor4u8(SunFlareColors[i].r, SunFlareColors[i].g, SunFlareColors[i].b, SunFlareColors[i].a);',
                 'GXColor4u8(color->r, color->g, color->b, color->a);')],
 'color loop2 indexed ptr': [('    u8 alpha;\n', '    u8 alpha;\n    GXColor* color;\n'),
                             ('            GXLoadTexObj',
                              '            color = &SunFlareColors[i];\n            GXLoadTexObj'),
                             ('GXColor4u8(SunFlareColors[i].r, SunFlareColors[i].g, SunFlareColors[i].b, '
                              'SunFlareColors[i].a);',
                              'GXColor4u8(color->r, color->g, color->b, color->a);')],
 'dist++ scl++ alphaexpr': [('        alpha = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));\n', ''),
                            ('SunFlareColors[i].a = alpha;',
                             'SunFlareColors[i].a = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));'),
                            ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; dist++, scl++, i++) {')],
 'dist++ scl[i] alphavar': [('        scl = SunFlareScales;\n', ''),
                            ('            MTXScale(scale, *scl, *scl, 1.0f);\n',
                             '            MTXScale(scale, SunFlareScales[i], SunFlareScales[i], 1.0f);\n'),
                            ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; dist++, i++) {')],
 'dist++ scl[i] alphaexpr': [('        scl = SunFlareScales;\n', ''),
                             ('            MTXScale(scale, *scl, *scl, 1.0f);\n',
                              '            MTXScale(scale, SunFlareScales[i], SunFlareScales[i], 1.0f);\n'),
                             ('        alpha = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));\n', ''),
                             ('SunFlareColors[i].a = alpha;',
                              'SunFlareColors[i].a = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));'),
                             ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; dist++, i++) {')],
 'dist[i] scl++ alphavar': [('        dist = SunFlareDists;\n', ''),
                            ('            MTXTrans(trans, sunScreen.x + toCenter.x * *dist, sunScreen.y + toCenter.y * '
                             '*dist, 0.0f);\n',
                             '            MTXTrans(trans, sunScreen.x + toCenter.x * SunFlareDists[i], sunScreen.y + '
                             'toCenter.y * SunFlareDists[i], 0.0f);\n'),
                            ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; scl++, i++) {')],
 'dist[i] scl++ alphaexpr': [('        dist = SunFlareDists;\n', ''),
                             ('            MTXTrans(trans, sunScreen.x + toCenter.x * *dist, sunScreen.y + toCenter.y '
                              '* *dist, 0.0f);\n',
                              '            MTXTrans(trans, sunScreen.x + toCenter.x * SunFlareDists[i], sunScreen.y + '
                              'toCenter.y * SunFlareDists[i], 0.0f);\n'),
                             ('        alpha = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));\n', ''),
                             ('SunFlareColors[i].a = alpha;',
                              'SunFlareColors[i].a = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));'),
                             ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; scl++, i++) {')],
 'dist[i] scl[i] alphavar': [('        dist = SunFlareDists;\n', ''),
                             ('            MTXTrans(trans, sunScreen.x + toCenter.x * *dist, sunScreen.y + toCenter.y '
                              '* *dist, 0.0f);\n',
                              '            MTXTrans(trans, sunScreen.x + toCenter.x * SunFlareDists[i], sunScreen.y + '
                              'toCenter.y * SunFlareDists[i], 0.0f);\n'),
                             ('        scl = SunFlareScales;\n', ''),
                             ('            MTXScale(scale, *scl, *scl, 1.0f);\n',
                              '            MTXScale(scale, SunFlareScales[i], SunFlareScales[i], 1.0f);\n'),
                             ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; i++) {')],
 'dist[i] scl[i] alphaexpr': [('        dist = SunFlareDists;\n', ''),
                              ('            MTXTrans(trans, sunScreen.x + toCenter.x * *dist, sunScreen.y + toCenter.y '
                               '* *dist, 0.0f);\n',
                               '            MTXTrans(trans, sunScreen.x + toCenter.x * SunFlareDists[i], sunScreen.y + '
                               'toCenter.y * SunFlareDists[i], 0.0f);\n'),
                              ('        scl = SunFlareScales;\n', ''),
                              ('            MTXScale(scale, *scl, *scl, 1.0f);\n',
                               '            MTXScale(scale, SunFlareScales[i], SunFlareScales[i], 1.0f);\n'),
                              ('        alpha = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));\n', ''),
                              ('SunFlareColors[i].a = alpha;',
                               'SunFlareColors[i].a = 0.5f + (dot * (dot * (dot * (255.0f * dot * dot))));'),
                              ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (i = 0; i < 6; i++) {')],
 'i s32': [('    int i;\n    int w;\n', '    s32 i;\n    int w;\n')],
 'i u32': [('    int i;\n    int w;\n', '    u32 i;\n    int w;\n')],
 'i s16': [('    int i;\n    int w;\n', '    s16 i;\n    int w;\n')],
 'i u16': [('    int i;\n    int w;\n', '    u16 i;\n    int w;\n')],
 'i u8': [('    int i;\n    int w;\n', '    u8 i;\n    int w;\n')],
 'i s8': [('    int i;\n    int w;\n', '    s8 i;\n    int w;\n')],
 'i unsigned int': [('    int i;\n    int w;\n', '    unsigned int i;\n    int w;\n')],
 'j loop1': [('    int w;\n', '    int w;\n    int j;\n'),
             ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (j = 0; j < 6; dist++, scl++, j++) {'),
             ('GXLoadPosMtxImm(mtx, GXPosMtxIds[i]);', 'GXLoadPosMtxImm(mtx, GXPosMtxIds[j]);'),
             ('SunFlareColors[i].a = alpha;', 'SunFlareColors[j].a = alpha;')],
 'j loop1 first': [('    int i;\n', '    int j;\n    int i;\n'),
                   ('for (i = 0; i < 6; dist++, scl++, i++) {', 'for (j = 0; j < 6; dist++, scl++, j++) {'),
                   ('GXLoadPosMtxImm(mtx, GXPosMtxIds[i]);', 'GXLoadPosMtxImm(mtx, GXPosMtxIds[j]);'),
                   ('SunFlareColors[i].a = alpha;', 'SunFlareColors[j].a = alpha;')],
 'l1 color top padTrue': [('    f32* dist;\n', '    GXColor* color;\n    f32* dist;\n'),
                          ('            SunFlareColors[i].a = alpha;\n',
                           '            color = &SunFlareColors[i];\n            color->a = alpha;\n')],
 'l1 color top padFalse': [('    PAD_STACK(4);\n', ''),
                           ('    f32* dist;\n', '    GXColor* color;\n    f32* dist;\n'),
                           ('            SunFlareColors[i].a = alpha;\n',
                            '            color = &SunFlareColors[i];\n            color->a = alpha;\n')],
 'l1 color afterscl padTrue': [('    u8 alpha;\n', '    u8 alpha;\n    GXColor* color;\n'),
                               ('            SunFlareColors[i].a = alpha;\n',
                                '            color = &SunFlareColors[i];\n            color->a = alpha;\n')],
 'l1 color afterscl padFalse': [('    PAD_STACK(4);\n', ''),
                                ('    u8 alpha;\n', '    u8 alpha;\n    GXColor* color;\n'),
                                ('            SunFlareColors[i].a = alpha;\n',
                                 '            color = &SunFlareColors[i];\n            color->a = alpha;\n')],
 'l1 color afteri padTrue': [('    int w;\n', '    int w;\n    GXColor* color;\n'),
                             ('            SunFlareColors[i].a = alpha;\n',
                              '            color = &SunFlareColors[i];\n            color->a = alpha;\n')],
 'l1 color afteri padFalse': [('    PAD_STACK(4);\n', ''),
                              ('    int w;\n', '    int w;\n    GXColor* color;\n'),
                              ('            SunFlareColors[i].a = alpha;\n',
                               '            color = &SunFlareColors[i];\n            color->a = alpha;\n')],
 'f32 alpha': [('    u8 alpha;\n', '    f32 alpha;\n')],
 'f32 alpha cast': [('    u8 alpha;\n', '    f32 alpha;\n'),
                    ('SunFlareColors[i].a = alpha;', 'SunFlareColors[i].a = (u8)alpha;')],
 'u32 alpha': [('    u8 alpha;\n', '    u32 alpha;\n')],
 'f32 alpha top': [('    u8 alpha;\n', ''), ('    f32 dot;\n', '    f32 dot;\n    f32 alpha;\n')],
 'id both loops': [('    u8 alpha;\n    int i;\n', '    u8 alpha;\n    u32* id;\n    int i;\n'),
                   ('        dist = SunFlareDists;\n        scl = SunFlareScales;\n',
                    '        dist = SunFlareDists;\n        scl = SunFlareScales;\n        id = GXPosMtxIds;\n'),
                   ('        for (i = 0; i < 6; dist++, scl++, i++) {\n',
                    '        for (i = 0; i < 6; dist++, scl++, id++, i++) {\n'),
                   ('            GXLoadPosMtxImm(mtx, GXPosMtxIds[i]);\n', '            GXLoadPosMtxImm(mtx, *id);\n'),
                   ('        for (i = 0; i < 6; i++) {\n            GXLoadTexObj',
                    '        id = GXPosMtxIds;\n        for (i = 0; i < 6; id++, i++) {\n            GXLoadTexObj'),
                   ('            GXSetCurrentMtx(GXPosMtxIds[i]);\n', '            GXSetCurrentMtx(*id);\n')],
 'id+color loop1': [('    u8 alpha;\n    int i;\n', '    u8 alpha;\n    GXColor* color;\n    u32* id;\n    int i;\n'),
                    ('        dist = SunFlareDists;\n        scl = SunFlareScales;\n',
                     '        dist = SunFlareDists;\n'
                     '        scl = SunFlareScales;\n'
                     '        id = GXPosMtxIds;\n'
                     '        color = SunFlareColors;\n'),
                    ('        for (i = 0; i < 6; dist++, scl++, i++) {\n',
                     '        for (i = 0; i < 6; dist++, scl++, id++, color++, i++) {\n'),
                    ('            GXLoadPosMtxImm(mtx, GXPosMtxIds[i]);\n', '            GXLoadPosMtxImm(mtx, *id);\n'),
                    ('            SunFlareColors[i].a = alpha;\n', '            color->a = alpha;\n'),
                    ('        for (i = 0; i < 6; i++) {\n            GXLoadTexObj',
                     '        id = GXPosMtxIds;\n        for (i = 0; i < 6; id++, i++) {\n            GXLoadTexObj'),
                    ('            GXSetCurrentMtx(GXPosMtxIds[i]);\n', '            GXSetCurrentMtx(*id);\n')],
 'id loop1 only': [('    u8 alpha;\n    int i;\n', '    u8 alpha;\n    u32* id;\n    int i;\n'),
                   ('        dist = SunFlareDists;\n        scl = SunFlareScales;\n',
                    '        dist = SunFlareDists;\n        scl = SunFlareScales;\n        id = GXPosMtxIds;\n'),
                   ('        for (i = 0; i < 6; dist++, scl++, i++) {\n',
                    '        for (i = 0; i < 6; dist++, scl++, id++, i++) {\n'),
                   ('            GXLoadPosMtxImm(mtx, GXPosMtxIds[i]);\n', '            GXLoadPosMtxImm(mtx, *id);\n')],
 'color loop1 only': [('    u8 alpha;\n    int i;\n', '    u8 alpha;\n    GXColor* color;\n    int i;\n'),
                      ('        dist = SunFlareDists;\n        scl = SunFlareScales;\n',
                       '        dist = SunFlareDists;\n'
                       '        scl = SunFlareScales;\n'
                       '        color = SunFlareColors;\n'),
                      ('        for (i = 0; i < 6; dist++, scl++, i++) {\n',
                       '        for (i = 0; i < 6; dist++, scl++, color++, i++) {\n'),
                      ('            SunFlareColors[i].a = alpha;\n', '            color->a = alpha;\n')],
 'alpha before dist': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n',
                        '    u8 alpha;\n    f32* dist;\n    f32* scl;\n')],
 'alpha before vp': [('    f32* dist;\n    f32* scl;\n    u8 alpha;\n', '    f32* dist;\n    f32* scl;\n'),
                     ('    WindowViewport* vp;\n', '    u8 alpha;\n    WindowViewport* vp;\n')]}

TRIED = {'inner dist outer scl,alpha': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner dist,scl outer alpha': "2026-12-04: 21/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner dist,scl,alpha': "2026-12-04: 21/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'inner dist,alpha outer scl': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner dist,alpha,scl': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'inner scl outer dist,alpha': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner scl,dist outer alpha': "2026-12-04: 21/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner scl,dist,alpha': "2026-12-04: 21/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'inner scl,alpha outer dist': "2026-12-04: 21/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner scl,alpha,dist': "2026-12-04: 21/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'inner alpha outer dist,scl': "2026-12-04: 21/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner alpha,dist outer scl': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner alpha,dist,scl': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'inner alpha,scl outer dist': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'inner alpha,scl,dist': "2026-12-04: 24/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'step scl++, dist++, i++': "2026-12-04: 14/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'step i++, scl++, dist++': "2026-12-04: 13/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'step dist++, i++, scl++': "2026-12-04: 15/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'step scl++, i++, dist++': "2026-12-04: 15/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'color both': "2026-12-04: 78/28 against the source's 17/0; seeded from an earlier agent's scratch file",
 'color loop2 indexed ptr': "2026-12-04: 107/98 against the source's 17/0; seeded from an earlier agent's scratch file",
 'dist++ scl++ alphaexpr': "2026-12-04: 104/94 against the source's 17/0; seeded from an earlier agent's scratch file",
 'dist++ scl[i] alphavar': "2026-12-04: 108/103 against the source's 17/0; seeded from an earlier agent's scratch file",
 'dist++ scl[i] alphaexpr': "2026-12-04: 106/96 against the source's 17/0; seeded from an earlier agent's scratch file",
 'dist[i] scl++ alphavar': "2026-12-04: 108/105 against the source's 17/0; seeded from an earlier agent's scratch file",
 'dist[i] scl++ alphaexpr': "2026-12-04: 105/98 against the source's 17/0; seeded from an earlier agent's scratch file",
 'dist[i] scl[i] alphavar': "2026-12-04: 107/98 against the source's 17/0; seeded from an earlier agent's scratch file",
 'dist[i] scl[i] alphaexpr': "2026-12-04: 114/119 against the source's 17/0; seeded from an earlier agent's scratch "
                             'file',
 'i s32': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'i u32': "2026-12-04: 19/2 against the source's 17/0; seeded from an earlier agent's scratch file",
 'i s16': "2026-12-04: 46/36 against the source's 17/0; seeded from an earlier agent's scratch file",
 'i u16': "2026-12-04: 46/36 against the source's 17/0; seeded from an earlier agent's scratch file",
 'i u8': "2026-12-04: 46/36 against the source's 17/0; seeded from an earlier agent's scratch file",
 'i s8': "2026-12-04: 46/36 against the source's 17/0; seeded from an earlier agent's scratch file",
 'i unsigned int': "2026-12-04: 19/2 against the source's 17/0; seeded from an earlier agent's scratch file",
 'j loop1': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'j loop1 first': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'l1 color top padTrue': "2026-12-04: 103/94 against the source's 17/0; seeded from an earlier agent's scratch file",
 'l1 color top padFalse': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'l1 color afterscl padTrue': "2026-12-04: 103/94 against the source's 17/0; seeded from an earlier agent's scratch "
                              'file',
 'l1 color afterscl padFalse': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch "
                               'file',
 'l1 color afteri padTrue': "2026-12-04: 103/94 against the source's 17/0; seeded from an earlier agent's scratch file",
 'l1 color afteri padFalse': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'f32 alpha': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'f32 alpha cast': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'u32 alpha': "2026-12-04: 37/19 against the source's 17/0; seeded from an earlier agent's scratch file",
 'f32 alpha top': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'id both loops': "2026-12-04: 60/15 against the source's 17/0; seeded from an earlier agent's scratch file",
 'id+color loop1': "2026-12-04: 67/19 against the source's 17/0; seeded from an earlier agent's scratch file",
 'id loop1 only': "2026-12-04: 21/8 against the source's 17/0; seeded from an earlier agent's scratch file",
 'color loop1 only': "2026-12-04: 66/17 against the source's 17/0; seeded from an earlier agent's scratch file",
 'alpha before dist': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file",
 'alpha before vp': "2026-12-04: 17/0 against the source's 17/0; seeded from an earlier agent's scratch file"}
