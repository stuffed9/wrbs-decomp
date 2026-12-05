# Spellings tried on wave:WaveLinearizeTexData, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'deref_tmp': [('= tmp[i];', '= *(tmp + i);')],
 'size_gt_i': [('i < size; i++', 'size > i; i++')],
 'preinc': [('i < size; i++', 'i < size; ++i')],
 'void_tmp': [('    u8* tmp;\n', '    void* tmp;\n'),
              ('= tmp[i];', '= ((u8*)tmp)[i];'),
              ('memcpy(tmp, data, size);', 'memcpy(tmp, data, size);')],
 'data_first_memcpy': [('    data = (u8*)GXGetTexObjData(texObj) + 0x80000000;\n', ''),
                       ('    width = GXGetTexObjWidth(texObj);\n',
                        '    data = (u8*)GXGetTexObjData(texObj) + 0x80000000;\n'
                        '    width = GXGetTexObjWidth(texObj);\n')],
 'data_ptr_cast': [('(u8*)GXGetTexObjData(texObj) + 0x80000000', '(u8*)((u32)GXGetTexObjData(texObj) + 0x80000000)')],
 'split_c': [('    s32 i;\n', '    s32 i;\n    u8 c;\n'),
             ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width '
              '/ 8)) * 8] = tmp[i];',
              '        c = tmp[i];\n'
              '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width '
              '/ 8)) * 8] = c;')],
 'split_c_top': [('    s32 width;\n', '    u8 c;\n    s32 width;\n'),
                 ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % '
                  '(width / 8)) * 8] = tmp[i];',
                  '        c = tmp[i];\n'
                  '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % '
                  '(width / 8)) * 8] = c;')],
 'shl4': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] '
           '= tmp[i];',
           'data[((i % 32) / 8 + ((i / 32) / (width / 8)) << 2) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] '
           '= tmp[i];')],
 'shl8': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] '
           '= tmp[i];',
           'data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) << '
           '3)] = tmp[i];')],
 'both': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] '
           '= tmp[i];',
           'data[((i % 32) / 8 + ((i / 32) / (width / 8)) << 2) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) << '
           '3)] = tmp[i];')],
 'v1': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + ((i % 32) % 8 + ((i / 32) % (width / 8)) * 8)] '
         '= tmp[i];')],
 'v2': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + ((i / 32) % (width / 8)) * 8 + (i % 32) % 8] = '
         'tmp[i];')],
 'v3': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (((i / 32) % (width / 8)) * 8 + (i % 32) % 8)] '
         '= tmp[i];')],
 'v4': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[(i % 32) % 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];')],
 'v5': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[(i % 32) % 8 + (((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + ((i / 32) % (width / 8)) * 8)] '
         '= tmp[i];')],
 'v6': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width] = '
         'tmp[i];')],
 'v7': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[(i % 32) % 8 + (((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width)] '
         '= tmp[i];')],
 'v8': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8] = '
         'tmp[i];')],
 'v9': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
         'tmp[i];',
         'data[((i / 32) % (width / 8)) * 8 + (((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8)] '
         '= tmp[i];')],
 'v10': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + (i % 32) % 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width] = '
          'tmp[i];')],
 'v11': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + ((i % 32) % 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width)] '
          '= tmp[i];')],
 'v12': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];')],
 'v13': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + ((i % 32) % 8 + ((i / 32) % (width / 8)) * 8)] '
          '= tmp[i];')],
 'v14': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + ((i / 32) % (width / 8)) * 8 + (i % 32) % 8] = '
          'tmp[i];')],
 'v15': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + (((i / 32) % (width / 8)) * 8 + (i % 32) % 8)] '
          '= tmp[i];')],
 'v16': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];')],
 'v17': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + (width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + ((i / 32) % (width / 8)) * 8)] '
          '= tmp[i];')],
 'v18': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4)] = '
          'tmp[i];')],
 'v19': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + (((i / 32) % (width / 8)) * 8 + width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4))] '
          '= tmp[i];')],
 'v20': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + (i % 32) % 8] = '
          'tmp[i];')],
 'v21': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + (width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + (i % 32) % 8)] '
          '= tmp[i];')],
 'v22': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + (i % 32) % 8 + width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4)] = '
          'tmp[i];')],
 'v23': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + ((i % 32) % 8 + width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4))] '
          '= tmp[i];')],
 'v24': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];')],
 'v25': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + ((i % 32) % 8 + ((i / 32) % (width / 8)) * 8)] '
          '= tmp[i];')],
 'v26': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + ((i / 32) % (width / 8)) * 8 + (i % 32) % 8] = '
          'tmp[i];')],
 'v27': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + (((i / 32) % (width / 8)) * 8 + (i % 32) % 8)] '
          '= tmp[i];')],
 'v28': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];')],
 'v29': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + ((((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + ((i / 32) % (width / 8)) * 8)] '
          '= tmp[i];')],
 'v30': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width] = '
          'tmp[i];')],
 'v31': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + (((i / 32) % (width / 8)) * 8 + (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width)] '
          '= tmp[i];')],
 'v32': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + (i % 32) % 8] = '
          'tmp[i];')],
 'v33': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + ((((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width + (i % 32) % 8)] '
          '= tmp[i];')],
 'v34': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + (i % 32) % 8 + (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width] = '
          'tmp[i];')],
 'v35': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + ((i % 32) % 8 + (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) * width)] '
          '= tmp[i];')],
 'v36': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];')],
 'v37': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + ((i % 32) % 8 + ((i / 32) % (width / 8)) * 8)] '
          '= tmp[i];')],
 'v38': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + ((i / 32) % (width / 8)) * 8 + (i % 32) % 8] = '
          'tmp[i];')],
 'v39': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + (((i / 32) % (width / 8)) * 8 + (i % 32) % 8)] '
          '= tmp[i];')],
 'v40': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];')],
 'v41': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + (width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + ((i / 32) % (width / 8)) * 8)] '
          '= tmp[i];')],
 'v42': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8)] = '
          'tmp[i];')],
 'v43': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[(i % 32) % 8 + (((i / 32) % (width / 8)) * 8 + width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8))] '
          '= tmp[i];')],
 'v44': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + (i % 32) % 8] = '
          'tmp[i];')],
 'v45': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + (width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8) + (i % 32) % 8)] '
          '= tmp[i];')],
 'v46': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + (i % 32) % 8 + width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8)] = '
          'tmp[i];')],
 'v47': [('data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = '
          'tmp[i];',
          'data[((i / 32) % (width / 8)) * 8 + ((i % 32) % 8 + width * (((i / 32) / (width / 8)) * 4 + (i % 32) / 8))] '
          '= tmp[i];')],
 'tilesW': [('    s32 i;\n', '    s32 i;\n    s32 tilesW;\n'),
            ('    memcpy(tmp, data, size);\n', '    memcpy(tmp, data, size);\n    tilesW = width / 8;\n'),
            ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / '
             '8)) * 8] = tmp[i];\n',
             '        data[((i % 32) / 8 + ((i / 32) / tilesW) * 4) * width + (i % 32) % 8 + ((i / 32) % tilesW) * 8] '
             '= tmp[i];\n')],
 'tile_texel': [('    s32 i;\n', '    s32 i;\n    s32 tile;\n    s32 texel;\n'),
                ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % '
                 '(width / 8)) * 8] = tmp[i];\n',
                 '        tile = i / 32;\n'
                 '        texel = i % 32;\n'
                 '        data[(texel / 8 + (tile / (width / 8)) * 4) * width + texel % 8 + (tile % (width / 8)) * 8] '
                 '= tmp[i];\n')],
 'xy': [('    s32 i;\n', '    s32 i;\n    s32 x;\n    s32 y;\n'),
        ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) '
         '* 8] = tmp[i];\n',
         '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
         '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
         '        data[y * width + x] = tmp[i];\n')],
 'yx': [('    s32 i;\n', '    s32 i;\n    s32 x;\n    s32 y;\n'),
        ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width / 8)) '
         '* 8] = tmp[i];\n',
         '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
         '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
         '        data[y * width + x] = tmp[i];\n')],
 'xy_tile': [('    s32 i;\n', '    s32 i;\n    s32 x;\n    s32 y;\n    s32 tile;\n    s32 texel;\n'),
             ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width '
              '/ 8)) * 8] = tmp[i];\n',
              '        tile = i / 32;\n'
              '        texel = i % 32;\n'
              '        x = texel % 8 + (tile % (width / 8)) * 8;\n'
              '        y = texel / 8 + (tile / (width / 8)) * 4;\n'
              '        data[y * width + x] = tmp[i];\n')],
 'yx_tile': [('    s32 i;\n', '    s32 i;\n    s32 x;\n    s32 y;\n    s32 tile;\n    s32 texel;\n'),
             ('        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % (width '
              '/ 8)) * 8] = tmp[i];\n',
              '        tile = i / 32;\n'
              '        texel = i % 32;\n'
              '        y = texel / 8 + (tile / (width / 8)) * 4;\n'
              '        x = texel % 8 + (tile % (width / 8)) * 8;\n'
              '        data[y * width + x] = tmp[i];\n')],
 'array_RAB': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = tmp[i];',
                '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i / 32) % '
                '(width / 8)) * 8] = tmp[i];')],
 'ptr_y_local': [('    s32 i;\n', '    s32 i;\n    s32 y;\n'),
                 ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = tmp[i];',
                  '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                  '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width) = tmp[i];')],
 'array_y_local': [('    s32 i;\n', '    s32 i;\n    s32 y;\n'),
                   ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width '
                    '/ 8)) * 4) * width) = tmp[i];',
                    '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                    '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width] = tmp[i];')],
 'array_y_local_row_first': [('    s32 i;\n', '    s32 i;\n    s32 y;\n'),
                             ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                              '32) / (width / 8)) * 4) * width) = tmp[i];',
                              '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                              '        data[y * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = tmp[i];')],
 'array_y_local_x_paren': [('    s32 i;\n', '    s32 i;\n    s32 y;\n'),
                           ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                            '/ (width / 8)) * 4) * width) = tmp[i];',
                            '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                            '        data[y * width + ((i % 32) % 8 + ((i / 32) % (width / 8)) * 8)] = tmp[i];')],
 'block_y': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];',
              '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
              '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width] = tmp[i];')],
 'x_local': [('    s32 i;\n', '    s32 i;\n    s32 x;\n'),
             ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];',
              '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
              '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + x] = tmp[i];')],
 'offset_helper': [('void WaveLinearizeTexData(',
                    'static inline s32 TexelOffset(s32 x, s32 y, s32 width) {\n'
                    '    return x + y * width;\n'
                    '}\n'
                    '\n'
                    'void WaveLinearizeTexData('),
                   ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width '
                    '/ 8)) * 4) * width) = tmp[i];',
                    '        data[TexelOffset((i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
                    '(width / 8)) * 4, width)] = tmp[i];')],
 'ptr_ARB': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];',
              '        *(data + (i % 32) % 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + ((i / 32) % '
              '(width / 8)) * 8) = tmp[i];')],
 'ptr_BAR': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];',
              '        *(data + ((i / 32) % (width / 8)) * 8 + (i % 32) % 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];')],
 'ptr_width_first': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                      '(width / 8)) * 4) * width) = tmp[i];',
                      '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + width * ((i % 32) / 8 + ((i / '
                      '32) / (width / 8)) * 4)) = tmp[i];')],
 'src pointer walk': [('    s32 i;\n', '    s32 i;\n    u8* src;\n'),
                      ('    for (i = 0; i < size; i++) {\n', '    src = tmp;\n    for (i = 0; i < size; i++) {\n'),
                      ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                       '(width / 8)) * 4) * width) = tmp[i];\n',
                       '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                       '(width / 8)) * 4) * width) = *src++;\n')],
 'u32 width': [('    s32 width;\n', '    u32 width;\n')],
 'tiles local': [('    s32 i;\n', '    s32 i;\n    s32 tiles;\n'),
                 ('    for (i = 0; i < size; i++) {\n', '    tiles = width / 8;\n    for (i = 0; i < size; i++) {\n'),
                 ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = tmp[i];\n',
                  '        *(data + (i % 32) % 8 + ((i / 32) % tiles) * 8 + ((i % 32) / 8 + ((i / 32) / tiles) * 4) * '
                  'width) = tmp[i];\n')],
 'row distributed': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                      '(width / 8)) * 4) * width) = tmp[i];\n',
                      '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8) * width + ((i / '
                      '32) / (width / 8)) * 4 * width) = tmp[i];\n')]}

TRIED = {'deref_tmp': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'size_gt_i': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'preinc': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'void_tmp': "2026-12-04: 334/7 against the source's 327/4; seeded from an earlier agent's scratch file",
 'data_first_memcpy': "2026-12-04: 333/10 against the source's 327/4; seeded from an earlier agent's scratch file",
 'data_ptr_cast': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'split_c': "2026-12-04: 332/9 against the source's 327/4; seeded from an earlier agent's scratch file",
 'split_c_top': "2026-12-04: 332/9 against the source's 327/4; seeded from an earlier agent's scratch file",
 'shl4': "2026-12-04: 397/117 against the source's 327/4; seeded from an earlier agent's scratch file",
 'shl8': "2026-12-04: did not compile against the source's 327/4; seeded from an earlier agent's scratch file",
 'both': "2026-12-04: did not compile against the source's 327/4; seeded from an earlier agent's scratch file",
 'v1': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v2': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v3': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v4': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v5': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v6': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v7': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v8': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v9': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v10': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v11': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v12': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v13': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v14': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v15': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v16': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v17': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v18': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v19': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v20': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v21': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v22': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v23': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v24': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v25': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v26': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v27': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v28': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v29': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v30': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v31': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v32': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v33': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v34': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v35': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v36': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v37': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v38': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v39': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v40': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v41': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v42': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v43': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v44': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v45': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v46': "2026-12-04: 354/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'v47': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'tilesW': "2026-12-04: 339/19 against the source's 327/4; seeded from an earlier agent's scratch file",
 'tile_texel': "2026-12-04: 327/4 against the source's 327/4; seeded from an earlier agent's scratch file",
 'xy': "2026-12-04: 310/239 against the source's 327/4; seeded from an earlier agent's scratch file",
 'yx': "2026-12-04: 310/239 against the source's 327/4; seeded from an earlier agent's scratch file",
 'xy_tile': "2026-12-04: 359/9 against the source's 327/4; seeded from an earlier agent's scratch file",
 'yx_tile': "2026-12-04: 359/9 against the source's 327/4; seeded from an earlier agent's scratch file",
 'array_RAB': "2026-12-05: 327/4 against the source's 354/4",
 'ptr_y_local': "2026-12-05: 359/9 against the source's 354/4",
 'array_y_local': "2026-12-05: 359/9 against the source's 354/4",
 'array_y_local_row_first': "2026-12-05: 294/98 against the source's 354/4",
 'array_y_local_x_paren': "2026-12-05: 381/165 against the source's 354/4",
 'block_y': "2026-12-05: 359/9 against the source's 354/4",
 'x_local': "2026-12-05: 359/9 against the source's 354/4",
 'offset_helper': "2026-12-05: 310/239 against the source's 354/4",
 'ptr_ARB': "2026-12-05: 289/93 against the source's 354/4",
 'ptr_BAR': "2026-12-05: 327/4 against the source's 354/4",
 'ptr_width_first': "2026-12-05: 354/4 against the source's 354/4",
 'src pointer walk': "2026-12-05: 423/127 against the source's 354/4",
 'u32 width': "2026-12-05: 354/18 against the source's 354/4",
 'tiles local': "2026-12-05: 347/19 against the source's 354/4",
 'row distributed': "2026-12-05: 413/92 against the source's 354/4"}
