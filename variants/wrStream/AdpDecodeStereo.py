# Spellings tried on wrStream:AdpDecodeStereo, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'u8 frame, (s8) casts': [('    s8* frame;\n', '    u8* frame;\n'),
                          ('        frame = (s8*)(src + off);\n', '        frame = src + off;\n'),
                          ('            header = frame[0];\n', '            header = (s8)frame[0];\n'),
                          ('            header = frame[1];\n', '            header = (s8)frame[1];\n'),
                          ('frame[i + 4] & 0xF', '(s8)frame[i + 4] & 0xF'),
                          ('frame[i + 4] >> 4', '(s8)frame[i + 4] >> 4')],
 '(s8) casts': [('            header = frame[0];\n', '            header = (s8)frame[0];\n'),
                ('            header = frame[1];\n', '            header = (s8)frame[1];\n')],
 '(int) casts': [('            header = frame[0];\n', '            header = (int)frame[0];\n'),
                 ('            header = frame[1];\n', '            header = (int)frame[1];\n')],
 's16 header cast': [('    int header;\n', '    s16 header;\n')],
 'header s32': [('    int header;\n', '    s32 header;\n')],
 'header long': [('    int header;\n', '    long header;\n')],
 'header u32': [('    int header;\n', '    u32 header;\n')],
 'header u16': [('    int header;\n', '    u16 header;\n')],
 'header unsigned': [('    int header;\n', '    unsigned int header;\n')],
 '(s16)': [('            header = frame[0];\n', '            header = (s16)frame[0];\n'),
           ('            header = frame[1];\n', '            header = (s16)frame[1];\n')],
 '*(frame+n)': [('            header = frame[0];\n', '            header = *(frame + 0);\n'),
                ('            header = frame[1];\n', '            header = *(frame + 1);\n')],
 '(char)': [('            header = frame[0];\n', '            header = (char)frame[0];\n'),
            ('            header = frame[1];\n', '            header = (char)frame[1];\n')],
 '(signed char)': [('            header = frame[0];\n', '            header = (signed char)frame[0];\n'),
                   ('            header = frame[1];\n', '            header = (signed char)frame[1];\n')],
 'u8 frame (s8)(u8)': [('            header = frame[0];\n', '            header = (s8)(u8)frame[0];\n'),
                       ('            header = frame[1];\n', '            header = (s8)(u8)frame[1];\n')],
 'src index': [('            header = frame[0];\n', '            header = (s8)src[off + 0];\n'),
               ('            header = frame[1];\n', '            header = (s8)src[off + 1];\n')],
 'count init back': [('    int count;\n', '    int count = 0;\n'), ('for (off = 0, count = 0;', 'for (off = 0;')],
 'direct': [('            header = frame[0];\n'
             '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n'
             '            header = frame[1];\n'
             '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
             '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, volume);\n'
             '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, volume);\n'),
            ('    int header;\n', '')],
 'data_local': [('            header = frame[0];\n'
                 '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n'
                 '            header = frame[1];\n'
                 '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                 '            data = frame[i + 4];\n'
                 '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], data & 0xF, volume);\n'
                 '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], data >> 4, volume);\n'),
                ('    int header;\n', '    int data;\n')],
 'frame_signed_char': [('    s8* frame;\n', '    signed char* frame;\n'),
                       ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b_0': [('    int header;\n', '    int header;\n    s8 b;\n'),
         ('header = frame[0];', 'b = frame[0];\n            header = b;'),
         ('header = frame[1];', 'b = frame[1];\n            header = b;')],
 'b_1': [('    int header;\n', '    s8 b;\n    int header;\n'),
         ('header = frame[0];', 'b = frame[0];\n            header = b;'),
         ('header = frame[1];', 'b = frame[1];\n            header = b;')],
 'b_top': [('    int header;\n', ''),
           ('    int off;\n', '    s8 b;\n    int off;\n'),
           ('    s16 buf', '    int header;\n    s16 buf'),
           ('header = frame[0];', 'b = frame[0];\n            header = b;'),
           ('header = frame[1];', 'b = frame[1];\n            header = b;')],
 'b s32': [('    int header;\n', '    int header;\n    s32 b;\n'),
           ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
           ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b long': [('    int header;\n', '    int header;\n    long b;\n'),
            ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
            ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b int': [('    int header;\n', '    int header;\n    int b;\n'),
           ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
           ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b s16': [('    int header;\n', '    int header;\n    s16 b;\n'),
           ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
           ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b u32': [('    int header;\n', '    int header;\n    u32 b;\n'),
           ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
           ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b char frame None': [('    int header;\n', '    int header;\n    char b;\n'),
                       ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                       ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b char frame char': [('    int header;\n', '    int header;\n    char b;\n'),
                       ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                       ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                       ('    s8* frame;\n', '    char* frame;\n'),
                       ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b char frame u8': [('    int header;\n', '    int header;\n    char b;\n'),
                     ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                     ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                     ('    s8* frame;\n', '    u8* frame;\n'),
                     ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b char frame signed char': [('    int header;\n', '    int header;\n    char b;\n'),
                              ('            header = frame[0];\n',
                               '            b = frame[0];\n            header = b;\n'),
                              ('            header = frame[1];\n',
                               '            b = frame[1];\n            header = b;\n'),
                              ('    s8* frame;\n', '    signed char* frame;\n'),
                              ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b signed char frame None': [('    int header;\n', '    int header;\n    signed char b;\n'),
                              ('            header = frame[0];\n',
                               '            b = frame[0];\n            header = b;\n'),
                              ('            header = frame[1];\n',
                               '            b = frame[1];\n            header = b;\n')],
 'b signed char frame char': [('    int header;\n', '    int header;\n    signed char b;\n'),
                              ('            header = frame[0];\n',
                               '            b = frame[0];\n            header = b;\n'),
                              ('            header = frame[1];\n',
                               '            b = frame[1];\n            header = b;\n'),
                              ('    s8* frame;\n', '    char* frame;\n'),
                              ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b signed char frame u8': [('    int header;\n', '    int header;\n    signed char b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = b;\n'),
                            ('    s8* frame;\n', '    u8* frame;\n'),
                            ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b signed char frame signed char': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                     ('            header = frame[0];\n',
                                      '            b = frame[0];\n            header = b;\n'),
                                     ('            header = frame[1];\n',
                                      '            b = frame[1];\n            header = b;\n'),
                                     ('    s8* frame;\n', '    signed char* frame;\n'),
                                     ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b s8 frame char': [('    int header;\n', '    int header;\n    s8 b;\n'),
                     ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                     ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                     ('    s8* frame;\n', '    char* frame;\n'),
                     ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b s8 frame u8': [('    int header;\n', '    int header;\n    s8 b;\n'),
                   ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                   ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                   ('    s8* frame;\n', '    u8* frame;\n'),
                   ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b s8 frame signed char': [('    int header;\n', '    int header;\n    s8 b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = b;\n'),
                            ('    s8* frame;\n', '    signed char* frame;\n'),
                            ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b u8 frame None': [('    int header;\n', '    int header;\n    u8 b;\n'),
                     ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                     ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b u8 frame char': [('    int header;\n', '    int header;\n    u8 b;\n'),
                     ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                     ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                     ('    s8* frame;\n', '    char* frame;\n'),
                     ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b u8 frame u8': [('    int header;\n', '    int header;\n    u8 b;\n'),
                   ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                   ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                   ('    s8* frame;\n', '    u8* frame;\n'),
                   ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b u8 frame signed char': [('    int header;\n', '    int header;\n    u8 b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = b;\n'),
                            ('    s8* frame;\n', '    signed char* frame;\n'),
                            ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b int frame char': [('    int header;\n', '    int header;\n    int b;\n'),
                      ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                      ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                      ('    s8* frame;\n', '    char* frame;\n'),
                      ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b int frame u8': [('    int header;\n', '    int header;\n    int b;\n'),
                    ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                    ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                    ('    s8* frame;\n', '    u8* frame;\n'),
                    ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b int frame signed char': [('    int header;\n', '    int header;\n    int b;\n'),
                             ('            header = frame[0];\n',
                              '            b = frame[0];\n            header = b;\n'),
                             ('            header = frame[1];\n',
                              '            b = frame[1];\n            header = b;\n'),
                             ('    s8* frame;\n', '    signed char* frame;\n'),
                             ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b s32 frame char': [('    int header;\n', '    int header;\n    s32 b;\n'),
                      ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                      ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                      ('    s8* frame;\n', '    char* frame;\n'),
                      ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b s32 frame u8': [('    int header;\n', '    int header;\n    s32 b;\n'),
                    ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                    ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                    ('    s8* frame;\n', '    u8* frame;\n'),
                    ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b s32 frame signed char': [('    int header;\n', '    int header;\n    s32 b;\n'),
                             ('            header = frame[0];\n',
                              '            b = frame[0];\n            header = b;\n'),
                             ('            header = frame[1];\n',
                              '            b = frame[1];\n            header = b;\n'),
                             ('    s8* frame;\n', '    signed char* frame;\n'),
                             ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b short frame None': [('    int header;\n', '    int header;\n    short b;\n'),
                        ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                        ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n')],
 'b short frame char': [('    int header;\n', '    int header;\n    short b;\n'),
                        ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                        ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                        ('    s8* frame;\n', '    char* frame;\n'),
                        ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b short frame u8': [('    int header;\n', '    int header;\n    short b;\n'),
                      ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                      ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                      ('    s8* frame;\n', '    u8* frame;\n'),
                      ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b short frame signed char': [('    int header;\n', '    int header;\n    short b;\n'),
                               ('            header = frame[0];\n',
                                '            b = frame[0];\n            header = b;\n'),
                               ('            header = frame[1];\n',
                                '            b = frame[1];\n            header = b;\n'),
                               ('    s8* frame;\n', '    signed char* frame;\n'),
                               ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b s16 frame char': [('    int header;\n', '    int header;\n    s16 b;\n'),
                      ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                      ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                      ('    s8* frame;\n', '    char* frame;\n'),
                      ('frame = (s8*)(src + off);', 'frame = (char*)(src + off);')],
 'b s16 frame u8': [('    int header;\n', '    int header;\n    s16 b;\n'),
                    ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                    ('            header = frame[1];\n', '            b = frame[1];\n            header = b;\n'),
                    ('    s8* frame;\n', '    u8* frame;\n'),
                    ('frame = (s8*)(src + off);', 'frame = (u8*)(src + off);')],
 'b s16 frame signed char': [('    int header;\n', '    int header;\n    s16 b;\n'),
                             ('            header = frame[0];\n',
                              '            b = frame[0];\n            header = b;\n'),
                             ('            header = frame[1];\n',
                              '            b = frame[1];\n            header = b;\n'),
                             ('    s8* frame;\n', '    signed char* frame;\n'),
                             ('frame = (s8*)(src + off);', 'frame = (signed char*)(src + off);')],
 'b u8 (s8) frame None': [('    int header;\n', '    int header;\n    u8 b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (s8)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (s8)b;\n')],
 'b u8 (s8) frame u8': [('    int header;\n', '    int header;\n    u8 b;\n'),
                        ('            header = frame[0];\n',
                         '            b = frame[0];\n            header = (s8)b;\n'),
                        ('            header = frame[1];\n',
                         '            b = frame[1];\n            header = (s8)b;\n'),
                        ('    s8* frame;\n', '    u8* frame;\n'),
                        ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b u8 (char) frame None': [('    int header;\n', '    int header;\n    u8 b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = (char)b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = (char)b;\n')],
 'b u8 (char) frame u8': [('    int header;\n', '    int header;\n    u8 b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (char)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (char)b;\n'),
                          ('    s8* frame;\n', '    u8* frame;\n'),
                          ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b u8 (signed char) frame None': [('    int header;\n', '    int header;\n    u8 b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (signed char)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (signed char)b;\n')],
 'b u8 (signed char) frame u8': [('    int header;\n', '    int header;\n    u8 b;\n'),
                                 ('            header = frame[0];\n',
                                  '            b = frame[0];\n            header = (signed char)b;\n'),
                                 ('            header = frame[1];\n',
                                  '            b = frame[1];\n            header = (signed char)b;\n'),
                                 ('    s8* frame;\n', '    u8* frame;\n'),
                                 ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b u8 (u8) frame None': [('    int header;\n', '    int header;\n    u8 b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (u8)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (u8)b;\n')],
 'b u8 (u8) frame u8': [('    int header;\n', '    int header;\n    u8 b;\n'),
                        ('            header = frame[0];\n',
                         '            b = frame[0];\n            header = (u8)b;\n'),
                        ('            header = frame[1];\n',
                         '            b = frame[1];\n            header = (u8)b;\n'),
                        ('    s8* frame;\n', '    u8* frame;\n'),
                        ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b u8 (int) frame None': [('    int header;\n', '    int header;\n    u8 b;\n'),
                           ('            header = frame[0];\n',
                            '            b = frame[0];\n            header = (int)b;\n'),
                           ('            header = frame[1];\n',
                            '            b = frame[1];\n            header = (int)b;\n')],
 'b u8 (int) frame u8': [('    int header;\n', '    int header;\n    u8 b;\n'),
                         ('            header = frame[0];\n',
                          '            b = frame[0];\n            header = (int)b;\n'),
                         ('            header = frame[1];\n',
                          '            b = frame[1];\n            header = (int)b;\n'),
                         ('    s8* frame;\n', '    u8* frame;\n'),
                         ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b u8 (s16) frame None': [('    int header;\n', '    int header;\n    u8 b;\n'),
                           ('            header = frame[0];\n',
                            '            b = frame[0];\n            header = (s16)b;\n'),
                           ('            header = frame[1];\n',
                            '            b = frame[1];\n            header = (s16)b;\n')],
 'b u8 (s16) frame u8': [('    int header;\n', '    int header;\n    u8 b;\n'),
                         ('            header = frame[0];\n',
                          '            b = frame[0];\n            header = (s16)b;\n'),
                         ('            header = frame[1];\n',
                          '            b = frame[1];\n            header = (s16)b;\n'),
                         ('    s8* frame;\n', '    u8* frame;\n'),
                         ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b char (s8) frame None': [('    int header;\n', '    int header;\n    char b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = (s8)b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = (s8)b;\n')],
 'b char (s8) frame u8': [('    int header;\n', '    int header;\n    char b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (s8)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (s8)b;\n'),
                          ('    s8* frame;\n', '    u8* frame;\n'),
                          ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b char (char) frame None': [('    int header;\n', '    int header;\n    char b;\n'),
                              ('            header = frame[0];\n',
                               '            b = frame[0];\n            header = (char)b;\n'),
                              ('            header = frame[1];\n',
                               '            b = frame[1];\n            header = (char)b;\n')],
 'b char (char) frame u8': [('    int header;\n', '    int header;\n    char b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = (char)b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = (char)b;\n'),
                            ('    s8* frame;\n', '    u8* frame;\n'),
                            ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b char (signed char) frame None': [('    int header;\n', '    int header;\n    char b;\n'),
                                     ('            header = frame[0];\n',
                                      '            b = frame[0];\n            header = (signed char)b;\n'),
                                     ('            header = frame[1];\n',
                                      '            b = frame[1];\n            header = (signed char)b;\n')],
 'b char (signed char) frame u8': [('    int header;\n', '    int header;\n    char b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (signed char)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (signed char)b;\n'),
                                   ('    s8* frame;\n', '    u8* frame;\n'),
                                   ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b char (u8) frame None': [('    int header;\n', '    int header;\n    char b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = (u8)b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = (u8)b;\n')],
 'b char (u8) frame u8': [('    int header;\n', '    int header;\n    char b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (u8)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (u8)b;\n'),
                          ('    s8* frame;\n', '    u8* frame;\n'),
                          ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b char (int) frame None': [('    int header;\n', '    int header;\n    char b;\n'),
                             ('            header = frame[0];\n',
                              '            b = frame[0];\n            header = (int)b;\n'),
                             ('            header = frame[1];\n',
                              '            b = frame[1];\n            header = (int)b;\n')],
 'b char (int) frame u8': [('    int header;\n', '    int header;\n    char b;\n'),
                           ('            header = frame[0];\n',
                            '            b = frame[0];\n            header = (int)b;\n'),
                           ('            header = frame[1];\n',
                            '            b = frame[1];\n            header = (int)b;\n'),
                           ('    s8* frame;\n', '    u8* frame;\n'),
                           ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b char (s16) frame None': [('    int header;\n', '    int header;\n    char b;\n'),
                             ('            header = frame[0];\n',
                              '            b = frame[0];\n            header = (s16)b;\n'),
                             ('            header = frame[1];\n',
                              '            b = frame[1];\n            header = (s16)b;\n')],
 'b char (s16) frame u8': [('    int header;\n', '    int header;\n    char b;\n'),
                           ('            header = frame[0];\n',
                            '            b = frame[0];\n            header = (s16)b;\n'),
                           ('            header = frame[1];\n',
                            '            b = frame[1];\n            header = (s16)b;\n'),
                           ('    s8* frame;\n', '    u8* frame;\n'),
                           ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b s8 (s8) frame None': [('    int header;\n', '    int header;\n    s8 b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (s8)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (s8)b;\n')],
 'b s8 (s8) frame u8': [('    int header;\n', '    int header;\n    s8 b;\n'),
                        ('            header = frame[0];\n',
                         '            b = frame[0];\n            header = (s8)b;\n'),
                        ('            header = frame[1];\n',
                         '            b = frame[1];\n            header = (s8)b;\n'),
                        ('    s8* frame;\n', '    u8* frame;\n'),
                        ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b s8 (char) frame None': [('    int header;\n', '    int header;\n    s8 b;\n'),
                            ('            header = frame[0];\n',
                             '            b = frame[0];\n            header = (char)b;\n'),
                            ('            header = frame[1];\n',
                             '            b = frame[1];\n            header = (char)b;\n')],
 'b s8 (char) frame u8': [('    int header;\n', '    int header;\n    s8 b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (char)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (char)b;\n'),
                          ('    s8* frame;\n', '    u8* frame;\n'),
                          ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b s8 (signed char) frame None': [('    int header;\n', '    int header;\n    s8 b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (signed char)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (signed char)b;\n')],
 'b s8 (signed char) frame u8': [('    int header;\n', '    int header;\n    s8 b;\n'),
                                 ('            header = frame[0];\n',
                                  '            b = frame[0];\n            header = (signed char)b;\n'),
                                 ('            header = frame[1];\n',
                                  '            b = frame[1];\n            header = (signed char)b;\n'),
                                 ('    s8* frame;\n', '    u8* frame;\n'),
                                 ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b s8 (u8) frame None': [('    int header;\n', '    int header;\n    s8 b;\n'),
                          ('            header = frame[0];\n',
                           '            b = frame[0];\n            header = (u8)b;\n'),
                          ('            header = frame[1];\n',
                           '            b = frame[1];\n            header = (u8)b;\n')],
 'b s8 (u8) frame u8': [('    int header;\n', '    int header;\n    s8 b;\n'),
                        ('            header = frame[0];\n',
                         '            b = frame[0];\n            header = (u8)b;\n'),
                        ('            header = frame[1];\n',
                         '            b = frame[1];\n            header = (u8)b;\n'),
                        ('    s8* frame;\n', '    u8* frame;\n'),
                        ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b s8 (int) frame None': [('    int header;\n', '    int header;\n    s8 b;\n'),
                           ('            header = frame[0];\n',
                            '            b = frame[0];\n            header = (int)b;\n'),
                           ('            header = frame[1];\n',
                            '            b = frame[1];\n            header = (int)b;\n')],
 'b s8 (int) frame u8': [('    int header;\n', '    int header;\n    s8 b;\n'),
                         ('            header = frame[0];\n',
                          '            b = frame[0];\n            header = (int)b;\n'),
                         ('            header = frame[1];\n',
                          '            b = frame[1];\n            header = (int)b;\n'),
                         ('    s8* frame;\n', '    u8* frame;\n'),
                         ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b s8 (s16) frame None': [('    int header;\n', '    int header;\n    s8 b;\n'),
                           ('            header = frame[0];\n',
                            '            b = frame[0];\n            header = (s16)b;\n'),
                           ('            header = frame[1];\n',
                            '            b = frame[1];\n            header = (s16)b;\n')],
 'b s8 (s16) frame u8': [('    int header;\n', '    int header;\n    s8 b;\n'),
                         ('            header = frame[0];\n',
                          '            b = frame[0];\n            header = (s16)b;\n'),
                         ('            header = frame[1];\n',
                          '            b = frame[1];\n            header = (s16)b;\n'),
                         ('    s8* frame;\n', '    u8* frame;\n'),
                         ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b signed char (s8) frame None': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (s8)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (s8)b;\n')],
 'b signed char (s8) frame u8': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                 ('            header = frame[0];\n',
                                  '            b = frame[0];\n            header = (s8)b;\n'),
                                 ('            header = frame[1];\n',
                                  '            b = frame[1];\n            header = (s8)b;\n'),
                                 ('    s8* frame;\n', '    u8* frame;\n'),
                                 ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b signed char (char) frame None': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                     ('            header = frame[0];\n',
                                      '            b = frame[0];\n            header = (char)b;\n'),
                                     ('            header = frame[1];\n',
                                      '            b = frame[1];\n            header = (char)b;\n')],
 'b signed char (char) frame u8': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (char)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (char)b;\n'),
                                   ('    s8* frame;\n', '    u8* frame;\n'),
                                   ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b signed char (signed char) frame None': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                            ('            header = frame[0];\n',
                                             '            b = frame[0];\n            header = (signed char)b;\n'),
                                            ('            header = frame[1];\n',
                                             '            b = frame[1];\n            header = (signed char)b;\n')],
 'b signed char (signed char) frame u8': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                          ('            header = frame[0];\n',
                                           '            b = frame[0];\n            header = (signed char)b;\n'),
                                          ('            header = frame[1];\n',
                                           '            b = frame[1];\n            header = (signed char)b;\n'),
                                          ('    s8* frame;\n', '    u8* frame;\n'),
                                          ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b signed char (u8) frame None': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (u8)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (u8)b;\n')],
 'b signed char (u8) frame u8': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                 ('            header = frame[0];\n',
                                  '            b = frame[0];\n            header = (u8)b;\n'),
                                 ('            header = frame[1];\n',
                                  '            b = frame[1];\n            header = (u8)b;\n'),
                                 ('    s8* frame;\n', '    u8* frame;\n'),
                                 ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b signed char (int) frame None': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                    ('            header = frame[0];\n',
                                     '            b = frame[0];\n            header = (int)b;\n'),
                                    ('            header = frame[1];\n',
                                     '            b = frame[1];\n            header = (int)b;\n')],
 'b signed char (int) frame u8': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                  ('            header = frame[0];\n',
                                   '            b = frame[0];\n            header = (int)b;\n'),
                                  ('            header = frame[1];\n',
                                   '            b = frame[1];\n            header = (int)b;\n'),
                                  ('    s8* frame;\n', '    u8* frame;\n'),
                                  ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b signed char (s16) frame None': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                    ('            header = frame[0];\n',
                                     '            b = frame[0];\n            header = (s16)b;\n'),
                                    ('            header = frame[1];\n',
                                     '            b = frame[1];\n            header = (s16)b;\n')],
 'b signed char (s16) frame u8': [('    int header;\n', '    int header;\n    signed char b;\n'),
                                  ('            header = frame[0];\n',
                                   '            b = frame[0];\n            header = (s16)b;\n'),
                                  ('            header = frame[1];\n',
                                   '            b = frame[1];\n            header = (s16)b;\n'),
                                  ('    s8* frame;\n', '    u8* frame;\n'),
                                  ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b unsigned char (s8) frame None': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                     ('            header = frame[0];\n',
                                      '            b = frame[0];\n            header = (s8)b;\n'),
                                     ('            header = frame[1];\n',
                                      '            b = frame[1];\n            header = (s8)b;\n')],
 'b unsigned char (s8) frame u8': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (s8)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (s8)b;\n'),
                                   ('    s8* frame;\n', '    u8* frame;\n'),
                                   ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b unsigned char (char) frame None': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                       ('            header = frame[0];\n',
                                        '            b = frame[0];\n            header = (char)b;\n'),
                                       ('            header = frame[1];\n',
                                        '            b = frame[1];\n            header = (char)b;\n')],
 'b unsigned char (char) frame u8': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                     ('            header = frame[0];\n',
                                      '            b = frame[0];\n            header = (char)b;\n'),
                                     ('            header = frame[1];\n',
                                      '            b = frame[1];\n            header = (char)b;\n'),
                                     ('    s8* frame;\n', '    u8* frame;\n'),
                                     ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b unsigned char (signed char) frame None': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                              ('            header = frame[0];\n',
                                               '            b = frame[0];\n            header = (signed char)b;\n'),
                                              ('            header = frame[1];\n',
                                               '            b = frame[1];\n            header = (signed char)b;\n')],
 'b unsigned char (signed char) frame u8': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                            ('            header = frame[0];\n',
                                             '            b = frame[0];\n            header = (signed char)b;\n'),
                                            ('            header = frame[1];\n',
                                             '            b = frame[1];\n            header = (signed char)b;\n'),
                                            ('    s8* frame;\n', '    u8* frame;\n'),
                                            ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b unsigned char (u8) frame None': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                     ('            header = frame[0];\n',
                                      '            b = frame[0];\n            header = (u8)b;\n'),
                                     ('            header = frame[1];\n',
                                      '            b = frame[1];\n            header = (u8)b;\n')],
 'b unsigned char (u8) frame u8': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                   ('            header = frame[0];\n',
                                    '            b = frame[0];\n            header = (u8)b;\n'),
                                   ('            header = frame[1];\n',
                                    '            b = frame[1];\n            header = (u8)b;\n'),
                                   ('    s8* frame;\n', '    u8* frame;\n'),
                                   ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b unsigned char (int) frame None': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                      ('            header = frame[0];\n',
                                       '            b = frame[0];\n            header = (int)b;\n'),
                                      ('            header = frame[1];\n',
                                       '            b = frame[1];\n            header = (int)b;\n')],
 'b unsigned char (int) frame u8': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                    ('            header = frame[0];\n',
                                     '            b = frame[0];\n            header = (int)b;\n'),
                                    ('            header = frame[1];\n',
                                     '            b = frame[1];\n            header = (int)b;\n'),
                                    ('    s8* frame;\n', '    u8* frame;\n'),
                                    ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 'b unsigned char (s16) frame None': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                      ('            header = frame[0];\n',
                                       '            b = frame[0];\n            header = (s16)b;\n'),
                                      ('            header = frame[1];\n',
                                       '            b = frame[1];\n            header = (s16)b;\n')],
 'b unsigned char (s16) frame u8': [('    int header;\n', '    int header;\n    unsigned char b;\n'),
                                    ('            header = frame[0];\n',
                                     '            b = frame[0];\n            header = (s16)b;\n'),
                                    ('            header = frame[1];\n',
                                     '            b = frame[1];\n            header = (s16)b;\n'),
                                    ('    s8* frame;\n', '    u8* frame;\n'),
                                    ('frame = (s8*)(src + off);', 'frame = (src + off);')],
 's8 param helper assigns': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {\n'
                              '    s16 shift = header & 0xF;\n'
                              '    s16 pred = header >> 4;\n',
                              'static s16 AdpDecodeNibble(AdpHistory* hist, s8 hdr, s16 nibble, u8 volume) {\n'
                              '    int header = hdr;\n'
                              '    s16 shift = header & 0xF;\n'
                              '    s16 pred = header >> 4;\n')],
 'chain header = b = frame[n]': [('    int header;\n', '    int header;\n    s8 b;\n'),
                                 ('            header = frame[0];\n', '            header = b = frame[0];\n'),
                                 ('            header = frame[1];\n', '            header = b = frame[1];\n')],
 'b_a_after_buf28': [('    int header;\n', '    int header;\n    s8 b;\n'),
                     ('            header = frame[0];\n',
                      '            b = frame[0];\n            header = b;\n            (void)b;\n')],
 'b_a_end_buf28': [('    int header;\n', '    int header;\n    s8 b;\n'),
                   ('            header = frame[0];\n', '            b = frame[0];\n            header = b;\n'),
                   ('            header = frame[1];\n', '            (void)b;\n            header = frame[1];\n')],
 'b_a_after_buf24': [('    int header;\n', '    int header;\n    s8 b;\n'),
                     ('            header = frame[0];\n',
                      '            b = frame[0];\n            header = b;\n            (void)b;\n'),
                     ('    s16 buf[28];', '    s16 buf[24];')],
 'print left only': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n',
                      '            DEBUG_PRINT("header %02x\\n", (u8)frame[0]);\n')],
 'print right before header1': [('            header = frame[1];\n',
                                 '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'
                                 '            header = frame[1];\n')],
 'print right after header1': [('            header = frame[1];\n',
                                '            header = frame[1];\n'
                                '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n')],
 'print header after right': [('            header = frame[1];\n',
                               '            header = frame[1];\n'
                               '            DEBUG_PRINT("header %02x\\n", header & 0xFF);\n')],
 's8 b left, print (u8)b': [('    int header;\n', '    int header;\n    s8 b;\n'),
                            ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n'
                             '            header = frame[0];\n',
                             '            b = frame[0];\n'
                             '            DEBUG_PRINT("header %02x\\n", (u8)b);\n'
                             '            header = b;\n')],
 's8 c right, print (u8)c': [('    int header;\n', '    int header;\n    s8 c;\n'),
                             ('            header = frame[1];\n',
                              '            c = frame[1];\n'
                              '            DEBUG_PRINT("header %02x\\n", (u8)c);\n'
                              '            header = c;\n')],
 'print scale of frame0': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n',
                            '            DEBUG_PRINT("scale %d\\n", frame[0] & 0xF);\n')],
 'print at frame level': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                          ('        frame = (s8*)(src + off);\n',
                           '        frame = (s8*)(src + off);\n'
                           '        DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n')],
 'right direct': [('            header = frame[1];\n'
                   '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                   '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, volume);\n')],
 'left direct': [('            header = frame[0];\n'
                  '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                  '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, volume);\n')],
 's8 param direct noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                              'static s16 AdpDecodeNibble(AdpHistory* hist, s8 header, s16 nibble, u8 volume) {'),
                             ('            header = frame[1];\n'
                              '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                              'volume);\n',
                              '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                              'volume);\n'),
                             ('            header = frame[0];\n'
                              '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                              'volume);\n',
                              '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                              'volume);\n'),
                             ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                             ('    int header;\n', '')],
 's8 param direct print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                            'static s16 AdpDecodeNibble(AdpHistory* hist, s8 header, s16 nibble, u8 volume) {'),
                           ('            header = frame[1];\n'
                            '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                            '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                            'volume);\n'),
                           ('            header = frame[0];\n'
                            '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                            'volume);\n',
                            '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                            'volume);\n'),
                           ('    int header;\n', '')],
 's8 param local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                             'static s16 AdpDecodeNibble(AdpHistory* hist, s8 header, s16 nibble, u8 volume) {'),
                            ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', '')],
 's8 param local print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                           'static s16 AdpDecodeNibble(AdpHistory* hist, s8 header, s16 nibble, u8 volume) {')],
 's8 param s8 local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                                'static s16 AdpDecodeNibble(AdpHistory* hist, s8 header, s16 nibble, u8 volume) {'),
                               ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                               ('    int header;\n', '    s8 header;\n')],
 'char param direct noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                                'static s16 AdpDecodeNibble(AdpHistory* hist, char header, s16 nibble, u8 volume) {'),
                               ('            header = frame[1];\n'
                                '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                                'volume);\n',
                                '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                                'volume);\n'),
                               ('            header = frame[0];\n'
                                '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                                'volume);\n',
                                '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                                'volume);\n'),
                               ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                               ('    int header;\n', '')],
 'char param direct print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                              'static s16 AdpDecodeNibble(AdpHistory* hist, char header, s16 nibble, u8 volume) {'),
                             ('            header = frame[1];\n'
                              '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                              'volume);\n',
                              '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                              'volume);\n'),
                             ('            header = frame[0];\n'
                              '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                              'volume);\n',
                              '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                              'volume);\n'),
                             ('    int header;\n', '')],
 'char param local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                               'static s16 AdpDecodeNibble(AdpHistory* hist, char header, s16 nibble, u8 volume) {'),
                              ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', '')],
 'char param local print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                             'static s16 AdpDecodeNibble(AdpHistory* hist, char header, s16 nibble, u8 volume) {')],
 'char param s8 local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                                  'static s16 AdpDecodeNibble(AdpHistory* hist, char header, s16 nibble, u8 volume) {'),
                                 ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                                 ('    int header;\n', '    s8 header;\n')],
 'u8 param direct noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                              'static s16 AdpDecodeNibble(AdpHistory* hist, u8 header, s16 nibble, u8 volume) {'),
                             ('            header = frame[1];\n'
                              '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                              'volume);\n',
                              '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                              'volume);\n'),
                             ('            header = frame[0];\n'
                              '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                              'volume);\n',
                              '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                              'volume);\n'),
                             ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                             ('    int header;\n', '')],
 'u8 param direct print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                            'static s16 AdpDecodeNibble(AdpHistory* hist, u8 header, s16 nibble, u8 volume) {'),
                           ('            header = frame[1];\n'
                            '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                            '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                            'volume);\n'),
                           ('            header = frame[0];\n'
                            '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                            'volume);\n',
                            '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                            'volume);\n'),
                           ('    int header;\n', '')],
 'u8 param local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                             'static s16 AdpDecodeNibble(AdpHistory* hist, u8 header, s16 nibble, u8 volume) {'),
                            ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', '')],
 'u8 param local print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                           'static s16 AdpDecodeNibble(AdpHistory* hist, u8 header, s16 nibble, u8 volume) {')],
 'u8 param s8 local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                                'static s16 AdpDecodeNibble(AdpHistory* hist, u8 header, s16 nibble, u8 volume) {'),
                               ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                               ('    int header;\n', '    s8 header;\n')],
 's16 param direct noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                               'static s16 AdpDecodeNibble(AdpHistory* hist, s16 header, s16 nibble, u8 volume) {'),
                              ('            header = frame[1];\n'
                               '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                               'volume);\n',
                               '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                               'volume);\n'),
                              ('            header = frame[0];\n'
                               '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                               'volume);\n',
                               '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                               'volume);\n'),
                              ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                              ('    int header;\n', '')],
 's16 param direct print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                             'static s16 AdpDecodeNibble(AdpHistory* hist, s16 header, s16 nibble, u8 volume) {'),
                            ('            header = frame[1];\n'
                             '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                             'volume);\n',
                             '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                             'volume);\n'),
                            ('            header = frame[0];\n'
                             '            outL[count] = AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, '
                             'volume);\n',
                             '            outL[count] = AdpDecodeNibble(&hist[0], frame[0], frame[i + 4] & 0xF, '
                             'volume);\n'),
                            ('    int header;\n', '')],
 's16 param local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                              'static s16 AdpDecodeNibble(AdpHistory* hist, s16 header, s16 nibble, u8 volume) {'),
                             ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', '')],
 's16 param local print': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                            'static s16 AdpDecodeNibble(AdpHistory* hist, s16 header, s16 nibble, u8 volume) {')],
 's16 param s8 local noprint': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                                 'static s16 AdpDecodeNibble(AdpHistory* hist, s16 header, s16 nibble, u8 volume) {'),
                                ('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                                ('    int header;\n', '    s8 header;\n')],
 'print both after left call': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                                ('            header = frame[1];\n',
                                 '            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n'
                                 '            header = frame[1];\n')],
 'print each before its header': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n',
                                   ''),
                                  ('            header = frame[0];\n',
                                   '            DEBUG_PRINT("header %02x\\n", (u8)frame[0]);\n'
                                   '            header = frame[0];\n'),
                                  ('            header = frame[1];\n',
                                   '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'
                                   '            header = frame[1];\n')],
 'print each after its header': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n', ''),
                                 ('            header = frame[0];\n',
                                  '            header = frame[0];\n'
                                  '            DEBUG_PRINT("header %02x\\n", (u8)frame[0]);\n'),
                                 ('            header = frame[1];\n',
                                  '            header = frame[1];\n'
                                  '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n')],
 'data s8 both': [('    int header;\n', '    int header;\n    s8 data;\n'),
                  ('            header = frame[0];\n',
                   '            data = frame[i + 4];\n            header = frame[0];\n'),
                  ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                   'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                  ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                   'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s8 right before hdr': [('    int header;\n', '    int header;\n    s8 data;\n'),
                              ('            header = frame[1];\n',
                               '            data = frame[i + 4];\n            header = frame[1];\n'),
                              ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                               'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s8 right after hdr': [('    int header;\n', '    int header;\n    s8 data;\n'),
                             ('            header = frame[1];\n',
                              '            header = frame[1];\n            data = frame[i + 4];\n'),
                             ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                              'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s8 both +printR': [('            header = frame[1];\n',
                           '            header = frame[1];\n'
                           '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                          ('    int header;\n', '    int header;\n    s8 data;\n'),
                          ('            header = frame[0];\n',
                           '            data = frame[i + 4];\n            header = frame[0];\n'),
                          ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                           'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                          ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                           'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s8 right before hdr +printR': [('            header = frame[1];\n',
                                       '            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                      ('    int header;\n', '    int header;\n    s8 data;\n'),
                                      ('            header = frame[1];\n',
                                       '            data = frame[i + 4];\n            header = frame[1];\n'),
                                      ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                       'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s8 right after hdr +printR': [('            header = frame[1];\n',
                                      '            header = frame[1];\n'
                                      '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                     ('    int header;\n', '    int header;\n    s8 data;\n'),
                                     ('            header = frame[1];\n'
                                      '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n',
                                      '            header = frame[1];\n'
                                      '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'
                                      '            data = frame[i + 4];\n'),
                                     ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                      'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data int both': [('    int header;\n', '    int header;\n    int data;\n'),
                   ('            header = frame[0];\n',
                    '            data = frame[i + 4];\n            header = frame[0];\n'),
                   ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                    'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                   ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                    'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data int right before hdr': [('    int header;\n', '    int header;\n    int data;\n'),
                               ('            header = frame[1];\n',
                                '            data = frame[i + 4];\n            header = frame[1];\n'),
                               ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data int right after hdr': [('    int header;\n', '    int header;\n    int data;\n'),
                              ('            header = frame[1];\n',
                               '            header = frame[1];\n            data = frame[i + 4];\n'),
                              ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                               'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data int both +printR': [('            header = frame[1];\n',
                            '            header = frame[1];\n'
                            '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                           ('    int header;\n', '    int header;\n    int data;\n'),
                           ('            header = frame[0];\n',
                            '            data = frame[i + 4];\n            header = frame[0];\n'),
                           ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                            'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                           ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                            'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data int right before hdr +printR': [('            header = frame[1];\n',
                                        '            header = frame[1];\n'
                                        '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                       ('    int header;\n', '    int header;\n    int data;\n'),
                                       ('            header = frame[1];\n',
                                        '            data = frame[i + 4];\n            header = frame[1];\n'),
                                       ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                        'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data int right after hdr +printR': [('            header = frame[1];\n',
                                       '            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                      ('    int header;\n', '    int header;\n    int data;\n'),
                                      ('            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n',
                                       '            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'
                                       '            data = frame[i + 4];\n'),
                                      ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                       'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data u8 both': [('    int header;\n', '    int header;\n    u8 data;\n'),
                  ('            header = frame[0];\n',
                   '            data = frame[i + 4];\n            header = frame[0];\n'),
                  ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                   'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                  ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                   'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data u8 right before hdr': [('    int header;\n', '    int header;\n    u8 data;\n'),
                              ('            header = frame[1];\n',
                               '            data = frame[i + 4];\n            header = frame[1];\n'),
                              ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                               'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data u8 right after hdr': [('    int header;\n', '    int header;\n    u8 data;\n'),
                             ('            header = frame[1];\n',
                              '            header = frame[1];\n            data = frame[i + 4];\n'),
                             ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                              'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data u8 both +printR': [('            header = frame[1];\n',
                           '            header = frame[1];\n'
                           '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                          ('    int header;\n', '    int header;\n    u8 data;\n'),
                          ('            header = frame[0];\n',
                           '            data = frame[i + 4];\n            header = frame[0];\n'),
                          ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                           'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                          ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                           'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data u8 right before hdr +printR': [('            header = frame[1];\n',
                                       '            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                      ('    int header;\n', '    int header;\n    u8 data;\n'),
                                      ('            header = frame[1];\n',
                                       '            data = frame[i + 4];\n            header = frame[1];\n'),
                                      ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                       'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data u8 right after hdr +printR': [('            header = frame[1];\n',
                                      '            header = frame[1];\n'
                                      '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                     ('    int header;\n', '    int header;\n    u8 data;\n'),
                                     ('            header = frame[1];\n'
                                      '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n',
                                      '            header = frame[1];\n'
                                      '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'
                                      '            data = frame[i + 4];\n'),
                                     ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                      'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s16 both': [('    int header;\n', '    int header;\n    s16 data;\n'),
                   ('            header = frame[0];\n',
                    '            data = frame[i + 4];\n            header = frame[0];\n'),
                   ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                    'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                   ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                    'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s16 right before hdr': [('    int header;\n', '    int header;\n    s16 data;\n'),
                               ('            header = frame[1];\n',
                                '            data = frame[i + 4];\n            header = frame[1];\n'),
                               ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s16 right after hdr': [('    int header;\n', '    int header;\n    s16 data;\n'),
                              ('            header = frame[1];\n',
                               '            header = frame[1];\n            data = frame[i + 4];\n'),
                              ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                               'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s16 both +printR': [('            header = frame[1];\n',
                            '            header = frame[1];\n'
                            '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                           ('    int header;\n', '    int header;\n    s16 data;\n'),
                           ('            header = frame[0];\n',
                            '            data = frame[i + 4];\n            header = frame[0];\n'),
                           ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume);\n',
                            'AdpDecodeNibble(&hist[0], header, data & 0xF, volume);\n'),
                           ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                            'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s16 right before hdr +printR': [('            header = frame[1];\n',
                                        '            header = frame[1];\n'
                                        '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                       ('    int header;\n', '    int header;\n    s16 data;\n'),
                                       ('            header = frame[1];\n',
                                        '            data = frame[i + 4];\n            header = frame[1];\n'),
                                       ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                        'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'data s16 right after hdr +printR': [('            header = frame[1];\n',
                                       '            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'),
                                      ('    int header;\n', '    int header;\n    s16 data;\n'),
                                      ('            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n',
                                       '            header = frame[1];\n'
                                       '            DEBUG_PRINT("header %02x\\n", (u8)frame[1]);\n'
                                       '            data = frame[i + 4];\n'),
                                      ('AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                                       'AdpDecodeNibble(&hist[1], header, data >> 4, volume);\n')],
 'sep + h/2': [('            header = frame[1];\n',
                '            DEBUG_PRINT("right %02x\\n", (u8)frame[1]);\n'
                '            header = frame[1];\n'
                '            DEBUG_PRINT("%d\\n", header / 2);\n')],
 'h/2 only': [('            header = frame[1];\n',
               '            header = frame[1];\n            DEBUG_PRINT("%d\\n", header / 2);\n')],
 'sep + h': [('            header = frame[1];\n',
              '            DEBUG_PRINT("right %02x\\n", (u8)frame[1]);\n'
              '            header = frame[1];\n'
              '            DEBUG_PRINT("%d\\n", header);\n')],
 'h only': [('            header = frame[1];\n',
             '            header = frame[1];\n            DEBUG_PRINT("%d\\n", header);\n')],
 'direct + f/2 after': [('            header = frame[1];\n'
                         '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                         '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, volume);\n'
                         '            DEBUG_PRINT("%d\\n", (s32)frame[1] / 2);\n')],
 'direct + f/2 before': [('            header = frame[1];\n'
                          '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                          '            DEBUG_PRINT("%d\\n", (s32)frame[1] / 2);\n'
                          '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                          'volume);\n')],
 'direct + pr before': [('            header = frame[1];\n'
                         '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                         '            DEBUG_PRINT("right %02x\\n", (u8)frame[1]);\n'
                         '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                         'volume);\n')],
 'direct + pr before + f/2 after': [('            header = frame[1];\n'
                                     '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                                     'volume);\n',
                                     '            DEBUG_PRINT("right %02x\\n", (u8)frame[1]);\n'
                                     '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                                     'volume);\n'
                                     '            DEBUG_PRINT("%d\\n", (s32)frame[1] / 2);\n')],
 'direct + h/2 before': [('            header = frame[1];\n'
                          '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                          '            DEBUG_PRINT("%d\\n", header / 2);\n'
                          '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                          'volume);\n')],
 'direct + h/2 after': [('            header = frame[1];\n'
                         '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                         '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, volume);\n'
                         '            DEBUG_PRINT("%d\\n", header / 2);\n')],
 'header=f1 after call + h/2': [('            header = frame[1];\n'
                                 '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                                 'volume);\n',
                                 '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                                 'volume);\n'
                                 '            header = frame[1];\n'
                                 '            DEBUG_PRINT("%d\\n", header / 2);\n')],
 'top pred,shift': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", pred, shift);\n')],
 'afterB pred,shift': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                        '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", pred, shift);\n')],
 'afterC pred,shift': [('    sample = (nibble << 6) + sample;\n',
                        '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", pred, shift);\n')],
 'beforeD pred,shift': [('    hist->h2 = hist->h1;\n',
                         '    DEBUG_PRINT("%d\\n", pred, shift);\n    hist->h2 = hist->h1;\n')],
 'top shift,pred': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", shift, pred);\n')],
 'afterB shift,pred': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                        '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", shift, pred);\n')],
 'afterC shift,pred': [('    sample = (nibble << 6) + sample;\n',
                        '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", shift, pred);\n')],
 'beforeD shift,pred': [('    hist->h2 = hist->h1;\n',
                         '    DEBUG_PRINT("%d\\n", shift, pred);\n    hist->h2 = hist->h1;\n')],
 'top header': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", header);\n')],
 'afterB header': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                    '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", header);\n')],
 'afterC header': [('    sample = (nibble << 6) + sample;\n',
                    '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", header);\n')],
 'beforeD header': [('    hist->h2 = hist->h1;\n', '    DEBUG_PRINT("%d\\n", header);\n    hist->h2 = hist->h1;\n')],
 'top h>>4': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", header >> 4);\n')],
 'afterB h>>4': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                  '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", header >> 4);\n')],
 'afterC h>>4': [('    sample = (nibble << 6) + sample;\n',
                  '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", header >> 4);\n')],
 'beforeD h>>4': [('    hist->h2 = hist->h1;\n', '    DEBUG_PRINT("%d\\n", header >> 4);\n    hist->h2 = hist->h1;\n')],
 'top (u8)h': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", (u8)header);\n')],
 'afterB (u8)h': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                   '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", (u8)header);\n')],
 'afterC (u8)h': [('    sample = (nibble << 6) + sample;\n',
                   '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", (u8)header);\n')],
 'beforeD (u8)h': [('    hist->h2 = hist->h1;\n', '    DEBUG_PRINT("%d\\n", (u8)header);\n    hist->h2 = hist->h1;\n')],
 'top pred': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", pred);\n')],
 'afterB pred': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                  '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", pred);\n')],
 'afterC pred': [('    sample = (nibble << 6) + sample;\n',
                  '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", pred);\n')],
 'beforeD pred': [('    hist->h2 = hist->h1;\n', '    DEBUG_PRINT("%d\\n", pred);\n    hist->h2 = hist->h1;\n')],
 'top shift': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", shift);\n')],
 'afterB shift': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                   '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", shift);\n')],
 'afterC shift': [('    sample = (nibble << 6) + sample;\n',
                   '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", shift);\n')],
 'beforeD shift': [('    hist->h2 = hist->h1;\n', '    DEBUG_PRINT("%d\\n", shift);\n    hist->h2 = hist->h1;\n')],
 'top h,nib': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", header, nibble);\n')],
 'afterB h,nib': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                   '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", header, nibble);\n')],
 'afterC h,nib': [('    sample = (nibble << 6) + sample;\n',
                   '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", header, nibble);\n')],
 'beforeD h,nib': [('    hist->h2 = hist->h1;\n',
                    '    DEBUG_PRINT("%d\\n", header, nibble);\n    hist->h2 = hist->h1;\n')],
 'top nib': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", nibble);\n')],
 'afterB nib': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                 '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", nibble);\n')],
 'afterC nib': [('    sample = (nibble << 6) + sample;\n',
                 '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", nibble);\n')],
 'beforeD nib': [('    hist->h2 = hist->h1;\n', '    DEBUG_PRINT("%d\\n", nibble);\n    hist->h2 = hist->h1;\n')],
 'top sample': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", sample);\n')],
 'afterB sample': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                    '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", sample);\n')],
 'afterC sample': [('    sample = (nibble << 6) + sample;\n',
                    '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", sample);\n')],
 'beforeD sample': [('    hist->h2 = hist->h1;\n', '    DEBUG_PRINT("%d\\n", sample);\n    hist->h2 = hist->h1;\n')],
 'top h1,h2': [('    s16 clamped;\n\n', '    s16 clamped;\n\n    DEBUG_PRINT("%d\\n", hist->h1, hist->h2);\n')],
 'afterB h1,h2': [('    nibble = (s16)(nibble << 12) >> shift;\n',
                   '    nibble = (s16)(nibble << 12) >> shift;\n    DEBUG_PRINT("%d\\n", hist->h1, hist->h2);\n')],
 'afterC h1,h2': [('    sample = (nibble << 6) + sample;\n',
                   '    sample = (nibble << 6) + sample;\n    DEBUG_PRINT("%d\\n", hist->h1, hist->h2);\n')],
 'beforeD h1,h2': [('    hist->h2 = hist->h1;\n',
                    '    DEBUG_PRINT("%d\\n", hist->h1, hist->h2);\n    hist->h2 = hist->h1;\n')],
 'swap local': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                 'static s16 AdpDecodeNibble(AdpHistory* hist, s16 nibble, int header, u8 volume) {'),
                ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume)',
                 'AdpDecodeNibble(&hist[0], frame[i + 4] & 0xF, header, volume)'),
                ('            header = frame[1];\n'
                 '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                 '            header = frame[1];\n'
                 '            outR[count] = AdpDecodeNibble(&hist[1], frame[i + 4] >> 4, header, volume);\n')],
 'swap direct': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                  'static s16 AdpDecodeNibble(AdpHistory* hist, s16 nibble, int header, u8 volume) {'),
                 ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume)',
                  'AdpDecodeNibble(&hist[0], frame[i + 4] & 0xF, header, volume)'),
                 ('            header = frame[1];\n'
                  '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                  '            outR[count] = AdpDecodeNibble(&hist[1], frame[i + 4] >> 4, frame[1], volume);\n')],
 'swap local + pr': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                      'static s16 AdpDecodeNibble(AdpHistory* hist, s16 nibble, int header, u8 volume) {'),
                     ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume)',
                      'AdpDecodeNibble(&hist[0], frame[i + 4] & 0xF, header, volume)'),
                     ('            header = frame[1];\n'
                      '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                      '            header = frame[1];\n'
                      '            DEBUG_PRINT("right %02x %d\\n", (u8)frame[1], header >> 4);\n'
                      '            outR[count] = AdpDecodeNibble(&hist[1], frame[i + 4] >> 4, header, volume);\n')],
 'swap direct + prf before': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                               'static s16 AdpDecodeNibble(AdpHistory* hist, s16 nibble, int header, u8 volume) {'),
                              ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume)',
                               'AdpDecodeNibble(&hist[0], frame[i + 4] & 0xF, header, volume)'),
                              ('            header = frame[1];\n'
                               '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                               'volume);\n',
                               '            DEBUG_PRINT("right %02x %d\\n", (u8)frame[1], frame[1] >> 4);\n'
                               '            outR[count] = AdpDecodeNibble(&hist[1], frame[i + 4] >> 4, frame[1], '
                               'volume);\n')],
 'swap direct + prf after': [('static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 nibble, u8 volume) {',
                              'static s16 AdpDecodeNibble(AdpHistory* hist, s16 nibble, int header, u8 volume) {'),
                             ('AdpDecodeNibble(&hist[0], header, frame[i + 4] & 0xF, volume)',
                              'AdpDecodeNibble(&hist[0], frame[i + 4] & 0xF, header, volume)'),
                             ('            header = frame[1];\n'
                              '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, '
                              'volume);\n',
                              '            outR[count] = AdpDecodeNibble(&hist[1], frame[i + 4] >> 4, frame[1], '
                              'volume);\n'
                              '            DEBUG_PRINT("right %02x %d\\n", (u8)frame[1], frame[1] >> 4);\n')],
 'direct + prf before': [('            header = frame[1];\n'
                          '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                          '            DEBUG_PRINT("right %02x %d\\n", (u8)frame[1], frame[1] >> 4);\n'
                          '            outR[count] = AdpDecodeNibble(&hist[1], frame[1], frame[i + 4] >> 4, '
                          'volume);\n')],
 'local + pr': [('            header = frame[1];\n'
                 '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n',
                 '            header = frame[1];\n'
                 '            DEBUG_PRINT("right %02x %d\\n", (u8)frame[1], header >> 4);\n'
                 '            outR[count] = AdpDecodeNibble(&hist[1], header, frame[i + 4] >> 4, volume);\n')],
 'header = (s16)frame[n], no print': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], (u8)frame[1]);\n',
                                       ''),
                                      ('header = frame[0];', 'header = (s16)frame[0];'),
                                      ('header = frame[1];', 'header = (s16)frame[1];')],
 'volatile frame, s8 b for the left, no print': [('            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], '
                                                  '(u8)frame[1]);\n',
                                                  ''),
                                                 ('    s8* frame;\n', '    volatile s8* frame;\n'),
                                                 ('frame = (s8*)(src + off);', 'frame = (volatile s8*)(src + off);'),
                                                 ('            header = frame[0];\n',
                                                  '            b = frame[0];\n            header = b;\n'),
                                                 ('    int header;\n', '    int header;\n    s8 b;\n')],
 'volatile frame, s8 b left, (s16)frame[1] arg right, no print': [('            DEBUG_PRINT("headers %02x %02x\\n", '
                                                                   '(u8)frame[0], (u8)frame[1]);\n',
                                                                   ''),
                                                                  ('    s8* frame;\n', '    volatile s8* frame;\n'),
                                                                  ('frame = (s8*)(src + off);',
                                                                   'frame = (volatile s8*)(src + off);'),
                                                                  ('            header = frame[0];\n',
                                                                   '            b = frame[0];\n'
                                                                   '            header = b;\n'),
                                                                  ('    int header;\n', '    int header;\n    s8 b;\n'),
                                                                  ('            header = frame[1];\n'
                                                                   '            outR[count] = '
                                                                   'AdpDecodeNibble(&hist[1], header,',
                                                                   '            outR[count] = '
                                                                   'AdpDecodeNibble(&hist[1], (s16)frame[1],')],
 'helper takes s8* to the header byte, print of it inside the helper, buf[24]': [('// Decodes one nibble of a frame: '
                                                                                  'the header byte has the scale in '
                                                                                  'its low half and the predictor in '
                                                                                  'its high half\n'
                                                                                  'static s16 '
                                                                                  'AdpDecodeNibble(AdpHistory* hist, '
                                                                                  'int header, s16 nibble, u8 volume) '
                                                                                  '{\n'
                                                                                  '    s16 shift = header & 0xF;\n'
                                                                                  '    s16 pred = header >> 4;\n'
                                                                                  '    s32 sample = AdpPredict(pred, '
                                                                                  'hist->h1, hist->h2);\n'
                                                                                  '    s16 out;\n'
                                                                                  '    s16 clamped;\n'
                                                                                  '\n'
                                                                                  '    nibble = (s16)(nibble << 12) >> '
                                                                                  'shift;\n'
                                                                                  '    sample = (nibble << 6) + '
                                                                                  'sample;\n'
                                                                                  '    clamped = '
                                                                                  'AdpClampSample(sample);\n'
                                                                                  '    out = (volume * clamped) >> 8;\n'
                                                                                  '    hist->h2 = hist->h1;\n'
                                                                                  '    hist->h1 = sample;\n'
                                                                                  '    return out;\n'
                                                                                  '}\n'
                                                                                  '\n'
                                                                                  '// Decodes size bytes (32-byte '
                                                                                  'frames of 28 stereo sample pairs) '
                                                                                  'and returns the number of samples\n'
                                                                                  '// TODO: registers only (5 lines): '
                                                                                  "the right channel's header byte "
                                                                                  'loads straight into header (lbz '
                                                                                  'r23;\n'
                                                                                  '// extsb r23, r23) where the '
                                                                                  'original loads into r0 and '
                                                                                  'sign-extends into another register '
                                                                                  '(lbz r0; extsb r23, r0),\n'
                                                                                  '// which also swaps r0 and r3 on '
                                                                                  "the high nibble's load. The print "
                                                                                  'of both headers gives the left '
                                                                                  'channel that shape\n'
                                                                                  '// (7 to 5): its `(u8)frame[0]` '
                                                                                  'makes the load an IR common '
                                                                                  'subexpression, extended into '
                                                                                  'header, the named int, as in\n'
                                                                                  "// the original. The original's "
                                                                                  '`lbz r0; extsb rN, r0` into a saved '
                                                                                  'register is in no other function of '
                                                                                  'the game.\n'
                                                                                  '// What the original needs, from '
                                                                                  'mwcc_explain replays (2026-12-06 '
                                                                                  'and 2026-12-10):\n'
                                                                                  '// 1. The shape: the byte already '
                                                                                  'in a register when it is extended. '
                                                                                  'Three ways give it (see '
                                                                                  'types-and-arguments.md):\n'
                                                                                  '//    an IR CSE of the load (the '
                                                                                  'print); an s8 local that the IR '
                                                                                  "doesn't propagate, `b = frame[0]; "
                                                                                  'header = b;` with b\n'
                                                                                  '//    read again in the block or a '
                                                                                  'volatile frame (left channel exact, '
                                                                                  '5 without the print); an s16 step '
                                                                                  'that the\n'
                                                                                  '//    post-colouring peephole '
                                                                                  'folds, an s16 helper parameter or '
                                                                                  '`header = (s16)frame[n]` (both '
                                                                                  'channels, 50).\n'
                                                                                  '//    For the right channel each of '
                                                                                  'them moves every saved register (47 '
                                                                                  'to 52), and so did a second byte '
                                                                                  'local.\n'
                                                                                  '// 2. The right load numbered after '
                                                                                  "the right data byte's extsb, i.e. "
                                                                                  'created later in code generation: '
                                                                                  '`(s16)frame[1]`\n'
                                                                                  '//    passed straight to the '
                                                                                  "helper's int header does it (an "
                                                                                  "inline's argument temps are set "
                                                                                  'last parameter first, so\n'
                                                                                  '//    after the nibble), and gives '
                                                                                  'the r0/r3 order. A load into a '
                                                                                  'variable (b, an IR CSE) is numbered '
                                                                                  'too early.\n'
                                                                                  '// 3. One more neighbour for the '
                                                                                  "right channel's extended header. "
                                                                                  'With 1 (b, volatile) and 2 '
                                                                                  'together, every\n'
                                                                                  '//    instruction matches and the '
                                                                                  'replay needs only the left header '
                                                                                  'live until the right one is '
                                                                                  'extended, with no use\n'
                                                                                  '//    of it in the asm; a dead '
                                                                                  'carry of header after the right '
                                                                                  'call kept it live through the whole '
                                                                                  'channel (degree 31\n'
                                                                                  '//    to 64, no change). On the '
                                                                                  'print source, `DEBUG_PRINT("right '
                                                                                  '%02x %d\\n", (u8)frame[1], header '
                                                                                  '>> 4);` after\n'
                                                                                  '//    `header = frame[1]` gives the '
                                                                                  'degree and every saved register, '
                                                                                  'but leaves the r0/r3 swap (5).\n'
                                                                                  '// Tried, no better (spellings in '
                                                                                  'variants/wrStream/AdpDecodeStereo.py): '
                                                                                  's8/u8/s16/s32/u32/long header and '
                                                                                  'casts on\n'
                                                                                  '// the loads (s8, char, s16, int, '
                                                                                  'u8 frame), every declaration order, '
                                                                                  'rewrite_search, print_probe; helper '
                                                                                  'header as\n'
                                                                                  '// s8/char/u8/s16, read twice or '
                                                                                  'through a local, a pointer to the '
                                                                                  'header byte, shift and pred as '
                                                                                  'parameters, either\n'
                                                                                  '// parameter order, a 4-bit '
                                                                                  'bitfield header struct (by pointer, '
                                                                                  'by value or as fields), header '
                                                                                  'passed directly; s8 b\n'
                                                                                  '// with every type and place and '
                                                                                  'read through casts (the IR '
                                                                                  'propagates it when read once in its '
                                                                                  'block); `header = b =\n'
                                                                                  '// frame[0]` (keeps b, 52); a data '
                                                                                  'byte local; prints at other places '
                                                                                  'and inside the helper; empty checks '
                                                                                  'on header\n'
                                                                                  '// (`if ((header >> 4) > 12) { if '
                                                                                  '(StreamState != NULL) {} }`, '
                                                                                  'dropped by the IR). Earlier: '
                                                                                  's16/s32/s8 pred, the orders\n'
                                                                                  '// of shift and pred, an out '
                                                                                  'pointer, a two-level helper per '
                                                                                  'data byte, h1/h2 locals, the helper '
                                                                                  'written out in the loop.\n'
                                                                                  'int AdpDecodeStereo(AdpHistory* '
                                                                                  'hist, u8* src, int size, s16* outL, '
                                                                                  's16* outR, u8 volume) {\n'
                                                                                  '    int off;\n'
                                                                                  '    int count;\n'
                                                                                  '    s8* frame;\n'
                                                                                  '    int i;\n'
                                                                                  '    int header;\n'
                                                                                  '    s16 buf[28]; // unused, needed '
                                                                                  'for the stack frame size (one '
                                                                                  "frame's samples of a channel?)\n"
                                                                                  '\n'
                                                                                  '    for (off = 0, count = 0; off < '
                                                                                  'size; off += 32) {\n'
                                                                                  '        frame = (s8*)(src + off);\n'
                                                                                  '        for (i = 0; i < 28; i++) {\n'
                                                                                  '            DEBUG_PRINT("headers '
                                                                                  '%02x %02x\\n", (u8)frame[0], '
                                                                                  '(u8)frame[1]);\n'
                                                                                  '            header = frame[0];\n'
                                                                                  '            outL[count] = '
                                                                                  'AdpDecodeNibble(&hist[0], header, '
                                                                                  'frame[i + 4] & 0xF, volume);\n'
                                                                                  '            header = frame[1];\n'
                                                                                  '            outR[count] = '
                                                                                  'AdpDecodeNibble(&hist[1], header, '
                                                                                  'frame[i + 4] >> 4, volume);\n'
                                                                                  '            count++;\n'
                                                                                  '        }\n'
                                                                                  '    }\n'
                                                                                  '    return count;\n'
                                                                                  '}\n',
                                                                                  '// Decodes one nibble of a frame: '
                                                                                  'the header byte has the scale in '
                                                                                  'its low half and the predictor in '
                                                                                  'its high half\n'
                                                                                  'static s16 '
                                                                                  'AdpDecodeNibble(AdpHistory* hist, '
                                                                                  's8* hdr, s16 nibble, u8 volume) {\n'
                                                                                  '    int header;\n'
                                                                                  '    s16 shift;\n'
                                                                                  '    s16 pred;\n'
                                                                                  '    s32 sample;\n'
                                                                                  '    s16 out;\n'
                                                                                  '    s16 clamped;\n'
                                                                                  '\n'
                                                                                  '    DEBUG_PRINT("header %02x\\n", '
                                                                                  '(u8)*hdr);\n'
                                                                                  '    header = *hdr;\n'
                                                                                  '    shift = header & 0xF;\n'
                                                                                  '    pred = header >> 4;\n'
                                                                                  '    sample = AdpPredict(pred, '
                                                                                  'hist->h1, hist->h2);\n'
                                                                                  '    nibble = (s16)(nibble << 12) >> '
                                                                                  'shift;\n'
                                                                                  '    sample = (nibble << 6) + '
                                                                                  'sample;\n'
                                                                                  '    clamped = '
                                                                                  'AdpClampSample(sample);\n'
                                                                                  '    out = (volume * clamped) >> 8;\n'
                                                                                  '    hist->h2 = hist->h1;\n'
                                                                                  '    hist->h1 = sample;\n'
                                                                                  '    return out;\n'
                                                                                  '}\n'
                                                                                  '\n'
                                                                                  'int AdpDecodeStereo(AdpHistory* '
                                                                                  'hist, u8* src, int size, s16* outL, '
                                                                                  's16* outR, u8 volume) {\n'
                                                                                  '    int off;\n'
                                                                                  '    int count;\n'
                                                                                  '    s8* frame;\n'
                                                                                  '    int i;\n'
                                                                                  '    s16 buf[24]; // unused, needed '
                                                                                  'for the stack frame size (one '
                                                                                  "frame's samples of a channel?)\n"
                                                                                  '\n'
                                                                                  '    for (off = 0, count = 0; off < '
                                                                                  'size; off += 32) {\n'
                                                                                  '        frame = (s8*)(src + off);\n'
                                                                                  '        for (i = 0; i < 28; i++) {\n'
                                                                                  '            outL[count] = '
                                                                                  'AdpDecodeNibble(&hist[0], '
                                                                                  '&frame[0], frame[i + 4] & 0xF, '
                                                                                  'volume);\n'
                                                                                  '            outR[count] = '
                                                                                  'AdpDecodeNibble(&hist[1], '
                                                                                  '&frame[1], frame[i + 4] >> 4, '
                                                                                  'volume);\n'
                                                                                  '            count++;\n'
                                                                                  '        }\n'
                                                                                  '    }\n'
                                                                                  '    return count;\n'
                                                                                  '}\n')],
 's16 header in the caller, helper int header assigned (header = 0 at its end), buf[24]': [('// Decodes one nibble of '
                                                                                            'a frame: the header byte '
                                                                                            'has the scale in its low '
                                                                                            'half and the predictor in '
                                                                                            'its high half\n'
                                                                                            'static s16 '
                                                                                            'AdpDecodeNibble(AdpHistory* '
                                                                                            'hist, int header, s16 '
                                                                                            'nibble, u8 volume) {\n'
                                                                                            '    s16 shift = header & '
                                                                                            '0xF;\n'
                                                                                            '    s16 pred = header >> '
                                                                                            '4;\n'
                                                                                            '    s32 sample = '
                                                                                            'AdpPredict(pred, '
                                                                                            'hist->h1, hist->h2);\n'
                                                                                            '    s16 out;\n'
                                                                                            '    s16 clamped;\n'
                                                                                            '\n'
                                                                                            '    nibble = (s16)(nibble '
                                                                                            '<< 12) >> shift;\n'
                                                                                            '    sample = (nibble << '
                                                                                            '6) + sample;\n'
                                                                                            '    clamped = '
                                                                                            'AdpClampSample(sample);\n'
                                                                                            '    out = (volume * '
                                                                                            'clamped) >> 8;\n'
                                                                                            '    hist->h2 = hist->h1;\n'
                                                                                            '    hist->h1 = sample;\n'
                                                                                            '    return out;\n'
                                                                                            '}\n'
                                                                                            '\n'
                                                                                            '// Decodes size bytes '
                                                                                            '(32-byte frames of 28 '
                                                                                            'stereo sample pairs) and '
                                                                                            'returns the number of '
                                                                                            'samples\n'
                                                                                            '// TODO: registers only '
                                                                                            '(5 lines): the right '
                                                                                            "channel's header byte "
                                                                                            'loads straight into '
                                                                                            'header (lbz r23;\n'
                                                                                            '// extsb r23, r23) where '
                                                                                            'the original loads into '
                                                                                            'r0 and sign-extends into '
                                                                                            'another register (lbz r0; '
                                                                                            'extsb r23, r0),\n'
                                                                                            '// which also swaps r0 '
                                                                                            'and r3 on the high '
                                                                                            "nibble's load. The print "
                                                                                            'of both headers gives the '
                                                                                            'left channel that shape\n'
                                                                                            '// (7 to 5): its '
                                                                                            '`(u8)frame[0]` makes the '
                                                                                            'load an IR common '
                                                                                            'subexpression, extended '
                                                                                            'into header, the named '
                                                                                            'int, as in\n'
                                                                                            '// the original. The '
                                                                                            "original's `lbz r0; extsb "
                                                                                            'rN, r0` into a saved '
                                                                                            'register is in no other '
                                                                                            'function of the game.\n'
                                                                                            '// What the original '
                                                                                            'needs, from mwcc_explain '
                                                                                            'replays (2026-12-06 and '
                                                                                            '2026-12-10):\n'
                                                                                            '// 1. The shape: the byte '
                                                                                            'already in a register '
                                                                                            'when it is extended. '
                                                                                            'Three ways give it (see '
                                                                                            'types-and-arguments.md):\n'
                                                                                            '//    an IR CSE of the '
                                                                                            'load (the print); an s8 '
                                                                                            "local that the IR doesn't "
                                                                                            'propagate, `b = frame[0]; '
                                                                                            'header = b;` with b\n'
                                                                                            '//    read again in the '
                                                                                            'block or a volatile frame '
                                                                                            '(left channel exact, 5 '
                                                                                            'without the print); an '
                                                                                            's16 step that the\n'
                                                                                            '//    post-colouring '
                                                                                            'peephole folds, an s16 '
                                                                                            'helper parameter or '
                                                                                            '`header = (s16)frame[n]` '
                                                                                            '(both channels, 50).\n'
                                                                                            '//    For the right '
                                                                                            'channel each of them '
                                                                                            'moves every saved '
                                                                                            'register (47 to 52), and '
                                                                                            'so did a second byte '
                                                                                            'local.\n'
                                                                                            '// 2. The right load '
                                                                                            'numbered after the right '
                                                                                            "data byte's extsb, i.e. "
                                                                                            'created later in code '
                                                                                            'generation: '
                                                                                            '`(s16)frame[1]`\n'
                                                                                            '//    passed straight to '
                                                                                            "the helper's int header "
                                                                                            "does it (an inline's "
                                                                                            'argument temps are set '
                                                                                            'last parameter first, so\n'
                                                                                            '//    after the nibble), '
                                                                                            'and gives the r0/r3 '
                                                                                            'order. A load into a '
                                                                                            'variable (b, an IR CSE) '
                                                                                            'is numbered too early.\n'
                                                                                            '// 3. One more neighbour '
                                                                                            "for the right channel's "
                                                                                            'extended header. With 1 '
                                                                                            '(b, volatile) and 2 '
                                                                                            'together, every\n'
                                                                                            '//    instruction matches '
                                                                                            'and the replay needs only '
                                                                                            'the left header live '
                                                                                            'until the right one is '
                                                                                            'extended, with no use\n'
                                                                                            '//    of it in the asm; a '
                                                                                            'dead carry of header '
                                                                                            'after the right call kept '
                                                                                            'it live through the whole '
                                                                                            'channel (degree 31\n'
                                                                                            '//    to 64, no change). '
                                                                                            'On the print source, '
                                                                                            '`DEBUG_PRINT("right %02x '
                                                                                            '%d\\n", (u8)frame[1], '
                                                                                            'header >> 4);` after\n'
                                                                                            '//    `header = frame[1]` '
                                                                                            'gives the degree and '
                                                                                            'every saved register, but '
                                                                                            'leaves the r0/r3 swap '
                                                                                            '(5).\n'
                                                                                            '// Tried, no better '
                                                                                            '(spellings in '
                                                                                            'variants/wrStream/AdpDecodeStereo.py): '
                                                                                            's8/u8/s16/s32/u32/long '
                                                                                            'header and casts on\n'
                                                                                            '// the loads (s8, char, '
                                                                                            's16, int, u8 frame), '
                                                                                            'every declaration order, '
                                                                                            'rewrite_search, '
                                                                                            'print_probe; helper '
                                                                                            'header as\n'
                                                                                            '// s8/char/u8/s16, read '
                                                                                            'twice or through a local, '
                                                                                            'a pointer to the header '
                                                                                            'byte, shift and pred as '
                                                                                            'parameters, either\n'
                                                                                            '// parameter order, a '
                                                                                            '4-bit bitfield header '
                                                                                            'struct (by pointer, by '
                                                                                            'value or as fields), '
                                                                                            'header passed directly; '
                                                                                            's8 b\n'
                                                                                            '// with every type and '
                                                                                            'place and read through '
                                                                                            'casts (the IR propagates '
                                                                                            'it when read once in its '
                                                                                            'block); `header = b =\n'
                                                                                            '// frame[0]` (keeps b, '
                                                                                            '52); a data byte local; '
                                                                                            'prints at other places '
                                                                                            'and inside the helper; '
                                                                                            'empty checks on header\n'
                                                                                            '// (`if ((header >> 4) > '
                                                                                            '12) { if (StreamState != '
                                                                                            'NULL) {} }`, dropped by '
                                                                                            'the IR). Earlier: '
                                                                                            's16/s32/s8 pred, the '
                                                                                            'orders\n'
                                                                                            '// of shift and pred, an '
                                                                                            'out pointer, a two-level '
                                                                                            'helper per data byte, '
                                                                                            'h1/h2 locals, the helper '
                                                                                            'written out in the loop.\n'
                                                                                            'int '
                                                                                            'AdpDecodeStereo(AdpHistory* '
                                                                                            'hist, u8* src, int size, '
                                                                                            's16* outL, s16* outR, u8 '
                                                                                            'volume) {\n'
                                                                                            '    int off;\n'
                                                                                            '    int count;\n'
                                                                                            '    s8* frame;\n'
                                                                                            '    int i;\n'
                                                                                            '    int header;\n'
                                                                                            '    s16 buf[28]; // '
                                                                                            'unused, needed for the '
                                                                                            'stack frame size (one '
                                                                                            "frame's samples of a "
                                                                                            'channel?)\n'
                                                                                            '\n'
                                                                                            '    for (off = 0, count = '
                                                                                            '0; off < size; off += 32) '
                                                                                            '{\n'
                                                                                            '        frame = (s8*)(src '
                                                                                            '+ off);\n'
                                                                                            '        for (i = 0; i < '
                                                                                            '28; i++) {\n'
                                                                                            '            '
                                                                                            'DEBUG_PRINT("headers %02x '
                                                                                            '%02x\\n", (u8)frame[0], '
                                                                                            '(u8)frame[1]);\n'
                                                                                            '            header = '
                                                                                            'frame[0];\n'
                                                                                            '            outL[count] = '
                                                                                            'AdpDecodeNibble(&hist[0], '
                                                                                            'header, frame[i + 4] & '
                                                                                            '0xF, volume);\n'
                                                                                            '            header = '
                                                                                            'frame[1];\n'
                                                                                            '            outR[count] = '
                                                                                            'AdpDecodeNibble(&hist[1], '
                                                                                            'header, frame[i + 4] >> '
                                                                                            '4, volume);\n'
                                                                                            '            count++;\n'
                                                                                            '        }\n'
                                                                                            '    }\n'
                                                                                            '    return count;\n'
                                                                                            '}\n',
                                                                                            '// Decodes one nibble of '
                                                                                            'a frame: the header byte '
                                                                                            'has the scale in its low '
                                                                                            'half and the predictor in '
                                                                                            'its high half\n'
                                                                                            'static s16 '
                                                                                            'AdpDecodeNibble(AdpHistory* '
                                                                                            'hist, int header, s16 '
                                                                                            'nibble, u8 volume) {\n'
                                                                                            '    s16 shift = header & '
                                                                                            '0xF;\n'
                                                                                            '    s16 pred = header >> '
                                                                                            '4;\n'
                                                                                            '    s32 sample = '
                                                                                            'AdpPredict(pred, '
                                                                                            'hist->h1, hist->h2);\n'
                                                                                            '    s16 out;\n'
                                                                                            '    s16 clamped;\n'
                                                                                            '\n'
                                                                                            '    nibble = (s16)(nibble '
                                                                                            '<< 12) >> shift;\n'
                                                                                            '    sample = (nibble << '
                                                                                            '6) + sample;\n'
                                                                                            '    clamped = '
                                                                                            'AdpClampSample(sample);\n'
                                                                                            '    out = (volume * '
                                                                                            'clamped) >> 8;\n'
                                                                                            '    hist->h2 = hist->h1;\n'
                                                                                            '    hist->h1 = sample;\n'
                                                                                            '    header = 0;\n'
                                                                                            '    return out;\n'
                                                                                            '}\n'
                                                                                            '\n'
                                                                                            '// Decodes size bytes '
                                                                                            '(32-byte frames of 28 '
                                                                                            'stereo sample pairs) and '
                                                                                            'returns the number of '
                                                                                            'samples\n'
                                                                                            '// extsb r23, r23) where '
                                                                                            'the original loads into '
                                                                                            'r0 and sign-extends into '
                                                                                            'another register (lbz r0; '
                                                                                            'extsb r23, r0),\n'
                                                                                            'int '
                                                                                            'AdpDecodeStereo(AdpHistory* '
                                                                                            'hist, u8* src, int size, '
                                                                                            's16* outL, s16* outR, u8 '
                                                                                            'volume) {\n'
                                                                                            '    int off;\n'
                                                                                            '    int count;\n'
                                                                                            '    s8* frame;\n'
                                                                                            '    int i;\n'
                                                                                            '    s16 header;\n'
                                                                                            '    s16 buf[24]; // '
                                                                                            'unused, needed for the '
                                                                                            'stack frame size (one '
                                                                                            "frame's samples of a "
                                                                                            'channel?)\n'
                                                                                            '\n'
                                                                                            '    for (off = 0, count = '
                                                                                            '0; off < size; off += 32) '
                                                                                            '{\n'
                                                                                            '        frame = (s8*)(src '
                                                                                            '+ off);\n'
                                                                                            '        for (i = 0; i < '
                                                                                            '28; i++) {\n'
                                                                                            '            header = '
                                                                                            'frame[0];\n'
                                                                                            '            outL[count] = '
                                                                                            'AdpDecodeNibble(&hist[0], '
                                                                                            'header, frame[i + 4] & '
                                                                                            '0xF, volume);\n'
                                                                                            '            header = '
                                                                                            'frame[1];\n'
                                                                                            '            outR[count] = '
                                                                                            'AdpDecodeNibble(&hist[1], '
                                                                                            'header, frame[i + 4] >> '
                                                                                            '4, volume);\n'
                                                                                            '            count++;\n'
                                                                                            '        }\n'
                                                                                            '    }\n'
                                                                                            '    return count;\n'
                                                                                            '}\n')],
 'right header as p = frame + 1; header = *p++;': [('// Decodes one nibble of a frame: the header byte has the scale '
                                                    'in its low half and the predictor in its high half\n'
                                                    'static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 '
                                                    'nibble, u8 volume) {\n'
                                                    '    s16 shift = header & 0xF;\n'
                                                    '    s16 pred = header >> 4;\n'
                                                    '    s32 sample = AdpPredict(pred, hist->h1, hist->h2);\n'
                                                    '    s16 out;\n'
                                                    '    s16 clamped;\n'
                                                    '\n'
                                                    '    nibble = (s16)(nibble << 12) >> shift;\n'
                                                    '    sample = (nibble << 6) + sample;\n'
                                                    '    clamped = AdpClampSample(sample);\n'
                                                    '    out = (volume * clamped) >> 8;\n'
                                                    '    hist->h2 = hist->h1;\n'
                                                    '    hist->h1 = sample;\n'
                                                    '    return out;\n'
                                                    '}\n'
                                                    '\n'
                                                    '// Decodes size bytes (32-byte frames of 28 stereo sample pairs) '
                                                    'and returns the number of samples\n'
                                                    "// TODO: registers only (5 lines): the right channel's header "
                                                    'byte loads straight into header (lbz r23;\n'
                                                    '// extsb r23, r23) where the original loads into r0 and '
                                                    'sign-extends into another register (lbz r0; extsb r23, r0),\n'
                                                    "// which also swaps r0 and r3 on the high nibble's load. The "
                                                    'print of both headers gives the left channel that shape\n'
                                                    '// (7 to 5): its `(u8)frame[0]` makes the load an IR common '
                                                    'subexpression, extended into header, the named int, as in\n'
                                                    "// the original. The original's `lbz r0; extsb rN, r0` into a "
                                                    'saved register is in no other function of the game.\n'
                                                    '// What the original needs, from mwcc_explain replays (2026-12-06 '
                                                    'and 2026-12-10):\n'
                                                    '// 1. The shape: the byte already in a register when it is '
                                                    'extended. Three ways give it (see types-and-arguments.md):\n'
                                                    '//    an IR CSE of the load (the print); an s8 local that the IR '
                                                    "doesn't propagate, `b = frame[0]; header = b;` with b\n"
                                                    '//    read again in the block or a volatile frame (left channel '
                                                    'exact, 5 without the print); an s16 step that the\n'
                                                    '//    post-colouring peephole folds, an s16 helper parameter or '
                                                    '`header = (s16)frame[n]` (both channels, 50).\n'
                                                    '//    For the right channel each of them moves every saved '
                                                    'register (47 to 52), and so did a second byte local.\n'
                                                    "// 2. The right load numbered after the right data byte's extsb, "
                                                    'i.e. created later in code generation: `(s16)frame[1]`\n'
                                                    "//    passed straight to the helper's int header does it (an "
                                                    "inline's argument temps are set last parameter first, so\n"
                                                    '//    after the nibble), and gives the r0/r3 order. A load into a '
                                                    'variable (b, an IR CSE) is numbered too early.\n'
                                                    "// 3. One more neighbour for the right channel's extended header. "
                                                    'With 1 (b, volatile) and 2 together, every\n'
                                                    '//    instruction matches and the replay needs only the left '
                                                    'header live until the right one is extended, with no use\n'
                                                    '//    of it in the asm; a dead carry of header after the right '
                                                    'call kept it live through the whole channel (degree 31\n'
                                                    '//    to 64, no change). On the print source, `DEBUG_PRINT("right '
                                                    '%02x %d\\n", (u8)frame[1], header >> 4);` after\n'
                                                    '//    `header = frame[1]` gives the degree and every saved '
                                                    'register, but leaves the r0/r3 swap (5).\n'
                                                    '// Tried, no better (spellings in '
                                                    'variants/wrStream/AdpDecodeStereo.py): s8/u8/s16/s32/u32/long '
                                                    'header and casts on\n'
                                                    '// the loads (s8, char, s16, int, u8 frame), every declaration '
                                                    'order, rewrite_search, print_probe; helper header as\n'
                                                    '// s8/char/u8/s16, read twice or through a local, a pointer to '
                                                    'the header byte, shift and pred as parameters, either\n'
                                                    '// parameter order, a 4-bit bitfield header struct (by pointer, '
                                                    'by value or as fields), header passed directly; s8 b\n'
                                                    '// with every type and place and read through casts (the IR '
                                                    'propagates it when read once in its block); `header = b =\n'
                                                    '// frame[0]` (keeps b, 52); a data byte local; prints at other '
                                                    'places and inside the helper; empty checks on header\n'
                                                    '// (`if ((header >> 4) > 12) { if (StreamState != NULL) {} }`, '
                                                    'dropped by the IR). Earlier: s16/s32/s8 pred, the orders\n'
                                                    '// of shift and pred, an out pointer, a two-level helper per data '
                                                    'byte, h1/h2 locals, the helper written out in the loop.\n'
                                                    'int AdpDecodeStereo(AdpHistory* hist, u8* src, int size, s16* '
                                                    'outL, s16* outR, u8 volume) {\n'
                                                    '    int off;\n'
                                                    '    int count;\n'
                                                    '    s8* frame;\n'
                                                    '    int i;\n'
                                                    '    int header;\n'
                                                    '    s16 buf[28]; // unused, needed for the stack frame size (one '
                                                    "frame's samples of a channel?)\n"
                                                    '\n'
                                                    '    for (off = 0, count = 0; off < size; off += 32) {\n'
                                                    '        frame = (s8*)(src + off);\n'
                                                    '        for (i = 0; i < 28; i++) {\n'
                                                    '            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], '
                                                    '(u8)frame[1]);\n'
                                                    '            header = frame[0];\n'
                                                    '            outL[count] = AdpDecodeNibble(&hist[0], header, '
                                                    'frame[i + 4] & 0xF, volume);\n'
                                                    '            header = frame[1];\n'
                                                    '            outR[count] = AdpDecodeNibble(&hist[1], header, '
                                                    'frame[i + 4] >> 4, volume);\n'
                                                    '            count++;\n'
                                                    '        }\n'
                                                    '    }\n'
                                                    '    return count;\n'
                                                    '}\n',
                                                    '// Decodes one nibble of a frame: the header byte has the scale '
                                                    'in its low half and the predictor in its high half\n'
                                                    'static s16 AdpDecodeNibble(AdpHistory* hist, int header, s16 '
                                                    'nibble, u8 volume) {\n'
                                                    '    s16 shift = header & 0xF;\n'
                                                    '    s16 pred = header >> 4;\n'
                                                    '    s32 sample = AdpPredict(pred, hist->h1, hist->h2);\n'
                                                    '    s16 out;\n'
                                                    '    s16 clamped;\n'
                                                    '\n'
                                                    '    nibble = (s16)(nibble << 12) >> shift;\n'
                                                    '    sample = (nibble << 6) + sample;\n'
                                                    '    clamped = AdpClampSample(sample);\n'
                                                    '    out = (volume * clamped) >> 8;\n'
                                                    '    hist->h2 = hist->h1;\n'
                                                    '    hist->h1 = sample;\n'
                                                    '    return out;\n'
                                                    '}\n'
                                                    '\n'
                                                    '// Decodes size bytes (32-byte frames of 28 stereo sample pairs) '
                                                    'and returns the number of samples\n'
                                                    '// extsb r23, r23) where the original loads into r0 and '
                                                    'sign-extends into another register (lbz r0; extsb r23, r0),\n'
                                                    'int AdpDecodeStereo(AdpHistory* hist, u8* src, int size, s16* '
                                                    'outL, s16* outR, u8 volume) {\n'
                                                    '    int off;\n'
                                                    '    int count;\n'
                                                    '    s8* frame;\n'
                                                    '    s8* p;\n'
                                                    '    int i;\n'
                                                    '    int header;\n'
                                                    '    s16 buf[28]; // unused, needed for the stack frame size (one '
                                                    "frame's samples of a channel?)\n"
                                                    '\n'
                                                    '    for (off = 0, count = 0; off < size; off += 32) {\n'
                                                    '        frame = (s8*)(src + off);\n'
                                                    '        for (i = 0; i < 28; i++) {\n'
                                                    '            DEBUG_PRINT("headers %02x %02x\\n", (u8)frame[0], '
                                                    '(u8)frame[1]);\n'
                                                    '            header = frame[0];\n'
                                                    '            outL[count] = AdpDecodeNibble(&hist[0], header, '
                                                    'frame[i + 4] & 0xF, volume);\n'
                                                    '            p = frame + 1;\n'
                                                    '            header = *p++;\n'
                                                    '            outR[count] = AdpDecodeNibble(&hist[1], header, '
                                                    'frame[i + 4] >> 4, volume);\n'
                                                    '            count++;\n'
                                                    '        }\n'
                                                    '    }\n'
                                                    '    return count;\n'
                                                    '}\n')],
 'right data byte in an int local, printed with (u8)frame[1] before header = frame[1] (whatif: keeping the nibble copy matches)': [('// '
                                                                                                                                    'Decodes '
                                                                                                                                    'one '
                                                                                                                                    'nibble '
                                                                                                                                    'of '
                                                                                                                                    'a '
                                                                                                                                    'frame: '
                                                                                                                                    'the '
                                                                                                                                    'header '
                                                                                                                                    'byte '
                                                                                                                                    'has '
                                                                                                                                    'the '
                                                                                                                                    'scale '
                                                                                                                                    'in '
                                                                                                                                    'its '
                                                                                                                                    'low '
                                                                                                                                    'half '
                                                                                                                                    'and '
                                                                                                                                    'the '
                                                                                                                                    'predictor '
                                                                                                                                    'in '
                                                                                                                                    'its '
                                                                                                                                    'high '
                                                                                                                                    'half\n'
                                                                                                                                    'static '
                                                                                                                                    's16 '
                                                                                                                                    'AdpDecodeNibble(AdpHistory* '
                                                                                                                                    'hist, '
                                                                                                                                    'int '
                                                                                                                                    'header, '
                                                                                                                                    's16 '
                                                                                                                                    'nibble, '
                                                                                                                                    'u8 '
                                                                                                                                    'volume) '
                                                                                                                                    '{\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'shift '
                                                                                                                                    '= '
                                                                                                                                    'header '
                                                                                                                                    '& '
                                                                                                                                    '0xF;\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'pred '
                                                                                                                                    '= '
                                                                                                                                    'header '
                                                                                                                                    '>> '
                                                                                                                                    '4;\n'
                                                                                                                                    '    '
                                                                                                                                    's32 '
                                                                                                                                    'sample '
                                                                                                                                    '= '
                                                                                                                                    'AdpPredict(pred, '
                                                                                                                                    'hist->h1, '
                                                                                                                                    'hist->h2);\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'out;\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'clamped;\n'
                                                                                                                                    '\n'
                                                                                                                                    '    '
                                                                                                                                    'nibble '
                                                                                                                                    '= '
                                                                                                                                    '(s16)(nibble '
                                                                                                                                    '<< '
                                                                                                                                    '12) '
                                                                                                                                    '>> '
                                                                                                                                    'shift;\n'
                                                                                                                                    '    '
                                                                                                                                    'sample '
                                                                                                                                    '= '
                                                                                                                                    '(nibble '
                                                                                                                                    '<< '
                                                                                                                                    '6) '
                                                                                                                                    '+ '
                                                                                                                                    'sample;\n'
                                                                                                                                    '    '
                                                                                                                                    'clamped '
                                                                                                                                    '= '
                                                                                                                                    'AdpClampSample(sample);\n'
                                                                                                                                    '    '
                                                                                                                                    'out '
                                                                                                                                    '= '
                                                                                                                                    '(volume '
                                                                                                                                    '* '
                                                                                                                                    'clamped) '
                                                                                                                                    '>> '
                                                                                                                                    '8;\n'
                                                                                                                                    '    '
                                                                                                                                    'hist->h2 '
                                                                                                                                    '= '
                                                                                                                                    'hist->h1;\n'
                                                                                                                                    '    '
                                                                                                                                    'hist->h1 '
                                                                                                                                    '= '
                                                                                                                                    'sample;\n'
                                                                                                                                    '    '
                                                                                                                                    'return '
                                                                                                                                    'out;\n'
                                                                                                                                    '}\n'
                                                                                                                                    '\n'
                                                                                                                                    '// '
                                                                                                                                    'Decodes '
                                                                                                                                    'size '
                                                                                                                                    'bytes '
                                                                                                                                    '(32-byte '
                                                                                                                                    'frames '
                                                                                                                                    'of '
                                                                                                                                    '28 '
                                                                                                                                    'stereo '
                                                                                                                                    'sample '
                                                                                                                                    'pairs) '
                                                                                                                                    'and '
                                                                                                                                    'returns '
                                                                                                                                    'the '
                                                                                                                                    'number '
                                                                                                                                    'of '
                                                                                                                                    'samples\n'
                                                                                                                                    '// '
                                                                                                                                    'TODO: '
                                                                                                                                    'registers '
                                                                                                                                    'only '
                                                                                                                                    '(5 '
                                                                                                                                    'lines): '
                                                                                                                                    'the '
                                                                                                                                    'right '
                                                                                                                                    "channel's "
                                                                                                                                    'header '
                                                                                                                                    'byte '
                                                                                                                                    'loads '
                                                                                                                                    'straight '
                                                                                                                                    'into '
                                                                                                                                    'header '
                                                                                                                                    '(lbz '
                                                                                                                                    'r23;\n'
                                                                                                                                    '// '
                                                                                                                                    'extsb '
                                                                                                                                    'r23, '
                                                                                                                                    'r23) '
                                                                                                                                    'where '
                                                                                                                                    'the '
                                                                                                                                    'original '
                                                                                                                                    'loads '
                                                                                                                                    'into '
                                                                                                                                    'r0 '
                                                                                                                                    'and '
                                                                                                                                    'sign-extends '
                                                                                                                                    'into '
                                                                                                                                    'another '
                                                                                                                                    'register '
                                                                                                                                    '(lbz '
                                                                                                                                    'r0; '
                                                                                                                                    'extsb '
                                                                                                                                    'r23, '
                                                                                                                                    'r0),\n'
                                                                                                                                    '// '
                                                                                                                                    'which '
                                                                                                                                    'also '
                                                                                                                                    'swaps '
                                                                                                                                    'r0 '
                                                                                                                                    'and '
                                                                                                                                    'r3 '
                                                                                                                                    'on '
                                                                                                                                    'the '
                                                                                                                                    'high '
                                                                                                                                    "nibble's "
                                                                                                                                    'load. '
                                                                                                                                    'The '
                                                                                                                                    'print '
                                                                                                                                    'of '
                                                                                                                                    'both '
                                                                                                                                    'headers '
                                                                                                                                    'gives '
                                                                                                                                    'the '
                                                                                                                                    'left '
                                                                                                                                    'channel '
                                                                                                                                    'that '
                                                                                                                                    'shape\n'
                                                                                                                                    '// '
                                                                                                                                    '(7 '
                                                                                                                                    'to '
                                                                                                                                    '5): '
                                                                                                                                    'its '
                                                                                                                                    '`(u8)frame[0]` '
                                                                                                                                    'makes '
                                                                                                                                    'the '
                                                                                                                                    'load '
                                                                                                                                    'an '
                                                                                                                                    'IR '
                                                                                                                                    'common '
                                                                                                                                    'subexpression, '
                                                                                                                                    'extended '
                                                                                                                                    'into '
                                                                                                                                    'header, '
                                                                                                                                    'the '
                                                                                                                                    'named '
                                                                                                                                    'int, '
                                                                                                                                    'as '
                                                                                                                                    'in\n'
                                                                                                                                    '// '
                                                                                                                                    'the '
                                                                                                                                    'original. '
                                                                                                                                    'The '
                                                                                                                                    "original's "
                                                                                                                                    '`lbz '
                                                                                                                                    'r0; '
                                                                                                                                    'extsb '
                                                                                                                                    'rN, '
                                                                                                                                    'r0` '
                                                                                                                                    'into '
                                                                                                                                    'a '
                                                                                                                                    'saved '
                                                                                                                                    'register '
                                                                                                                                    'is '
                                                                                                                                    'in '
                                                                                                                                    'no '
                                                                                                                                    'other '
                                                                                                                                    'function '
                                                                                                                                    'of '
                                                                                                                                    'the '
                                                                                                                                    'game.\n'
                                                                                                                                    '// '
                                                                                                                                    'What '
                                                                                                                                    'the '
                                                                                                                                    'original '
                                                                                                                                    'needs, '
                                                                                                                                    'from '
                                                                                                                                    'mwcc_explain '
                                                                                                                                    'replays '
                                                                                                                                    '(2026-12-06 '
                                                                                                                                    'and '
                                                                                                                                    '2026-12-10):\n'
                                                                                                                                    '// '
                                                                                                                                    '1. '
                                                                                                                                    'The '
                                                                                                                                    'shape: '
                                                                                                                                    'the '
                                                                                                                                    'byte '
                                                                                                                                    'already '
                                                                                                                                    'in '
                                                                                                                                    'a '
                                                                                                                                    'register '
                                                                                                                                    'when '
                                                                                                                                    'it '
                                                                                                                                    'is '
                                                                                                                                    'extended. '
                                                                                                                                    'Three '
                                                                                                                                    'ways '
                                                                                                                                    'give '
                                                                                                                                    'it '
                                                                                                                                    '(see '
                                                                                                                                    'types-and-arguments.md):\n'
                                                                                                                                    '//    '
                                                                                                                                    'an '
                                                                                                                                    'IR '
                                                                                                                                    'CSE '
                                                                                                                                    'of '
                                                                                                                                    'the '
                                                                                                                                    'load '
                                                                                                                                    '(the '
                                                                                                                                    'print); '
                                                                                                                                    'an '
                                                                                                                                    's8 '
                                                                                                                                    'local '
                                                                                                                                    'that '
                                                                                                                                    'the '
                                                                                                                                    'IR '
                                                                                                                                    "doesn't "
                                                                                                                                    'propagate, '
                                                                                                                                    '`b '
                                                                                                                                    '= '
                                                                                                                                    'frame[0]; '
                                                                                                                                    'header '
                                                                                                                                    '= '
                                                                                                                                    'b;` '
                                                                                                                                    'with '
                                                                                                                                    'b\n'
                                                                                                                                    '//    '
                                                                                                                                    'read '
                                                                                                                                    'again '
                                                                                                                                    'in '
                                                                                                                                    'the '
                                                                                                                                    'block '
                                                                                                                                    'or '
                                                                                                                                    'a '
                                                                                                                                    'volatile '
                                                                                                                                    'frame '
                                                                                                                                    '(left '
                                                                                                                                    'channel '
                                                                                                                                    'exact, '
                                                                                                                                    '5 '
                                                                                                                                    'without '
                                                                                                                                    'the '
                                                                                                                                    'print); '
                                                                                                                                    'an '
                                                                                                                                    's16 '
                                                                                                                                    'step '
                                                                                                                                    'that '
                                                                                                                                    'the\n'
                                                                                                                                    '//    '
                                                                                                                                    'post-colouring '
                                                                                                                                    'peephole '
                                                                                                                                    'folds, '
                                                                                                                                    'an '
                                                                                                                                    's16 '
                                                                                                                                    'helper '
                                                                                                                                    'parameter '
                                                                                                                                    'or '
                                                                                                                                    '`header '
                                                                                                                                    '= '
                                                                                                                                    '(s16)frame[n]` '
                                                                                                                                    '(both '
                                                                                                                                    'channels, '
                                                                                                                                    '50).\n'
                                                                                                                                    '//    '
                                                                                                                                    'For '
                                                                                                                                    'the '
                                                                                                                                    'right '
                                                                                                                                    'channel '
                                                                                                                                    'each '
                                                                                                                                    'of '
                                                                                                                                    'them '
                                                                                                                                    'moves '
                                                                                                                                    'every '
                                                                                                                                    'saved '
                                                                                                                                    'register '
                                                                                                                                    '(47 '
                                                                                                                                    'to '
                                                                                                                                    '52), '
                                                                                                                                    'and '
                                                                                                                                    'so '
                                                                                                                                    'did '
                                                                                                                                    'a '
                                                                                                                                    'second '
                                                                                                                                    'byte '
                                                                                                                                    'local.\n'
                                                                                                                                    '// '
                                                                                                                                    '2. '
                                                                                                                                    'The '
                                                                                                                                    'right '
                                                                                                                                    'load '
                                                                                                                                    'numbered '
                                                                                                                                    'after '
                                                                                                                                    'the '
                                                                                                                                    'right '
                                                                                                                                    'data '
                                                                                                                                    "byte's "
                                                                                                                                    'extsb, '
                                                                                                                                    'i.e. '
                                                                                                                                    'created '
                                                                                                                                    'later '
                                                                                                                                    'in '
                                                                                                                                    'code '
                                                                                                                                    'generation: '
                                                                                                                                    '`(s16)frame[1]`\n'
                                                                                                                                    '//    '
                                                                                                                                    'passed '
                                                                                                                                    'straight '
                                                                                                                                    'to '
                                                                                                                                    'the '
                                                                                                                                    "helper's "
                                                                                                                                    'int '
                                                                                                                                    'header '
                                                                                                                                    'does '
                                                                                                                                    'it '
                                                                                                                                    '(an '
                                                                                                                                    "inline's "
                                                                                                                                    'argument '
                                                                                                                                    'temps '
                                                                                                                                    'are '
                                                                                                                                    'set '
                                                                                                                                    'last '
                                                                                                                                    'parameter '
                                                                                                                                    'first, '
                                                                                                                                    'so\n'
                                                                                                                                    '//    '
                                                                                                                                    'after '
                                                                                                                                    'the '
                                                                                                                                    'nibble), '
                                                                                                                                    'and '
                                                                                                                                    'gives '
                                                                                                                                    'the '
                                                                                                                                    'r0/r3 '
                                                                                                                                    'order. '
                                                                                                                                    'A '
                                                                                                                                    'load '
                                                                                                                                    'into '
                                                                                                                                    'a '
                                                                                                                                    'variable '
                                                                                                                                    '(b, '
                                                                                                                                    'an '
                                                                                                                                    'IR '
                                                                                                                                    'CSE) '
                                                                                                                                    'is '
                                                                                                                                    'numbered '
                                                                                                                                    'too '
                                                                                                                                    'early.\n'
                                                                                                                                    '// '
                                                                                                                                    '3. '
                                                                                                                                    'One '
                                                                                                                                    'more '
                                                                                                                                    'neighbour '
                                                                                                                                    'for '
                                                                                                                                    'the '
                                                                                                                                    'right '
                                                                                                                                    "channel's "
                                                                                                                                    'extended '
                                                                                                                                    'header. '
                                                                                                                                    'With '
                                                                                                                                    '1 '
                                                                                                                                    '(b, '
                                                                                                                                    'volatile) '
                                                                                                                                    'and '
                                                                                                                                    '2 '
                                                                                                                                    'together, '
                                                                                                                                    'every\n'
                                                                                                                                    '//    '
                                                                                                                                    'instruction '
                                                                                                                                    'matches '
                                                                                                                                    'and '
                                                                                                                                    'the '
                                                                                                                                    'replay '
                                                                                                                                    'needs '
                                                                                                                                    'only '
                                                                                                                                    'the '
                                                                                                                                    'left '
                                                                                                                                    'header '
                                                                                                                                    'live '
                                                                                                                                    'until '
                                                                                                                                    'the '
                                                                                                                                    'right '
                                                                                                                                    'one '
                                                                                                                                    'is '
                                                                                                                                    'extended, '
                                                                                                                                    'with '
                                                                                                                                    'no '
                                                                                                                                    'use\n'
                                                                                                                                    '//    '
                                                                                                                                    'of '
                                                                                                                                    'it '
                                                                                                                                    'in '
                                                                                                                                    'the '
                                                                                                                                    'asm; '
                                                                                                                                    'a '
                                                                                                                                    'dead '
                                                                                                                                    'carry '
                                                                                                                                    'of '
                                                                                                                                    'header '
                                                                                                                                    'after '
                                                                                                                                    'the '
                                                                                                                                    'right '
                                                                                                                                    'call '
                                                                                                                                    'kept '
                                                                                                                                    'it '
                                                                                                                                    'live '
                                                                                                                                    'through '
                                                                                                                                    'the '
                                                                                                                                    'whole '
                                                                                                                                    'channel '
                                                                                                                                    '(degree '
                                                                                                                                    '31\n'
                                                                                                                                    '//    '
                                                                                                                                    'to '
                                                                                                                                    '64, '
                                                                                                                                    'no '
                                                                                                                                    'change). '
                                                                                                                                    'On '
                                                                                                                                    'the '
                                                                                                                                    'print '
                                                                                                                                    'source, '
                                                                                                                                    '`DEBUG_PRINT("right '
                                                                                                                                    '%02x '
                                                                                                                                    '%d\\n", '
                                                                                                                                    '(u8)frame[1], '
                                                                                                                                    'header '
                                                                                                                                    '>> '
                                                                                                                                    '4);` '
                                                                                                                                    'after\n'
                                                                                                                                    '//    '
                                                                                                                                    '`header '
                                                                                                                                    '= '
                                                                                                                                    'frame[1]` '
                                                                                                                                    'gives '
                                                                                                                                    'the '
                                                                                                                                    'degree '
                                                                                                                                    'and '
                                                                                                                                    'every '
                                                                                                                                    'saved '
                                                                                                                                    'register, '
                                                                                                                                    'but '
                                                                                                                                    'leaves '
                                                                                                                                    'the '
                                                                                                                                    'r0/r3 '
                                                                                                                                    'swap '
                                                                                                                                    '(5).\n'
                                                                                                                                    '// '
                                                                                                                                    'Tried, '
                                                                                                                                    'no '
                                                                                                                                    'better '
                                                                                                                                    '(spellings '
                                                                                                                                    'in '
                                                                                                                                    'variants/wrStream/AdpDecodeStereo.py): '
                                                                                                                                    's8/u8/s16/s32/u32/long '
                                                                                                                                    'header '
                                                                                                                                    'and '
                                                                                                                                    'casts '
                                                                                                                                    'on\n'
                                                                                                                                    '// '
                                                                                                                                    'the '
                                                                                                                                    'loads '
                                                                                                                                    '(s8, '
                                                                                                                                    'char, '
                                                                                                                                    's16, '
                                                                                                                                    'int, '
                                                                                                                                    'u8 '
                                                                                                                                    'frame), '
                                                                                                                                    'every '
                                                                                                                                    'declaration '
                                                                                                                                    'order, '
                                                                                                                                    'rewrite_search, '
                                                                                                                                    'print_probe; '
                                                                                                                                    'helper '
                                                                                                                                    'header '
                                                                                                                                    'as\n'
                                                                                                                                    '// '
                                                                                                                                    's8/char/u8/s16, '
                                                                                                                                    'read '
                                                                                                                                    'twice '
                                                                                                                                    'or '
                                                                                                                                    'through '
                                                                                                                                    'a '
                                                                                                                                    'local, '
                                                                                                                                    'a '
                                                                                                                                    'pointer '
                                                                                                                                    'to '
                                                                                                                                    'the '
                                                                                                                                    'header '
                                                                                                                                    'byte, '
                                                                                                                                    'shift '
                                                                                                                                    'and '
                                                                                                                                    'pred '
                                                                                                                                    'as '
                                                                                                                                    'parameters, '
                                                                                                                                    'either\n'
                                                                                                                                    '// '
                                                                                                                                    'parameter '
                                                                                                                                    'order, '
                                                                                                                                    'a '
                                                                                                                                    '4-bit '
                                                                                                                                    'bitfield '
                                                                                                                                    'header '
                                                                                                                                    'struct '
                                                                                                                                    '(by '
                                                                                                                                    'pointer, '
                                                                                                                                    'by '
                                                                                                                                    'value '
                                                                                                                                    'or '
                                                                                                                                    'as '
                                                                                                                                    'fields), '
                                                                                                                                    'header '
                                                                                                                                    'passed '
                                                                                                                                    'directly; '
                                                                                                                                    's8 '
                                                                                                                                    'b\n'
                                                                                                                                    '// '
                                                                                                                                    'with '
                                                                                                                                    'every '
                                                                                                                                    'type '
                                                                                                                                    'and '
                                                                                                                                    'place '
                                                                                                                                    'and '
                                                                                                                                    'read '
                                                                                                                                    'through '
                                                                                                                                    'casts '
                                                                                                                                    '(the '
                                                                                                                                    'IR '
                                                                                                                                    'propagates '
                                                                                                                                    'it '
                                                                                                                                    'when '
                                                                                                                                    'read '
                                                                                                                                    'once '
                                                                                                                                    'in '
                                                                                                                                    'its '
                                                                                                                                    'block); '
                                                                                                                                    '`header '
                                                                                                                                    '= '
                                                                                                                                    'b '
                                                                                                                                    '=\n'
                                                                                                                                    '// '
                                                                                                                                    'frame[0]` '
                                                                                                                                    '(keeps '
                                                                                                                                    'b, '
                                                                                                                                    '52); '
                                                                                                                                    'a '
                                                                                                                                    'data '
                                                                                                                                    'byte '
                                                                                                                                    'local; '
                                                                                                                                    'prints '
                                                                                                                                    'at '
                                                                                                                                    'other '
                                                                                                                                    'places '
                                                                                                                                    'and '
                                                                                                                                    'inside '
                                                                                                                                    'the '
                                                                                                                                    'helper; '
                                                                                                                                    'empty '
                                                                                                                                    'checks '
                                                                                                                                    'on '
                                                                                                                                    'header\n'
                                                                                                                                    '// '
                                                                                                                                    '(`if '
                                                                                                                                    '((header '
                                                                                                                                    '>> '
                                                                                                                                    '4) '
                                                                                                                                    '> '
                                                                                                                                    '12) '
                                                                                                                                    '{ '
                                                                                                                                    'if '
                                                                                                                                    '(StreamState '
                                                                                                                                    '!= '
                                                                                                                                    'NULL) '
                                                                                                                                    '{} '
                                                                                                                                    '}`, '
                                                                                                                                    'dropped '
                                                                                                                                    'by '
                                                                                                                                    'the '
                                                                                                                                    'IR). '
                                                                                                                                    'Earlier: '
                                                                                                                                    's16/s32/s8 '
                                                                                                                                    'pred, '
                                                                                                                                    'the '
                                                                                                                                    'orders\n'
                                                                                                                                    '// '
                                                                                                                                    'of '
                                                                                                                                    'shift '
                                                                                                                                    'and '
                                                                                                                                    'pred, '
                                                                                                                                    'an '
                                                                                                                                    'out '
                                                                                                                                    'pointer, '
                                                                                                                                    'a '
                                                                                                                                    'two-level '
                                                                                                                                    'helper '
                                                                                                                                    'per '
                                                                                                                                    'data '
                                                                                                                                    'byte, '
                                                                                                                                    'h1/h2 '
                                                                                                                                    'locals, '
                                                                                                                                    'the '
                                                                                                                                    'helper '
                                                                                                                                    'written '
                                                                                                                                    'out '
                                                                                                                                    'in '
                                                                                                                                    'the '
                                                                                                                                    'loop.\n'
                                                                                                                                    'int '
                                                                                                                                    'AdpDecodeStereo(AdpHistory* '
                                                                                                                                    'hist, '
                                                                                                                                    'u8* '
                                                                                                                                    'src, '
                                                                                                                                    'int '
                                                                                                                                    'size, '
                                                                                                                                    's16* '
                                                                                                                                    'outL, '
                                                                                                                                    's16* '
                                                                                                                                    'outR, '
                                                                                                                                    'u8 '
                                                                                                                                    'volume) '
                                                                                                                                    '{\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'off;\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'count;\n'
                                                                                                                                    '    '
                                                                                                                                    's8* '
                                                                                                                                    'frame;\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'i;\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'header;\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'buf[28]; '
                                                                                                                                    '// '
                                                                                                                                    'unused, '
                                                                                                                                    'needed '
                                                                                                                                    'for '
                                                                                                                                    'the '
                                                                                                                                    'stack '
                                                                                                                                    'frame '
                                                                                                                                    'size '
                                                                                                                                    '(one '
                                                                                                                                    "frame's "
                                                                                                                                    'samples '
                                                                                                                                    'of '
                                                                                                                                    'a '
                                                                                                                                    'channel?)\n'
                                                                                                                                    '\n'
                                                                                                                                    '    '
                                                                                                                                    'for '
                                                                                                                                    '(off '
                                                                                                                                    '= '
                                                                                                                                    '0, '
                                                                                                                                    'count '
                                                                                                                                    '= '
                                                                                                                                    '0; '
                                                                                                                                    'off '
                                                                                                                                    '< '
                                                                                                                                    'size; '
                                                                                                                                    'off '
                                                                                                                                    '+= '
                                                                                                                                    '32) '
                                                                                                                                    '{\n'
                                                                                                                                    '        '
                                                                                                                                    'frame '
                                                                                                                                    '= '
                                                                                                                                    '(s8*)(src '
                                                                                                                                    '+ '
                                                                                                                                    'off);\n'
                                                                                                                                    '        '
                                                                                                                                    'for '
                                                                                                                                    '(i '
                                                                                                                                    '= '
                                                                                                                                    '0; '
                                                                                                                                    'i '
                                                                                                                                    '< '
                                                                                                                                    '28; '
                                                                                                                                    'i++) '
                                                                                                                                    '{\n'
                                                                                                                                    '            '
                                                                                                                                    'DEBUG_PRINT("headers '
                                                                                                                                    '%02x '
                                                                                                                                    '%02x\\n", '
                                                                                                                                    '(u8)frame[0], '
                                                                                                                                    '(u8)frame[1]);\n'
                                                                                                                                    '            '
                                                                                                                                    'header '
                                                                                                                                    '= '
                                                                                                                                    'frame[0];\n'
                                                                                                                                    '            '
                                                                                                                                    'outL[count] '
                                                                                                                                    '= '
                                                                                                                                    'AdpDecodeNibble(&hist[0], '
                                                                                                                                    'header, '
                                                                                                                                    'frame[i '
                                                                                                                                    '+ '
                                                                                                                                    '4] '
                                                                                                                                    '& '
                                                                                                                                    '0xF, '
                                                                                                                                    'volume);\n'
                                                                                                                                    '            '
                                                                                                                                    'header '
                                                                                                                                    '= '
                                                                                                                                    'frame[1];\n'
                                                                                                                                    '            '
                                                                                                                                    'outR[count] '
                                                                                                                                    '= '
                                                                                                                                    'AdpDecodeNibble(&hist[1], '
                                                                                                                                    'header, '
                                                                                                                                    'frame[i '
                                                                                                                                    '+ '
                                                                                                                                    '4] '
                                                                                                                                    '>> '
                                                                                                                                    '4, '
                                                                                                                                    'volume);\n'
                                                                                                                                    '            '
                                                                                                                                    'count++;\n'
                                                                                                                                    '        '
                                                                                                                                    '}\n'
                                                                                                                                    '    '
                                                                                                                                    '}\n'
                                                                                                                                    '    '
                                                                                                                                    'return '
                                                                                                                                    'count;\n'
                                                                                                                                    '}\n',
                                                                                                                                    '// '
                                                                                                                                    'Decodes '
                                                                                                                                    'one '
                                                                                                                                    'nibble '
                                                                                                                                    'of '
                                                                                                                                    'a '
                                                                                                                                    'frame: '
                                                                                                                                    'the '
                                                                                                                                    'header '
                                                                                                                                    'byte '
                                                                                                                                    'has '
                                                                                                                                    'the '
                                                                                                                                    'scale '
                                                                                                                                    'in '
                                                                                                                                    'its '
                                                                                                                                    'low '
                                                                                                                                    'half '
                                                                                                                                    'and '
                                                                                                                                    'the '
                                                                                                                                    'predictor '
                                                                                                                                    'in '
                                                                                                                                    'its '
                                                                                                                                    'high '
                                                                                                                                    'half\n'
                                                                                                                                    'static '
                                                                                                                                    's16 '
                                                                                                                                    'AdpDecodeNibble(AdpHistory* '
                                                                                                                                    'hist, '
                                                                                                                                    'int '
                                                                                                                                    'header, '
                                                                                                                                    's16 '
                                                                                                                                    'nibble, '
                                                                                                                                    'u8 '
                                                                                                                                    'volume) '
                                                                                                                                    '{\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'shift '
                                                                                                                                    '= '
                                                                                                                                    'header '
                                                                                                                                    '& '
                                                                                                                                    '0xF;\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'pred '
                                                                                                                                    '= '
                                                                                                                                    'header '
                                                                                                                                    '>> '
                                                                                                                                    '4;\n'
                                                                                                                                    '    '
                                                                                                                                    's32 '
                                                                                                                                    'sample '
                                                                                                                                    '= '
                                                                                                                                    'AdpPredict(pred, '
                                                                                                                                    'hist->h1, '
                                                                                                                                    'hist->h2);\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'out;\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'clamped;\n'
                                                                                                                                    '\n'
                                                                                                                                    '    '
                                                                                                                                    'nibble '
                                                                                                                                    '= '
                                                                                                                                    '(s16)(nibble '
                                                                                                                                    '<< '
                                                                                                                                    '12) '
                                                                                                                                    '>> '
                                                                                                                                    'shift;\n'
                                                                                                                                    '    '
                                                                                                                                    'sample '
                                                                                                                                    '= '
                                                                                                                                    '(nibble '
                                                                                                                                    '<< '
                                                                                                                                    '6) '
                                                                                                                                    '+ '
                                                                                                                                    'sample;\n'
                                                                                                                                    '    '
                                                                                                                                    'clamped '
                                                                                                                                    '= '
                                                                                                                                    'AdpClampSample(sample);\n'
                                                                                                                                    '    '
                                                                                                                                    'out '
                                                                                                                                    '= '
                                                                                                                                    '(volume '
                                                                                                                                    '* '
                                                                                                                                    'clamped) '
                                                                                                                                    '>> '
                                                                                                                                    '8;\n'
                                                                                                                                    '    '
                                                                                                                                    'hist->h2 '
                                                                                                                                    '= '
                                                                                                                                    'hist->h1;\n'
                                                                                                                                    '    '
                                                                                                                                    'hist->h1 '
                                                                                                                                    '= '
                                                                                                                                    'sample;\n'
                                                                                                                                    '    '
                                                                                                                                    'return '
                                                                                                                                    'out;\n'
                                                                                                                                    '}\n'
                                                                                                                                    '\n'
                                                                                                                                    '// '
                                                                                                                                    'Decodes '
                                                                                                                                    'size '
                                                                                                                                    'bytes '
                                                                                                                                    '(32-byte '
                                                                                                                                    'frames '
                                                                                                                                    'of '
                                                                                                                                    '28 '
                                                                                                                                    'stereo '
                                                                                                                                    'sample '
                                                                                                                                    'pairs) '
                                                                                                                                    'and '
                                                                                                                                    'returns '
                                                                                                                                    'the '
                                                                                                                                    'number '
                                                                                                                                    'of '
                                                                                                                                    'samples\n'
                                                                                                                                    '// '
                                                                                                                                    'extsb '
                                                                                                                                    'r23, '
                                                                                                                                    'r23) '
                                                                                                                                    'where '
                                                                                                                                    'the '
                                                                                                                                    'original '
                                                                                                                                    'loads '
                                                                                                                                    'into '
                                                                                                                                    'r0 '
                                                                                                                                    'and '
                                                                                                                                    'sign-extends '
                                                                                                                                    'into '
                                                                                                                                    'another '
                                                                                                                                    'register '
                                                                                                                                    '(lbz '
                                                                                                                                    'r0; '
                                                                                                                                    'extsb '
                                                                                                                                    'r23, '
                                                                                                                                    'r0),\n'
                                                                                                                                    'int '
                                                                                                                                    'AdpDecodeStereo(AdpHistory* '
                                                                                                                                    'hist, '
                                                                                                                                    'u8* '
                                                                                                                                    'src, '
                                                                                                                                    'int '
                                                                                                                                    'size, '
                                                                                                                                    's16* '
                                                                                                                                    'outL, '
                                                                                                                                    's16* '
                                                                                                                                    'outR, '
                                                                                                                                    'u8 '
                                                                                                                                    'volume) '
                                                                                                                                    '{\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'off;\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'count;\n'
                                                                                                                                    '    '
                                                                                                                                    's8* '
                                                                                                                                    'frame;\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'i;\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'header;\n'
                                                                                                                                    '    '
                                                                                                                                    'int '
                                                                                                                                    'data;\n'
                                                                                                                                    '    '
                                                                                                                                    's16 '
                                                                                                                                    'buf[28]; '
                                                                                                                                    '// '
                                                                                                                                    'unused, '
                                                                                                                                    'needed '
                                                                                                                                    'for '
                                                                                                                                    'the '
                                                                                                                                    'stack '
                                                                                                                                    'frame '
                                                                                                                                    'size '
                                                                                                                                    '(one '
                                                                                                                                    "frame's "
                                                                                                                                    'samples '
                                                                                                                                    'of '
                                                                                                                                    'a '
                                                                                                                                    'channel?)\n'
                                                                                                                                    '\n'
                                                                                                                                    '    '
                                                                                                                                    'for '
                                                                                                                                    '(off '
                                                                                                                                    '= '
                                                                                                                                    '0, '
                                                                                                                                    'count '
                                                                                                                                    '= '
                                                                                                                                    '0; '
                                                                                                                                    'off '
                                                                                                                                    '< '
                                                                                                                                    'size; '
                                                                                                                                    'off '
                                                                                                                                    '+= '
                                                                                                                                    '32) '
                                                                                                                                    '{\n'
                                                                                                                                    '        '
                                                                                                                                    'frame '
                                                                                                                                    '= '
                                                                                                                                    '(s8*)(src '
                                                                                                                                    '+ '
                                                                                                                                    'off);\n'
                                                                                                                                    '        '
                                                                                                                                    'for '
                                                                                                                                    '(i '
                                                                                                                                    '= '
                                                                                                                                    '0; '
                                                                                                                                    'i '
                                                                                                                                    '< '
                                                                                                                                    '28; '
                                                                                                                                    'i++) '
                                                                                                                                    '{\n'
                                                                                                                                    '            '
                                                                                                                                    'DEBUG_PRINT("headers '
                                                                                                                                    '%02x '
                                                                                                                                    '%02x\\n", '
                                                                                                                                    '(u8)frame[0], '
                                                                                                                                    '(u8)frame[1]);\n'
                                                                                                                                    '            '
                                                                                                                                    'header '
                                                                                                                                    '= '
                                                                                                                                    'frame[0];\n'
                                                                                                                                    '            '
                                                                                                                                    'outL[count] '
                                                                                                                                    '= '
                                                                                                                                    'AdpDecodeNibble(&hist[0], '
                                                                                                                                    'header, '
                                                                                                                                    'frame[i '
                                                                                                                                    '+ '
                                                                                                                                    '4] '
                                                                                                                                    '& '
                                                                                                                                    '0xF, '
                                                                                                                                    'volume);\n'
                                                                                                                                    '            '
                                                                                                                                    'data '
                                                                                                                                    '= '
                                                                                                                                    'frame[i '
                                                                                                                                    '+ '
                                                                                                                                    '4];\n'
                                                                                                                                    '            '
                                                                                                                                    'DEBUG_PRINT("right '
                                                                                                                                    '%02x '
                                                                                                                                    '%02x\\n", '
                                                                                                                                    '(u8)data, '
                                                                                                                                    '(u8)frame[1]);\n'
                                                                                                                                    '            '
                                                                                                                                    'header '
                                                                                                                                    '= '
                                                                                                                                    'frame[1];\n'
                                                                                                                                    '            '
                                                                                                                                    'outR[count] '
                                                                                                                                    '= '
                                                                                                                                    'AdpDecodeNibble(&hist[1], '
                                                                                                                                    'header, '
                                                                                                                                    'data '
                                                                                                                                    '>> '
                                                                                                                                    '4, '
                                                                                                                                    'volume);\n'
                                                                                                                                    '            '
                                                                                                                                    'count++;\n'
                                                                                                                                    '        '
                                                                                                                                    '}\n'
                                                                                                                                    '    '
                                                                                                                                    '}\n'
                                                                                                                                    '    '
                                                                                                                                    'return '
                                                                                                                                    'count;\n'
                                                                                                                                    '}\n')],
 'nested inline with an assigned int nibble parameter, s8 data local and right print, buf[22]': [('// Decodes one '
                                                                                                  'nibble of a frame: '
                                                                                                  'the header byte has '
                                                                                                  'the scale in its '
                                                                                                  'low half and the '
                                                                                                  'predictor in its '
                                                                                                  'high half\n'
                                                                                                  'static s16 '
                                                                                                  'AdpDecodeNibble(AdpHistory* '
                                                                                                  'hist, int header, '
                                                                                                  's16 nibble, u8 '
                                                                                                  'volume) {\n'
                                                                                                  '    s16 shift = '
                                                                                                  'header & 0xF;\n'
                                                                                                  '    s16 pred = '
                                                                                                  'header >> 4;\n'
                                                                                                  '    s32 sample = '
                                                                                                  'AdpPredict(pred, '
                                                                                                  'hist->h1, '
                                                                                                  'hist->h2);\n'
                                                                                                  '    s16 out;\n'
                                                                                                  '    s16 clamped;\n'
                                                                                                  '\n'
                                                                                                  '    nibble = '
                                                                                                  '(s16)(nibble << 12) '
                                                                                                  '>> shift;\n'
                                                                                                  '    sample = '
                                                                                                  '(nibble << 6) + '
                                                                                                  'sample;\n'
                                                                                                  '    clamped = '
                                                                                                  'AdpClampSample(sample);\n'
                                                                                                  '    out = (volume * '
                                                                                                  'clamped) >> 8;\n'
                                                                                                  '    hist->h2 = '
                                                                                                  'hist->h1;\n'
                                                                                                  '    hist->h1 = '
                                                                                                  'sample;\n'
                                                                                                  '    return out;\n'
                                                                                                  '}\n'
                                                                                                  '\n'
                                                                                                  '// Decodes size '
                                                                                                  'bytes (32-byte '
                                                                                                  'frames of 28 stereo '
                                                                                                  'sample pairs) and '
                                                                                                  'returns the number '
                                                                                                  'of samples\n'
                                                                                                  '// TODO: registers '
                                                                                                  'only (5 lines): the '
                                                                                                  "right channel's "
                                                                                                  'header byte loads '
                                                                                                  'straight into '
                                                                                                  'header (lbz r23;\n'
                                                                                                  '// extsb r23, r23) '
                                                                                                  'where the original '
                                                                                                  'loads into r0 and '
                                                                                                  'sign-extends into '
                                                                                                  'another register '
                                                                                                  '(lbz r0; extsb r23, '
                                                                                                  'r0),\n'
                                                                                                  '// which also swaps '
                                                                                                  'r0 and r3 on the '
                                                                                                  "high nibble's load. "
                                                                                                  'The print of both '
                                                                                                  'headers gives the '
                                                                                                  'left channel that '
                                                                                                  'shape\n'
                                                                                                  '// (7 to 5): its '
                                                                                                  '`(u8)frame[0]` '
                                                                                                  'makes the load an '
                                                                                                  'IR common '
                                                                                                  'subexpression, '
                                                                                                  'extended into '
                                                                                                  'header, the named '
                                                                                                  'int, as in\n'
                                                                                                  '// the original. '
                                                                                                  "The original's `lbz "
                                                                                                  'r0; extsb rN, r0` '
                                                                                                  'into a saved '
                                                                                                  'register is in no '
                                                                                                  'other function of '
                                                                                                  'the game.\n'
                                                                                                  '// What the '
                                                                                                  'original needs, '
                                                                                                  'from mwcc_explain '
                                                                                                  'replays (2026-12-06 '
                                                                                                  'and 2026-12-10):\n'
                                                                                                  '// 1. The shape: '
                                                                                                  'the byte already in '
                                                                                                  'a register when it '
                                                                                                  'is extended. Three '
                                                                                                  'ways give it (see '
                                                                                                  'types-and-arguments.md):\n'
                                                                                                  '//    an IR CSE of '
                                                                                                  'the load (the '
                                                                                                  'print); an s8 local '
                                                                                                  "that the IR doesn't "
                                                                                                  'propagate, `b = '
                                                                                                  'frame[0]; header = '
                                                                                                  'b;` with b\n'
                                                                                                  '//    read again in '
                                                                                                  'the block or a '
                                                                                                  'volatile frame '
                                                                                                  '(left channel '
                                                                                                  'exact, 5 without '
                                                                                                  'the print); an s16 '
                                                                                                  'step that the\n'
                                                                                                  '//    '
                                                                                                  'post-colouring '
                                                                                                  'peephole folds, an '
                                                                                                  's16 helper '
                                                                                                  'parameter or '
                                                                                                  '`header = '
                                                                                                  '(s16)frame[n]` '
                                                                                                  '(both channels, '
                                                                                                  '50).\n'
                                                                                                  '//    For the right '
                                                                                                  'channel each of '
                                                                                                  'them moves every '
                                                                                                  'saved register (47 '
                                                                                                  'to 52), and so did '
                                                                                                  'a second byte '
                                                                                                  'local.\n'
                                                                                                  '// 2. The right '
                                                                                                  'load numbered after '
                                                                                                  'the right data '
                                                                                                  "byte's extsb, i.e. "
                                                                                                  'created later in '
                                                                                                  'code generation: '
                                                                                                  '`(s16)frame[1]`\n'
                                                                                                  '//    passed '
                                                                                                  'straight to the '
                                                                                                  "helper's int header "
                                                                                                  'does it (an '
                                                                                                  "inline's argument "
                                                                                                  'temps are set last '
                                                                                                  'parameter first, '
                                                                                                  'so\n'
                                                                                                  '//    after the '
                                                                                                  'nibble), and gives '
                                                                                                  'the r0/r3 order. A '
                                                                                                  'load into a '
                                                                                                  'variable (b, an IR '
                                                                                                  'CSE) is numbered '
                                                                                                  'too early.\n'
                                                                                                  '// 3. One more '
                                                                                                  'neighbour for the '
                                                                                                  "right channel's "
                                                                                                  'extended header. '
                                                                                                  'With 1 (b, '
                                                                                                  'volatile) and 2 '
                                                                                                  'together, every\n'
                                                                                                  '//    instruction '
                                                                                                  'matches and the '
                                                                                                  'replay needs only '
                                                                                                  'the left header '
                                                                                                  'live until the '
                                                                                                  'right one is '
                                                                                                  'extended, with no '
                                                                                                  'use\n'
                                                                                                  '//    of it in the '
                                                                                                  'asm; a dead carry '
                                                                                                  'of header after the '
                                                                                                  'right call kept it '
                                                                                                  'live through the '
                                                                                                  'whole channel '
                                                                                                  '(degree 31\n'
                                                                                                  '//    to 64, no '
                                                                                                  'change). On the '
                                                                                                  'print source, '
                                                                                                  '`DEBUG_PRINT("right '
                                                                                                  '%02x %d\\n", '
                                                                                                  '(u8)frame[1], '
                                                                                                  'header >> 4);` '
                                                                                                  'after\n'
                                                                                                  '//    `header = '
                                                                                                  'frame[1]` gives the '
                                                                                                  'degree and every '
                                                                                                  'saved register, but '
                                                                                                  'leaves the r0/r3 '
                                                                                                  'swap (5).\n'
                                                                                                  '// Tried, no better '
                                                                                                  '(spellings in '
                                                                                                  'variants/wrStream/AdpDecodeStereo.py): '
                                                                                                  's8/u8/s16/s32/u32/long '
                                                                                                  'header and casts '
                                                                                                  'on\n'
                                                                                                  '// the loads (s8, '
                                                                                                  'char, s16, int, u8 '
                                                                                                  'frame), every '
                                                                                                  'declaration order, '
                                                                                                  'rewrite_search, '
                                                                                                  'print_probe; helper '
                                                                                                  'header as\n'
                                                                                                  '// s8/char/u8/s16, '
                                                                                                  'read twice or '
                                                                                                  'through a local, a '
                                                                                                  'pointer to the '
                                                                                                  'header byte, shift '
                                                                                                  'and pred as '
                                                                                                  'parameters, either\n'
                                                                                                  '// parameter order, '
                                                                                                  'a 4-bit bitfield '
                                                                                                  'header struct (by '
                                                                                                  'pointer, by value '
                                                                                                  'or as fields), '
                                                                                                  'header passed '
                                                                                                  'directly; s8 b\n'
                                                                                                  '// with every type '
                                                                                                  'and place and read '
                                                                                                  'through casts (the '
                                                                                                  'IR propagates it '
                                                                                                  'when read once in '
                                                                                                  'its block); `header '
                                                                                                  '= b =\n'
                                                                                                  '// frame[0]` (keeps '
                                                                                                  'b, 52); a data byte '
                                                                                                  'local; prints at '
                                                                                                  'other places and '
                                                                                                  'inside the helper; '
                                                                                                  'empty checks on '
                                                                                                  'header\n'
                                                                                                  '// (`if ((header >> '
                                                                                                  '4) > 12) { if '
                                                                                                  '(StreamState != '
                                                                                                  'NULL) {} }`, '
                                                                                                  'dropped by the IR). '
                                                                                                  'Earlier: s16/s32/s8 '
                                                                                                  'pred, the orders\n'
                                                                                                  '// of shift and '
                                                                                                  'pred, an out '
                                                                                                  'pointer, a '
                                                                                                  'two-level helper '
                                                                                                  'per data byte, '
                                                                                                  'h1/h2 locals, the '
                                                                                                  'helper written out '
                                                                                                  'in the loop.\n'
                                                                                                  'int '
                                                                                                  'AdpDecodeStereo(AdpHistory* '
                                                                                                  'hist, u8* src, int '
                                                                                                  'size, s16* outL, '
                                                                                                  's16* outR, u8 '
                                                                                                  'volume) {\n'
                                                                                                  '    int off;\n'
                                                                                                  '    int count;\n'
                                                                                                  '    s8* frame;\n'
                                                                                                  '    int i;\n'
                                                                                                  '    int header;\n'
                                                                                                  '    s16 buf[28]; // '
                                                                                                  'unused, needed for '
                                                                                                  'the stack frame '
                                                                                                  "size (one frame's "
                                                                                                  'samples of a '
                                                                                                  'channel?)\n'
                                                                                                  '\n'
                                                                                                  '    for (off = 0, '
                                                                                                  'count = 0; off < '
                                                                                                  'size; off += 32) {\n'
                                                                                                  '        frame = '
                                                                                                  '(s8*)(src + off);\n'
                                                                                                  '        for (i = 0; '
                                                                                                  'i < 28; i++) {\n'
                                                                                                  '            '
                                                                                                  'DEBUG_PRINT("headers '
                                                                                                  '%02x %02x\\n", '
                                                                                                  '(u8)frame[0], '
                                                                                                  '(u8)frame[1]);\n'
                                                                                                  '            header '
                                                                                                  '= frame[0];\n'
                                                                                                  '            '
                                                                                                  'outL[count] = '
                                                                                                  'AdpDecodeNibble(&hist[0], '
                                                                                                  'header, frame[i + '
                                                                                                  '4] & 0xF, volume);\n'
                                                                                                  '            header '
                                                                                                  '= frame[1];\n'
                                                                                                  '            '
                                                                                                  'outR[count] = '
                                                                                                  'AdpDecodeNibble(&hist[1], '
                                                                                                  'header, frame[i + '
                                                                                                  '4] >> 4, volume);\n'
                                                                                                  '            '
                                                                                                  'count++;\n'
                                                                                                  '        }\n'
                                                                                                  '    }\n'
                                                                                                  '    return count;\n'
                                                                                                  '}\n',
                                                                                                  '// Decodes one '
                                                                                                  'nibble\n'
                                                                                                  'static s16 '
                                                                                                  'AdpExpandNibble(int '
                                                                                                  'nibble, s16 shift) '
                                                                                                  '{\n'
                                                                                                  '    nibble = '
                                                                                                  '(s16)(nibble << 12) '
                                                                                                  '>> shift;\n'
                                                                                                  '    return nibble;\n'
                                                                                                  '}\n'
                                                                                                  '\n'
                                                                                                  'static s16 '
                                                                                                  'AdpDecodeNibble(AdpHistory* '
                                                                                                  'hist, int header, '
                                                                                                  's16 nibble, u8 '
                                                                                                  'volume) {\n'
                                                                                                  '    s16 shift = '
                                                                                                  'header & 0xF;\n'
                                                                                                  '    s16 pred = '
                                                                                                  'header >> 4;\n'
                                                                                                  '    s32 sample = '
                                                                                                  'AdpPredict(pred, '
                                                                                                  'hist->h1, '
                                                                                                  'hist->h2);\n'
                                                                                                  '    s16 out;\n'
                                                                                                  '    s16 clamped;\n'
                                                                                                  '\n'
                                                                                                  '    nibble = '
                                                                                                  'AdpExpandNibble(nibble, '
                                                                                                  'shift);\n'
                                                                                                  '    sample = '
                                                                                                  '(nibble << 6) + '
                                                                                                  'sample;\n'
                                                                                                  '    clamped = '
                                                                                                  'AdpClampSample(sample);\n'
                                                                                                  '    out = (volume * '
                                                                                                  'clamped) >> 8;\n'
                                                                                                  '    hist->h2 = '
                                                                                                  'hist->h1;\n'
                                                                                                  '    hist->h1 = '
                                                                                                  'sample;\n'
                                                                                                  '    return out;\n'
                                                                                                  '}\n'
                                                                                                  '\n'
                                                                                                  '// Decodes size '
                                                                                                  'bytes (32-byte '
                                                                                                  'frames of 28 stereo '
                                                                                                  'sample pairs) and '
                                                                                                  'returns the number '
                                                                                                  'of samples\n'
                                                                                                  '// extsb r23, r23) '
                                                                                                  'where the original '
                                                                                                  'loads into r0 and '
                                                                                                  'sign-extends into '
                                                                                                  'another register '
                                                                                                  '(lbz r0; extsb r23, '
                                                                                                  'r0),\n'
                                                                                                  'int '
                                                                                                  'AdpDecodeStereo(AdpHistory* '
                                                                                                  'hist, u8* src, int '
                                                                                                  'size, s16* outL, '
                                                                                                  's16* outR, u8 '
                                                                                                  'volume) {\n'
                                                                                                  '    int off;\n'
                                                                                                  '    int count;\n'
                                                                                                  '    s8* frame;\n'
                                                                                                  '    int i;\n'
                                                                                                  '    int header;\n'
                                                                                                  '    s8 data;\n'
                                                                                                  '    s16 buf[22]; // '
                                                                                                  'unused, needed for '
                                                                                                  'the stack frame '
                                                                                                  "size (one frame's "
                                                                                                  'samples of a '
                                                                                                  'channel?)\n'
                                                                                                  '\n'
                                                                                                  '    for (off = 0, '
                                                                                                  'count = 0; off < '
                                                                                                  'size; off += 32) {\n'
                                                                                                  '        frame = '
                                                                                                  '(s8*)(src + off);\n'
                                                                                                  '        for (i = 0; '
                                                                                                  'i < 28; i++) {\n'
                                                                                                  '            '
                                                                                                  'DEBUG_PRINT("headers '
                                                                                                  '%02x %02x\\n", '
                                                                                                  '(u8)frame[0], '
                                                                                                  '(u8)frame[1]);\n'
                                                                                                  '            header '
                                                                                                  '= frame[0];\n'
                                                                                                  '            '
                                                                                                  'outL[count] = '
                                                                                                  'AdpDecodeNibble(&hist[0], '
                                                                                                  'header, frame[i + '
                                                                                                  '4] & 0xF, volume);\n'
                                                                                                  '            data = '
                                                                                                  'frame[i + 4];\n'
                                                                                                  '            '
                                                                                                  'DEBUG_PRINT("right '
                                                                                                  '%02x %02x\\n", '
                                                                                                  '(u8)data, '
                                                                                                  '(u8)frame[1]);\n'
                                                                                                  '            header '
                                                                                                  '= frame[1];\n'
                                                                                                  '            '
                                                                                                  'outR[count] = '
                                                                                                  'AdpDecodeNibble(&hist[1], '
                                                                                                  'header, data >> 4, '
                                                                                                  'volume);\n'
                                                                                                  '            '
                                                                                                  'count++;\n'
                                                                                                  '        }\n'
                                                                                                  '    }\n'
                                                                                                  '    return count;\n'
                                                                                                  '}\n')]}

TRIED = {'u8 frame, (s8) casts': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 '(s8) casts': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 '(int) casts': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 's16 header cast': "2026-12-04: 50/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'header s32': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'header long': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'header u32': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'header u16': "2026-12-04: 26/7 against the source's 7/0; seeded from an earlier agent's scratch file",
 'header unsigned': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 '(s16)': "2026-12-04: 50/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 '*(frame+n)': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 '(char)': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 '(signed char)': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'u8 frame (s8)(u8)': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'src index': "2026-12-04: 19/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'count init back': "2026-12-04: 9/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'direct': "2026-12-04: 35/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'data_local': "2026-12-04: 54/17 against the source's 7/0; seeded from an earlier agent's scratch file",
 'frame_signed_char': "2026-12-04: 7/0 against the source's 7/0; seeded from an earlier agent's scratch file",
 'b_0': "2026-12-04: 12/5 against the source's 7/0; seeded from an earlier agent's scratch file",
 'b_1': "2026-12-04: 12/5 against the source's 7/0; seeded from an earlier agent's scratch file",
 'b_top': "2026-12-04: 12/5 against the source's 7/0; seeded from an earlier agent's scratch file",
 'b s32': "2026-12-05: 12/5 against the source's 7/0",
 'b long': "2026-12-05: 12/5 against the source's 7/0",
 'b int': "2026-12-05: 12/5 against the source's 7/0",
 'b s16': "2026-12-05: 55/5 against the source's 7/0",
 'b u32': "2026-12-05: 12/5 against the source's 7/0",
 'b char frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b char frame char': "2026-12-05: 12/5 against the source's 7/0",
 'b char frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b char frame signed char': "2026-12-05: 12/5 against the source's 7/0",
 'b signed char frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b signed char frame char': "2026-12-05: 12/5 against the source's 7/0",
 'b signed char frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b signed char frame signed char': "2026-12-05: 12/5 against the source's 7/0",
 'b s8 frame char': "2026-12-05: 12/5 against the source's 7/0",
 'b s8 frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b s8 frame signed char': "2026-12-05: 12/5 against the source's 7/0",
 'b u8 frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b u8 frame char': "2026-12-05: 14/8 against the source's 7/0",
 'b u8 frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b u8 frame signed char': "2026-12-05: 14/8 against the source's 7/0",
 'b int frame char': "2026-12-05: 12/5 against the source's 7/0",
 'b int frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b int frame signed char': "2026-12-05: 12/5 against the source's 7/0",
 'b s32 frame char': "2026-12-05: 12/5 against the source's 7/0",
 'b s32 frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b s32 frame signed char': "2026-12-05: 12/5 against the source's 7/0",
 'b short frame None': "2026-12-05: 55/5 against the source's 7/0",
 'b short frame char': "2026-12-05: 55/5 against the source's 7/0",
 'b short frame u8': "2026-12-05: 15/13 against the source's 7/0",
 'b short frame signed char': "2026-12-05: 55/5 against the source's 7/0",
 'b s16 frame char': "2026-12-05: 55/5 against the source's 7/0",
 'b s16 frame u8': "2026-12-05: 15/13 against the source's 7/0",
 'b s16 frame signed char': "2026-12-05: 55/5 against the source's 7/0",
 'b u8 (s8) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b u8 (s8) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b u8 (char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b u8 (char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b u8 (signed char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b u8 (signed char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b u8 (u8) frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b u8 (u8) frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b u8 (int) frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b u8 (int) frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b u8 (s16) frame None': "2026-12-05: 57/7 against the source's 7/0",
 'b u8 (s16) frame u8': "2026-12-05: 15/13 against the source's 7/0",
 'b char (s8) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b char (s8) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b char (char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b char (char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b char (signed char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b char (signed char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b char (u8) frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b char (u8) frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b char (int) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b char (int) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b char (s16) frame None': "2026-12-05: 55/5 against the source's 7/0",
 'b char (s16) frame u8': "2026-12-05: 56/15 against the source's 7/0",
 'b s8 (s8) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b s8 (s8) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b s8 (char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b s8 (char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b s8 (signed char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b s8 (signed char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b s8 (u8) frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b s8 (u8) frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b s8 (int) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b s8 (int) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b s8 (s16) frame None': "2026-12-05: 55/5 against the source's 7/0",
 'b s8 (s16) frame u8': "2026-12-05: 56/15 against the source's 7/0",
 'b signed char (s8) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b signed char (s8) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b signed char (char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b signed char (char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b signed char (signed char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b signed char (signed char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b signed char (u8) frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b signed char (u8) frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b signed char (int) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b signed char (int) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b signed char (s16) frame None': "2026-12-05: 55/5 against the source's 7/0",
 'b signed char (s16) frame u8': "2026-12-05: 56/15 against the source's 7/0",
 'b unsigned char (s8) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b unsigned char (s8) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b unsigned char (char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b unsigned char (char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b unsigned char (signed char) frame None': "2026-12-05: 12/5 against the source's 7/0",
 'b unsigned char (signed char) frame u8': "2026-12-05: 30/13 against the source's 7/0",
 'b unsigned char (u8) frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b unsigned char (u8) frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b unsigned char (int) frame None': "2026-12-05: 14/8 against the source's 7/0",
 'b unsigned char (int) frame u8': "2026-12-05: 15/10 against the source's 7/0",
 'b unsigned char (s16) frame None': "2026-12-05: 57/7 against the source's 7/0",
 'b unsigned char (s16) frame u8': "2026-12-05: 15/13 against the source's 7/0",
 's8 param helper assigns': "2026-12-05: 58/11 against the source's 7/0",
 'chain header = b = frame[n]': "2026-12-05: 52/0 against the source's 7/0; fakematch",
 'b_a_after_buf28': "2026-12-05: 5/0 against the source's 7/0",
 'b_a_end_buf28': "2026-12-05: 5/0 against the source's 7/0",
 'b_a_after_buf24': "2026-12-05: 10/5 against the source's 7/0",
 'print left only': "2026-12-06: 5/0 against the source's 5/0",
 'print right before header1': "2026-12-06: 52/0 against the source's 5/0",
 'print right after header1': "2026-12-06: 52/0 against the source's 5/0",
 'print header after right': "2026-12-06: 5/0 against the source's 5/0",
 's8 b left, print (u8)b': "2026-12-06: 5/0 against the source's 5/0",
 's8 c right, print (u8)c': "2026-12-06: 52/0 against the source's 5/0",
 'print scale of frame0': "2026-12-06: 95/2 against the source's 5/0",
 'print at frame level': "2026-12-06: 7/0 against the source's 5/0",
 'right direct': "2026-12-06: 21/0 against the source's 5/0",
 'left direct': "2026-12-06: 35/0 against the source's 5/0",
 's8 param direct noprint': "2026-12-06: 29/5 against the source's 5/0",
 's8 param direct print': "2026-12-06: 29/5 against the source's 5/0",
 's8 param local noprint': "2026-12-06: 53/6 against the source's 5/0",
 's8 param local print': "2026-12-06: 53/6 against the source's 5/0",
 's8 param s8 local noprint': "2026-12-06: 24/0 against the source's 5/0",
 'char param direct noprint': "2026-12-06: 29/5 against the source's 5/0",
 'char param direct print': "2026-12-06: 29/5 against the source's 5/0",
 'char param local noprint': "2026-12-06: 53/6 against the source's 5/0",
 'char param local print': "2026-12-06: 53/6 against the source's 5/0",
 'char param s8 local noprint': "2026-12-06: 24/0 against the source's 5/0",
 'u8 param direct noprint': "2026-12-06: 30/8 against the source's 5/0",
 'u8 param direct print': "2026-12-06: 30/8 against the source's 5/0",
 'u8 param local noprint': "2026-12-06: 52/7 against the source's 5/0",
 'u8 param local print': "2026-12-06: 52/7 against the source's 5/0",
 'u8 param s8 local noprint': "2026-12-06: 9/3 against the source's 5/0",
 's16 param direct noprint': "2026-12-06: 52/5 against the source's 5/0",
 's16 param direct print': "2026-12-06: 52/5 against the source's 5/0",
 's16 param local noprint': "2026-12-06: 50/0 against the source's 5/0",
 's16 param local print': "2026-12-06: 50/0 against the source's 5/0",
 's16 param s8 local noprint': "2026-12-06: 47/0 against the source's 5/0",
 'print both after left call': "2026-12-06: 52/0 against the source's 5/0",
 'print each before its header': "2026-12-06: 52/0 against the source's 5/0",
 'print each after its header': "2026-12-06: 52/0 against the source's 5/0",
 'data s8 both': "2026-12-06: 62/22 against the source's 5/0",
 'data s8 right before hdr': "2026-12-06: 10/5 against the source's 5/0",
 'data s8 right after hdr': "2026-12-06: 10/5 against the source's 5/0",
 'data s8 both +printR': "2026-12-06: 62/22 against the source's 5/0",
 'data s8 right before hdr +printR': "2026-12-06: 57/5 against the source's 5/0",
 'data s8 right after hdr +printR': "2026-12-06: 57/5 against the source's 5/0",
 'data int both': "2026-12-06: 55/17 against the source's 5/0",
 'data int right before hdr': "2026-12-06: 10/5 against the source's 5/0",
 'data int right after hdr': "2026-12-06: 10/5 against the source's 5/0",
 'data int both +printR': "2026-12-06: 55/17 against the source's 5/0",
 'data int right before hdr +printR': "2026-12-06: 57/5 against the source's 5/0",
 'data int right after hdr +printR': "2026-12-06: 57/5 against the source's 5/0",
 'data u8 both': "2026-12-06: 61/23 against the source's 5/0",
 'data u8 right before hdr': "2026-12-06: 28/8 against the source's 5/0",
 'data u8 right after hdr': "2026-12-06: 28/8 against the source's 5/0",
 'data u8 both +printR': "2026-12-06: 61/23 against the source's 5/0",
 'data u8 right before hdr +printR': "2026-12-06: 10/10 against the source's 5/0",
 'data u8 right after hdr +printR': "2026-12-06: 10/10 against the source's 5/0",
 'data s16 both': "2026-12-06: 58/24 against the source's 5/0",
 'data s16 right before hdr': "2026-12-06: 10/5 against the source's 5/0",
 'data s16 right after hdr': "2026-12-06: 10/5 against the source's 5/0",
 'data s16 both +printR': "2026-12-06: 58/24 against the source's 5/0",
 'data s16 right before hdr +printR': "2026-12-06: 57/5 against the source's 5/0",
 'data s16 right after hdr +printR': "2026-12-06: 57/5 against the source's 5/0",
 'sep + h/2': "2026-12-06: 5/0 against the source's 5/0",
 'h/2 only': "2026-12-06: 23/0 against the source's 5/0",
 'sep + h': "2026-12-06: 57/5 against the source's 5/0",
 'h only': "2026-12-06: 10/5 against the source's 5/0",
 'direct + f/2 after': "2026-12-06: 24/2 against the source's 5/0",
 'direct + f/2 before': "2026-12-06: 21/0 against the source's 5/0",
 'direct + pr before': "2026-12-06: 54/0 against the source's 5/0",
 'direct + pr before + f/2 after': "2026-12-06: 52/2 against the source's 5/0",
 'direct + h/2 before': "2026-12-06: 21/0 against the source's 5/0",
 'direct + h/2 after': "2026-12-06: 21/0 against the source's 5/0",
 'header=f1 after call + h/2': "2026-12-06: 24/2 against the source's 5/0",
 'top pred,shift': "2026-12-06: 77/36 against the source's 5/0",
 'afterB pred,shift': "2026-12-06: 77/36 against the source's 5/0",
 'afterC pred,shift': "2026-12-06: 77/36 against the source's 5/0",
 'beforeD pred,shift': "2026-12-06: 77/36 against the source's 5/0",
 'top shift,pred': "2026-12-06: 77/36 against the source's 5/0",
 'afterB shift,pred': "2026-12-06: 77/36 against the source's 5/0",
 'afterC shift,pred': "2026-12-06: 77/36 against the source's 5/0",
 'beforeD shift,pred': "2026-12-06: 77/36 against the source's 5/0",
 'top header': "2026-12-06: 10/5 against the source's 5/0",
 'afterB header': "2026-12-06: 10/5 against the source's 5/0",
 'afterC header': "2026-12-06: 10/5 against the source's 5/0",
 'beforeD header': "2026-12-06: 10/5 against the source's 5/0",
 'top h>>4': "2026-12-06: 10/5 against the source's 5/0",
 'afterB h>>4': "2026-12-06: 10/5 against the source's 5/0",
 'afterC h>>4': "2026-12-06: 10/5 against the source's 5/0",
 'beforeD h>>4': "2026-12-06: 10/5 against the source's 5/0",
 'top (u8)h': "2026-12-06: 10/5 against the source's 5/0",
 'afterB (u8)h': "2026-12-06: 10/5 against the source's 5/0",
 'afterC (u8)h': "2026-12-06: 10/5 against the source's 5/0",
 'beforeD (u8)h': "2026-12-06: 10/5 against the source's 5/0",
 'top pred': "2026-12-06: 65/25 against the source's 5/0",
 'afterB pred': "2026-12-06: 65/25 against the source's 5/0",
 'afterC pred': "2026-12-06: 65/25 against the source's 5/0",
 'beforeD pred': "2026-12-06: 65/25 against the source's 5/0",
 'top shift': "2026-12-06: 71/31 against the source's 5/0",
 'afterB shift': "2026-12-06: 71/31 against the source's 5/0",
 'afterC shift': "2026-12-06: 71/31 against the source's 5/0",
 'beforeD shift': "2026-12-06: 71/31 against the source's 5/0",
 'top h,nib': "2026-12-06: 41/22 against the source's 5/0",
 'afterB h,nib': "2026-12-06: 41/22 against the source's 5/0",
 'afterC h,nib': "2026-12-06: 41/22 against the source's 5/0",
 'beforeD h,nib': "2026-12-06: 41/22 against the source's 5/0",
 'top nib': "2026-12-06: 41/22 against the source's 5/0",
 'afterB nib': "2026-12-06: 41/22 against the source's 5/0",
 'afterC nib': "2026-12-06: 41/22 against the source's 5/0",
 'beforeD nib': "2026-12-06: 41/22 against the source's 5/0",
 'top sample': "2026-12-06: 69/9 against the source's 5/0",
 'afterB sample': "2026-12-06: 69/9 against the source's 5/0",
 'afterC sample': "2026-12-06: 69/9 against the source's 5/0",
 'beforeD sample': "2026-12-06: 69/9 against the source's 5/0",
 'top h1,h2': "2026-12-06: 10/5 against the source's 5/0",
 'afterB h1,h2': "2026-12-06: 10/5 against the source's 5/0",
 'afterC h1,h2': "2026-12-06: 10/5 against the source's 5/0",
 'beforeD h1,h2': "2026-12-06: 10/5 against the source's 5/0",
 'swap local': "2026-12-06: 5/0 against the source's 5/0",
 'swap direct': "2026-12-06: 21/0 against the source's 5/0",
 'swap local + pr': "2026-12-06: 5/0 against the source's 5/0",
 'swap direct + prf before': "2026-12-06: 10/5 against the source's 5/0",
 'swap direct + prf after': "2026-12-06: 24/2 against the source's 5/0",
 'direct + prf before': "2026-12-06: 10/5 against the source's 5/0",
 'local + pr': "2026-12-06: 5/0 against the source's 5/0",
 'header = (s16)frame[n], no print': "2026-12-10: 50/0 against the source's 5/0",
 'volatile frame, s8 b for the left, no print': "2026-12-10: 5/0 against the source's 5/0",
 'volatile frame, s8 b left, (s16)frame[1] arg right, no print': "2026-12-10: 50/0 against the source's 5/0",
 'helper takes s8* to the header byte, print of it inside the helper, buf[24]': "2026-12-10: 35/0 against the source's "
                                                                                '5/0; 2026-12-10 session: whole '
                                                                                'helper+function rewrites; see TODO',
 's16 header in the caller, helper int header assigned (header = 0 at its end), buf[24]': '2026-12-10: 47/0 against '
                                                                                          "the source's 5/0; "
                                                                                          '2026-12-10 session: whole '
                                                                                          'helper+function rewrites; '
                                                                                          'see TODO',
 'right header as p = frame + 1; header = *p++;': "2026-12-10: 53/2 against the source's 5/0; 2026-12-10 session: "
                                                  'whole helper+function rewrites; see TODO',
 'right data byte in an int local, printed with (u8)frame[1] before header = frame[1] (whatif: keeping the nibble copy matches)': '2026-12-10: '
                                                                                                                                  '50/0 '
                                                                                                                                  'against '
                                                                                                                                  'the '
                                                                                                                                  "source's "
                                                                                                                                  '5/0; '
                                                                                                                                  '2026-12-10 '
                                                                                                                                  'session: '
                                                                                                                                  'whole '
                                                                                                                                  'helper+function '
                                                                                                                                  'rewrites; '
                                                                                                                                  'see '
                                                                                                                                  'TODO',
 'nested inline with an assigned int nibble parameter, s8 data local and right print, buf[22]': '2026-12-10: 11/6 '
                                                                                                "against the source's "
                                                                                                '5/0; 2026-12-10 '
                                                                                                'session: whole '
                                                                                                'helper+function '
                                                                                                'rewrites; see TODO'}
