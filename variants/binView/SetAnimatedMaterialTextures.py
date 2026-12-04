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
               '    f32 frac;\n    f32 scaleT;\n    f32 scaleS;\n    u32* texRef;')]}

TRIED = {'keys before if': "2026-12-04: 84/41 against the source's 12/6; seeded from an earlier agent's scratch file",
 'keys before if, uv too': "2026-12-04: 84/42 against the source's 12/6; seeded from an earlier agent's scratch file",
 'keys in if': "2026-12-04: 115/89 against the source's 12/6; seeded from an earlier agent's scratch file",
 'c0 via & then index': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file",
 'keys block': "2026-12-04: 115/89 against the source's 12/6; seeded from an earlier agent's scratch file",
 'idx paren': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file",
 'scene plus': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file",
 'swap': "2026-12-04: 19/16 against the source's 12/6; seeded from an earlier agent's scratch file",
 'decl T S': "2026-12-04: 12/6 against the source's 12/6; seeded from an earlier agent's scratch file"}
