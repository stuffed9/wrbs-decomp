# Spellings tried on binView:SetAnimatedMaterialTextures, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'keys before if': [('    GXColor* c1;\n\n    numLayers',
                     '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n\n    numLayers'),
                    ('        if (i == 0) {\n'
                     '            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                     '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                     '        key0 = &mat->keys[k0];\n'
                     '        key1 = &mat->keys[k1];\n'
                     '        if (i == 0) {\n'
                     '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                     '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n')],
 'keys before if, uv too': [('    GXColor* c1;\n\n    numLayers',
                             '    GXColor* c1;\n'
                             '    AnimMaterialKey* key0;\n'
                             '    AnimMaterialKey* key1;\n'
                             '\n'
                             '    numLayers'),
                            ('        if (i == 0) {\n'
                             '            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                             '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                             '        key0 = &mat->keys[k0];\n'
                             '        key1 = &mat->keys[k1];\n'
                             '        if (i == 0) {\n'
                             '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                             '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n'),
                            ('uv0 = &CurScenePtr->uvTransformArray[mat->keys[k0].uvTransformIdx[i]];',
                             'uv0 = &CurScenePtr->uvTransformArray[key0->uvTransformIdx[i]];'),
                            ('uv1 = &CurScenePtr->uvTransformArray[mat->keys[k1].uvTransformIdx[i]];',
                             'uv1 = &CurScenePtr->uvTransformArray[key1->uvTransformIdx[i]];')],
 'keys in if': [('    GXColor* c1;\n\n    numLayers',
                 '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n\n    numLayers'),
                ('        if (i == 0) {\n'
                 '            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                 '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                 '        if (i == 0) {\n'
                 '            key0 = &mat->keys[k0];\n'
                 '            key1 = &mat->keys[k1];\n'
                 '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                 '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n')],
 'c0 via & then index': [('        if (i == 0) {\n'
                          '            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                          '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                          '        if (i == 0) {\n'
                          '            c0 = CurScenePtr->colorArray + (&mat->keys[k0])->colorIdx;\n'
                          '            c1 = CurScenePtr->colorArray + (&mat->keys[k1])->colorIdx;\n')],
 'keys block': [('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                 '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                 '            AnimMaterialKey* key0 = &mat->keys[k0];\n'
                 '            AnimMaterialKey* key1 = &mat->keys[k1];\n'
                 '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                 '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n')],
 'idx paren': [('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                '            c0 = &CurScenePtr->colorArray[(&mat->keys[k0])->colorIdx];\n'
                '            c1 = &CurScenePtr->colorArray[(&mat->keys[k1])->colorIdx];\n')],
 'scene plus': [('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                 '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                 '            c0 = CurScenePtr->colorArray + mat->keys[k0].colorIdx;\n'
                 '            c1 = CurScenePtr->colorArray + mat->keys[k1].colorIdx;\n')],
 'swap': [('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
           '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
           '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n'
           '            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n')],
 'decl T S': [('    f32 frac;\n    f32 scaleS;\n    f32 scaleT;\n    u32* texRef;',
               '    f32 frac;\n    f32 scaleT;\n    f32 scaleS;\n    u32* texRef;')],
 'time8': [('c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];',
            'c0 = &CurScenePtr->colorArray[mat->keys[k0].time[8]];'),
           ('c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];',
            'c1 = &CurScenePtr->colorArray[mat->keys[k1].time[8]];')],
 'keysptr': [('c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];',
              'c0 = &CurScenePtr->colorArray[(mat->keys + k0)->colorIdx];'),
             ('c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];',
              'c1 = &CurScenePtr->colorArray[(mat->keys + k1)->colorIdx];')],
 'unk_m1': [('c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];',
             'c0 = &CurScenePtr->colorArray[mat->keys[k0].unk12[-1]];'),
            ('c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];',
             'c1 = &CurScenePtr->colorArray[mat->keys[k1].unk12[-1]];')],
 'idx_i0': [('c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];',
             'c0 = &CurScenePtr->colorArray[(&mat->keys[k0].colorIdx)[i]];'),
            ('c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];',
             'c1 = &CurScenePtr->colorArray[(&mat->keys[k1].colorIdx)[i]];')],
 'keys local color only': [('    GXColor* c1;\n', '    GXColor* c1;\n    AnimMaterialKey* keys;\n'),
                           ('    numLayers = MATERIAL_NUM_LAYERS(mat->header);\n    for',
                            '    numLayers = MATERIAL_NUM_LAYERS(mat->header);\n    keys = mat->keys;\n    for'),
                           ('c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];',
                            'c0 = &CurScenePtr->colorArray[keys[k0].colorIdx];'),
                           ('c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];',
                            'c1 = &CurScenePtr->colorArray[keys[k1].colorIdx];')],
 'keys local in if': [('    GXColor* c1;\n', '    GXColor* c1;\n    AnimMaterialKey* keys;\n'),
                      ('c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];',
                       'keys = mat->keys;\n            c0 = &CurScenePtr->colorArray[keys[k0].colorIdx];'),
                      ('c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];',
                       'c1 = &CurScenePtr->colorArray[keys[k1].colorIdx];')],
 'key0 key1 ptrs': [('    GXColor* c1;\n',
                     '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n'),
                    ('c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];',
                     'key0 = mat->keys + k0;\n'
                     '            key1 = mat->keys + k1;\n'
                     '            c0 = &CurScenePtr->colorArray[key0->colorIdx];'),
                    ('c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];',
                     'c1 = &CurScenePtr->colorArray[key1->colorIdx];')],
 'byte loop': [('    GXColor* c1;\n', '    GXColor* c1;\n    s32 j;\n'),
               ('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
                '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
                '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
                '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
                '            for (j = 0; j < 4; j++) {\n'
                '                ((u8*)&color)[j] = (1.0 - frac) * ((u8*)c0)[j] + frac * ((u8*)c1)[j];\n'
                '            }\n')],
 'byte loop k': [('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
                  '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
                  '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
                  '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
                  '            for (k = 0; k < 4; k++) {\n'
                  '                ((u8*)&color)[k] = (1.0 - frac) * ((u8*)c0)[k] + frac * ((u8*)c1)[k];\n'
                  '            }\n')],
 'if in else-less merged': [('        if (i == 0) {\n            c0', '        if (!i) {\n            c0')],
 'dead colorIdx reads': [('            GXSetTevColor(GX_TEVREG0, color);\n',
                          '            GXSetTevColor(GX_TEVREG0, color);\n'
                          '            mat->keys[k0].colorIdx;\n'
                          '            mat->keys[k1].colorIdx;\n')],
 'dead colorIdx reads k1 first': [('            GXSetTevColor(GX_TEVREG0, color);\n',
                                   '            GXSetTevColor(GX_TEVREG0, color);\n'
                                   '            mat->keys[k1].colorIdx;\n'
                                   '            mat->keys[k0].colorIdx;\n')],
 'dead key reads': [('            GXSetTevColor(GX_TEVREG0, color);\n',
                     '            GXSetTevColor(GX_TEVREG0, color);\n'
                     '            mat->keys[k0];\n'
                     '            mat->keys[k1];\n')],
 'keys in if + dead key reads': [('    GXColor* c1;\n',
                                  '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n'),
                                 ('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                                  '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                                  '            key0 = &mat->keys[k0];\n'
                                  '            key1 = &mat->keys[k1];\n'
                                  '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                                  '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n'),
                                 ('            GXSetTevColor(GX_TEVREG0, color);\n',
                                  '            GXSetTevColor(GX_TEVREG0, color);\n'
                                  '            key0->colorIdx;\n'
                                  '            key1->colorIdx;\n')],
 'keys in if + dead key1 key0': [('    GXColor* c1;\n',
                                  '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n'),
                                 ('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                                  '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                                  '            key0 = &mat->keys[k0];\n'
                                  '            key1 = &mat->keys[k1];\n'
                                  '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                                  '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n'),
                                 ('            GXSetTevColor(GX_TEVREG0, color);\n',
                                  '            GXSetTevColor(GX_TEVREG0, color);\n'
                                  '            key1->colorIdx;\n'
                                  '            key0->colorIdx;\n')],
 'keys in if + dead bare': [('    GXColor* c1;\n',
                             '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n'),
                            ('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                             '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                             '            key0 = &mat->keys[k0];\n'
                             '            key1 = &mat->keys[k1];\n'
                             '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                             '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n'),
                            ('            GXSetTevColor(GX_TEVREG0, color);\n',
                             '            GXSetTevColor(GX_TEVREG0, color);\n'
                             '            *key0;\n'
                             '            *key1;\n')],
 'keys in if + dead time': [('    GXColor* c1;\n',
                             '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n'),
                            ('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                             '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                             '            key0 = &mat->keys[k0];\n'
                             '            key1 = &mat->keys[k1];\n'
                             '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                             '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n'),
                            ('            GXSetTevColor(GX_TEVREG0, color);\n',
                             '            GXSetTevColor(GX_TEVREG0, color);\n'
                             '            key0->time[0];\n'
                             '            key1->time[0];\n')],
 'dead time0 reads': [('            GXSetTevColor(GX_TEVREG0, color);\n',
                       '            GXSetTevColor(GX_TEVREG0, color);\n'
                       '            mat->keys[k0].time[0];\n'
                       '            mat->keys[k1].time[0];\n')],
 'keys in if + dead at loop end': [('    GXColor* c1;\n',
                                    '    GXColor* c1;\n    AnimMaterialKey* key0;\n    AnimMaterialKey* key1;\n'),
                                   ('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                                    '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                                    '            key0 = &mat->keys[k0];\n'
                                    '            key1 = &mat->keys[k1];\n'
                                    '            c0 = &CurScenePtr->colorArray[key0->colorIdx];\n'
                                    '            c1 = &CurScenePtr->colorArray[key1->colorIdx];\n'),
                                   ('        QvLoadTexture(*texRef, i, numLayers, wrap, (mat->header >> (numLayers * 2 '
                                    '+ 8)) & 3);\n',
                                    '        QvLoadTexture(*texRef, i, numLayers, wrap, (mat->header >> (numLayers * 2 '
                                    '+ 8)) & 3);\n'
                                    '        key0->colorIdx;\n'
                                    '        key1->colorIdx;\n')],
 'dead colorIdx at loop end': [('        QvLoadTexture(*texRef, i, numLayers, wrap, (mat->header >> (numLayers * 2 + '
                                '8)) & 3);\n',
                                '        QvLoadTexture(*texRef, i, numLayers, wrap, (mat->header >> (numLayers * 2 + '
                                '8)) & 3);\n'
                                '        mat->keys[k0].colorIdx;\n'
                                '        mat->keys[k1].colorIdx;\n')],
 'loop on k1': [('            for (k = 1; k < mat->numKeys; k++) {\n'
                 '                if (mat->keys[k].time[i] * 16 > t) {\n'
                 '                    break;\n'
                 '                }\n'
                 '            }\n'
                 '            k0 = k - 1;\n'
                 '            k1 = k;\n',
                 '            for (k1 = 1; k1 < mat->numKeys; k1++) {\n'
                 '                if (mat->keys[k1].time[i] * 16 > t) {\n'
                 '                    break;\n'
                 '                }\n'
                 '            }\n'
                 '            k0 = k1 - 1;\n')],
 'k1 = k first': [('            for (k = 1; k < mat->numKeys; k++) {\n'
                   '                if (mat->keys[k].time[i] * 16 > t) {\n'
                   '                    break;\n'
                   '                }\n'
                   '            }\n'
                   '            k0 = k - 1;\n'
                   '            k1 = k;\n',
                   '            for (k = 1; k < mat->numKeys; k++) {\n'
                   '                if (mat->keys[k].time[i] * 16 > t) {\n'
                   '                    break;\n'
                   '                }\n'
                   '            }\n'
                   '            k1 = k;\n'
                   '            k0 = k - 1;\n')],
 'k0 = k1 - 1': [('            for (k = 1; k < mat->numKeys; k++) {\n'
                  '                if (mat->keys[k].time[i] * 16 > t) {\n'
                  '                    break;\n'
                  '                }\n'
                  '            }\n'
                  '            k0 = k - 1;\n'
                  '            k1 = k;\n',
                  '            for (k = 1; k < mat->numKeys; k++) {\n'
                  '                if (mat->keys[k].time[i] * 16 > t) {\n'
                  '                    break;\n'
                  '                }\n'
                  '            }\n'
                  '            k1 = k;\n'
                  '            k0 = k1 - 1;\n')],
 'one k0 first': [('            k1 = 0;\n            k0 = 0;\n', '            k0 = 0;\n            k1 = 0;\n')],
 'one chain': [('            k1 = 0;\n            k0 = 0;\n', '            k0 = k1 = 0;\n')],
 'one chain2': [('            k1 = 0;\n            k0 = 0;\n', '            k1 = k0 = 0;\n')],
 'c0 c1 as u8*': [('    GXColor* c0;\n    GXColor* c1;\n', '    u8* c0;\n    u8* c1;\n'),
                  ('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                   '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                   '            c0 = (u8*)&CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                   '            c1 = (u8*)&CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n'),
                  ('c0->r', 'c0[0]'),
                  ('c1->r', 'c1[0]'),
                  ('c0->g', 'c0[1]'),
                  ('c1->g', 'c1[1]'),
                  ('c0->b', 'c0[2]'),
                  ('c1->b', 'c1[2]'),
                  ('c0->a', 'c0[3]'),
                  ('c1->a', 'c1[3]')],
 'idx plus base': [('            c0 = &CurScenePtr->colorArray[mat->keys[k0].colorIdx];\n'
                    '            c1 = &CurScenePtr->colorArray[mat->keys[k1].colorIdx];\n',
                    '            c0 = mat->keys[k0].colorIdx + CurScenePtr->colorArray;\n'
                    '            c1 = mat->keys[k1].colorIdx + CurScenePtr->colorArray;\n')],
 'dead k1 first': [('            mat->keys[k0].time[i] * 16;\n            mat->keys[k1].time[i] * 16;\n',
                    '            mat->keys[k1].time[i] * 16;\n            mat->keys[k0].time[i] * 16;\n')],
 'decl c1 c0': [('    GXColor* c0;\n    GXColor* c1;\n', '    GXColor* c1;\n    GXColor* c0;\n')],
 'print colorIdx': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * '
                     '16);\n',
                     '            DEBUG_PRINT("color %d -> %d\\n", mat->keys[k0].colorIdx, '
                     'mat->keys[k1].colorIdx);\n')],
 'print raw times': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * '
                      '16);\n',
                      '            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i], mat->keys[k1].time[i]);\n')],
 'print times before GXSetTevColor': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                                       'mat->keys[k1].time[i] * 16);\n',
                                       ''),
                                      ('            GXSetTevColor(GX_TEVREG0, color);\n',
                                       '            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                                       'mat->keys[k1].time[i] * 16);\n'
                                       '            GXSetTevColor(GX_TEVREG0, color);\n')],
 'no print': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * 16);\n',
               '')],
 't after k1': [('    s32 t;\n    s32 k0;\n    s32 k1;\n', '    s32 k0;\n    s32 k1;\n    s32 t;\n')],
 'u8 arrays': [('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
                '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
                '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
                '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
                '            ((u8*)&color)[0] = (1.0 - frac) * ((u8*)c0)[0] + frac * ((u8*)c1)[0];\n'
                '            ((u8*)&color)[1] = (1.0 - frac) * ((u8*)c0)[1] + frac * ((u8*)c1)[1];\n'
                '            ((u8*)&color)[2] = (1.0 - frac) * ((u8*)c0)[2] + frac * ((u8*)c1)[2];\n'
                '            ((u8*)&color)[3] = (1.0 - frac) * ((u8*)c0)[3] + frac * ((u8*)c1)[3];\n')],
 'deg local in loop top': [('    GXColor* c1;\n', '    GXColor* c1;\n    f32 degToRad;\n'),
                           ('    for (i = 0; i < numLayers; i++) {\n        if (mat->keys',
                            '    for (i = 0; i < numLayers; i++) {\n'
                            '        degToRad = (f32)(M_PI / 180.0);\n'
                            '        if (mat->keys'),
                           ('(f32)(M_PI / 180.0) * uv->rotDeg', 'degToRad * uv->rotDeg')],
 'deg local before loop': [('    GXColor* c1;\n', '    GXColor* c1;\n    f32 degToRad;\n'),
                           ('    numLayers = MATERIAL_NUM_LAYERS(mat->header);\n    for (i = 0;',
                            '    numLayers = MATERIAL_NUM_LAYERS(mat->header);\n'
                            '    degToRad = (f32)(M_PI / 180.0);\n'
                            '    for (i = 0;'),
                           ('(f32)(M_PI / 180.0) * uv->rotDeg', 'degToRad * uv->rotDeg')],
 'deg local init': [('    GXColor* c1;\n', '    GXColor* c1;\n    f32 degToRad = (f32)(M_PI / 180.0);\n'),
                    ('(f32)(M_PI / 180.0) * uv->rotDeg', 'degToRad * uv->rotDeg')],
 'deg local in rot block': [('    GXColor* c1;\n', '    GXColor* c1;\n    f32 rad;\n'),
                            ("            MTXRotRad(tmp, 'z', (f32)(M_PI / 180.0) * uv->rotDeg);",
                             '            rad = (f32)(M_PI / 180.0) * uv->rotDeg;\n'
                             "            MTXRotRad(tmp, 'z', rad);")],
 'print at top of if': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                         'mat->keys[k1].time[i] * 16);\n',
                         ''),
                        ('        if (i == 0) {\n',
                         '        if (i == 0) {\n'
                         '            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                         'mat->keys[k1].time[i] * 16);\n')],
 'print before if': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * '
                      '16);\n',
                      ''),
                     ('        if (i == 0) {\n',
                      '        DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * '
                      '16);\n'
                      '        if (i == 0) {\n')],
 'print after c0 c1': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] '
                        '* 16);\n',
                        ''),
                       ('            color.r = ',
                        '            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] '
                        '* 16);\n'
                        '            color.r = ')],
 'print k0 only at top': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                           'mat->keys[k1].time[i] * 16);\n',
                           ''),
                          ('        if (i == 0) {\n',
                           '        if (i == 0) {\n'
                           '            DEBUG_PRINT("time %d\\n", mat->keys[k0].time[i] * 16);\n')],
 'print at top and after': [('        if (i == 0) {\n',
                             '        if (i == 0) {\n'
                             '            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                             'mat->keys[k1].time[i] * 16);\n')],
 'one print at top, both': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                             'mat->keys[k1].time[i] * 16);\n',
                             ''),
                            ('            DEBUG_PRINT("colors %d -> %d\\n", mat->keys[k0].colorIdx, '
                             'mat->keys[k1].colorIdx);\n',
                             '            DEBUG_PRINT("colors %d -> %d, time %d -> %d\\n", mat->keys[k0].colorIdx, '
                             'mat->keys[k1].colorIdx,\n'
                             '                        mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * 16);\n')],
 'one print at bottom, both': [('            DEBUG_PRINT("colors %d -> %d\\n", mat->keys[k0].colorIdx, '
                                'mat->keys[k1].colorIdx);\n',
                                ''),
                               ('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                                'mat->keys[k1].time[i] * 16);\n',
                                '            DEBUG_PRINT("colors %d -> %d, time %d -> %d\\n", mat->keys[k0].colorIdx, '
                                'mat->keys[k1].colorIdx,\n'
                                '                        mat->keys[k0].time[i] * 16, mat->keys[k1].time[i] * 16);\n')],
 'top k0 only': [('            DEBUG_PRINT("colors %d -> %d\\n", mat->keys[k0].colorIdx, mat->keys[k1].colorIdx);\n',
                  '            DEBUG_PRINT("color %d\\n", mat->keys[k0].colorIdx);\n')],
 'top colors and bottom colors': [('            DEBUG_PRINT("time %d -> %d\\n", mat->keys[k0].time[i] * 16, '
                                   'mat->keys[k1].time[i] * 16);\n',
                                   '            DEBUG_PRINT("colors %d -> %d\\n", mat->keys[k0].colorIdx, '
                                   'mat->keys[k1].colorIdx);\n')],
 'no colors print at top': [('            DEBUG_PRINT("colors %d -> %d\\n", mat->keys[k0].colorIdx, '
                             'mat->keys[k1].colorIdx);\n',
                             '')],
 'ret_byval': [('void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {',
                'static GXColor LerpColor(GXColor c0, GXColor c1, f32 frac) {\n'
                '    GXColor c;\n'
                '\n'
                '    c.r = (1.0 - frac) * c0.r + frac * c1.r;\n'
                '    c.g = (1.0 - frac) * c0.g + frac * c1.g;\n'
                '    c.b = (1.0 - frac) * c0.b + frac * c1.b;\n'
                '    c.a = (1.0 - frac) * c0.a + frac * c1.a;\n'
                '    return c;\n'
                '}\n'
                '\n'
                'void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {'),
               ('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
                '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
                '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
                '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
                '            color = LerpColor(*c0, *c1, frac);\n')],
 'out_byval': [('void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {',
                'static void LerpColor(GXColor* out, GXColor c0, GXColor c1, f32 frac) {\n'
                '    out->r = (1.0 - frac) * c0.r + frac * c1.r;\n'
                '    out->g = (1.0 - frac) * c0.g + frac * c1.g;\n'
                '    out->b = (1.0 - frac) * c0.b + frac * c1.b;\n'
                '    out->a = (1.0 - frac) * c0.a + frac * c1.a;\n'
                '}\n'
                '\n'
                'void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {'),
               ('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
                '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
                '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
                '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
                '            LerpColor(&color, *c0, *c1, frac);\n')],
 'out_ptr': [('void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {',
              'static void LerpColor(GXColor* out, GXColor* c0, GXColor* c1, f32 frac) {\n'
              '    out->r = (1.0 - frac) * c0->r + frac * c1->r;\n'
              '    out->g = (1.0 - frac) * c0->g + frac * c1->g;\n'
              '    out->b = (1.0 - frac) * c0->b + frac * c1->b;\n'
              '    out->a = (1.0 - frac) * c0->a + frac * c1->a;\n'
              '}\n'
              '\n'
              'void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {'),
             ('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
              '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
              '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
              '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
              '            LerpColor(&color, c0, c1, frac);\n')],
 'u8': [('void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {',
         'static u8 LerpU8(u8 a, u8 b, f32 frac) {\n'
         '    return (1.0 - frac) * a + frac * b;\n'
         '}\n'
         '\n'
         'void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {'),
        ('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
         '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
         '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
         '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
         '            color.r = LerpU8(c0->r, c1->r, frac);\n'
         '            color.g = LerpU8(c0->g, c1->g, frac);\n'
         '            color.b = LerpU8(c0->b, c1->b, frac);\n'
         '            color.a = LerpU8(c0->a, c1->a, frac);\n')],
 'u8_double': [('void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {',
                'static u8 LerpU8(u8 a, u8 b, double frac) {\n'
                '    return (1.0 - frac) * a + frac * b;\n'
                '}\n'
                '\n'
                'void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {'),
               ('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
                '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
                '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
                '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
                '            color.r = LerpU8(c0->r, c1->r, frac);\n'
                '            color.g = LerpU8(c0->g, c1->g, frac);\n'
                '            color.b = LerpU8(c0->b, c1->b, frac);\n'
                '            color.a = LerpU8(c0->a, c1->a, frac);\n')],
 'u8_f32': [('void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {',
             'static u8 LerpU8(f32 a, f32 b, f32 frac) {\n'
             '    return (1.0 - frac) * a + frac * b;\n'
             '}\n'
             '\n'
             'void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time) {'),
            ('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
             '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
             '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
             '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
             '            color.r = LerpU8(c0->r, c1->r, frac);\n'
             '            color.g = LerpU8(c0->g, c1->g, frac);\n'
             '            color.b = LerpU8(c0->b, c1->b, frac);\n'
             '            color.a = LerpU8(c0->a, c1->a, frac);\n')],
 'u8_locals': [('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
                '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
                '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
                '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
                '            {\n'
                '                u8 r0 = c0->r, g0 = c0->g, b0 = c0->b, a0 = c0->a;\n'
                '                color.r = (1.0 - frac) * r0 + frac * c1->r;\n'
                '                color.g = (1.0 - frac) * g0 + frac * c1->g;\n'
                '                color.b = (1.0 - frac) * b0 + frac * c1->b;\n'
                '                color.a = (1.0 - frac) * a0 + frac * c1->a;\n'
                '            }\n')],
 'c_copies': [('            color.r = (1.0 - frac) * c0->r + frac * c1->r;\n'
               '            color.g = (1.0 - frac) * c0->g + frac * c1->g;\n'
               '            color.b = (1.0 - frac) * c0->b + frac * c1->b;\n'
               '            color.a = (1.0 - frac) * c0->a + frac * c1->a;\n',
               '            {\n'
               '                GXColor a = *c0, b = *c1;\n'
               '            color.r = (1.0 - frac) * a.r + frac * b.r;\n'
               '            color.g = (1.0 - frac) * a.g + frac * b.g;\n'
               '            color.b = (1.0 - frac) * a.b + frac * b.b;\n'
               '            color.a = (1.0 - frac) * a.a + frac * b.a;\n'
               '            }\n')]}

TRIED = {'keys before if': "2026-12-04: 84/41 against the source's 12/6; seeded from an earlier agent's scratch file",
 'keys before if, uv too': "2026-12-04: 84/42 against the source's 12/6; seeded from an earlier agent's scratch file",
 'keys in if': "2026-12-04: 115/89 against the source's 12/6; seeded from an earlier agent's scratch file",
 'c0 via & then index': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file",
 'keys block': "2026-12-04: 115/89 against the source's 12/6; seeded from an earlier agent's scratch file",
 'idx paren': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file",
 'scene plus': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file",
 'swap': "2026-12-05: 13/5 against the source's 7/2",
 'decl T S': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file",
 'time8': "2026-12-05: 12/6 against the source's 12/6; fakematch",
 'keysptr': "2026-12-05: 12/6 against the source's 12/6",
 'unk_m1': "2026-12-05: 12/6 against the source's 12/6; fakematch",
 'idx_i0': "2026-12-05: 21/9 against the source's 12/6",
 'keys local color only': "2026-12-05: 84/9 against the source's 12/6",
 'keys local in if': "2026-12-05: 84/9 against the source's 12/6",
 'key0 key1 ptrs': "2026-12-05: 115/89 against the source's 12/6",
 'byte loop': "2026-12-08: 110/85 against the source's 7/2",
 'byte loop k': "2026-12-05: 117/91 against the source's 12/6",
 'if in else-less merged': "2026-12-05: 12/6 against the source's 12/6",
 'dead colorIdx reads': "2026-12-05: 7/2 against the source's 7/2; fakematch",
 'dead colorIdx reads k1 first': "2026-12-05: 10/2 against the source's 7/2; fakematch",
 'dead key reads': "2026-12-05: 7/2 against the source's 7/2; fakematch",
 'keys in if + dead key reads': "2026-12-05: 15/14 against the source's 7/2; fakematch",
 'keys in if + dead key1 key0': "2026-12-05: 15/14 against the source's 7/2; fakematch",
 'keys in if + dead bare': "2026-12-05: 110/85 against the source's 7/2; fakematch",
 'keys in if + dead time': "2026-12-05: 110/85 against the source's 7/2; fakematch",
 'dead time0 reads': "2026-12-05: 7/2 against the source's 7/2; fakematch",
 'keys in if + dead at loop end': "2026-12-05: 18/12 against the source's 7/2; fakematch",
 'dead colorIdx at loop end': "2026-12-05: 21/9 against the source's 7/2; fakematch",
 'loop on k1': "2026-12-05: 50/42 against the source's 7/2",
 'k1 = k first': "2026-12-05: 7/2 against the source's 7/2",
 'k0 = k1 - 1': "2026-12-05: 7/2 against the source's 7/2",
 'one k0 first': "2026-12-05: 9/2 against the source's 7/2",
 'one chain': "2026-12-05: 7/2 against the source's 7/2",
 'one chain2': "2026-12-05: 9/2 against the source's 7/2",
 'c0 c1 as u8*': "2026-12-05: 7/2 against the source's 7/2",
 'idx plus base': "2026-12-05: 7/2 against the source's 7/2",
 'dead k1 first': "2026-12-05: 10/2 against the source's 7/2; fakematch",
 'decl c1 c0': "2026-12-05: 18/2 against the source's 7/2",
 'print colorIdx': "2026-12-06: 14/2 against the source's 7/2",
 'print raw times': "2026-12-06: 14/2 against the source's 7/2",
 'print times before GXSetTevColor': "2026-12-06: 24/9 against the source's 7/2",
 'no print': "2026-12-08: 11/2 against the source's 3/2",
 't after k1': "2026-12-06: 18/2 against the source's 7/2",
 'u8 arrays': "2026-12-08: 7/2 against the source's 7/2",
 'deg local in loop top': "2026-12-08: 45/4 against the source's 7/2",
 'deg local before loop': "2026-12-08: 46/2 against the source's 7/2",
 'deg local init': "2026-12-08: 46/2 against the source's 7/2",
 'deg local in rot block': "2026-12-08: 7/2 against the source's 7/2",
 'print at top of if': "2026-12-08: 20/12 against the source's 3/2",
 'print before if': "2026-12-08: 78/38 against the source's 3/2",
 'print after c0 c1': "2026-12-08: 20/12 against the source's 3/2",
 'print k0 only at top': "2026-12-08: 20/12 against the source's 3/2",
 'print at top and after': "2026-12-08: 15/11 against the source's 3/2",
 'one print at top, both': "2026-12-08: 20/12 against the source's 3/2",
 'one print at bottom, both': "2026-12-08: 7/2 against the source's 3/2",
 'top k0 only': "2026-12-08: 3/2 against the source's 3/2",
 'top colors and bottom colors': "2026-12-08: 11/2 against the source's 3/2",
 'no colors print at top': "2026-12-08: 7/2 against the source's 3/2",
 'ret_byval': "2026-12-08: 198/188 against the source's 3/2",
 'out_byval': "2026-12-08: 202/183 against the source's 3/2",
 'out_ptr': "2026-12-08: 3/2 against the source's 3/2",
 'u8': "2026-12-08: 108/101 against the source's 3/2",
 'u8_double': "2026-12-08: 119/113 against the source's 3/2",
 'u8_f32': "2026-12-08: 107/112 against the source's 3/2",
 'u8_locals': "2026-12-08: 41/41 against the source's 3/2",
 'c_copies': "2026-12-08: 202/183 against the source's 3/2"}
