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
              'sizeof(CameraShot))];\n')]}

TRIED = {'R sizeof first': "2026-12-04: 20/11 against the source's 20/11; seeded from an earlier agent's scratch file",
 'R u32': "2026-12-04: 20/11 against the source's 20/11; seeded from an earlier agent's scratch file",
 'R index': "2026-12-04: 20/11 against the source's 20/11; seeded from an earlier agent's scratch file"}
