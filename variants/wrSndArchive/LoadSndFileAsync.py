# Spellings tried on wrSndArchive:LoadSndFileAsync, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'no copy': [('    char* n; // fakematch\n\n    n = name;\n    offset = FindSndFileOffset(n, &size);',
              '    offset = FindSndFileOffset(name, &size);')],
 'copy declared first': [('void* LoadSndFileAsync(char* name, u32* outSize, s32 useCurrHeap, DVDCallback callback, s32 '
                          'prio) {\n'
                          '    u32 size;',
                          'void* LoadSndFileAsync(char* name, u32* outSize, s32 useCurrHeap, DVDCallback callback, s32 '
                          'prio) {\n'
                          '    char* n;\n'
                          '    u32 size;'),
                         ('    char* n; // fakematch\n\n', '\n')],
 'copy as initializer': [('    char* n; // fakematch\n\n    n = name;\n    offset = FindSndFileOffset(n, &size);',
                          '    char* n = name;\n\n    offset = FindSndFileOffset(n, &size);')],
 'diagnostic: inline writes its name': [('    char* n; // fakematch\n'
                                         '\n'
                                         '    n = name;\n'
                                         '    offset = FindSndFileOffset(n, &size);',
                                         '    offset = FindSndFileOffset(name, &size);'),
                                        ('    if (!SndDataArchiveIsOpen) {\n        return -1;\n    }\n    for (entry',
                                         '    if (!SndDataArchiveIsOpen) {\n'
                                         '        return -1;\n'
                                         '    }\n'
                                         '    name = name;\n'
                                         '    for (entry')],
 'name passed as cast': [('    char* n; // fakematch\n\n    n = name;\n    offset = FindSndFileOffset(n, &size);',
                          '    offset = FindSndFileOffset((char*)name, &size);')]}

TRIED = {'no copy': "2026-12-08: 2/0 against the source's 0/0",
 'copy declared first': "2026-12-08: 7/0 against the source's 0/0",
 'copy as initializer': "2026-12-08: 0/0 against the source's 0/0",
 'diagnostic: inline writes its name': "2026-12-08: 7/0 against the source's 0/0",
 'name passed as cast': "2026-12-08: 2/0 against the source's 0/0"}
