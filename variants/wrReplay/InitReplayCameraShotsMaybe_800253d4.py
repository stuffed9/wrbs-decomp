# Spellings tried on wrReplay:InitReplayCameraShotsMaybe_800253d4, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'R sizeof first': [('    ReplayCamTriggers = (CameraTrigger*)((u8*)ReplayCamShots + OSRoundUp32B(NumReplayCameraShots '
                     '* sizeof(CameraShot)));\n',
                     '    ReplayCamTriggers = (CameraTrigger*)((u8*)ReplayCamShots + OSRoundUp32B(sizeof(CameraShot) * '
                     'NumReplayCameraShots));\n')],
 'R u32': [('    ReplayCamTriggers = (CameraTrigger*)((u8*)ReplayCamShots + OSRoundUp32B(NumReplayCameraShots * '
            'sizeof(CameraShot)));\n',
            '    ReplayCamTriggers = (CameraTrigger*)((u32)ReplayCamShots + OSRoundUp32B(NumReplayCameraShots * '
            'sizeof(CameraShot)));\n')],
 'R index': [('    ReplayCamTriggers = (CameraTrigger*)((u8*)ReplayCamShots + OSRoundUp32B(NumReplayCameraShots * '
              'sizeof(CameraShot)));\n',
              '    ReplayCamTriggers = (CameraTrigger*)&((u8*)ReplayCamShots)[OSRoundUp32B(NumReplayCameraShots * '
              'sizeof(CameraShot))];\n')],
 'locals first': [('    s16 i;\n', '    s16 i;\n    s16 numShots;\n    s16 numTriggers;\n'),
                  ('    NumReplayCameraShots = slot->numShots;\n'
                   '    NumReplayCamTriggers = slot->numTriggers;\n'
                   '    ReplayCamShots = (CameraShot*)slot->data;\n',
                   '    numShots = slot->numShots;\n'
                   '    numTriggers = slot->numTriggers;\n'
                   '    NumReplayCameraShots = numShots;\n'
                   '    NumReplayCamTriggers = numTriggers;\n'
                   '    ReplayCamShots = (CameraShot*)slot->data;\n')],
 'data first': [('    NumReplayCameraShots = slot->numShots;\n'
                 '    NumReplayCamTriggers = slot->numTriggers;\n'
                 '    ReplayCamShots = (CameraShot*)slot->data;\n',
                 '    ReplayCamShots = (CameraShot*)slot->data;\n'
                 '    NumReplayCameraShots = slot->numShots;\n'
                 '    NumReplayCamTriggers = slot->numTriggers;\n')],
 'volatile shots': [('extern s16 NumReplayCameraShots;', 'extern volatile s16 NumReplayCameraShots;')],
 'volatile trig': [('extern s16 NumReplayCamTriggers;', 'extern volatile s16 NumReplayCamTriggers;')],
 's32 cast': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
               'OSRoundUp32B((s32)NumReplayCameraShots * sizeof(CameraShot))')],
 's16 cast': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
               'OSRoundUp32B((s16)NumReplayCameraShots * sizeof(CameraShot))')],
 'int sizeof': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
                 'OSRoundUp32B(NumReplayCameraShots * (s32)sizeof(CameraShot))')],
 'u32 cast': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
               'OSRoundUp32B((u32)NumReplayCameraShots * sizeof(CameraShot))')],
 'literal': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))', 'OSRoundUp32B(NumReplayCameraShots * 208)')],
 'slot numShots': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
                    'OSRoundUp32B(slot->numShots * sizeof(CameraShot))')],
 'ternary i': [('i = NextGameState == 9 ? 1 : 0;', 'i = (NextGameState == 9);')],
 's32 slot idx': [('slot = &ReplayCamFileSlots[i];', 'slot = &ReplayCamFileSlots[(s32)i];')],
 's16 of s32': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
                 'OSRoundUp32B((s16)(s32)NumReplayCameraShots * sizeof(CameraShot))')],
 's32 s16': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
              'OSRoundUp32B((s32)(s16)NumReplayCameraShots * sizeof(CameraShot))')],
 's16 plus0': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
                'OSRoundUp32B((s16)(NumReplayCameraShots + 0) * sizeof(CameraShot))')],
 'i local': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))', 'OSRoundUp32B(i * sizeof(CameraShot))'),
             ('    ReplayCamTriggers =', '    i = NumReplayCameraShots;\n    ReplayCamTriggers =')],
 's16 local': [('    s16 i;\n', '    s16 i;\n    s16 numShots;\n'),
               ('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
                'OSRoundUp32B(numShots * sizeof(CameraShot))'),
               ('    ReplayCamTriggers =', '    numShots = NumReplayCameraShots;\n    ReplayCamTriggers =')],
 's32 local': [('    s16 i;\n', '    s16 i;\n    s32 numShots;\n'),
               ('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
                'OSRoundUp32B(numShots * sizeof(CameraShot))'),
               ('    ReplayCamTriggers =', '    numShots = NumReplayCameraShots;\n    ReplayCamTriggers =')],
 'u32 local': [('    s16 i;\n', '    s16 i;\n    u32 size;\n'),
               ('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))', 'size'),
               ('    ReplayCamTriggers =',
                '    size = OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot));\n    ReplayCamTriggers =')],
 'ternary': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
              'OSRoundUp32B((NumReplayCameraShots) * sizeof(CameraShot))')],
 'helper s16': [('void InitReplayCameraShotsMaybe_800253d4(void) {',
                 'static inline u32 ShotsSize(s16 n) {\n'
                 '    return OSRoundUp32B(n * sizeof(CameraShot));\n'
                 '}\n'
                 '\n'
                 'void InitReplayCameraShotsMaybe_800253d4(void) {'),
                ('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))', 'ShotsSize(NumReplayCameraShots)')],
 'helper s32': [('void InitReplayCameraShotsMaybe_800253d4(void) {',
                 'static inline u32 ShotsSize(s32 n) {\n'
                 '    return OSRoundUp32B(n * sizeof(CameraShot));\n'
                 '}\n'
                 '\n'
                 'void InitReplayCameraShotsMaybe_800253d4(void) {'),
                ('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))', 'ShotsSize(NumReplayCameraShots)')],
 'numShots probe': [('    NumReplayCameraShots = slot->numShots;',
                     '    NumReplayCameraShots = (s16)(s32)slot->numShots;')],
 'numTrig probe': [('    NumReplayCamTriggers = slot->numTriggers;',
                    '    NumReplayCamTriggers = (s16)(s32)slot->numTriggers;')],
 'numShots int': [('    NumReplayCameraShots = slot->numShots;', '    NumReplayCameraShots = slot->numShots + 0;')],
 'shots via s32 decl': [('extern s16 NumReplayCameraShots;',
                         'extern s16 NumReplayCameraShots;\n#define SHOTS ((s16)(NumReplayCameraShots))'),
                        ('OSRoundUp32B(NumReplayCameraShots *', 'OSRoundUp32B(SHOTS *')],
 'nested shots': [('    NumReplayCameraShots = slot->numShots;\n', ''),
                  ('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
                   'OSRoundUp32B((NumReplayCameraShots = slot->numShots) * sizeof(CameraShot))')],
 'i chain': [('    NumReplayCameraShots = slot->numShots;\n', '    i = NumReplayCameraShots = slot->numShots;\n'),
             ('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))', 'OSRoundUp32B(i * sizeof(CameraShot))')],
 'u16 decl': [('extern s16 NumReplayCameraShots;', 'extern u16 NumReplayCameraShots;')],
 's8 cast': [('OSRoundUp32B(NumReplayCameraShots * sizeof(CameraShot))',
              'OSRoundUp32B((s32)(s16)(s32)NumReplayCameraShots * sizeof(CameraShot))')],
 'trig s32 tmp': [('    NumReplayCamTriggers = slot->numTriggers;',
                   '    NumReplayCamTriggers = (s32)slot->numTriggers;')]}

TRIED = {'R sizeof first': "2026-12-04: 20/11 against the source's 20/11; seeded from an earlier agent's scratch file",
 'R u32': "2026-12-04: 20/11 against the source's 20/11; seeded from an earlier agent's scratch file",
 'R index': "2026-12-04: 20/11 against the source's 20/11; seeded from an earlier agent's scratch file",
 'locals first': "2026-12-04: 44/19 against the source's 9/0",
 'data first': "2026-12-04: 15/8 against the source's 9/0",
 'volatile shots': "2026-12-04: 9/0 against the source's 9/0",
 'volatile trig': "2026-12-04: 9/0 against the source's 9/0",
 's32 cast': "2026-12-04: 9/0 against the source's 9/0",
 's16 cast': "2026-12-04: 9/0 against the source's 9/0",
 'int sizeof': "2026-12-04: 9/0 against the source's 9/0",
 'u32 cast': "2026-12-04: 9/0 against the source's 9/0",
 'literal': "2026-12-04: 9/0 against the source's 9/0",
 'slot numShots': "2026-12-04: 21/6 against the source's 9/0",
 'ternary i': "2026-12-04: 293/293 against the source's 9/0",
 's32 slot idx': "2026-12-04: 9/0 against the source's 9/0",
 's16 of s32': "2026-12-04: 0/0 against the source's 9/0; probe: a no-op extsh on the reload that the peephole removes after colouring; fakematch",
 's32 s16': "2026-12-04: 9/0 against the source's 9/0",
 's16 plus0': "2026-12-04: 0/0 against the source's 9/0; probe: a no-op extsh on the reload that the peephole removes after colouring; fakematch",
 'i local': "2026-12-04: 9/0 against the source's 9/0",
 's16 local': "2026-12-04: 17/8 against the source's 9/0",
 's32 local': "2026-12-04: 17/8 against the source's 9/0",
 'u32 local': "2026-12-04: 17/8 against the source's 9/0",
 'ternary': "2026-12-04: 9/0 against the source's 9/0",
 'helper s16': "2026-12-04: 27/18 against the source's 9/0",
 'helper s32': "2026-12-04: 27/18 against the source's 9/0",
 'numShots probe': "2026-12-04: 9/0 against the source's 9/0",
 'numTrig probe': "2026-12-04: 9/0 against the source's 9/0",
 'numShots int': "2026-12-04: 9/0 against the source's 9/0",
 'shots via s32 decl': "2026-12-04: 9/0 against the source's 9/0",
 'nested shots': "2026-12-04: 43/8 against the source's 9/0",
 'i chain': "2026-12-04: 49/14 against the source's 9/0",
 'u16 decl': "2026-12-04: 12/4 against the source's 9/0",
 's8 cast': "2026-12-04: 0/0 against the source's 9/0; probe: a no-op extsh on the reload that the peephole removes after colouring; fakematch",
 'trig s32 tmp': "2026-12-04: 9/0 against the source's 9/0"}
