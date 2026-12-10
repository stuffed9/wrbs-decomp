# Spellings tried on wrSound:InitSound, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'ternary_call': [('    s32 outputMode;\n', ''),
                  ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                  ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                   '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                   '    }\n'
                   '    SetSoundOutputMode(outputMode);\n',
                   '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                   'SND_OUTPUTMODE_MONO);\n')],
 'ternary_var': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                 ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                  '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                  '    }\n'
                  '    SetSoundOutputMode(outputMode);\n',
                  '    outputMode = OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                  'SND_OUTPUTMODE_MONO;\n'
                  '    SetSoundOutputMode(outputMode);\n')],
 'ifelse_call': [('    s32 outputMode;\n', ''),
                 ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                 ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                  '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                  '    }\n'
                  '    SetSoundOutputMode(outputMode);\n',
                  '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                  '        SetSoundOutputMode(SND_OUTPUTMODE_STEREO);\n'
                  '    } else {\n'
                  '        SetSoundOutputMode(SND_OUTPUTMODE_MONO);\n'
                  '    }\n')],
 'u8_ternary_var': [('    s32 outputMode;\n', '    u8 outputMode;\n'),
                    ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                    ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                     '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                     '    }\n'
                     '    SetSoundOutputMode(outputMode);\n',
                     '    outputMode = OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                     'SND_OUTPUTMODE_MONO;\n'
                     '    SetSoundOutputMode(outputMode);\n')],
 'mono_after_sndvol': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                       ('    SetMusicAndSfxVolume(-1, -1);\n',
                        '    SetMusicAndSfxVolume(-1, -1);\n    outputMode = SND_OUTPUTMODE_MONO;\n')],
 'ifelse_var': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                 '    }\n'
                 '    SetSoundOutputMode(outputMode);\n',
                 '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                 '    } else {\n'
                 '        outputMode = SND_OUTPUTMODE_MONO;\n'
                 '    }\n'
                 '    SetSoundOutputMode(outputMode);\n')],
 'heap_inline': [('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                  '    void* arenaLo;\n'
                  '    void* arenaHi;\n'
                  '    s32 outputMode;\n',
                  '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n    s32 outputMode;\n'),
                 ('    arenaLo = OSGetArenaLo();\n'
                  '    arenaHi = OSGetArenaHi();\n'
                  '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                  '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                  '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                  '    OSSetArenaLo(arenaHi);\n',
                  '    InitSoundHeap();\n'),
                 ('void InitSound(void) {\n',
                  'static void InitSoundHeap(void) {\n'
                  '    void* arenaLo;\n'
                  '    void* arenaHi;\n'
                  '\n'
                  '    arenaLo = OSGetArenaLo();\n'
                  '    arenaHi = OSGetArenaHi();\n'
                  '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                  '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                  '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                  '    OSSetArenaLo(arenaHi);\n'
                  '}\n'
                  '\n'
                  'void InitSound(void) {\n')],
 'hooks_last': [('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                 '    void* arenaLo;\n'
                 '    void* arenaHi;\n'
                 '    s32 outputMode;\n',
                 '    void* arenaLo;\n'
                 '    void* arenaHi;\n'
                 '    s32 outputMode;\n'
                 '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n')],
 'mode_first': [('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                 '    void* arenaLo;\n'
                 '    void* arenaHi;\n'
                 '    s32 outputMode;\n',
                 '    s32 outputMode;\n'
                 '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                 '    void* arenaLo;\n'
                 '    void* arenaHi;\n')],
 'mode_first_u8': [('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                    '    void* arenaLo;\n'
                    '    void* arenaHi;\n'
                    '    s32 outputMode;\n',
                    '    u8 outputMode;\n'
                    '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                    '    void* arenaLo;\n'
                    '    void* arenaHi;\n')],
 'arena_u32': [('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                '    void* arenaLo;\n'
                '    void* arenaHi;\n'
                '    s32 outputMode;\n',
                '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                '    u32 arenaLo;\n'
                '    u32 arenaHi;\n'
                '    s32 outputMode;\n'),
               ('    arenaLo = OSGetArenaLo();\n'
                '    arenaHi = OSGetArenaHi();\n'
                '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                '    OSSetArenaLo(arenaHi);\n',
                '    arenaLo = (u32)OSGetArenaLo();\n'
                '    arenaHi = (u32)OSGetArenaHi();\n'
                '    arenaLo = OSRoundUp32B(arenaLo);\n'
                '    arenaHi = OSRoundDown32B(arenaHi);\n'
                '    SoundHeap = OSCreateHeap((void*)arenaLo, (void*)arenaHi);\n'
                '    OSSetArenaLo((void*)arenaHi);\n')],
 'arena_direct': [('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                   '    void* arenaLo;\n'
                   '    void* arenaHi;\n'
                   '    s32 outputMode;\n',
                   '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n'
                   '    void* arenaLo;\n'
                   '    void* arenaHi;\n'
                   '    s32 outputMode;\n'),
                  ('    arenaLo = OSGetArenaLo();\n'
                   '    arenaHi = OSGetArenaHi();\n'
                   '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                   '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                   '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                   '    OSSetArenaLo(arenaHi);\n',
                   '    arenaLo = (void*)OSRoundUp32B(OSGetArenaLo());\n'
                   '    arenaHi = (void*)OSRoundDown32B(OSGetArenaHi());\n'
                   '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                   '    OSSetArenaLo(arenaHi);\n')],
 'cmp_call': [('    s32 outputMode;\n', ''),
              ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
              ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
               '        outputMode = SND_OUTPUTMODE_STEREO;\n'
               '    }\n'
               '    SetSoundOutputMode(outputMode);\n',
               '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO);\n')],
 'cmp_var': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
             ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
              '        outputMode = SND_OUTPUTMODE_STEREO;\n'
              '    }\n'
              '    SetSoundOutputMode(outputMode);\n',
              '    outputMode = OSGetSoundMode() == OS_SOUND_MODE_STEREO;\n    SetSoundOutputMode(outputMode);\n')],
 'zero_by_mode': [('    AuxReverbStd.tempDisableFX = FALSE;\n', '    AuxReverbStd.tempDisableFX = outputMode;\n')],
 'mode_before_sndinit': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                         ('    SndInit(64', '    outputMode = SND_OUTPUTMODE_MONO;\n    SndInit(64')],
 'mode_top': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
              ('    arenaLo = OSGetArenaLo();\n',
               '    outputMode = SND_OUTPUTMODE_MONO;\n    arenaLo = OSGetArenaLo();\n')],
 'inline_void': [('    s32 outputMode;\n', ''),
                 ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                 ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                  '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                  '    }\n'
                  '    SetSoundOutputMode(outputMode);\n',
                  '    InitSoundOutputMode();\n'),
                 ('void InitSound(void) {\n',
                  'static void InitSoundOutputMode(void) {\n'
                  '    s32 outputMode = SND_OUTPUTMODE_MONO;\n'
                  '\n'
                  '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                  '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                  '    }\n'
                  '    SetSoundOutputMode(outputMode);\n'
                  '}\n'
                  '\n'
                  'void InitSound(void) {\n')],
 'inline_ret': [('    s32 outputMode;\n', ''),
                ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                 '    }\n'
                 '    SetSoundOutputMode(outputMode);\n',
                 '    SetSoundOutputMode(GetDefaultOutputMode());\n'),
                ('void InitSound(void) {\n',
                 'static s32 GetDefaultOutputMode(void) {\n'
                 '    s32 outputMode = SND_OUTPUTMODE_MONO;\n'
                 '\n'
                 '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                 '    }\n'
                 '    return outputMode;\n'
                 '}\n'
                 '\n'
                 'void InitSound(void) {\n')],
 'inline_ret2': [('    s32 outputMode;\n', ''),
                 ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                 ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                  '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                  '    }\n'
                  '    SetSoundOutputMode(outputMode);\n',
                  '    SetSoundOutputMode(GetDefaultOutputMode());\n'),
                 ('void InitSound(void) {\n',
                  'static s32 GetDefaultOutputMode(void) {\n'
                  '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                  '        return SND_OUTPUTMODE_STEREO;\n'
                  '    }\n'
                  '    return SND_OUTPUTMODE_MONO;\n'
                  '}\n'
                  '\n'
                  'void InitSound(void) {\n')],
 'inline_param': [('    s32 outputMode;\n', ''),
                  ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                  ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                   '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                   '    }\n'
                   '    SetSoundOutputMode(outputMode);\n',
                   '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n'),
                  ('void InitSound(void) {\n',
                   'static void SetDefaultOutputMode(s32 outputMode) {\n'
                   '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                   '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                   '    }\n'
                   '    SetSoundOutputMode(outputMode);\n'
                   '}\n'
                   '\n'
                   'void InitSound(void) {\n')],
 'arena_hi_first': [('    arenaLo = OSGetArenaLo();\n'
                     '    arenaHi = OSGetArenaHi();\n'
                     '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                     '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                     '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                     '    OSSetArenaLo(arenaHi);\n',
                     '    arenaLo = OSGetArenaLo();\n'
                     '    arenaHi = OSGetArenaHi();\n'
                     '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                     '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                     '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                     '    OSSetArenaLo(arenaHi);\n')],
 'om after tempDisable': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                          ('    AuxReverbStd.tempDisableFX = FALSE;\n',
                           '    AuxReverbStd.tempDisableFX = FALSE;\n    outputMode = SND_OUTPUTMODE_MONO;\n')],
 'om after variation': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                        ('    AuxChorus.variation = 0;\n',
                         '    AuxChorus.variation = 0;\n    outputMode = SND_OUTPUTMODE_MONO;\n')],
 'om before callbacks': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                         ('    SndSetAuxProcessingCallbacks(0, SndAuxCallbackReverbSTD',
                          '    outputMode = SND_OUTPUTMODE_MONO;\n'
                          '    SndSetAuxProcessingCallbacks(0, SndAuxCallbackReverbSTD')],
 'om before setmusic': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                        ('    SetMusicAndSfxVolume(-1, -1);\n',
                         '    outputMode = SND_OUTPUTMODE_MONO;\n    SetMusicAndSfxVolume(-1, -1);\n')],
 'aramBase local': [('    s32 outputMode;\n', '    s32 outputMode;\n    u32 aramBase;\n'),
                    ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                     '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                     '    aramBase = SOUND_ARAM_BASE;\n'
                     '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                     '    SndAramAllocPtr = aramBase;\n')],
 'aramBase local + om after setmusic': [('    s32 outputMode;\n', '    s32 outputMode;\n    u32 aramBase;\n'),
                                        ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                                         '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                                         '    aramBase = SOUND_ARAM_BASE;\n'
                                         '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                                         '    SndAramAllocPtr = aramBase;\n'),
                                        ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                        ('    SetMusicAndSfxVolume(-1, -1);\n',
                                         '    SetMusicAndSfxVolume(-1, -1);\n    outputMode = SND_OUTPUTMODE_MONO;\n')],
 'helper s32': [('void InitSound(void) {\n',
                 'static inline void SetDefaultOutputMode(s32 mode) {\n'
                 '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        mode = SND_OUTPUTMODE_STEREO;\n'
                 '    }\n'
                 '    SetSoundOutputMode(mode);\n'
                 '}\n'
                 '\n'
                 'void InitSound(void) {\n'),
                ('    s32 outputMode;\n', ''),
                ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                 '    }\n'
                 '    SetSoundOutputMode(outputMode);\n',
                 '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n')],
 'helper s32 + aramBase': [('void InitSound(void) {\n',
                            'static inline void SetDefaultOutputMode(s32 mode) {\n'
                            '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        mode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    SetSoundOutputMode(mode);\n'
                            '}\n'
                            '\n'
                            'void InitSound(void) {\n'),
                           ('    s32 outputMode;\n', ''),
                           ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                           ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    SetSoundOutputMode(outputMode);\n',
                            '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n'),
                           ('    void* arenaHi;\n', '    void* arenaHi;\n    u32 aramBase;\n'),
                           ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                            '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                            '    aramBase = SOUND_ARAM_BASE;\n'
                            '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                            '    SndAramAllocPtr = aramBase;\n')],
 'helper u8': [('void InitSound(void) {\n',
                'static inline void SetDefaultOutputMode(u8 mode) {\n'
                '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                '        mode = SND_OUTPUTMODE_STEREO;\n'
                '    }\n'
                '    SetSoundOutputMode(mode);\n'
                '}\n'
                '\n'
                'void InitSound(void) {\n'),
               ('    s32 outputMode;\n', ''),
               ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
               ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                '    }\n'
                '    SetSoundOutputMode(outputMode);\n',
                '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n')],
 'helper u8 + aramBase': [('void InitSound(void) {\n',
                           'static inline void SetDefaultOutputMode(u8 mode) {\n'
                           '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                           '        mode = SND_OUTPUTMODE_STEREO;\n'
                           '    }\n'
                           '    SetSoundOutputMode(mode);\n'
                           '}\n'
                           '\n'
                           'void InitSound(void) {\n'),
                          ('    s32 outputMode;\n', ''),
                          ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                          ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                           '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                           '    }\n'
                           '    SetSoundOutputMode(outputMode);\n',
                           '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n'),
                          ('    void* arenaHi;\n', '    void* arenaHi;\n    u32 aramBase;\n'),
                          ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                           '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                           '    aramBase = SOUND_ARAM_BASE;\n'
                           '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                           '    SndAramAllocPtr = aramBase;\n')],
 'helper SND_OUTPUTMODE': [('void InitSound(void) {\n',
                            'static inline void SetDefaultOutputMode(SND_OUTPUTMODE mode) {\n'
                            '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        mode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    SetSoundOutputMode(mode);\n'
                            '}\n'
                            '\n'
                            'void InitSound(void) {\n'),
                           ('    s32 outputMode;\n', ''),
                           ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                           ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    SetSoundOutputMode(outputMode);\n',
                            '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n')],
 'helper SND_OUTPUTMODE + aramBase': [('void InitSound(void) {\n',
                                       'static inline void SetDefaultOutputMode(SND_OUTPUTMODE mode) {\n'
                                       '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                       '        mode = SND_OUTPUTMODE_STEREO;\n'
                                       '    }\n'
                                       '    SetSoundOutputMode(mode);\n'
                                       '}\n'
                                       '\n'
                                       'void InitSound(void) {\n'),
                                      ('    s32 outputMode;\n', ''),
                                      ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                      ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                       '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                       '    }\n'
                                       '    SetSoundOutputMode(outputMode);\n',
                                       '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n'),
                                      ('    void* arenaHi;\n', '    void* arenaHi;\n    u32 aramBase;\n'),
                                      ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                                       '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                                       '    aramBase = SOUND_ARAM_BASE;\n'
                                       '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                                       '    SndAramAllocPtr = aramBase;\n')],
 'helper int': [('void InitSound(void) {\n',
                 'static inline void SetDefaultOutputMode(int mode) {\n'
                 '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        mode = SND_OUTPUTMODE_STEREO;\n'
                 '    }\n'
                 '    SetSoundOutputMode(mode);\n'
                 '}\n'
                 '\n'
                 'void InitSound(void) {\n'),
                ('    s32 outputMode;\n', ''),
                ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                 '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                 '    }\n'
                 '    SetSoundOutputMode(outputMode);\n',
                 '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n')],
 'helper int + aramBase': [('void InitSound(void) {\n',
                            'static inline void SetDefaultOutputMode(int mode) {\n'
                            '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        mode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    SetSoundOutputMode(mode);\n'
                            '}\n'
                            '\n'
                            'void InitSound(void) {\n'),
                           ('    s32 outputMode;\n', ''),
                           ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                           ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    SetSoundOutputMode(outputMode);\n',
                            '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n'),
                           ('    void* arenaHi;\n', '    void* arenaHi;\n    u32 aramBase;\n'),
                           ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                            '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                            '    aramBase = SOUND_ARAM_BASE;\n'
                            '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                            '    SndAramAllocPtr = aramBase;\n')],
 'aramBase init at top': [('    void* arenaHi;\n', '    void* arenaHi;\n    u32 aramBase = SOUND_ARAM_BASE;\n'),
                          ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                           '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                           '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                           '    SndAramAllocPtr = aramBase;\n')],
 'aramBase init at top, first decl': [('    void* arenaLo;\n',
                                       '    u32 aramBase = SOUND_ARAM_BASE;\n    void* arenaLo;\n'),
                                      ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                                       '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                                       '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                                       '    SndAramAllocPtr = aramBase;\n')],
 'aramSize local': [('    void* arenaHi;\n', '    void* arenaHi;\n    u32 aramSize;\n'),
                    ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                     '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                     '    aramSize = SOUND_ARAM_BASE - ARGetBaseAddress();\n'
                     '    SndInit(64, 2, 62, 0, aramSize);\n'
                     '    SndAramAllocPtr = SOUND_ARAM_BASE;\n')],
 'inline with local': [('void InitSound(void) {\n',
                        'static inline void InitSoundOutputMode(void) {\n'
                        '    s32 outputMode = SND_OUTPUTMODE_MONO;\n'
                        '\n'
                        '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                        '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                        '    }\n'
                        '    SetSoundOutputMode(outputMode);\n'
                        '}\n'
                        '\n'
                        'void InitSound(void) {\n'),
                       ('    s32 outputMode;\n', ''),
                       ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                       ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                        '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                        '    }\n'
                        '    SetSoundOutputMode(outputMode);\n',
                        '    InitSoundOutputMode();\n')],
 'inline with local, separate init': [('void InitSound(void) {\n',
                                       'static inline void InitSoundOutputMode(void) {\n'
                                       '    s32 outputMode;\n'
                                       '\n'
                                       '    outputMode = SND_OUTPUTMODE_MONO;\n'
                                       '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                       '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                       '    }\n'
                                       '    SetSoundOutputMode(outputMode);\n'
                                       '}\n'
                                       '\n'
                                       'void InitSound(void) {\n'),
                                      ('    s32 outputMode;\n', ''),
                                      ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                      ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                       '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                       '    }\n'
                                       '    SetSoundOutputMode(outputMode);\n',
                                       '    InitSoundOutputMode();\n')],
 'inline with param': [('void InitSound(void) {\n',
                        'static inline void InitSoundOutputMode(s32 mode) {\n'
                        '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                        '        mode = SND_OUTPUTMODE_STEREO;\n'
                        '    }\n'
                        '    SetSoundOutputMode(mode);\n'
                        '}\n'
                        '\n'
                        'void InitSound(void) {\n'),
                       ('    s32 outputMode;\n', ''),
                       ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                       ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                        '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                        '    }\n'
                        '    SetSoundOutputMode(outputMode);\n',
                        '    InitSoundOutputMode(SND_OUTPUTMODE_MONO);\n')],
 'inline returning mode': [('void InitSound(void) {\n',
                            'static inline s32 GetDefaultOutputMode(void) {\n'
                            '    s32 mode = SND_OUTPUTMODE_MONO;\n'
                            '\n'
                            '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        mode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    return mode;\n'
                            '}\n'
                            '\n'
                            'void InitSound(void) {\n'),
                           ('    s32 outputMode;\n', ''),
                           ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                           ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n'
                            '    SetSoundOutputMode(outputMode);\n',
                            '    SetSoundOutputMode(GetDefaultOutputMode());\n')],
 'inline returning mode, kept local': [('void InitSound(void) {\n',
                                        'static inline s32 GetDefaultOutputMode(void) {\n'
                                        '    s32 mode = SND_OUTPUTMODE_MONO;\n'
                                        '\n'
                                        '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                        '        mode = SND_OUTPUTMODE_STEREO;\n'
                                        '    }\n'
                                        '    return mode;\n'
                                        '}\n'
                                        '\n'
                                        'void InitSound(void) {\n'),
                                       ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                       ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                        '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                        '    }\n'
                                        '    SetSoundOutputMode(outputMode);\n',
                                        '    outputMode = GetDefaultOutputMode();\n'
                                        '    SetSoundOutputMode(outputMode);\n')],
 'inline param': [('void InitSound(void) {\n',
                   'static void SetDefaultOutputMode(s32 mode) {\n'
                   '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                   '        mode = SND_OUTPUTMODE_STEREO;\n'
                   '    }\n'
                   '    SetSoundOutputMode(mode);\n'
                   '}\n'
                   '\n'
                   'void InitSound(void) {\n'),
                  ('    s32 outputMode;\n', ''),
                  ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                  ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                   '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                   '    }\n'
                   '    SetSoundOutputMode(outputMode);\n',
                   '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n')],
 'inline ternary': [('void InitSound(void) {\n',
                     'static void SetDefaultOutputMode(void) {\n'
                     '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                     'SND_OUTPUTMODE_MONO);\n'
                     '}\n'
                     '\n'
                     'void InitSound(void) {\n'),
                    ('    s32 outputMode;\n', ''),
                    ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                    ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                     '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                     '    }\n'
                     '    SetSoundOutputMode(outputMode);\n',
                     '    SetDefaultOutputMode();\n')],
 'ternary + aramBase': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                        ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                         '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                         '    }\n',
                         '    outputMode = OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                         'SND_OUTPUTMODE_MONO;\n'),
                        ('    s32 outputMode;\n', '    s32 outputMode;\n    u32 aramBase;\n'),
                        ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                         '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                         '    aramBase = SOUND_ARAM_BASE;\n'
                         '    SndInit(64, 2, 62, 0, aramBase - ARGetBaseAddress());\n'
                         '    SndAramAllocPtr = aramBase;\n')],
 'ternary + aramSize': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                        ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                         '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                         '    }\n',
                         '    outputMode = OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                         'SND_OUTPUTMODE_MONO;\n'),
                        ('    s32 outputMode;\n', '    s32 outputMode;\n    u32 aramBase;\n'),
                        ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                         '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                         '    aramBase = SOUND_ARAM_BASE - ARGetBaseAddress();\n'
                         '    SndInit(64, 2, 62, 0, aramBase);\n'
                         '    SndAramAllocPtr = SOUND_ARAM_BASE;\n')],
 'alloc first': [('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                  '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                  '    SndAramAllocPtr = SOUND_ARAM_BASE;\n'
                  '    SndInit(64, 2, 62, 0, SndAramAllocPtr - ARGetBaseAddress());\n')],
 'ternary + alloc first': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                           ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                            '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                            '    }\n',
                            '    outputMode = OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                            'SND_OUTPUTMODE_MONO;\n'),
                           ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n'
                            '    SndAramAllocPtr = SOUND_ARAM_BASE;\n',
                            '    SndAramAllocPtr = SOUND_ARAM_BASE;\n'
                            '    SndInit(64, 2, 62, 0, SndAramAllocPtr - ARGetBaseAddress());\n')],
 'a1080': [('    arenaLo = OSGetArenaLo();\n'
            '    arenaHi = OSGetArenaHi();\n'
            '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
            '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
            '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
            '    OSSetArenaLo(arenaHi);\n',
            '    arenaLo = OSGetArenaLo();\n'
            '    arenaHi = OSGetArenaHi();\n'
            '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
            '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
            '    OSSetArenaLo(arenaHi);\n')],
 'a1080+ifelse_call': [('    s32 outputMode;\n', ''),
                       ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                       ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                        '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                        '    }\n'
                        '    SetSoundOutputMode(outputMode);\n',
                        '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                        '        SetSoundOutputMode(SND_OUTPUTMODE_STEREO);\n'
                        '    } else {\n'
                        '        SetSoundOutputMode(SND_OUTPUTMODE_MONO);\n'
                        '    }\n'),
                       ('    arenaLo = OSGetArenaLo();\n'
                        '    arenaHi = OSGetArenaHi();\n'
                        '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                        '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                        '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                        '    OSSetArenaLo(arenaHi);\n',
                        '    arenaLo = OSGetArenaLo();\n'
                        '    arenaHi = OSGetArenaHi();\n'
                        '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                        '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
                        '    OSSetArenaLo(arenaHi);\n')],
 'a1080+inline ternary': [('void InitSound(void) {\n',
                           'static void SetDefaultOutputMode(void) {\n'
                           '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                           'SND_OUTPUTMODE_MONO);\n'
                           '}\n'
                           '\n'
                           'void InitSound(void) {\n'),
                          ('    s32 outputMode;\n', ''),
                          ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                          ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                           '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                           '    }\n'
                           '    SetSoundOutputMode(outputMode);\n',
                           '    SetDefaultOutputMode();\n'),
                          ('    arenaLo = OSGetArenaLo();\n'
                           '    arenaHi = OSGetArenaHi();\n'
                           '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                           '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                           '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                           '    OSSetArenaLo(arenaHi);\n',
                           '    arenaLo = OSGetArenaLo();\n'
                           '    arenaHi = OSGetArenaHi();\n'
                           '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                           '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
                           '    OSSetArenaLo(arenaHi);\n')],
 'a1080+inline with param': [('void InitSound(void) {\n',
                              'static inline void InitSoundOutputMode(s32 mode) {\n'
                              '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                              '        mode = SND_OUTPUTMODE_STEREO;\n'
                              '    }\n'
                              '    SetSoundOutputMode(mode);\n'
                              '}\n'
                              '\n'
                              'void InitSound(void) {\n'),
                             ('    s32 outputMode;\n', ''),
                             ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                             ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                              '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                              '    }\n'
                              '    SetSoundOutputMode(outputMode);\n',
                              '    InitSoundOutputMode(SND_OUTPUTMODE_MONO);\n'),
                             ('    arenaLo = OSGetArenaLo();\n'
                              '    arenaHi = OSGetArenaHi();\n'
                              '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                              '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                              '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                              '    OSSetArenaLo(arenaHi);\n',
                              '    arenaLo = OSGetArenaLo();\n'
                              '    arenaHi = OSGetArenaHi();\n'
                              '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                              '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
                              '    OSSetArenaLo(arenaHi);\n')],
 'a1080+inline_param': [('void InitSound(void) {\n',
                         'static void SetDefaultOutputMode(s32 mode) {\n'
                         '    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                         '        mode = SND_OUTPUTMODE_STEREO;\n'
                         '    }\n'
                         '    SetSoundOutputMode(mode);\n'
                         '}\n'
                         '\n'
                         'void InitSound(void) {\n'),
                        ('    s32 outputMode;\n', ''),
                        ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                        ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                         '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                         '    }\n'
                         '    SetSoundOutputMode(outputMode);\n',
                         '    SetDefaultOutputMode(SND_OUTPUTMODE_MONO);\n'),
                        ('    arenaLo = OSGetArenaLo();\n'
                         '    arenaHi = OSGetArenaHi();\n'
                         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                         '    OSSetArenaLo(arenaHi);\n',
                         '    arenaLo = OSGetArenaLo();\n'
                         '    arenaHi = OSGetArenaHi();\n'
                         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                         '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
                         '    OSSetArenaLo(arenaHi);\n')],
 'a1080+ternary_call': [('    s32 outputMode;\n', ''),
                        ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                        ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                         '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                         '    }\n'
                         '    SetSoundOutputMode(outputMode);\n',
                         '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                         'SND_OUTPUTMODE_MONO);\n'),
                        ('    arenaLo = OSGetArenaLo();\n'
                         '    arenaHi = OSGetArenaHi();\n'
                         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                         '    OSSetArenaLo(arenaHi);\n',
                         '    arenaLo = OSGetArenaLo();\n'
                         '    arenaHi = OSGetArenaHi();\n'
                         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                         '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
                         '    OSSetArenaLo(arenaHi);\n')],
 'a1080+ternary_var': [('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                       ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                        '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                        '    }\n'
                        '    SetSoundOutputMode(outputMode);\n',
                        '    outputMode = OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                        'SND_OUTPUTMODE_MONO;\n'
                        '    SetSoundOutputMode(outputMode);\n'),
                       ('    arenaLo = OSGetArenaLo();\n'
                        '    arenaHi = OSGetArenaHi();\n'
                        '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                        '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                        '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                        '    OSSetArenaLo(arenaHi);\n',
                        '    arenaLo = OSGetArenaLo();\n'
                        '    arenaHi = OSGetArenaHi();\n'
                        '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                        '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
                        '    OSSetArenaLo(arenaHi);\n')],
 'b1': [('    arenaLo = OSGetArenaLo();\n'
         '    arenaHi = OSGetArenaHi();\n'
         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
         '    OSSetArenaLo(arenaHi);\n',
         '    arenaLo = OSGetArenaLo();\n'
         '    arenaHi = (void*)OSRoundDown32B(OSGetArenaHi());\n'
         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
         '    OSSetArenaLo(arenaHi);\n')],
 'b2': [('    arenaLo = OSGetArenaLo();\n'
         '    arenaHi = OSGetArenaHi();\n'
         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
         '    OSSetArenaLo(arenaHi);\n',
         '    arenaLo = (void*)OSRoundUp32B(OSGetArenaLo());\n'
         '    arenaHi = OSGetArenaHi();\n'
         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
         '    OSSetArenaLo(arenaHi);\n')],
 'b3_argassign': [('    arenaLo = OSGetArenaLo();\n'
                   '    arenaHi = OSGetArenaHi();\n'
                   '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                   '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                   '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                   '    OSSetArenaLo(arenaHi);\n',
                   '    arenaLo = OSGetArenaLo();\n'
                   '    arenaHi = OSGetArenaHi();\n'
                   '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi = '
                   '(void*)OSRoundDown32B(arenaHi));\n'
                   '    OSSetArenaLo(arenaHi);\n')],
 'b4': [('    arenaLo = OSGetArenaLo();\n'
         '    arenaHi = OSGetArenaHi();\n'
         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
         '    OSSetArenaLo(arenaHi);\n',
         '    arenaLo = OSGetArenaLo();\n'
         '    arenaHi = OSGetArenaHi();\n'
         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi = (void*)OSRoundDown32B(arenaHi));\n'
         '    OSSetArenaLo(arenaHi);\n')],
 'b5_hiFirstGet': [('    arenaLo = OSGetArenaLo();\n'
                    '    arenaHi = OSGetArenaHi();\n'
                    '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                    '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                    '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                    '    OSSetArenaLo(arenaHi);\n',
                    '    arenaHi = OSGetArenaHi();\n'
                    '    arenaLo = OSGetArenaLo();\n'
                    '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                    '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), arenaHi);\n'
                    '    OSSetArenaLo(arenaHi);\n')],
 'b6_lo_round_in_heap_hi_after': [('    arenaLo = OSGetArenaLo();\n'
                                   '    arenaHi = OSGetArenaHi();\n'
                                   '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                   '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                   '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                   '    OSSetArenaLo(arenaHi);\n',
                                   '    arenaLo = OSGetArenaLo();\n'
                                   '    arenaHi = OSGetArenaHi();\n'
                                   '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), '
                                   '(void*)OSRoundDown32B(arenaHi));\n'
                                   '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                   '    OSSetArenaLo(arenaHi);\n')],
 'b7_heapLo': [('    void* arenaHi;\n', '    void* arenaHi;\n    void* heapLo;\n'),
               ('    arenaLo = OSGetArenaLo();\n'
                '    arenaHi = OSGetArenaHi();\n'
                '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                '    OSSetArenaLo(arenaHi);\n',
                '    arenaLo = OSGetArenaLo();\n'
                '    arenaHi = OSGetArenaHi();\n'
                '    heapLo = (void*)OSRoundUp32B(arenaLo);\n'
                '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                '    SoundHeap = OSCreateHeap(heapLo, arenaHi);\n'
                '    OSSetArenaLo(arenaHi);\n')],
 'b8_lo_round_var_unsplit': [('    arenaLo = OSGetArenaLo();\n'
                              '    arenaHi = OSGetArenaHi();\n'
                              '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                              '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                              '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                              '    OSSetArenaLo(arenaHi);\n',
                              '    arenaLo = OSGetArenaLo();\n'
                              '    arenaHi = OSGetArenaHi();\n'
                              '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                              '    SoundHeap = OSCreateHeap(arenaLo, (void*)OSRoundDown32B(arenaHi));\n'
                              '    OSSetArenaLo((void*)OSRoundDown32B(arenaHi));\n')],
 'heap_inline_params': [('void InitSound(void) {\n',
                         'static void InitSoundHeap(void* arenaLo, void* arenaHi) {\n'
                         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                         '    OSSetArenaLo(arenaHi);\n'
                         '}\n'
                         '\n'
                         'void InitSound(void) {\n'),
                        ('    arenaLo = OSGetArenaLo();\n'
                         '    arenaHi = OSGetArenaHi();\n'
                         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                         '    OSSetArenaLo(arenaHi);\n',
                         '    arenaLo = OSGetArenaLo();\n'
                         '    arenaHi = OSGetArenaHi();\n'
                         '    InitSoundHeap(arenaLo, arenaHi);\n')],
 'heap_inline_params_direct': [('void InitSound(void) {\n',
                                'static void InitSoundHeap(void* arenaLo, void* arenaHi) {\n'
                                '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                '    OSSetArenaLo(arenaHi);\n'
                                '}\n'
                                '\n'
                                'void InitSound(void) {\n'),
                               ('    arenaLo = OSGetArenaLo();\n'
                                '    arenaHi = OSGetArenaHi();\n'
                                '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                '    OSSetArenaLo(arenaHi);\n',
                                '    InitSoundHeap(OSGetArenaLo(), OSGetArenaHi());\n'),
                               ('    void* arenaLo;\n    void* arenaHi;\n', '')],
 'hooks_after': [('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n    void* arenaLo;\n    void* arenaHi;\n',
                  '    void* arenaLo;\n'
                  '    void* arenaHi;\n'
                  '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n')],
 'register_arena': [('    void* arenaLo;\n    void* arenaHi;\n',
                     '    register void* arenaLo;\n    register void* arenaHi;\n')],
 'a_cse': [('    arenaLo = OSGetArenaLo();\n'
            '    arenaHi = OSGetArenaHi();\n'
            '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
            '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
            '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
            '    OSSetArenaLo(arenaHi);\n',
            '    arenaLo = OSGetArenaLo();\n'
            '    arenaHi = OSGetArenaHi();\n'
            '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), (void*)OSRoundDown32B(arenaHi));\n'
            '    OSSetArenaLo((void*)OSRoundDown32B(arenaHi));\n')],
 'perm_64_via_om': [('    SndInit(64,', '    outputMode = 64;\n    SndInit(outputMode,')],
 'perm_full': [('    OSSetArenaLo(arenaHi);\n', '    OSSetArenaLo(arenaHi);\n    mode = OSGetSoundMode();\n'),
               ('    s32 outputMode;\n', '    s32 outputMode;\n    u32 mode;\n'),
               ('    SndInit(64,', '    outputMode = 64;\n    SndInit(outputMode,'),
               ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO)', '    if (mode == OS_SOUND_MODE_STEREO)')],
 'voices_local': [('    s32 outputMode;\n', '    s32 outputMode;\n    s32 voices;\n'),
                  ('    SndInit(64,', '    voices = 64;\n    SndInit(voices,')],
 'voices_local_top': [('    s32 outputMode;\n', '    s32 outputMode;\n    s32 voices = 64;\n'),
                      ('    SndInit(64,', '    SndInit(voices,')],
 'dead hi h2 P2': [('#include <wr/wrSpatialSound.h>\n', '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                   ('    AuxReverbStd.tempDisableFX = FALSE;\n',
                    '    AuxReverbStd.tempDisableFX = FALSE;\n    DEBUG_PRINT("%d", (s32)arenaHi / 2);\n')],
 'dead hi ne P2': [('#include <wr/wrSpatialSound.h>\n', '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                   ('    AuxReverbStd.tempDisableFX = FALSE;\n',
                    '    AuxReverbStd.tempDisableFX = FALSE;\n    DEBUG_PRINT("%d", arenaHi != NULL);\n')],
 'dead hi h2 P6': [('#include <wr/wrSpatialSound.h>\n', '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                   ('    SetMusicAndSfxVolume(-1, -1);\n',
                    '    SetMusicAndSfxVolume(-1, -1);\n    DEBUG_PRINT("%d", (s32)arenaHi / 2);\n')],
 'dead hi ne P6': [('#include <wr/wrSpatialSound.h>\n', '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                   ('    SetMusicAndSfxVolume(-1, -1);\n',
                    '    SetMusicAndSfxVolume(-1, -1);\n    DEBUG_PRINT("%d", arenaHi != NULL);\n')],
 'dead hi h2 P8': [('#include <wr/wrSpatialSound.h>\n', '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                   ('    LoadSoundVolumeTables();\n',
                    '    LoadSoundVolumeTables();\n    DEBUG_PRINT("%d", (s32)arenaHi / 2);\n')],
 'dead hi ne P8': [('#include <wr/wrSpatialSound.h>\n', '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                   ('    LoadSoundVolumeTables();\n',
                    '    LoadSoundVolumeTables();\n    DEBUG_PRINT("%d", arenaHi != NULL);\n')],
 'dead hi h2 P10': [('#include <wr/wrSpatialSound.h>\n',
                     '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                    ('    InitSpatialSoundData();\n',
                     '    InitSpatialSoundData();\n    DEBUG_PRINT("%d", (s32)arenaHi / 2);\n')],
 'dead hi ne P10': [('#include <wr/wrSpatialSound.h>\n',
                     '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                    ('    InitSpatialSoundData();\n',
                     '    InitSpatialSoundData();\n    DEBUG_PRINT("%d", arenaHi != NULL);\n')],
 'dead hi h2 P11': [('#include <wr/wrSpatialSound.h>\n',
                     '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                    ('    LoadSoundStateStack(0, 0);\n',
                     '    LoadSoundStateStack(0, 0);\n    DEBUG_PRINT("%d", (s32)arenaHi / 2);\n')],
 'dead hi ne P11': [('#include <wr/wrSpatialSound.h>\n',
                     '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                    ('    LoadSoundStateStack(0, 0);\n',
                     '    LoadSoundStateStack(0, 0);\n    DEBUG_PRINT("%d", arenaHi != NULL);\n')],
 'setarenalo_plain': [('    OSSetArenaLo(arenaLo = arenaHi);\n', '    OSSetArenaLo(arenaHi);\n')],
 'dead argetbase after SndVolume': [('    s32 outputMode;\n', ''),
                                    ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                    ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                     '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                     '    }\n'
                                     '    SetSoundOutputMode(outputMode);\n',
                                     '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? '
                                     'SND_OUTPUTMODE_STEREO : SND_OUTPUTMODE_MONO);\n'),
                                    ('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n',
                                     '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n    u32 base;\n'),
                                    ('#include <wr/wrSpatialSound.h>\n',
                                     '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                                    ('    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());\n',
                                     '    base = ARGetBaseAddress();\n'
                                     '    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - base);\n'),
                                    ('    SndVolume(127, 0, 0xFF);\n',
                                     '    DEBUG_PRINT("ARAM base %d\\n", base != 0);\n    SndVolume(127, 0, 0xFF);\n')],
 'dead sndinit result': [('    s32 outputMode;\n', ''),
                         ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                         ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                          '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                          '    }\n'
                          '    SetSoundOutputMode(outputMode);\n',
                          '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                          'SND_OUTPUTMODE_MONO);\n'),
                         ('    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n',
                          '    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };\n    s32 result;\n'),
                         ('#include <wr/wrSpatialSound.h>\n',
                          '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                         ('    SndInit(64,', '    result = SndInit(64,'),
                         ('    SndVolume(127, 0, 0xFF);\n',
                          '    DEBUG_PRINT("SndInit %d\\n", result != 0);\n    SndVolume(127, 0, 0xFF);\n')],
 'hi rounded twice by shift': [('    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                '    OSSetArenaLo(arenaLo = arenaHi);\n',
                                '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), '
                                '(void*)OSRoundDown32B(arenaHi));\n'
                                '    OSSetArenaLo((void*)(((u32)arenaHi >> 5) << 5));\n')],
 'vn hi: print bounds, 3 spellings, dead read': [('    s32 outputMode;\n', ''),
                                                 ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                                 ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                                  '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                                  '    }\n'
                                                  '    SetSoundOutputMode(outputMode);\n',
                                                  '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? '
                                                  'SND_OUTPUTMODE_STEREO : SND_OUTPUTMODE_MONO);\n'),
                                                 ('#include <wr/wrSpatialSound.h>\n',
                                                  '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                                                 ('    arenaLo = OSGetArenaLo();\n'
                                                  '    arenaHi = OSGetArenaHi();\n'
                                                  '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                                  '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                                  '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                                  '    OSSetArenaLo(arenaLo = arenaHi);\n',
                                                  '    arenaLo = OSGetArenaLo();\n'
                                                  '    arenaHi = OSGetArenaHi();\n'
                                                  '    DEBUG_PRINT("sound heap %08x-%08x\\n", OSRoundUp32B(arenaLo), '
                                                  'OSRoundDown32B(arenaHi));\n'
                                                  '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), '
                                                  '(void*)OSRoundDown32B(arenaHi));\n'
                                                  '    OSSetArenaLo((void*)((s32)arenaHi & ~31));\n'),
                                                 ('    SndVolume(127, 0, 0xFF);\n',
                                                  '    DEBUG_PRINT("%d", ((unsigned int)arenaHi & ~31) / 2);\n'
                                                  '    SndVolume(127, 0, 0xFF);\n')],
 'vn hi: print bounds, one spelling, dead read': [('    s32 outputMode;\n', ''),
                                                  ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                                  ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                                   '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                                   '    }\n'
                                                   '    SetSoundOutputMode(outputMode);\n',
                                                   '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? '
                                                   'SND_OUTPUTMODE_STEREO : SND_OUTPUTMODE_MONO);\n'),
                                                  ('#include <wr/wrSpatialSound.h>\n',
                                                   '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                                                  ('    arenaLo = OSGetArenaLo();\n'
                                                   '    arenaHi = OSGetArenaHi();\n'
                                                   '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                                   '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                                   '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                                   '    OSSetArenaLo(arenaLo = arenaHi);\n',
                                                   '    arenaLo = OSGetArenaLo();\n'
                                                   '    arenaHi = OSGetArenaHi();\n'
                                                   '    DEBUG_PRINT("sound heap %08x-%08x\\n", OSRoundUp32B(arenaLo), '
                                                   'OSRoundDown32B(arenaHi));\n'
                                                   '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), '
                                                   '(void*)OSRoundDown32B(arenaHi));\n'
                                                   '    OSSetArenaLo((void*)OSRoundDown32B(arenaHi));\n'),
                                                  ('    SndVolume(127, 0, 0xFF);\n',
                                                   '    DEBUG_PRINT("%d", (s32)OSRoundDown32B(arenaHi) / 2);\n'
                                                   '    SndVolume(127, 0, 0xFF);\n')],
 'vn hi: hascall arg, dead read': [('    s32 outputMode;\n', ''),
                                   ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                   ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                    '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                    '    }\n'
                                    '    SetSoundOutputMode(outputMode);\n',
                                    '    SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? '
                                    'SND_OUTPUTMODE_STEREO : SND_OUTPUTMODE_MONO);\n'),
                                   ('#include <wr/wrSpatialSound.h>\n',
                                    '#include <wr/wrSpatialSound.h>\n#include <wr/debugprint.h>\n'),
                                   ('    arenaLo = OSGetArenaLo();\n'
                                    '    arenaHi = OSGetArenaHi();\n'
                                    '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                    '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                    '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                    '    OSSetArenaLo(arenaLo = arenaHi);\n',
                                    '    arenaLo = OSGetArenaLo();\n'
                                    '    SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), '
                                    '(void*)OSRoundDown32B(arenaHi = OSGetArenaHi()));\n'
                                    '    OSSetArenaLo((void*)OSRoundDown32B(arenaHi));\n'),
                                   ('    SndVolume(127, 0, 0xFF);\n',
                                    '    DEBUG_PRINT("%d", ((s32)arenaHi & ~31) / 2);\n'
                                    '    SndVolume(127, 0, 0xFF);\n')],
 'vn hi: print size, heapLo/heapHi locals, dead read': [('    s32 outputMode;\n', ''),
                                                        ('    outputMode = SND_OUTPUTMODE_MONO;\n', ''),
                                                        ('    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {\n'
                                                         '        outputMode = SND_OUTPUTMODE_STEREO;\n'
                                                         '    }\n'
                                                         '    SetSoundOutputMode(outputMode);\n',
                                                         '    SetSoundOutputMode(OSGetSoundMode() == '
                                                         'OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : '
                                                         'SND_OUTPUTMODE_MONO);\n'),
                                                        ('#include <wr/wrSpatialSound.h>\n',
                                                         '#include <wr/wrSpatialSound.h>\n'
                                                         '#include <wr/debugprint.h>\n'),
                                                        ('    void* arenaHi;\n',
                                                         '    void* arenaHi;\n    void* heapLo;\n    void* heapHi;\n'),
                                                        ('    arenaLo = OSGetArenaLo();\n'
                                                         '    arenaHi = OSGetArenaHi();\n'
                                                         '    arenaLo = (void*)OSRoundUp32B(arenaLo);\n'
                                                         '    arenaHi = (void*)OSRoundDown32B(arenaHi);\n'
                                                         '    SoundHeap = OSCreateHeap(arenaLo, arenaHi);\n'
                                                         '    OSSetArenaLo(arenaLo = arenaHi);\n',
                                                         '    arenaLo = OSGetArenaLo();\n'
                                                         '    arenaHi = OSGetArenaHi();\n'
                                                         '    DEBUG_PRINT("sound heap %d bytes\\n", '
                                                         'OSRoundDown32B(arenaHi) - OSRoundUp32B(arenaLo));\n'
                                                         '    heapLo = (void*)OSRoundUp32B(arenaLo);\n'
                                                         '    heapHi = (void*)OSRoundDown32B(arenaHi);\n'
                                                         '    SoundHeap = OSCreateHeap(heapLo, heapHi);\n'
                                                         '    OSSetArenaLo(heapHi);\n'),
                                                        ('    SndVolume(127, 0, 0xFF);\n',
                                                         '    DEBUG_PRINT("%d", (s32)heapHi / 2);\n'
                                                         '    SndVolume(127, 0, 0xFF);\n')]}

TRIED = {'ternary_call': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'ternary_var': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'ifelse_call': "2026-12-04: 33/13 against the source's 23/3; seeded from an earlier agent's scratch file",
 'u8_ternary_var': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'mono_after_sndvol': "2026-12-04: 31/10 against the source's 23/3; seeded from an earlier agent's scratch file",
 'ifelse_var': "2026-12-04: 33/12 against the source's 23/3; seeded from an earlier agent's scratch file",
 'heap_inline': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'hooks_last': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'mode_first': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'mode_first_u8': "2026-12-04: 23/4 against the source's 23/3; seeded from an earlier agent's scratch file",
 'arena_u32': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'arena_direct': "2026-12-04: 25/7 against the source's 23/3; seeded from an earlier agent's scratch file",
 'cmp_call': "2026-12-04: 36/17 against the source's 23/3; seeded from an earlier agent's scratch file",
 'cmp_var': "2026-12-04: 36/17 against the source's 23/3; seeded from an earlier agent's scratch file",
 'zero_by_mode': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'mode_before_sndinit': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'mode_top': "2026-12-04: 22/2 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline_void': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline_ret': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline_ret2': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline_param': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'arena_hi_first': "2026-12-06: 23/3 against the source's 23/3",
 'om after tempDisable': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'om after variation': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'om before callbacks': "2026-12-04: 31/10 against the source's 23/3; seeded from an earlier agent's scratch file",
 'om before setmusic': "2026-12-04: 31/10 against the source's 23/3; seeded from an earlier agent's scratch file",
 'aramBase local': "2026-12-05: 29/5 against the source's 23/3",
 'aramBase local + om after setmusic': "2026-12-04: 35/12 against the source's 23/3; seeded from an earlier agent's "
                                       'scratch file',
 'helper s32': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'helper s32 + aramBase': "2026-12-04: 32/11 against the source's 23/3; seeded from an earlier agent's scratch file",
 'helper u8': "2026-12-04: 29/10 against the source's 23/3; seeded from an earlier agent's scratch file",
 'helper u8 + aramBase': "2026-12-04: 33/12 against the source's 23/3; seeded from an earlier agent's scratch file",
 'helper SND_OUTPUTMODE': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'helper SND_OUTPUTMODE + aramBase': "2026-12-04: 32/11 against the source's 23/3; seeded from an earlier agent's "
                                     'scratch file',
 'helper int': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'helper int + aramBase': "2026-12-04: 32/11 against the source's 23/3; seeded from an earlier agent's scratch file",
 'aramBase init at top': "2026-12-04: 29/7 against the source's 23/3; seeded from an earlier agent's scratch file",
 'aramBase init at top, first decl': "2026-12-04: 29/7 against the source's 23/3; seeded from an earlier agent's "
                                     'scratch file',
 'aramSize local': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline with local': "2026-12-04: did not compile against the source's 23/3; seeded from an earlier agent's scratch "
                      'file',
 'inline with local, separate init': "2026-12-04: 23/3 against the source's 23/3; seeded from an earlier agent's "
                                     'scratch file',
 'inline with param': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline returning mode': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline returning mode, kept local': "2026-12-04: 24/5 against the source's 23/3; seeded from an earlier agent's "
                                      'scratch file',
 'inline param': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'inline ternary': "2026-12-04: 28/9 against the source's 23/3; seeded from an earlier agent's scratch file",
 'ternary + aramBase': "2026-12-05: 32/11 against the source's 23/3",
 'ternary + aramSize': "2026-12-05: 28/9 against the source's 23/3",
 'alloc first': "2026-12-05: 35/15 against the source's 23/3",
 'ternary + alloc first': "2026-12-05: 40/22 against the source's 23/3",
 'a1080': "2026-12-06: 24/7 against the source's 23/3",
 'a1080+ifelse_call': "2026-12-06: 26/10 against the source's 23/3",
 'a1080+inline ternary': "2026-12-06: 21/6 against the source's 23/3",
 'a1080+inline with param': "2026-12-06: 21/6 against the source's 23/3",
 'a1080+inline_param': "2026-12-06: 21/6 against the source's 23/3",
 'a1080+ternary_call': "2026-12-06: 21/6 against the source's 23/3",
 'a1080+ternary_var': "2026-12-06: 21/6 against the source's 23/3",
 'b1': "2026-12-06: 23/3 against the source's 23/3",
 'b2': "2026-12-06: 25/7 against the source's 23/3",
 'b3_argassign': "2026-12-06: 24/5 against the source's 23/3; fakematch",
 'b4': "2026-12-06: 25/4 against the source's 23/3; fakematch",
 'b5_hiFirstGet': "2026-12-06: 26/10 against the source's 23/3",
 'b6_lo_round_in_heap_hi_after': "2026-12-06: 24/5 against the source's 23/3",
 'b7_heapLo': "2026-12-06: 23/3 against the source's 23/3",
 'b8_lo_round_var_unsplit': "2026-12-06: 25/4 against the source's 23/3",
 'heap_inline_params': "2026-12-06: 23/3 against the source's 23/3",
 'heap_inline_params_direct': "2026-12-06: 26/7 against the source's 23/3",
 'hooks_after': "2026-12-06: 23/3 against the source's 23/3",
 'register_arena': "2026-12-06: 23/3 against the source's 23/3",
 'a_cse': "2026-12-06: 24/5 against the source's 23/3",
 'perm_64_via_om': "2026-12-07: 28/9 against the source's 23/3; fakematch",
 'perm_full': "2026-12-07: 4/3 against the source's 23/3; fakematch",
 'voices_local': "2026-12-07: 23/3 against the source's 23/3",
 'voices_local_top': "2026-12-07: 23/3 against the source's 23/3",
 'dead hi h2 P2': "2026-12-07: 23/5 against the source's 23/3; fakematch",
 'dead hi ne P2': "2026-12-07: 27/5 against the source's 23/3; fakematch",
 'dead hi h2 P6': "2026-12-07: 24/6 against the source's 23/3; fakematch",
 'dead hi ne P6': "2026-12-07: 24/6 against the source's 23/3; fakematch",
 'dead hi h2 P8': "2026-12-07: 24/6 against the source's 23/3; fakematch",
 'dead hi ne P8': "2026-12-07: 24/6 against the source's 23/3; fakematch",
 'dead hi h2 P10': "2026-12-07: 24/6 against the source's 23/3; fakematch",
 'dead hi ne P10': "2026-12-07: 24/6 against the source's 23/3; fakematch",
 'dead hi h2 P11': "2026-12-07: 16/5 against the source's 23/3; fakematch",
 'dead hi ne P11': "2026-12-07: 16/5 against the source's 23/3; fakematch",
 'setarenalo_plain': "2026-12-09: 23/3 against the source's 23/3; 2026-12-09",
 'dead argetbase after SndVolume': "2026-12-09: 2/1 against the source's 23/3; 2026-12-09: diagnostic dead reads; "
                                   'fakematch',
 'dead sndinit result': "2026-12-09: 29/9 against the source's 23/3; 2026-12-09: diagnostic dead reads; fakematch",
 'hi rounded twice by shift': "2026-12-09: 7/4 against the source's 23/3; 2026-12-09",
 'vn hi: print bounds, 3 spellings, dead read': "2026-12-10: 0/0 against the source's 23/3; 2026-12-10: diagnostics of "
                                                'the rounded arenaHi as a codegen temp (backend value numbering); '
                                                'fakematch',
 'vn hi: print bounds, one spelling, dead read': "2026-12-10: 20/4 against the source's 23/3; 2026-12-10: diagnostics "
                                                 'of the rounded arenaHi as a codegen temp (backend value numbering); '
                                                 'fakematch',
 'vn hi: hascall arg, dead read': "2026-12-10: 5/4 against the source's 23/3; 2026-12-10: diagnostics of the rounded "
                                  'arenaHi as a codegen temp (backend value numbering); fakematch',
 'vn hi: print size, heapLo/heapHi locals, dead read': "2026-12-10: 22/3 against the source's 23/3; 2026-12-10: "
                                                       'diagnostics of the rounded arenaHi as a codegen temp (backend '
                                                       'value numbering); fakematch'}
