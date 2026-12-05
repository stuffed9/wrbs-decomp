# Spellings tried on wrAmbientSfx:LoadCourseSrmData, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'reverb arg': [('CourseSrmData = ReadFromAram(CourseSrmData, ',
                 'CourseSrmData = ReadFromAram(CourseSrmData->reverb, ')],
 'if (CSD)': [('if (CourseSrmData != NULL) {\n                CourseSrmData = Read',
               'if (CourseSrmData) {\n                CourseSrmData = Read')],
 'end ternary': [('                        if (j >= 4) {\n'
                  '                            end = CourseSrmFileTable[idx].size;\n'
                  '                        } else {\n'
                  '                            end = CourseSrmData->zones[j].sfx.offset;\n'
                  '                        }\n',
                  '                        end = (j < 4) ? CourseSrmData->zones[j].sfx.offset : '
                  'CourseSrmFileTable[idx].size;\n')],
 'end ternary2': [('                        if (j >= 4) {\n'
                   '                            end = CourseSrmFileTable[idx].size;\n'
                   '                        } else {\n'
                   '                            end = CourseSrmData->zones[j].sfx.offset;\n'
                   '                        }\n',
                   '                        end = (j >= 4) ? CourseSrmFileTable[idx].size : '
                   'CourseSrmData->zones[j].sfx.offset;\n')],
 'end if<4': [('                        if (j >= 4) {\n'
               '                            end = CourseSrmFileTable[idx].size;\n'
               '                        } else {\n'
               '                            end = CourseSrmData->zones[j].sfx.offset;\n'
               '                        }\n',
               '                        if (j < 4) {\n'
               '                            end = CourseSrmData->zones[j].sfx.offset;\n'
               '                        } else {\n'
               '                            end = CourseSrmFileTable[idx].size;\n'
               '                        }\n')],
 'assign in if': [('            CourseSrmData = OSAllocFromHeap(__OSCurrHeap, CourseSrmFileTable[idx].size);\n'
                   '            if (CourseSrmData != NULL) {',
                   '            if ((CourseSrmData = OSAllocFromHeap(__OSCurrHeap, CourseSrmFileTable[idx].size)) != '
                   'NULL) {')],
 'srm local': [('                    base = (u8*)CourseSrmData;\n'
                '                    CourseSrmData->zones[i].reverb = 127.0f * (*(s32*)&CourseSrmData->zones[i].reverb '
                '/ 16777216.0f);\n',
                '                    srm = CourseSrmData;\n'
                '                    srm->zones[i].reverb = 127.0f * (*(s32*)&srm->zones[i].reverb / 16777216.0f);\n'),
               ('    u8* base;\n', '    SrmFile* srm;\n'),
               ('CreateDgnGroup(base + offset, end - offset, CourseSrmData->zones[i].name);',
                'CreateDgnGroup((u8*)srm + offset, end - offset, CourseSrmData->zones[i].name);')],
 'base cast': [('                    base = (u8*)CourseSrmData;\n'
                '                    CourseSrmData->zones[i].reverb = 127.0f * (*(s32*)&CourseSrmData->zones[i].reverb '
                '/ 16777216.0f);\n',
                '                    base = (u8*)CourseSrmData;\n'
                '                    ((SrmFile*)base)->zones[i].reverb = 127.0f * '
                '(*(s32*)&((SrmFile*)base)->zones[i].reverb / 16777216.0f);\n')],
 'base in loop block': [('    u8* base;\n', ''),
                        ('                for (i = 0; i < 4; i++) {\n                    base = (u8*)CourseSrmData;\n',
                         '                for (i = 0; i < 4; i++) {\n'
                         '                    u8* base = (u8*)CourseSrmData;\n')],
 'base decl in loop': [('    u8* base;\n', ''),
                       ('                for (i = 0; i < 4; i++) {\n                    base = (u8*)CourseSrmData;\n',
                        '                for (i = 0; i < 4; i++) {\n'
                        '                    u8* base;\n'
                        '\n'
                        '                    base = (u8*)CourseSrmData;\n')],
 'base+offset+end in if': [('    u8* base;\n', ''),
                           ('    u32 offset;\n    u32 end;\n', ''),
                           ('                for (i = 0; i < 4; i++) {\n'
                            '                    base = (u8*)CourseSrmData;\n',
                            '                for (i = 0; i < 4; i++) {\n'
                            '                    u8* base = (u8*)CourseSrmData;\n'),
                           ('                    if (CourseSrmData->zones[i].sfx.offset != 0) {\n',
                            '                    if (CourseSrmData->zones[i].sfx.offset != 0) {\n'
                            '                        u32 offset;\n'
                            '                        u32 end;\n'
                            '\n')],
 'test 0': [('            if (CourseSrmData != NULL) {\n', '            if (CourseSrmData != 0) {\n')],
 'base after offset': [('                    base = (u8*)CourseSrmData;\n', ''),
                       ('                    offset = CourseSrmData->zones[i].sfx.offset;\n',
                        '                    offset = CourseSrmData->zones[i].sfx.offset;\n'
                        '                    base = (u8*)CourseSrmData;\n')],
 'base before call': [('                    base = (u8*)CourseSrmData;\n', ''),
                      ('                        CourseSrmData->zones[i].sfx.group =\n',
                       '                        base = (u8*)CourseSrmData;\n'
                       '                        CourseSrmData->zones[i].sfx.group =\n')],
 'base before end': [('                    base = (u8*)CourseSrmData;\n', ''),
                     ('                        if (j >= 4) {\n',
                      '                        base = (u8*)CourseSrmData;\n                        if (j >= 4) {\n')],
 'base after reverb': [('                    base = (u8*)CourseSrmData;\n', ''),
                       ('                    CourseSrmData->zones[i].reverb = 127.0f * '
                        '(*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f);\n',
                        '                    CourseSrmData->zones[i].reverb = 127.0f * '
                        '(*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f);\n'
                        '                    base = (u8*)CourseSrmData;\n')],
 'base in if': [('                    base = (u8*)CourseSrmData;\n', ''),
                ('                    if (CourseSrmData->zones[i].sfx.offset != 0) {\n',
                 '                    if (CourseSrmData->zones[i].sfx.offset != 0) {\n'
                 '                        base = (u8*)CourseSrmData;\n')],
 'base with offset': [('                    base = (u8*)CourseSrmData;\n', ''),
                      ('                        offset = CourseSrmData->zones[i].sfx.offset;\n',
                       '                        base = (u8*)CourseSrmData;\n'
                       '                        offset = CourseSrmData->zones[i].sfx.offset;\n')],
 'offset before end': [('                        offset = CourseSrmData->zones[i].sfx.offset;\n', ''),
                       ('                        if (j >= 4) {\n',
                        '                        offset = CourseSrmData->zones[i].sfx.offset;\n'
                        '                        if (j >= 4) {\n')],
 'offset first in if': [('                        offset = CourseSrmData->zones[i].sfx.offset;\n', ''),
                        ('                    if (CourseSrmData->zones[i].sfx.offset != 0) {\n',
                         '                    if (CourseSrmData->zones[i].sfx.offset != 0) {\n'
                         '                        offset = CourseSrmData->zones[i].sfx.offset;\n')],
 'no base': [('                    base = (u8*)CourseSrmData;\n', ''),
             ('CreateDgnGroup(base + offset', 'CreateDgnGroup((u8*)CourseSrmData + offset')],
 'void cast arg': [('                CourseSrmData = ReadFromAram(CourseSrmData, CourseSrmFileTable[idx].aramAddr, '
                    'CourseSrmFileTable[idx].size, 1);\n',
                    '                CourseSrmData = ReadFromAram((void*)CourseSrmData, '
                    'CourseSrmFileTable[idx].aramAddr, CourseSrmFileTable[idx].size, 1);\n')],
 'u8 cast arg': [('                CourseSrmData = ReadFromAram(CourseSrmData, CourseSrmFileTable[idx].aramAddr, '
                  'CourseSrmFileTable[idx].size, 1);\n',
                  '                CourseSrmData = ReadFromAram((u8*)CourseSrmData, CourseSrmFileTable[idx].aramAddr, '
                  'CourseSrmFileTable[idx].size, 1);\n')],
 'cast result': [('                CourseSrmData = ReadFromAram(CourseSrmData, CourseSrmFileTable[idx].aramAddr, '
                  'CourseSrmFileTable[idx].size, 1);\n',
                  '                CourseSrmData = (SrmFile*)ReadFromAram(CourseSrmData, '
                  'CourseSrmFileTable[idx].aramAddr, CourseSrmFileTable[idx].size, 1);\n')],
 'ptr_u32_test': [('            if (CourseSrmData != NULL) {\n', '            if ((u32)CourseSrmData != 0) {\n')],
 'no base, no cast': [('                    base = (u8*)CourseSrmData;\n', ''),
                      ('CreateDgnGroup(base + offset,', 'CreateDgnGroup((u8*)CourseSrmData + offset,'),
                      ('CourseSrmData->zones[i].sfx.offset != 0) {\n                        for',
                       'CourseSrmData->zones[i].sfx.offset) {\n                        for')],
 'reverb loop j': [('                for (i = 0; i < 5; i++) {\n'
                    '                    CourseSrmData->reverb[i] = *(s32*)&CourseSrmData->reverb[i] / 16777216.0f;',
                    '                for (j = 0; j < 5; j++) {\n'
                    '                    CourseSrmData->reverb[j] = *(s32*)&CourseSrmData->reverb[j] / 16777216.0f;')],
 'reverb loop idx-free k': [('    s32 j;\n', '    s32 j;\n    s32 k;\n'),
                            ('                for (i = 0; i < 5; i++) {\n'
                             '                    CourseSrmData->reverb[i] = *(s32*)&CourseSrmData->reverb[i] / '
                             '16777216.0f;',
                             '                for (k = 0; k < 5; k++) {\n'
                             '                    CourseSrmData->reverb[k] = *(s32*)&CourseSrmData->reverb[k] / '
                             '16777216.0f;')],
 'file ptr end': [('    u8* base;\n', '    u8* base;\n    AramSndFile* file;\n'),
                  ('            CourseSrmData = OSAllocFromHeap(',
                   '            file = &CourseSrmFileTable[idx];\n            CourseSrmData = OSAllocFromHeap('),
                  ('end = CourseSrmFileTable[idx].size;', 'end = file->size;')],
 'end before if': [('                        if (j >= 4) {\n'
                    '                            end = CourseSrmFileTable[idx].size;\n'
                    '                        } else {\n'
                    '                            end = CourseSrmData->zones[j].sfx.offset;\n'
                    '                        }\n',
                    '                        end = CourseSrmFileTable[idx].size;\n'
                    '                        if (j < 4) {\n'
                    '                            end = CourseSrmData->zones[j].sfx.offset;\n'
                    '                        }\n')],
 'scale local in loop': [('    u8* base;\n', '    u8* base;\n    f32 scale;\n'),
                         ('                    CourseSrmData->zones[i].reverb = 127.0f * (',
                          '                    scale = 127.0f;\n'
                          '                    CourseSrmData->zones[i].reverb = scale * (')],
 'scale local before loop': [('    u8* base;\n', '    u8* base;\n    f32 scale;\n'),
                             ('                for (i = 0; i < 4; i++) {\n                    base',
                              '                scale = 127.0f;\n'
                              '                for (i = 0; i < 4; i++) {\n'
                              '                    base'),
                             ('                    CourseSrmData->zones[i].reverb = 127.0f * (',
                              '                    CourseSrmData->zones[i].reverb = scale * (')],
 'scale local first decl': [('    s32 idx;\n', '    f32 scale;\n    s32 idx;\n'),
                            ('                    CourseSrmData->zones[i].reverb = 127.0f * (',
                             '                    scale = 127.0f;\n'
                             '                    CourseSrmData->zones[i].reverb = scale * (')],
 'f local zone': [('    u32 end;\n', '    u32 end;\n    f32 f;\n'),
                  ('                    CourseSrmData->zones[i].reverb = 127.0f * '
                   '(*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f);\n',
                   '                    f = *(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f;\n'
                   '                    CourseSrmData->zones[i].reverb = 127.0f * f;\n')],
 'f local zone, scaled': [('    u32 end;\n', '    u32 end;\n    f32 f;\n'),
                          ('                    CourseSrmData->zones[i].reverb = 127.0f * '
                           '(*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f);\n',
                           '                    f = 127.0f * (*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f);\n'
                           '                    CourseSrmData->zones[i].reverb = f;\n')],
 'scale reused both loops': [('    u32 end;\n', '    u32 end;\n    f32 scale;\n'),
                             ('                for (i = 0; i < 5; i++) {\n',
                              '                scale = 1.0f;\n                for (i = 0; i < 5; i++) {\n'),
                             ('CourseSrmData->reverb[i] = *(s32*)', 'CourseSrmData->reverb[i] = scale * *(s32*)'),
                             ('                for (i = 0; i < 4; i++) {\n                    base',
                              '                scale = 127.0f;\n'
                              '                for (i = 0; i < 4; i++) {\n'
                              '                    base'),
                             ('CourseSrmData->zones[i].reverb = 127.0f * (',
                              'CourseSrmData->zones[i].reverb = scale * (')],
 '127 after': [('CourseSrmData->zones[i].reverb = 127.0f * (*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f);',
                'CourseSrmData->zones[i].reverb = (*(s32*)&CourseSrmData->zones[i].reverb / 16777216.0f) * 127.0f;')],
 '127 int': [('CourseSrmData->zones[i].reverb = 127.0f * (', 'CourseSrmData->zones[i].reverb = 127 * (')],
 'scale nested (permuter)': [('    u32 end;\n', '    u32 end;\n    f32 scale;\n'),
                             ('CourseSrmData->zones[i].reverb = 127.0f * (',
                              'CourseSrmData->zones[i].reverb = (scale = 127.0f) * (')]}

TRIED = {'reverb arg': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'if (CSD)': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'end ternary': "2026-12-04: 19/9 against the source's 13/2; seeded from an earlier agent's scratch file",
 'end ternary2': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'end if<4': "2026-12-04: 19/9 against the source's 13/2; seeded from an earlier agent's scratch file",
 'assign in if': "2026-12-04: 12/5 against the source's 13/2; seeded from an earlier agent's scratch file",
 'srm local': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base cast': "2026-12-04: 14/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base in loop block': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base decl in loop': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base+offset+end in if': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'test 0': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base after offset': "2026-12-04: 15/0 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base before call': "2026-12-04: 15/0 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base before end': "2026-12-04: 15/0 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base after reverb': "2026-12-04: 15/0 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base in if': "2026-12-04: 15/0 against the source's 13/2; seeded from an earlier agent's scratch file",
 'base with offset': "2026-12-04: 15/0 against the source's 13/2; seeded from an earlier agent's scratch file",
 'offset before end': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'offset first in if': "2026-12-04: 16/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'no base': "2026-12-04: 21/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'void cast arg': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'u8 cast arg': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'cast result': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'ptr_u32_test': "2026-12-04: 13/2 against the source's 13/2; seeded from an earlier agent's scratch file",
 'no base, no cast': "2026-12-05: 21/2 against the source's 13/2",
 'reverb loop j': "2026-12-05: 13/2 against the source's 13/2",
 'reverb loop idx-free k': "2026-12-05: 13/2 against the source's 13/2",
 'file ptr end': "2026-12-05: 27/9 against the source's 13/2",
 'end before if': "2026-12-05: 17/6 against the source's 13/2",
 'scale local in loop': "2026-12-05: 13/2 against the source's 13/2",
 'scale local before loop': "2026-12-05: 13/2 against the source's 13/2",
 'scale local first decl': "2026-12-05: 13/2 against the source's 13/2",
 'f local zone': "2026-12-05: 13/2 against the source's 13/2",
 'f local zone, scaled': "2026-12-05: 13/2 against the source's 13/2",
 'scale reused both loops': "2026-12-05: 15/7 against the source's 13/2",
 '127 after': "2026-12-05: 13/2 against the source's 13/2",
 '127 int': "2026-12-05: 13/2 against the source's 13/2",
 'scale nested (permuter)': "2026-12-05: 7/0 against the source's 13/2; fakematch"}
