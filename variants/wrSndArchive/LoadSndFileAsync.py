# Spellings tried on wrSndArchive:LoadSndFileAsync, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'array_param': [('void* LoadSndFileAsync(char* name, u32* outSize',
                  'void* LoadSndFileAsync(char name[], u32* outSize')],
 'register_param': [('void* LoadSndFileAsync(char* name, u32* outSize',
                     'void* LoadSndFileAsync(register char* name, u32* outSize')],
 'cast_arg': [('offset = FindSndFileOffset(name, &size);\n'
               '    if (offset < 0) {\n'
               '        return NULL;\n'
               '    }\n'
               '    if (!useCurrHeap) {\n'
               '        buf = OSAllocFromHeap(SoundHeap, size);\n'
               '    } else {\n'
               '        buf = OSAllocFromHeap(__OSCurrHeap, size);\n'
               '    }\n'
               '    if (buf == NULL) {\n'
               '        if (outSize != NULL) {\n'
               '            *outSize = 0;\n'
               '        }\n'
               '        return NULL;\n'
               '    }\n'
               '    DVDReadAsyncPrio',
               'offset = FindSndFileOffset((char*)name, &size);\n'
               '    if (offset < 0) {\n'
               '        return NULL;\n'
               '    }\n'
               '    if (!useCurrHeap) {\n'
               '        buf = OSAllocFromHeap(SoundHeap, size);\n'
               '    } else {\n'
               '        buf = OSAllocFromHeap(__OSCurrHeap, size);\n'
               '    }\n'
               '    if (buf == NULL) {\n'
               '        if (outSize != NULL) {\n'
               '            *outSize = 0;\n'
               '        }\n'
               '        return NULL;\n'
               '    }\n'
               '    DVDReadAsyncPrio')],
 'junk_name_copy_last': [('    s32 offset;\n\n    offset = FindSndFileOffset(name, &size);',
                          '    s32 offset;\n    char* n;\n\n    n = name;\n    offset = FindSndFileOffset(n, &size);')]}

TRIED = {'array_param': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'register_param': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'cast_arg': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'junk_name_copy_last': "2026-12-05: 0/0 against the source's 2/0; fakematch"}
