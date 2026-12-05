# Spellings tried on wrjetskishadow:RenderP1JetSkiShadowTexture, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'count_ternary': [('    if (JetSkis[0].dolphinMode == 1) {\n'
                    '        count = scene->numObjects - 3;\n'
                    '    } else {\n'
                    '        count = scene->numObjects;\n'
                    '    }\n',
                    '    count = JetSkis[0].dolphinMode == 1 ? scene->numObjects - 3 : scene->numObjects;\n')],
 'count_u16': [('    s32 count;\n', '    u16 count;\n')],
 'count_int': [('    s32 count;\n', '    int count;\n')],
 'count before mtx': [('    if (JetSkis[0].dolphinMode == 1) {\n'
                       '        count = scene->numObjects - 3;\n'
                       '    } else {\n'
                       '        count = scene->numObjects;\n'
                       '    }\n',
                       ''),
                      ('    for (i = first; i < 20; i++) {\n'
                       '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i % 10]);\n'
                       '    }\n',
                       '    if (JetSkis[0].dolphinMode == 1) {\n'
                       '        count = scene->numObjects - 3;\n'
                       '    } else {\n'
                       '        count = scene->numObjects;\n'
                       '    }\n'
                       '    for (i = first; i < 20; i++) {\n'
                       '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i % 10]);\n'
                       '    }\n')],
 'count first': [('    if (JetSkis[0].dolphinMode == 1) {\n'
                  '        count = scene->numObjects - 3;\n'
                  '    } else {\n'
                  '        count = scene->numObjects;\n'
                  '    }\n',
                  ''),
                 ('    if (JetSkis[0].anim != FALLEN) {\n        first = 10;',
                  '    if (JetSkis[0].dolphinMode == 1) {\n'
                  '        count = scene->numObjects - 3;\n'
                  '    } else {\n'
                  '        count = scene->numObjects;\n'
                  '    }\n'
                  '    if (JetSkis[0].anim != FALLEN) {\n'
                  '        first = 10;')],
 'count -=': [('    if (JetSkis[0].dolphinMode == 1) {\n'
               '        count = scene->numObjects - 3;\n'
               '    } else {\n'
               '        count = scene->numObjects;\n'
               '    }\n',
               '    count = scene->numObjects;\n    if (JetSkis[0].dolphinMode == 1) {\n        count -= 3;\n    }\n')],
 'count neq': [('    if (JetSkis[0].dolphinMode == 1) {\n'
                '        count = scene->numObjects - 3;\n'
                '    } else {\n'
                '        count = scene->numObjects;\n'
                '    }\n',
                '    if (JetSkis[0].dolphinMode != 1) {\n'
                '        count = scene->numObjects;\n'
                '    } else {\n'
                '        count = scene->numObjects - 3;\n'
                '    }\n')],
 'L00 L10 M1 L20': [('    for (i = first; i < 20; i++) {\n'
                     '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i % 10]);\n'
                     '    }\n',
                     '    for (j = first; j < 20; j++) {\n'
                     '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[j], GXPosMtxIds[j % 10]);\n'
                     '    }\n')],
 'L01 L10 M0 L20': [('        for (i = 0; i < 10; i++) {\n'
                     '            GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i]);\n'
                     '        }\n',
                     '        for (j = 0; j < 10; j++) {\n'
                     '            GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[j], GXPosMtxIds[j]);\n'
                     '        }\n')],
 'L01 L10 M1 L20': [('        for (i = 0; i < 10; i++) {\n'
                     '            GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i]);\n'
                     '        }\n',
                     '        for (j = 0; j < 10; j++) {\n'
                     '            GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[j], GXPosMtxIds[j]);\n'
                     '        }\n'),
                    ('    for (i = first; i < 20; i++) {\n'
                     '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i % 10]);\n'
                     '    }\n',
                     '    for (j = first; j < 20; j++) {\n'
                     '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[j], GXPosMtxIds[j % 10]);\n'
                     '    }\n')],
 'blk k': [('    for (; first < count; first++) {\n'
            '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
            '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
            '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
            '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n',
            '    for (; first < count; first++) {\n'
            '        s32 k;\n'
            '\n'
            '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
            '        for (k = 0; k < obj->numSubMeshes; k++) {\n'
            '            SetSubMeshVtxDescFmtAndArrays(obj, k);\n'
            '            SetMaterialTextures(obj->subMeshes[k].materialIdx, 0);\n'),
           ('            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
            '        }\n'
            '    }\n'
            '\n'
            '    GXSetZCompLoc',
            '            GXCallDisplayList(obj->subMeshes[k].dl->data, obj->subMeshes[k].dl->size);\n'
            '        }\n'
            '    }\n'
            '\n'
            '    GXSetZCompLoc')],
 'blk obj2 i': [('    for (; first < count; first++) {\n'
                 '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                 '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n',
                 '    for (; first < count; first++) {\n'
                 '        GeomStruct* obj2;\n'
                 '\n'
                 '        obj2 = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (i = 0; i < obj2->numSubMeshes; i++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj2, i);\n'
                 '            SetMaterialTextures(obj2->subMeshes[i].materialIdx, 0);\n'),
                ('            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc',
                 '            GXCallDisplayList(obj2->subMeshes[i].dl->data, obj2->subMeshes[i].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc')],
 'blk obj2 k': [('    for (; first < count; first++) {\n'
                 '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                 '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n',
                 '    for (; first < count; first++) {\n'
                 '        GeomStruct* obj2;\n'
                 '        s32 k;\n'
                 '\n'
                 '        obj2 = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (k = 0; k < obj2->numSubMeshes; k++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj2, k);\n'
                 '            SetMaterialTextures(obj2->subMeshes[k].materialIdx, 0);\n'),
                ('            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc',
                 '            GXCallDisplayList(obj2->subMeshes[k].dl->data, obj2->subMeshes[k].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc')],
 'blk k obj2': [('    for (; first < count; first++) {\n'
                 '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                 '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n',
                 '    for (; first < count; first++) {\n'
                 '        s32 k;\n'
                 '        GeomStruct* obj2;\n'
                 '\n'
                 '        obj2 = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (k = 0; k < obj2->numSubMeshes; k++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj2, k);\n'
                 '            SetMaterialTextures(obj2->subMeshes[k].materialIdx, 0);\n'),
                ('            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc',
                 '            GXCallDisplayList(obj2->subMeshes[k].dl->data, obj2->subMeshes[k].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc')],
 'blk obj2 j': [('    for (; first < count; first++) {\n'
                 '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                 '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n',
                 '    for (; first < count; first++) {\n'
                 '        GeomStruct* obj2;\n'
                 '\n'
                 '        obj2 = (GeomStruct*)scene->objectPtrArray[first];\n'
                 '        for (j = 0; j < obj2->numSubMeshes; j++) {\n'
                 '            SetSubMeshVtxDescFmtAndArrays(obj2, j);\n'
                 '            SetMaterialTextures(obj2->subMeshes[j].materialIdx, 0);\n'),
                ('            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc',
                 '            GXCallDisplayList(obj2->subMeshes[j].dl->data, obj2->subMeshes[j].dl->size);\n'
                 '        }\n'
                 '    }\n'
                 '\n'
                 '    GXSetZCompLoc')],
 'count block': [('    s32 count;\n', ''),
                 ('    if (JetSkis[0].dolphinMode == 1) {\n        count',
                  '    {\n    s32 count;\n    if (JetSkis[0].dolphinMode == 1) {\n        count'),
                 ('    }\n\n    GXSetZCompLoc', '    }\n    }\n\n    GXSetZCompLoc')],
 'obj blk both': [('    GeomStruct* obj;\n', ''),
                  ('        for (i = 0; i < 10; i++) {\n            obj = ',
                   '        for (i = 0; i < 10; i++) {\n            GeomStruct* obj = '),
                  ('    for (; first < count; first++) {\n        obj = ',
                   '    for (; first < count; first++) {\n        GeomStruct* obj = ')],
 'j in if': [('    s32 j;\n', ''),
             ('    if (JetSkis[0].anim != FALLEN) {\n        for (i = 0; i < 10; i++) {\n            GXLoad',
              '    if (JetSkis[0].anim != FALLEN) {\n'
              '        s32 j;\n'
              '\n'
              '        for (i = 0; i < 10; i++) {\n'
              '            GXLoad')],
 'j,obj in if; obj blk2': [('    s32 j;\n', ''),
                           ('    GeomStruct* obj;\n', ''),
                           ('    if (JetSkis[0].anim != FALLEN) {\n'
                            '        for (i = 0; i < 10; i++) {\n'
                            '            GXLoad',
                            '    if (JetSkis[0].anim != FALLEN) {\n'
                            '        GeomStruct* obj;\n'
                            '        s32 j;\n'
                            '\n'
                            '        for (i = 0; i < 10; i++) {\n'
                            '            GXLoad'),
                           ('    for (; first < count; first++) {\n        obj = ',
                            '    for (; first < count; first++) {\n        GeomStruct* obj = ')],
 'obj,j in if; obj blk2': [('    s32 j;\n', ''),
                           ('    GeomStruct* obj;\n', ''),
                           ('    if (JetSkis[0].anim != FALLEN) {\n'
                            '        for (i = 0; i < 10; i++) {\n'
                            '            GXLoad',
                            '    if (JetSkis[0].anim != FALLEN) {\n'
                            '        s32 j;\n'
                            '        GeomStruct* obj;\n'
                            '\n'
                            '        for (i = 0; i < 10; i++) {\n'
                            '            GXLoad'),
                           ('    for (; first < count; first++) {\n        obj = ',
                            '    for (; first < count; first++) {\n        GeomStruct* obj = ')],
 'first ternary': [('    if (JetSkis[0].anim != FALLEN) {\n'
                    '        first = 10;\n'
                    '    } else {\n'
                    '        first = 17;\n'
                    '    }\n',
                    '    first = JetSkis[0].anim != FALLEN ? 10 : 17;\n')],
 'first inv': [('    if (JetSkis[0].anim != FALLEN) {\n        first = 10;\n    } else {\n        first = 17;\n    }\n',
                '    if (JetSkis[0].anim == FALLEN) {\n'
                '        first = 17;\n'
                '    } else {\n'
                '        first = 10;\n'
                '    }\n')],
 'both ternary': [('    if (JetSkis[0].anim != FALLEN) {\n'
                   '        first = 10;\n'
                   '    } else {\n'
                   '        first = 17;\n'
                   '    }\n',
                   '    first = JetSkis[0].anim != FALLEN ? 10 : 17;\n'),
                  ('    if (JetSkis[0].dolphinMode == 1) {\n'
                   '        count = scene->numObjects - 3;\n'
                   '    } else {\n'
                   '        count = scene->numObjects;\n'
                   '    }\n',
                   '    count = JetSkis[0].dolphinMode == 1 ? scene->numObjects - 3 : scene->numObjects;\n')],
 'first in else of loops': [('    if (JetSkis[0].anim != FALLEN) {\n'
                             '        first = 10;\n'
                             '    } else {\n'
                             '        first = 17;\n'
                             '    }\n',
                             ''),
                            ('    if (JetSkis[0].anim != FALLEN) {\n'
                             '        for (i = 0; i < 10; i++) {\n'
                             '            GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i]);',
                             '    first = 17;\n'
                             '    if (JetSkis[0].anim != FALLEN) {\n'
                             '        first = 10;\n'
                             '        for (i = 0; i < 10; i++) {\n'
                             '            GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i]);')],
 'inl obj mtx both': [('void RenderP1JetSkiShadowTexture(void) {\n',
                       'static inline void DrawReflectionObject(GeomStruct* obj, Mtx mtx) {\n'
                       '    s32 i;\n'
                       '    for (i = 0; i < obj->numSubMeshes; i++) {\n'
                       '        SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                       '        SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                       '        if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                       '            LoadWaterClipTexMtxs(mtx);\n'
                       '            AddWaterClipTevStages(1, 1, 1);\n'
                       '        }\n'
                       '        GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                       '    }\n'
                       '}\n'
                       '\n'
                       'void RenderP1JetSkiShadowTexture(void) {\n'),
                      ('        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                       '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                       '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                       '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                       '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                       '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
                       '                AddWaterClipTevStages(1, 1, 1);\n'
                       '            }\n'
                       '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                       '        }\n',
                       '        DrawReflectionObject((GeomStruct*)scene->objectPtrArray[first], '
                       'sJetSkiViewPosMtx[first]);\n'),
                      ('            obj = (GeomStruct*)scene->objectPtrArray[i];\n'
                       '            for (j = 0; j < obj->numSubMeshes; j++) {\n'
                       '                SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                       '                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'
                       '                if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                       '                    LoadWaterClipTexMtxs(sJetSkiViewPosMtx[i]);\n'
                       '                    AddWaterClipTevStages(1, 1, 1);\n'
                       '                }\n'
                       '                GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);\n'
                       '            }\n',
                       '            DrawReflectionObject((GeomStruct*)scene->objectPtrArray[i], '
                       'sJetSkiViewPosMtx[i]);\n')],
 'inl obj mtx 4': [('void RenderP1JetSkiShadowTexture(void) {\n',
                    'static inline void DrawReflectionObject(GeomStruct* obj, Mtx mtx) {\n'
                    '    s32 i;\n'
                    '    for (i = 0; i < obj->numSubMeshes; i++) {\n'
                    '        SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                    '        SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                    '        if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                    '            LoadWaterClipTexMtxs(mtx);\n'
                    '            AddWaterClipTevStages(1, 1, 1);\n'
                    '        }\n'
                    '        GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                    '    }\n'
                    '}\n'
                    '\n'
                    'void RenderP1JetSkiShadowTexture(void) {\n'),
                   ('        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                    '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                    '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                    '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                    '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                    '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
                    '                AddWaterClipTevStages(1, 1, 1);\n'
                    '            }\n'
                    '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                    '        }\n',
                    '        DrawReflectionObject((GeomStruct*)scene->objectPtrArray[first], '
                    'sJetSkiViewPosMtx[first]);\n')],
 'inl obj idx both': [('void RenderP1JetSkiShadowTexture(void) {\n',
                       'static inline void DrawReflectionObject(GeomStruct* obj, s32 idx) {\n'
                       '    s32 i;\n'
                       '    for (i = 0; i < obj->numSubMeshes; i++) {\n'
                       '        SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                       '        SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                       '        if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                       '            LoadWaterClipTexMtxs(sJetSkiViewPosMtx[idx]);\n'
                       '            AddWaterClipTevStages(1, 1, 1);\n'
                       '        }\n'
                       '        GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                       '    }\n'
                       '}\n'
                       '\n'
                       'void RenderP1JetSkiShadowTexture(void) {\n'),
                      ('        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                       '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                       '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                       '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                       '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                       '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
                       '                AddWaterClipTevStages(1, 1, 1);\n'
                       '            }\n'
                       '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                       '        }\n',
                       '        DrawReflectionObject((GeomStruct*)scene->objectPtrArray[first], first);\n'),
                      ('            obj = (GeomStruct*)scene->objectPtrArray[i];\n'
                       '            for (j = 0; j < obj->numSubMeshes; j++) {\n'
                       '                SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                       '                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'
                       '                if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                       '                    LoadWaterClipTexMtxs(sJetSkiViewPosMtx[i]);\n'
                       '                    AddWaterClipTevStages(1, 1, 1);\n'
                       '                }\n'
                       '                GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);\n'
                       '            }\n',
                       '            DrawReflectionObject((GeomStruct*)scene->objectPtrArray[i], i);\n')],
 'inl scene idx both': [('void RenderP1JetSkiShadowTexture(void) {\n',
                         'static inline void DrawReflectionObject(Scene* scene, s32 idx) {\n'
                         '    GeomStruct* obj = (GeomStruct*)scene->objectPtrArray[idx];\n'
                         '    s32 i;\n'
                         '    for (i = 0; i < obj->numSubMeshes; i++) {\n'
                         '        SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                         '        SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                         '        if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                         '            LoadWaterClipTexMtxs(sJetSkiViewPosMtx[idx]);\n'
                         '            AddWaterClipTevStages(1, 1, 1);\n'
                         '        }\n'
                         '        GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                         '    }\n'
                         '}\n'
                         '\n'
                         'void RenderP1JetSkiShadowTexture(void) {\n'),
                        ('        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                         '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                         '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                         '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                         '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                         '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
                         '                AddWaterClipTevStages(1, 1, 1);\n'
                         '            }\n'
                         '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                         '        }\n',
                         '        DrawReflectionObject(scene, first);\n'),
                        ('            obj = (GeomStruct*)scene->objectPtrArray[i];\n'
                         '            for (j = 0; j < obj->numSubMeshes; j++) {\n'
                         '                SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                         '                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'
                         '                if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                         '                    LoadWaterClipTexMtxs(sJetSkiViewPosMtx[i]);\n'
                         '                    AddWaterClipTevStages(1, 1, 1);\n'
                         '                }\n'
                         '                GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);\n'
                         '            }\n',
                         '            DrawReflectionObject(scene, i);\n')],
 'inl sub both': [('void RenderP1JetSkiShadowTexture(void) {\n',
                   'static inline void DrawReflectionSubMesh(GeomStruct* obj, s32 i, s32 idx) {\n'
                   '    SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                   '    SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                   '    if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                   '        LoadWaterClipTexMtxs(sJetSkiViewPosMtx[idx]);\n'
                   '        AddWaterClipTevStages(1, 1, 1);\n'
                   '    }\n'
                   '    GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                   '}\n'
                   '\n'
                   'void RenderP1JetSkiShadowTexture(void) {\n'),
                  ('        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                   '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                   '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                   '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                   '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                   '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
                   '                AddWaterClipTevStages(1, 1, 1);\n'
                   '            }\n'
                   '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                   '        }\n',
                   '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                   '                for (i = 0; i < obj->numSubMeshes; i++) {\n'
                   '            DrawReflectionSubMesh(obj, i, first);\n'
                   '        }\n'),
                  ('            obj = (GeomStruct*)scene->objectPtrArray[i];\n'
                   '            for (j = 0; j < obj->numSubMeshes; j++) {\n'
                   '                SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                   '                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'
                   '                if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                   '                    LoadWaterClipTexMtxs(sJetSkiViewPosMtx[i]);\n'
                   '                    AddWaterClipTevStages(1, 1, 1);\n'
                   '                }\n'
                   '                GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);\n'
                   '            }\n',
                   '            obj = (GeomStruct*)scene->objectPtrArray[i];\n'
                   '                        for (j = 0; j < obj->numSubMeshes; j++) {\n'
                   '                DrawReflectionSubMesh(obj, j, i);\n'
                   '            }\n')],
 'inl clip both': [('void RenderP1JetSkiShadowTexture(void) {\n',
                    'static inline void SetupWaterClip(Mtx mtx) {\n'
                    '    if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                    '        LoadWaterClipTexMtxs(mtx);\n'
                    '        AddWaterClipTevStages(1, 1, 1);\n'
                    '    }\n'
                    '}\n'
                    '\n'
                    'void RenderP1JetSkiShadowTexture(void) {\n'),
                   ('        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                    '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                    '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                    '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                    '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                    '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
                    '                AddWaterClipTevStages(1, 1, 1);\n'
                    '            }\n'
                    '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                    '        }\n',
                    '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                    '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                    '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                    '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
                    '            SetupWaterClip(sJetSkiViewPosMtx[first]);\n'
                    '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                    '        }\n'),
                   ('            obj = (GeomStruct*)scene->objectPtrArray[i];\n'
                    '            for (j = 0; j < obj->numSubMeshes; j++) {\n'
                    '                SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                    '                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'
                    '                if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
                    '                    LoadWaterClipTexMtxs(sJetSkiViewPosMtx[i]);\n'
                    '                    AddWaterClipTevStages(1, 1, 1);\n'
                    '                }\n'
                    '                GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);\n'
                    '            }\n',
                    '            obj = (GeomStruct*)scene->objectPtrArray[i];\n'
                    '            for (j = 0; j < obj->numSubMeshes; j++) {\n'
                    '                SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                    '                SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'
                    '                SetupWaterClip(sJetSkiViewPosMtx[i]);\n'
                    '                GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);\n'
                    '            }\n')],
 'count in i, j inner': [('    for (; first < count; first++) {\n'
                          '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                          '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                          '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                          '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n',
                          '    for (; first < count; first++) {\n'
                          '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                          '        for (j = 0; j < obj->numSubMeshes; j++) {\n'
                          '            SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                          '            SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'),
                         ('            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);\n'
                          '        }\n'
                          '    }\n',
                          '            GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);\n'
                          '        }\n'
                          '    }\n'),
                         ('    if (JetSkis[0].dolphinMode == 1) {\n'
                          '        count = scene->numObjects - 3;\n'
                          '    } else {\n'
                          '        count = scene->numObjects;\n'
                          '    }\n',
                          '    if (JetSkis[0].dolphinMode == 1) {\n'
                          '        i = scene->numObjects - 3;\n'
                          '    } else {\n'
                          '        i = scene->numObjects;\n'
                          '    }\n'),
                         ('    for (; first < count; first++) {', '    for (; first < i; first++) {'),
                         ('    s32 count;\n', '')],
 'count in i, j inner, mtx loop j': [('    for (; first < count; first++) {\n'
                                      '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                                      '        for (i = 0; i < obj->numSubMeshes; i++) {\n'
                                      '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
                                      '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n',
                                      '    for (; first < count; first++) {\n'
                                      '        obj = (GeomStruct*)scene->objectPtrArray[first];\n'
                                      '        for (j = 0; j < obj->numSubMeshes; j++) {\n'
                                      '            SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
                                      '            SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'),
                                     ('            GXCallDisplayList(obj->subMeshes[i].dl->data, '
                                      'obj->subMeshes[i].dl->size);\n'
                                      '        }\n'
                                      '    }\n',
                                      '            GXCallDisplayList(obj->subMeshes[j].dl->data, '
                                      'obj->subMeshes[j].dl->size);\n'
                                      '        }\n'
                                      '    }\n'),
                                     ('    if (JetSkis[0].dolphinMode == 1) {\n'
                                      '        count = scene->numObjects - 3;\n'
                                      '    } else {\n'
                                      '        count = scene->numObjects;\n'
                                      '    }\n',
                                      '    if (JetSkis[0].dolphinMode == 1) {\n'
                                      '        i = scene->numObjects - 3;\n'
                                      '    } else {\n'
                                      '        i = scene->numObjects;\n'
                                      '    }\n'),
                                     ('    for (; first < count; first++) {', '    for (; first < i; first++) {'),
                                     ('    s32 count;\n', ''),
                                     ('    for (i = first; i < 20; i++) {\n'
                                      '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i % '
                                      '10]);',
                                      '    for (j = first; j < 20; j++) {\n'
                                      '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[j], GXPosMtxIds[j % '
                                      '10]);')],
 'mtx loop uses count': [('    for (i = first; i < 20; i++) {\n'
                          '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], GXPosMtxIds[i % 10]);',
                          '    for (count = first; count < 20; count++) {\n'
                          '        GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[count], GXPosMtxIds[count % 10]);')],
 'inner loop4 uses count? no; mtx loop count + count in i j inner': [('    for (; first < count; first++) {\n'
                                                                      '        obj = '
                                                                      '(GeomStruct*)scene->objectPtrArray[first];\n'
                                                                      '        for (i = 0; i < obj->numSubMeshes; i++) '
                                                                      '{\n'
                                                                      '            SetSubMeshVtxDescFmtAndArrays(obj, '
                                                                      'i);\n'
                                                                      '            '
                                                                      'SetMaterialTextures(obj->subMeshes[i].materialIdx, '
                                                                      '0);\n',
                                                                      '    for (; first < count; first++) {\n'
                                                                      '        obj = '
                                                                      '(GeomStruct*)scene->objectPtrArray[first];\n'
                                                                      '        for (j = 0; j < obj->numSubMeshes; j++) '
                                                                      '{\n'
                                                                      '            SetSubMeshVtxDescFmtAndArrays(obj, '
                                                                      'j);\n'
                                                                      '            '
                                                                      'SetMaterialTextures(obj->subMeshes[j].materialIdx, '
                                                                      '0);\n'),
                                                                     ('            '
                                                                      'GXCallDisplayList(obj->subMeshes[i].dl->data, '
                                                                      'obj->subMeshes[i].dl->size);\n'
                                                                      '        }\n'
                                                                      '    }\n',
                                                                      '            '
                                                                      'GXCallDisplayList(obj->subMeshes[j].dl->data, '
                                                                      'obj->subMeshes[j].dl->size);\n'
                                                                      '        }\n'
                                                                      '    }\n'),
                                                                     ('    if (JetSkis[0].dolphinMode == 1) {\n'
                                                                      '        count = scene->numObjects - 3;\n'
                                                                      '    } else {\n'
                                                                      '        count = scene->numObjects;\n'
                                                                      '    }\n',
                                                                      '    if (JetSkis[0].dolphinMode == 1) {\n'
                                                                      '        i = scene->numObjects - 3;\n'
                                                                      '    } else {\n'
                                                                      '        i = scene->numObjects;\n'
                                                                      '    }\n'),
                                                                     ('    for (; first < count; first++) {',
                                                                      '    for (; first < i; first++) {'),
                                                                     ('    for (i = first; i < 20; i++) {\n'
                                                                      '        '
                                                                      'GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[i], '
                                                                      'GXPosMtxIds[i % 10]);',
                                                                      '    for (count = first; count < 20; count++) {\n'
                                                                      '        '
                                                                      'GXLoadPosMtxImm(Player1JetSkiReflectionPartMtxs[count], '
                                                                      'GXPosMtxIds[count % 10]);')],
 'scene split': [('    scene = CurScenePtr = JetSkis[0].qvStructs[3].scenePtr;\n',
                  '    scene = JetSkis[0].qvStructs[3].scenePtr;\n    CurScenePtr = scene;\n')],
 'scene from global': [('    scene = CurScenePtr = JetSkis[0].qvStructs[3].scenePtr;\n',
                        '    CurScenePtr = JetSkis[0].qvStructs[3].scenePtr;\n    scene = CurScenePtr;\n')],
 'scene rev assign': [('    scene = CurScenePtr = JetSkis[0].qvStructs[3].scenePtr;\n',
                       '    CurScenePtr = scene = JetSkis[0].qvStructs[3].scenePtr;\n')],
 'color late init': [('    GXColor color = { 255, 255, 255, 64 };\n', '    GXColor color;\n'),
                     ('    color.a = CurWeatherParams->jetSkiReflectionAlpha;\n',
                      '    color.r = color.g = color.b = 255;\n'
                      '    color.a = CurWeatherParams->jetSkiReflectionAlpha;\n')],
 'lastj': [('        for (i = 0; i < obj->numSubMeshes; i++) {\n'
            '            SetSubMeshVtxDescFmtAndArrays(obj, i);\n'
            '            SetMaterialTextures(obj->subMeshes[i].materialIdx, 0);\n'
            '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
            '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
            '                AddWaterClipTevStages(1, 1, 1);\n'
            '            }\n'
            '            GXCallDisplayList(obj->subMeshes[i].dl->data, obj->subMeshes[i].dl->size);',
            '        for (j = 0; j < obj->numSubMeshes; j++) {\n'
            '            SetSubMeshVtxDescFmtAndArrays(obj, j);\n'
            '            SetMaterialTextures(obj->subMeshes[j].materialIdx, 0);\n'
            '            if (JetSkiLodPerWindow[0][0] % 4 != 2) {\n'
            '                LoadWaterClipTexMtxs(sJetSkiViewPosMtx[first]);\n'
            '                AddWaterClipTevStages(1, 1, 1);\n'
            '            }\n'
            '            GXCallDisplayList(obj->subMeshes[j].dl->data, obj->subMeshes[j].dl->size);')]}

TRIED = {'count_ternary': "2026-12-04: 26/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'count_u16': "2026-12-04: 27/1 against the source's 10/0; seeded from an earlier agent's scratch file",
 'count_int': "2026-12-04: 10/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'count before mtx': "2026-12-04: 111/26 against the source's 10/0; seeded from an earlier agent's scratch file",
 'count first': "2026-12-04: 115/30 against the source's 10/0; seeded from an earlier agent's scratch file",
 'count -=': "2026-12-04: 26/17 against the source's 10/0; seeded from an earlier agent's scratch file",
 'count neq': "2026-12-04: 13/3 against the source's 10/0; seeded from an earlier agent's scratch file",
 'L00 L10 M1 L20': "2026-12-04: 28/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'L01 L10 M0 L20': "2026-12-04: 16/2 against the source's 10/0; seeded from an earlier agent's scratch file",
 'L01 L10 M1 L20': "2026-12-04: 16/2 against the source's 10/0; seeded from an earlier agent's scratch file",
 'blk k': "2026-12-04: 19/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'blk obj2 i': "2026-12-04: 19/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'blk obj2 k': "2026-12-04: 19/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'blk k obj2': "2026-12-04: 15/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'blk obj2 j': "2026-12-04: 19/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'count block': "2026-12-04: 22/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'obj blk both': "2026-12-04: 19/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'j in if': "2026-12-04: 110/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'j,obj in if; obj blk2': "2026-12-04: 110/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'obj,j in if; obj blk2': "2026-12-04: 19/0 against the source's 10/0; seeded from an earlier agent's scratch file",
 'first ternary': "2026-12-04: 25/2 against the source's 10/0; seeded from an earlier agent's scratch file",
 'first inv': "2026-12-04: 13/3 against the source's 10/0; seeded from an earlier agent's scratch file",
 'both ternary': "2026-12-04: 27/2 against the source's 10/0; seeded from an earlier agent's scratch file",
 'first in else of loops': "2026-12-04: 67/30 against the source's 10/0; seeded from an earlier agent's scratch file",
 'inl obj mtx both': "2026-12-04: 95/36 against the source's 10/0",
 'inl obj mtx 4': "2026-12-04: 24/0 against the source's 10/0",
 'inl obj idx both': "2026-12-04: 95/36 against the source's 10/0",
 'inl scene idx both': "2026-12-04: 95/36 against the source's 10/0",
 'inl sub both': "2026-12-04: 10/0 against the source's 10/0",
 'inl clip both': "2026-12-04: 10/0 against the source's 10/0",
 'count in i, j inner': "2026-12-04: 26/0 against the source's 10/0",
 'count in i, j inner, mtx loop j': "2026-12-04: 19/0 against the source's 10/0",
 'mtx loop uses count': "2026-12-04: 28/0 against the source's 10/0",
 'inner loop4 uses count? no; mtx loop count + count in i j inner': "2026-12-04: 19/0 against the source's 10/0",
 'scene split': "2026-12-05: 78/0 against the source's 10/0",
 'scene from global': "2026-12-05: 92/1 against the source's 10/0",
 'scene rev assign': "2026-12-05: 91/0 against the source's 10/0",
 'color late init': "2026-12-05: 46/11 against the source's 10/0",
 'lastj': "2026-12-05: 14/0 against the source's 10/0"}
