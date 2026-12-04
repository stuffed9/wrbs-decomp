# Spellings tried on wrMemCard:VerifyAndRepairCardSaveFile, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'loop on slot': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n', '    s32 checksum;\n    CARDStat stat;\n'),
                  ('        for (i = 0; i < 8; i++) {\n'
                   '            CARDSetIconFormat(&stat, i, CARD_STAT_ICON_RGB5A3);\n'
                   '            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);\n',
                   '        for (slot = 0; slot < 8; slot++) {\n'
                   '            CARDSetIconFormat(&stat, slot, CARD_STAT_ICON_RGB5A3);\n'
                   '            CARDSetIconSpeed(&stat, slot, CARD_STAT_SPEED_FAST);\n')],
 'loop on result': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n', '    s32 checksum;\n    CARDStat stat;\n'),
                    ('        for (i = 0; i < 8; i++) {\n'
                     '            CARDSetIconFormat(&stat, i, CARD_STAT_ICON_RGB5A3);\n'
                     '            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);\n',
                     '        for (result = 0; result < 8; result++) {\n'
                     '            CARDSetIconFormat(&stat, result, CARD_STAT_ICON_RGB5A3);\n'
                     '            CARDSetIconSpeed(&stat, result, CARD_STAT_SPEED_FAST);\n')],
 'loop on fileNo': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n', '    s32 checksum;\n    CARDStat stat;\n'),
                    ('        for (i = 0; i < 8; i++) {\n'
                     '            CARDSetIconFormat(&stat, i, CARD_STAT_ICON_RGB5A3);\n'
                     '            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);\n',
                     '        for (fileNo = 0; fileNo < 8; fileNo++) {\n'
                     '            CARDSetIconFormat(&stat, fileNo, CARD_STAT_ICON_RGB5A3);\n'
                     '            CARDSetIconSpeed(&stat, fileNo, CARD_STAT_SPEED_FAST);\n')],
 'loop on checksum': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n',
                       '    s32 checksum;\n    CARDStat stat;\n'),
                      ('        for (i = 0; i < 8; i++) {\n'
                       '            CARDSetIconFormat(&stat, i, CARD_STAT_ICON_RGB5A3);\n'
                       '            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);\n',
                       '        for (checksum = 0; checksum < 8; checksum++) {\n'
                       '            CARDSetIconFormat(&stat, checksum, CARD_STAT_ICON_RGB5A3);\n'
                       '            CARDSetIconSpeed(&stat, checksum, CARD_STAT_SPEED_FAST);\n')],
 'inner block i': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n', '    s32 checksum;\n    CARDStat stat;\n'),
                   ('        for (i = 0; i < 8; i++) {\n',
                    '        {\n            s32 i;\n        for (i = 0; i < 8; i++) {\n'),
                   ('            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);\n        }\n',
                    '            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);\n        }\n        }\n')],
 'written out': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n', '    s32 checksum;\n    CARDStat stat;\n'),
                 ('        for (i = 0; i < 8; i++) {\n'
                  '            CARDSetIconFormat(&stat, i, CARD_STAT_ICON_RGB5A3);\n'
                  '            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);\n'
                  '        }\n',
                  '        CARDSetIconFormat(&stat, 0, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 0, CARD_STAT_SPEED_FAST);\n'
                  '        CARDSetIconFormat(&stat, 1, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 1, CARD_STAT_SPEED_FAST);\n'
                  '        CARDSetIconFormat(&stat, 2, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 2, CARD_STAT_SPEED_FAST);\n'
                  '        CARDSetIconFormat(&stat, 3, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 3, CARD_STAT_SPEED_FAST);\n'
                  '        CARDSetIconFormat(&stat, 4, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 4, CARD_STAT_SPEED_FAST);\n'
                  '        CARDSetIconFormat(&stat, 5, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 5, CARD_STAT_SPEED_FAST);\n'
                  '        CARDSetIconFormat(&stat, 6, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 6, CARD_STAT_SPEED_FAST);\n'
                  '        CARDSetIconFormat(&stat, 7, CARD_STAT_ICON_RGB5A3);\n'
                  '        CARDSetIconSpeed(&stat, 7, CARD_STAT_SPEED_FAST);\n')],
 'register s32 i': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n',
                     '    s32 checksum;\n    register s32 i;\n    CARDStat stat;\n')],
 'register int i': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n',
                     '    s32 checksum;\n    register int i;\n    CARDStat stat;\n')],
 'u32 i': [('    s32 checksum;\n    s32 i;\n    CARDStat stat;\n',
            '    s32 checksum;\n    u32 i;\n    CARDStat stat;\n')],
 'i first': [('    s32 result;\n    s32 slot;\n    s32 fileNo;\n    s32 checksum;\n    s32 i;\n',
              '    s32 i;\n    s32 result;\n    s32 slot;\n    s32 fileNo;\n    s32 checksum;\n')]}

TRIED = {'loop on slot': "2026-12-04: 41/4 against the source's 46/9; seeded from an earlier agent's scratch file",
 'loop on result': "2026-12-04: 41/4 against the source's 46/9; seeded from an earlier agent's scratch file",
 'loop on fileNo': "2026-12-04: 47/7 against the source's 46/9; seeded from an earlier agent's scratch file",
 'loop on checksum': "2026-12-04: 41/4 against the source's 46/9; seeded from an earlier agent's scratch file",
 'inner block i': "2026-12-04: 98/61 against the source's 46/9; seeded from an earlier agent's scratch file",
 'written out': "2026-12-04: 108/71 against the source's 46/9; seeded from an earlier agent's scratch file",
 'register s32 i': "2026-12-04: 46/9 against the source's 46/9; seeded from an earlier agent's scratch file",
 'register int i': "2026-12-04: 46/9 against the source's 46/9; seeded from an earlier agent's scratch file",
 'u32 i': "2026-12-04: 46/9 against the source's 46/9; seeded from an earlier agent's scratch file",
 'i first': "2026-12-04: 46/9 against the source's 46/9; seeded from an earlier agent's scratch file"}
