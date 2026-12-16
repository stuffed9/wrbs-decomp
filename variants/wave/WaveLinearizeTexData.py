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
                      '32) / (width / 8)) * 4 * width) = tmp[i];\n')],
 'xy_ptr_x_yw_xy_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_xy_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_xy_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_xy_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_xy_block_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_yx_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_yx_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_yx_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_yx_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + x + y * width) = src[i];\n')],
 'xy_ptr_x_yw_yx_block_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        *(dst + x + y * width) = src[i];\n')],
 'xy_idx_x_yw_xy_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_xy_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_xy_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_xy_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_xy_block_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_yx_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_yx_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_yx_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_yx_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[x + y * width] = src[i];\n')],
 'xy_idx_x_yw_yx_block_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        dst[x + y * width] = src[i];\n')],
 'xy_idx_yw_x_xy_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_xy_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_xy_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_xy_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_xy_block_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_yx_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_yx_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_yx_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_yx_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[y * width + x] = src[i];\n')],
 'xy_idx_yw_x_yx_block_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        dst[y * width + x] = src[i];\n')],
 'xy_ptr_yw_x_xy_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_xy_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_xy_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_xy_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_xy_block_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_yx_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_yx_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_yx_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_yx_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        *(dst + y * width + x) = src[i];\n')],
 'xy_ptr_yw_x_yx_block_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        *(dst + y * width + x) = src[i];\n')],
 'xy_idx_wy_x_xy_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_xy_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_xy_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_xy_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_xy_block_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_yx_top_ixy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 x;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_yx_top_xyi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 x;\n    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_yx_top_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 i;\n    s32 y;\n    s32 x;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_yx_top_yxi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                             '    s32 y;\n    s32 x;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) '
                             '/ (width / 8)) * 4) * width) = src[i];\n',
                             '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                             '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                             '        dst[width * y + x] = src[i];\n')],
 'xy_idx_wy_x_yx_block_iyx': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                               '    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                               '32) / (width / 8)) * 4) * width) = src[i];\n',
                               '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                               '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                               '        dst[width * y + x] = src[i];\n')],
 'y_ptr_iy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
               '    s32 i;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width) = src[i];\n')],
 'y_ptr_yi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
               '    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width) = src[i];\n')],
 'y_idx_iy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
               '    s32 i;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
               '        dst[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width] = src[i];\n')],
 'y_idx_yi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
               '    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
              ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
               '        dst[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width] = src[i];\n')],
 'y_idx_yfirst_iy': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                      '    s32 i;\n    s32 y;\n\n    for (i = 0; i < size; i++) {\n'),
                     ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                      '(width / 8)) * 4) * width) = src[i];\n',
                      '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                      '        dst[y * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = src[i];\n')],
 'y_idx_yfirst_yi': [('    s32 i;\n\n    for (i = 0; i < size; i++) {\n',
                      '    s32 y;\n    s32 i;\n\n    for (i = 0; i < size; i++) {\n'),
                     ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                      '(width / 8)) * 4) * width) = src[i];\n',
                      '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                      '        dst[y * width + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8] = src[i];\n')],
 'off_xyw_ptr': [('static inline void Untile8(',
                  'static inline s32 TexelOffset(s32 x, s32 y, s32 width) {\n'
                  '    return x + y * width;\n'
                  '}\n'
                  '\n'
                  'static inline void Untile8('),
                 ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = src[i];\n',
                  '        *(dst + TexelOffset((i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
                  '(width / 8)) * 4, width)) = src[i];\n')],
 'off_xyw_idx': [('static inline void Untile8(',
                  'static inline s32 TexelOffset(s32 x, s32 y, s32 width) {\n'
                  '    return x + y * width;\n'
                  '}\n'
                  '\n'
                  'static inline void Untile8('),
                 ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = src[i];\n',
                  '        dst[TexelOffset((i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
                  '(width / 8)) * 4, width)] = src[i];\n')],
 'off_xyw_ywx': [('static inline void Untile8(',
                  'static inline s32 TexelOffset(s32 x, s32 y, s32 width) {\n'
                  '    return y * width + x;\n'
                  '}\n'
                  '\n'
                  'static inline void Untile8('),
                 ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = src[i];\n',
                  '        dst[TexelOffset((i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
                  '(width / 8)) * 4, width)] = src[i];\n')],
 'ptr_fn': [('static inline void Untile8(',
             'static inline u8* TexelPtr(u8* p, s32 x, s32 y, s32 width) {\n'
             '    return p + x + y * width;\n'
             '}\n'
             '\n'
             'static inline void Untile8('),
            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
             '4) * width) = src[i];\n',
             '        *TexelPtr(dst, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / (width / '
             '8)) * 4, width) = src[i];\n')],
 'ptr_fn2': [('static inline void Untile8(',
              'static inline u8* TexelPtr(u8* p, s32 x, s32 y, s32 width) {\n'
              '    return &p[x + y * width];\n'
              '}\n'
              '\n'
              'static inline void Untile8('),
             ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = src[i];\n',
              '        *TexelPtr(dst, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / (width / '
              '8)) * 4, width) = src[i];\n')],
 'row_fn': [('static inline void Untile8(',
             'static inline s32 RowOffset(s32 y, s32 width) {\n'
             '    return y * width;\n'
             '}\n'
             '\n'
             'static inline void Untile8('),
            ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
             '4) * width) = src[i];\n',
             '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + RowOffset((i % 32) / 8 + ((i / 32) / '
             '(width / 8)) * 4, width)) = src[i];\n')],
 'tp_itp_tp': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 i;\n'
                '    s32 tile;\n'
                '    s32 pos;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        tile = i / 32;\n'
                '        pos = i % 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_itp_pt': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 i;\n'
                '    s32 tile;\n'
                '    s32 pos;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        pos = i % 32;\n'
                '        tile = i / 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 't_itp': [('    s32 i;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = src[i];\n',
            '    s32 i;\n'
            '    s32 tile;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        tile = i / 32;\n'
            '        *(dst + (i % 32) % 8 + (tile % (width / 8)) * 8 + ((i % 32) / 8 + (tile / (width / 8)) * 4) * '
            'width) = src[i];\n')],
 'p_itp': [('    s32 i;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = src[i];\n',
            '    s32 i;\n'
            '    s32 pos;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        pos = i % 32;\n'
            '        *(dst + pos % 8 + ((i / 32) % (width / 8)) * 8 + (pos / 8 + ((i / 32) / (width / 8)) * 4) * '
            'width) = src[i];\n')],
 'tp_ipt_tp': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 i;\n'
                '    s32 pos;\n'
                '    s32 tile;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        tile = i / 32;\n'
                '        pos = i % 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_ipt_pt': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 i;\n'
                '    s32 pos;\n'
                '    s32 tile;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        pos = i % 32;\n'
                '        tile = i / 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_tip_tp': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 tile;\n'
                '    s32 i;\n'
                '    s32 pos;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        tile = i / 32;\n'
                '        pos = i % 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_tip_pt': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 tile;\n'
                '    s32 i;\n'
                '    s32 pos;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        pos = i % 32;\n'
                '        tile = i / 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 't_tip': [('    s32 i;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = src[i];\n',
            '    s32 tile;\n'
            '    s32 i;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        tile = i / 32;\n'
            '        *(dst + (i % 32) % 8 + (tile % (width / 8)) * 8 + ((i % 32) / 8 + (tile / (width / 8)) * 4) * '
            'width) = src[i];\n')],
 'tp_tpi_tp': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 tile;\n'
                '    s32 pos;\n'
                '    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        tile = i / 32;\n'
                '        pos = i % 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_tpi_pt': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 tile;\n'
                '    s32 pos;\n'
                '    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        pos = i % 32;\n'
                '        tile = i / 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'p_tpi': [('    s32 i;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = src[i];\n',
            '    s32 pos;\n'
            '    s32 i;\n'
            '\n'
            '    for (i = 0; i < size; i++) {\n'
            '        pos = i % 32;\n'
            '        *(dst + pos % 8 + ((i / 32) % (width / 8)) * 8 + (pos / 8 + ((i / 32) / (width / 8)) * 4) * '
            'width) = src[i];\n')],
 'tp_pit_tp': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 pos;\n'
                '    s32 i;\n'
                '    s32 tile;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        tile = i / 32;\n'
                '        pos = i % 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_pit_pt': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 pos;\n'
                '    s32 i;\n'
                '    s32 tile;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        pos = i % 32;\n'
                '        tile = i / 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_pti_tp': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 pos;\n'
                '    s32 tile;\n'
                '    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        tile = i / 32;\n'
                '        pos = i % 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tp_pti_pt': [('    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '    s32 pos;\n'
                '    s32 tile;\n'
                '    s32 i;\n'
                '\n'
                '    for (i = 0; i < size; i++) {\n'
                '        pos = i % 32;\n'
                '        tile = i / 32;\n'
                '        *(dst + pos % 8 + (tile % (width / 8)) * 8 + (pos / 8 + (tile / (width / 8)) * 4) * width) = '
                'src[i];\n')],
 'tpq_itpq': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 i;\n'
               '    s32 tile;\n'
               '    s32 pos;\n'
               '    s32 ty;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_itqp': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 i;\n'
               '    s32 tile;\n'
               '    s32 ty;\n'
               '    s32 pos;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_iptq': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 i;\n'
               '    s32 pos;\n'
               '    s32 tile;\n'
               '    s32 ty;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_ipqt': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 i;\n'
               '    s32 pos;\n'
               '    s32 ty;\n'
               '    s32 tile;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_iqtp': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 i;\n'
               '    s32 ty;\n'
               '    s32 tile;\n'
               '    s32 pos;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_iqpt': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 i;\n'
               '    s32 ty;\n'
               '    s32 pos;\n'
               '    s32 tile;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_tipq': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 tile;\n'
               '    s32 i;\n'
               '    s32 pos;\n'
               '    s32 ty;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_tiqp': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 tile;\n'
               '    s32 i;\n'
               '    s32 ty;\n'
               '    s32 pos;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_tpiq': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 tile;\n'
               '    s32 pos;\n'
               '    s32 i;\n'
               '    s32 ty;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_tpqi': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 tile;\n'
               '    s32 pos;\n'
               '    s32 ty;\n'
               '    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_tqip': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 tile;\n'
               '    s32 ty;\n'
               '    s32 i;\n'
               '    s32 pos;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_tqpi': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 tile;\n'
               '    s32 ty;\n'
               '    s32 pos;\n'
               '    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_pitq': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 pos;\n'
               '    s32 i;\n'
               '    s32 tile;\n'
               '    s32 ty;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_piqt': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 pos;\n'
               '    s32 i;\n'
               '    s32 ty;\n'
               '    s32 tile;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_ptiq': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 pos;\n'
               '    s32 tile;\n'
               '    s32 i;\n'
               '    s32 ty;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_ptqi': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 pos;\n'
               '    s32 tile;\n'
               '    s32 ty;\n'
               '    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_pqit': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 pos;\n'
               '    s32 ty;\n'
               '    s32 i;\n'
               '    s32 tile;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_pqti': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 pos;\n'
               '    s32 ty;\n'
               '    s32 tile;\n'
               '    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_qitp': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 ty;\n'
               '    s32 i;\n'
               '    s32 tile;\n'
               '    s32 pos;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_qipt': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 ty;\n'
               '    s32 i;\n'
               '    s32 pos;\n'
               '    s32 tile;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_qtip': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 ty;\n'
               '    s32 tile;\n'
               '    s32 i;\n'
               '    s32 pos;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_qtpi': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 ty;\n'
               '    s32 tile;\n'
               '    s32 pos;\n'
               '    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_qpit': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 ty;\n'
               '    s32 pos;\n'
               '    s32 i;\n'
               '    s32 tile;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'tpq_qpti': [('    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '    s32 ty;\n'
               '    s32 pos;\n'
               '    s32 tile;\n'
               '    s32 i;\n'
               '\n'
               '    for (i = 0; i < size; i++) {\n'
               '        tile = i / 32;\n'
               '        pos = i % 32;\n'
               '        ty = tile / (width / 8);\n'
               '        *(dst + pos % 8 + (tile - ty * (width / 8)) * 8 + (pos / 8 + ty * 4) * width) = src[i];\n')],
 'memcpy1': [('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = src[i];\n',
              '        memcpy(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
              '8)) * 4) * width, src + i, 1);\n')],
 'memcpy1b': [('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
               '* 4) * width) = src[i];\n',
               '        memcpy(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width '
               '/ 8)) * 4) * width, &src[i], 1);\n')],
 'dxywv': [('static inline void Untile8(',
            'static inline void SetTexel(u8* p, s32 x, s32 y, s32 w, u8 v) {\n'
            '    p[x + y * w] = v;\n'
            '}\n'
            '\n'
            'static inline void Untile8('),
           ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = src[i];\n',
            '        SetTexel(dst, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / (width / '
            '8)) * 4, width, src[i]);\n')],
 'dvxyw': [('static inline void Untile8(',
            'static inline void SetTexel(u8* p, u8 v, s32 x, s32 y, s32 w) {\n'
            '    p[x + y * w] = v;\n'
            '}\n'
            '\n'
            'static inline void Untile8('),
           ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = src[i];\n',
            '        SetTexel(dst, src[i], (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
            '(width / 8)) * 4, width);\n')],
 'dxywv_ptr': [('static inline void Untile8(',
                'static inline void SetTexel(u8* p, s32 x, s32 y, s32 w, u8 v) {\n'
                '    *(p + x + y * w) = v;\n'
                '}\n'
                '\n'
                'static inline void Untile8('),
               ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '        SetTexel(dst, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / (width '
                '/ 8)) * 4, width, src[i]);\n')],
 'dvxyw_ptr': [('static inline void Untile8(',
                'static inline void SetTexel(u8* p, u8 v, s32 x, s32 y, s32 w) {\n'
                '    *(p + x + y * w) = v;\n'
                '}\n'
                '\n'
                'static inline void Untile8('),
               ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '        SetTexel(dst, src[i], (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
                '(width / 8)) * 4, width);\n')],
 'pv': [('static inline void Untile8(',
         'static inline void PutByte(u8* p, u8 v) {\n    *p = v;\n}\n\nstatic inline void Untile8('),
        ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = src[i];\n',
         '        PutByte(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
         '* 4) * width, src[i]);\n')],
 'vp': [('static inline void Untile8(',
         'static inline void PutByte(u8 v, u8* p) {\n    *p = v;\n}\n\nstatic inline void Untile8('),
        ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = src[i];\n',
         '        PutByte(src[i], dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
         '(width / 8)) * 4) * width);\n')],
 'pq': [('static inline void Untile8(',
         'static inline void CopyByte(u8* p, u8* q) {\n    *p = *q;\n}\n\nstatic inline void Untile8('),
        ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = src[i];\n',
         '        CopyByte(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
         '8)) * 4) * width, src + i);\n')],
 'qp': [('static inline void Untile8(',
         'static inline void CopyByte(u8* q, u8* p) {\n    *p = *q;\n}\n\nstatic inline void Untile8('),
        ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = src[i];\n',
         '        CopyByte(src + i, dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
         '(width / 8)) * 4) * width);\n')],
 'srcpp': [('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = src[i];\n',
            '        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = *src++;\n')],
 'srcpp_idx': [('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = src[i];\n',
                '        dst[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
                '4) * width] = *src++;\n')],
 'tiles_local_init': [('static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                       '    s32 i;\n'
                       '\n'
                       '    for (i = 0; i < size; i++) {\n',
                       'static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                       '    s32 tiles = width / 8;\n'
                       '    s32 i;\n'
                       '\n'
                       '    for (i = 0; i < size; i++) {\n'),
                      ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                       '(width / 8)) * 4) * width) = src[i];\n',
                       '        *(dst + (i % 32) % 8 + ((i / 32) % tiles) * 8 + ((i % 32) / 8 + ((i / 32) / tiles) * '
                       '4) * width) = src[i];\n')],
 'tiles_local_stmt': [('static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                       '    s32 i;\n'
                       '\n'
                       '    for (i = 0; i < size; i++) {\n',
                       'static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                       '    s32 i;\n'
                       '    s32 tiles;\n'
                       '\n'
                       '    tiles = width / 8;\n'
                       '    for (i = 0; i < size; i++) {\n'),
                      ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                       '(width / 8)) * 4) * width) = src[i];\n',
                       '        *(dst + (i % 32) % 8 + ((i / 32) % tiles) * 8 + ((i % 32) / 8 + ((i / 32) / tiles) * '
                       '4) * width) = src[i];\n')],
 'tiles_local_stmt2': [('static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                        '    s32 i;\n'
                        '\n'
                        '    for (i = 0; i < size; i++) {\n',
                        'static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                        '    s32 tiles;\n'
                        '    s32 i;\n'
                        '\n'
                        '    tiles = width / 8;\n'
                        '    for (i = 0; i < size; i++) {\n'),
                       ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                        '(width / 8)) * 4) * width) = src[i];\n',
                        '        *(dst + (i % 32) % 8 + ((i / 32) % tiles) * 8 + ((i % 32) / 8 + ((i / 32) / tiles) * '
                        '4) * width) = src[i];\n')],
 'tiles_param': [('static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                  '    s32 i;\n'
                  '\n'
                  '    for (i = 0; i < size; i++) {\n',
                  'static inline void Untile8(u8* dst, u8* src, s32 width, s32 tiles, s32 size) {\n'
                  '    s32 i;\n'
                  '\n'
                  '    for (i = 0; i < size; i++) {\n'),
                 ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = src[i];\n',
                  '        *(dst + (i % 32) % 8 + ((i / 32) % tiles) * 8 + ((i % 32) / 8 + ((i / 32) / tiles) * 4) * '
                  'width) = src[i];\n'),
                 ('    Untile8(data, tmp, width, size);\n', '    Untile8(data, tmp, width, width / 8, size);\n')],
 'tiles_param2': [('static inline void Untile8(u8* dst, u8* src, s32 width, s32 size) {\n'
                   '    s32 i;\n'
                   '\n'
                   '    for (i = 0; i < size; i++) {\n',
                   'static inline void Untile8(u8* dst, u8* src, s32 tiles, s32 width, s32 size) {\n'
                   '    s32 i;\n'
                   '\n'
                   '    for (i = 0; i < size; i++) {\n'),
                  ('        *(dst + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                   '8)) * 4) * width) = src[i];\n',
                   '        *(dst + (i % 32) % 8 + ((i / 32) % tiles) * 8 + ((i % 32) / 8 + ((i / 32) / tiles) * 4) * '
                   'width) = src[i];\n'),
                  ('    Untile8(data, tmp, width, size);\n', '    Untile8(data, tmp, width / 8, width, size);\n')],
 'block_i': [('    s32 size;\n    s32 i;\n', '    s32 size;\n'),
             ('    for (i = 0; i < size; i++) {\n'
              '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];\n'
              '    }\n',
              '    {\n'
              '        s32 i;\n'
              '\n'
              '        for (i = 0; i < size; i++) {\n'
              '            *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
              '8)) * 4) * width) = tmp[i];\n'
              '        }\n'
              '    }\n')],
 'print_off_before': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                       '(width / 8)) * 4) * width) = tmp[i];\n',
                       '        DEBUG_PRINT("%d -> %d\\n", i, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) '
                       '/ 8 + ((i / 32) / (width / 8)) * 4) * width);\n'
                       '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                       '(width / 8)) * 4) * width) = tmp[i];\n')],
 'register_i': [('    s32 i;\n', '    register s32 i;\n')],
 'register_all': [('    s32 width;\n    u8* tmp;\n    u8* data;\n    s32 size;\n    s32 i;\n',
                   '    register s32 width;\n'
                   '    register u8* tmp;\n'
                   '    register u8* data;\n'
                   '    register s32 size;\n'
                   '    register s32 i;\n')],
 'while_loop': [('    for (i = 0; i < size; i++) {\n'
                 '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                 '8)) * 4) * width) = tmp[i];\n'
                 '    }\n',
                 '    i = 0;\n'
                 '    while (i < size) {\n'
                 '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                 '8)) * 4) * width) = tmp[i];\n'
                 '        i++;\n'
                 '    }\n')],
 'unsigned_char_tmp_index': [('= tmp[i];', '= *(u8*)((u32)tmp + i);')],
 'struct_cast': [('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                  'typedef struct {\n    u8 v;\n} Texel;\n\nvoid WaveLinearizeTexData(GXTexObj* texObj) {\n'),
                 ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = tmp[i];\n',
                  '        *(Texel*)(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                  '(width / 8)) * 4) * width) = *(Texel*)(tmp + i);\n')],
 'struct_idx': [('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                 'typedef struct {\n    u8 v;\n} Texel;\n\nvoid WaveLinearizeTexData(GXTexObj* texObj) {\n'),
                ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                 '8)) * 4) * width) = tmp[i];\n',
                 '        ((Texel*)data)[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                 '(width / 8)) * 4) * width] = ((Texel*)tmp)[i];\n')],
 'struct_bf': [('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                'typedef struct {\n'
                '    u8 a : 4;\n'
                '    u8 b : 4;\n'
                '} Texel;\n'
                '\n'
                'void WaveLinearizeTexData(GXTexObj* texObj) {\n'),
               ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = tmp[i];\n',
                '        *(Texel*)(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                '(width / 8)) * 4) * width) = *(Texel*)(tmp + i);\n')],
 'y_reg': [('    s32 i;\n', '    s32 i;\n    register s32 y;\n'),
           ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = tmp[i];\n',
            '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
            '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width) = tmp[i];\n')],
 'y_muleq': [('    s32 i;\n', '    s32 i;\n    s32 y;\n'),
             ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];\n',
              '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
              '        y *= width;\n'
              '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y) = tmp[i];\n')],
 'int_i': [('    s32 i;\n', '    int i;\n')],
 'int_w': [('    s32 width;\n', '    int width;\n')],
 'int_s': [('    s32 size;\n', '    int size;\n')],
 'int_all': [('    s32 i;\n', '    int i;\n'),
             ('    s32 width;\n', '    int width;\n'),
             ('    s32 size;\n', '    int size;\n')],
 'int_iw': [('    s32 i;\n', '    int i;\n'), ('    s32 width;\n', '    int width;\n')],
 'int_is': [('    s32 i;\n', '    int i;\n'), ('    s32 size;\n', '    int size;\n')],
 'u32_s': [('    s32 size;\n', '    u32 size;\n')],
 'u32_s_int_i': [('    s32 size;\n', '    u32 size;\n'), ('    s32 i;\n', '    int i;\n')],
 'phys': [('(u8*)GXGetTexObjData(texObj) + 0x80000000', 'OSPhysicalToCached(GXGetTexObjData(texObj))')],
 'u16_w_int_i': [('    s32 width;\n', '    u16 width;\n'), ('    s32 i;\n', '    int i;\n')],
 's16_w': [('    s32 width;\n', '    s16 width;\n')],
 'u16_w': [('    s32 width;\n', '    u16 width;\n')],
 'web_height': [('    size = width * GXGetTexObjHeight(texObj);\n',
                 '    i = GXGetTexObjHeight(texObj);\n    size = width * i;\n')],
 'web_fmt': [('    if (GXGetTexObjFmt(texObj) != GX_TF_I8 && GXGetTexObjFmt(texObj) != GX_TF_IA4) {\n',
              '    if ((i = GXGetTexObjFmt(texObj)) != GX_TF_I8 && (i = GXGetTexObjFmt(texObj)) != GX_TF_IA4) {\n')],
 'imemcpy': [('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
              'void* __memcpy(void* dst, const void* src, unsigned long n);\n'
              '\n'
              'void WaveLinearizeTexData(GXTexObj* texObj) {\n'),
             ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];\n',
              '        __memcpy(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
              '(width / 8)) * 4) * width, tmp + i, 1);\n')],
 'imemcpy_amp': [('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                  'void* __memcpy(void* dst, const void* src, unsigned long n);\n'
                  '\n'
                  'void WaveLinearizeTexData(GXTexObj* texObj) {\n'),
                 ('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                  '8)) * 4) * width) = tmp[i];\n',
                  '        __memcpy(&data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                  '(width / 8)) * 4) * width], &tmp[i], 1);\n')],
 'ne': [('    for (i = 0; i < size; i++) {\n'
         '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n'
         '    }\n',
         '    for (i = 0; i != size; i++) {\n'
         '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n'
         '    }\n')],
 'dowhile': [('    for (i = 0; i < size; i++) {\n'
              '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];\n'
              '    }\n',
              '    i = 0;\n'
              '    do {\n'
              '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) '
              '* 4) * width) = tmp[i];\n'
              '    } while (++i < size);\n')],
 'dowhile_guard': [('    for (i = 0; i < size; i++) {\n'
                    '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width '
                    '/ 8)) * 4) * width) = tmp[i];\n'
                    '    }\n',
                    '    if (size > 0) {\n'
                    '        i = 0;\n'
                    '        do {\n'
                    '            *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                    '(width / 8)) * 4) * width) = tmp[i];\n'
                    '        } while (++i < size);\n'
                    '    }\n')],
 'le': [('    for (i = 0; i < size; i++) {\n'
         '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n'
         '    }\n',
         '    for (i = 0; i <= size - 1; i++) {\n'
         '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n'
         '    }\n')],
 'for_init_decl_order': [('    for (i = 0; i < size; i++) {\n'
                          '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                          '(width / 8)) * 4) * width) = tmp[i];\n'
                          '    }\n',
                          '    i = 0;\n'
                          '    for (; i < size; i++) {\n'
                          '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                          '(width / 8)) * 4) * width) = tmp[i];\n'
                          '    }\n')],
 'pxy': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
          '4) * width) = tmp[i];\n',
          '        DEBUG_PRINT("%d %d\\n", (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
          '(width / 8)) * 4);\n'
          '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
          '4) * width) = tmp[i];\n')],
 'px': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n',
         '        DEBUG_PRINT("%d\\n", (i % 32) % 8 + ((i / 32) % (width / 8)) * 8);\n'
         '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n')],
 'py': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n',
         '        DEBUG_PRINT("%d\\n", (i % 32) / 8 + ((i / 32) / (width / 8)) * 4);\n'
         '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) '
         '* width) = tmp[i];\n')],
 'ptx': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
          '4) * width) = tmp[i];\n',
          '        DEBUG_PRINT("%d\\n", (i / 32) % (width / 8));\n'
          '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
          '4) * width) = tmp[i];\n')],
 'ptile': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = tmp[i];\n',
            '        DEBUG_PRINT("%d %d\\n", (i / 32) % (width / 8), (i / 32) / (width / 8));\n'
            '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / 8)) * '
            '4) * width) = tmp[i];\n')],
 'pxy_after': [('        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = tmp[i];\n',
                '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = tmp[i];\n'
                '        DEBUG_PRINT("%d %d\\n", (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) '
                '/ (width / 8)) * 4);\n')],
 'no_helper': [('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) '
                '/ (width / 8)) * 4,\n'
                '                  tmp + i);',
                '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width / '
                '8)) * 4) * width) = tmp[i];')],
 'y_local': [('    s32 size;\n    s32 i;\n\n    if (texObj == NULL)',
              '    s32 size;\n    s32 i;\n    s32 y;\n\n    if (texObj == NULL)'),
             ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) / '
              '(width / 8)) * 4,\n'
              '                  tmp + i);',
              '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
              '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y * width) = tmp[i];')],
 'y_local_muleq': [('    s32 size;\n    s32 i;\n\n    if (texObj == NULL)',
                    '    s32 size;\n    s32 i;\n    s32 y;\n\n    if (texObj == NULL)'),
                   ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                    '32) / (width / 8)) * 4,\n'
                    '                  tmp + i);',
                    '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                    '        y *= width;\n'
                    '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + y) = tmp[i];')],
 'xy_locals': [('    s32 size;\n    s32 i;\n\n    if (texObj == NULL)',
                '    s32 size;\n    s32 i;\n    s32 x;\n    s32 y;\n\n    if (texObj == NULL)'),
               ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / 32) '
                '/ (width / 8)) * 4,\n'
                '                  tmp + i);',
                '        x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                '        y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                '        data[y * width + x] = tmp[i];')],
 'body_ptr_xy': [('    dst[y * width + x] = *src;\n', '    *(dst + x + y * width) = *src;\n')],
 'body_arr_xy': [('    dst[y * width + x] = *src;\n', '    dst[x + y * width] = *src;\n')],
 'body_ptr_yx': [('    dst[y * width + x] = *src;\n', '    *(dst + y * width + x) = *src;\n')],
 'body_src0': [('    dst[y * width + x] = *src;\n', '    dst[y * width + x] = src[0];\n')],
 'body_dst_add': [('    dst[y * width + x] = *src;\n', '    dst += y * width + x;\n    *dst = *src;\n')],
 'body_dst_row': [('    dst[y * width + x] = *src;\n', '    dst += y * width;\n    dst[x] = *src;\n')],
 'body_postinc': [('    dst[y * width + x] = *src;\n', '    dst += y * width + x;\n    *dst++ = *src++;\n')],
 'src_index': [('static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src) {\n',
                'static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src, s32 i) {\n'),
               ('    dst[y * width + x] = *src;\n', '    dst[y * width + x] = src[i];\n'),
               ('tmp + i);', 'tmp, i);')],
 'value_param': [('static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src) {\n',
                  'static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8 value) {\n'),
                 ('    dst[y * width + x] = *src;\n', '    dst[y * width + x] = value;\n'),
                 ('tmp + i);', 'tmp[i]);')],
 'struct_texel': [('static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src) {\n',
                   'typedef struct {\n'
                   '    u8 v;\n'
                   '} Texel;\n'
                   '\n'
                   'static inline void CopyTexel(Texel* dst, s32 width, s32 x, s32 y, Texel* src) {\n'),
                  ('CopyTexel(data,', 'CopyTexel((Texel*)data,'),
                  ('tmp + i);', '(Texel*)(tmp + i));')],
 'addr_helper': [('static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src) {\n'
                  '    dst[y * width + x] = *src;\n'
                  '}\n',
                  'static inline u8* TexelAddr(u8* dst, s32 width, s32 x, s32 y) {\n'
                  '    return dst + y * width + x;\n'
                  '}\n'),
                 ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                  '32) / (width / 8)) * 4,\n'
                  '                  tmp + i);',
                  '        *TexelAddr(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                  '32) / (width / 8)) * 4) = tmp[i];')],
 'tiles in loop': [('    for (i = 0; i < size; i++) {\n'
                    '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                    '32) / (width / 8)) * 4,\n'
                    '                  tmp + i);\n'
                    '    }\n',
                    '    for (i = 0; i < size; i++) {\n'
                    '        s32 tiles = width / 8;\n'
                    '\n'
                    '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % tiles) * 8, (i % 32) / 8 + ((i / 32) / '
                    'tiles) * 4,\n'
                    '                  tmp + i);\n'
                    '    }\n')],
 'tile pix in loop': [('    for (i = 0; i < size; i++) {\n'
                       '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i '
                       '/ 32) / (width / 8)) * 4,\n'
                       '                  tmp + i);\n'
                       '    }\n',
                       '    for (i = 0; i < size; i++) {\n'
                       '        s32 tile = i / 32;\n'
                       '        s32 pix = i % 32;\n'
                       '\n'
                       '        CopyTexel(data, width, pix % 8 + (tile % (width / 8)) * 8, pix / 8 + (tile / (width / '
                       '8)) * 4,\n'
                       '                  tmp + i);\n'
                       '    }\n')],
 'tile in loop': [('    for (i = 0; i < size; i++) {\n'
                   '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                   '32) / (width / 8)) * 4,\n'
                   '                  tmp + i);\n'
                   '    }\n',
                   '    for (i = 0; i < size; i++) {\n'
                   '        s32 tile = i / 32;\n'
                   '\n'
                   '        CopyTexel(data, width, (i % 32) % 8 + (tile % (width / 8)) * 8, (i % 32) / 8 + (tile / '
                   '(width / 8)) * 4,\n'
                   '                  tmp + i);\n'
                   '    }\n')],
 'pix in loop': [('    for (i = 0; i < size; i++) {\n'
                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                  '32) / (width / 8)) * 4,\n'
                  '                  tmp + i);\n'
                  '    }\n',
                  '    for (i = 0; i < size; i++) {\n'
                  '        s32 pix = i % 32;\n'
                  '\n'
                  '        CopyTexel(data, width, pix % 8 + ((i / 32) % (width / 8)) * 8, pix / 8 + ((i / 32) / (width '
                  '/ 8)) * 4,\n'
                  '                  tmp + i);\n'
                  '    }\n')],
 'tile pix tiles in loop': [('    for (i = 0; i < size; i++) {\n'
                             '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 '
                             '+ ((i / 32) / (width / 8)) * 4,\n'
                             '                  tmp + i);\n'
                             '    }\n',
                             '    for (i = 0; i < size; i++) {\n'
                             '        s32 tiles = width / 8;\n'
                             '        s32 tile = i / 32;\n'
                             '        s32 pix = i % 32;\n'
                             '\n'
                             '        CopyTexel(data, width, pix % 8 + (tile % tiles) * 8, pix / 8 + (tile / tiles) * '
                             '4,\n'
                             '                  tmp + i);\n'
                             '    }\n')],
 'x y in loop': [('    for (i = 0; i < size; i++) {\n'
                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                  '32) / (width / 8)) * 4,\n'
                  '                  tmp + i);\n'
                  '    }\n',
                  '    for (i = 0; i < size; i++) {\n'
                  '        s32 x = (i % 32) % 8 + ((i / 32) % (width / 8)) * 8;\n'
                  '        s32 y = (i % 32) / 8 + ((i / 32) / (width / 8)) * 4;\n'
                  '\n'
                  '        CopyTexel(data, width, x, y,\n'
                  '                  tmp + i);\n'
                  '    }\n')],
 'src in loop': [('    for (i = 0; i < size; i++) {\n'
                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                  '32) / (width / 8)) * 4,\n'
                  '                  tmp + i);\n'
                  '    }\n',
                  '    for (i = 0; i < size; i++) {\n'
                  '        u8* src = tmp + i;\n'
                  '\n'
                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i / '
                  '32) / (width / 8)) * 4,\n'
                  '                  src);\n'
                  '    }\n')],
 'i declared in a block around the loop': [('    s32 size;\n    s32 i;\n', '    s32 size;\n'),
                                           ('    memcpy(tmp, data, size);\n    for (i = 0; i < size; i++) {\n',
                                            '    memcpy(tmp, data, size);\n'
                                            '    {\n'
                                            '        s32 i;\n'
                                            '\n'
                                            '    for (i = 0; i < size; i++) {\n'),
                                           ('                  tmp + i);\n    }\n',
                                            '                  tmp + i);\n    }\n    }\n')],
 'width reused as tiles per row after size': [('    memcpy(tmp, data, size);\n',
                                               '    memcpy(tmp, data, size);\n    width /= 8;\n'),
                                              ('(width / 8)) * 8', '(width)) * 8'),
                                              ('(width / 8)) * 4', '(width)) * 4'),
                                              ('CopyTexel(data, width,', 'CopyTexel(data, width * 8,')],
 'fresh flat x plus y times w': [('    for (i = 0; i < size; i++) {\n'
                                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % '
                                  '32) / 8 + ((i / 32) / (width / 8)) * 4,\n'
                                  '                  tmp + i);\n'
                                  '    }',
                                  '    for (i = 0; i < size; i++) {\n'
                                  '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / '
                                  '32) / (width / 8)) * 4) * width] = tmp[i];\n'
                                  '    }')],
 'fresh flat y times w plus x': [('    for (i = 0; i < size; i++) {\n'
                                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % '
                                  '32) / 8 + ((i / 32) / (width / 8)) * 4,\n'
                                  '                  tmp + i);\n'
                                  '    }',
                                  '    for (i = 0; i < size; i++) {\n'
                                  '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + '
                                  '((i / 32) % (width / 8)) * 8] = tmp[i];\n'
                                  '    }')],
 'fresh flat w times y plus x': [('    for (i = 0; i < size; i++) {\n'
                                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % '
                                  '32) / 8 + ((i / 32) / (width / 8)) * 4,\n'
                                  '                  tmp + i);\n'
                                  '    }',
                                  '    for (i = 0; i < size; i++) {\n'
                                  '        data[width * ((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) + (i % 32) % 8 + '
                                  '((i / 32) % (width / 8)) * 8] = tmp[i];\n'
                                  '    }')],
 'fresh flat x plus w times y': [('    for (i = 0; i < size; i++) {\n'
                                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % '
                                  '32) / 8 + ((i / 32) / (width / 8)) * 4,\n'
                                  '                  tmp + i);\n'
                                  '    }',
                                  '    for (i = 0; i < size; i++) {\n'
                                  '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + width * ((i % 32) / 8 + '
                                  '((i / 32) / (width / 8)) * 4)] = tmp[i];\n'
                                  '    }')],
 'fresh ptr deref': [('    for (i = 0; i < size; i++) {\n'
                      '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i '
                      '/ 32) / (width / 8)) * 4,\n'
                      '                  tmp + i);\n'
                      '    }',
                      '    for (i = 0; i < size; i++) {\n'
                      '        *(data + (i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                      '(width / 8)) * 4) * width) = *(tmp + i);\n'
                      '    }')],
 'fresh countdown n': [('    s32 i;\n', '    s32 i;\n    s32 n;\n'),
                       ('    for (i = 0; i < size; i++) {\n'
                        '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + '
                        '((i / 32) / (width / 8)) * 4,\n'
                        '                  tmp + i);\n'
                        '    }',
                        '    for (i = 0, n = size; n > 0; n--, i++) {\n'
                        '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / (width '
                        '/ 8)) * 4) * width] = tmp[i];\n'
                        '    }')],
 'fresh i lt size swapped': [('    for (i = 0; i < size; i++) {\n'
                              '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);\n'
                              '    }',
                              '    for (i = 0; size > i; i++) {\n'
                              '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                              '(width / 8)) * 4) * width] = tmp[i];\n'
                              '    }')],
 'fresh texel local u8': [('    s32 i;\n', '    s32 i;\n    u8 texel;\n'),
                          ('    for (i = 0; i < size; i++) {\n'
                           '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + '
                           '((i / 32) / (width / 8)) * 4,\n'
                           '                  tmp + i);\n'
                           '    }',
                           '    for (i = 0; i < size; i++) {\n'
                           '        texel = tmp[i];\n'
                           '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                           '(width / 8)) * 4) * width] = texel;\n'
                           '    }')],
 'height no size helper': [('    s32 size;\n', '    s32 height;\n'),
                           ('    size = width * GXGetTexObjHeight(texObj);\n',
                            '    height = GXGetTexObjHeight(texObj);\n'),
                           ('OSAlloc(size)', 'OSAlloc(width * height)'),
                           ('memcpy(tmp, data, size)', 'memcpy(tmp, data, width * height)'),
                           ('    for (i = 0; i < size; i++) {\n'
                            '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 '
                            '+ ((i / 32) / (width / 8)) * 4,\n'
                            '                  tmp + i);\n'
                            '    }',
                            '    for (i = 0; i < width * height; i++) {\n'
                            '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 '
                            '+ ((i / 32) / (width / 8)) * 4,\n'
                            '                  tmp + i);\n'
                            '    }')],
 'height no size plain': [('    s32 size;\n', '    s32 height;\n'),
                          ('    size = width * GXGetTexObjHeight(texObj);\n',
                           '    height = GXGetTexObjHeight(texObj);\n'),
                          ('OSAlloc(size)', 'OSAlloc(width * height)'),
                          ('memcpy(tmp, data, size)', 'memcpy(tmp, data, width * height)'),
                          ('    for (i = 0; i < size; i++) {\n'
                           '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + '
                           '((i / 32) / (width / 8)) * 4,\n'
                           '                  tmp + i);\n'
                           '    }',
                           '    for (i = 0; i < width * height; i++) {\n'
                           '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                           '(width / 8)) * 4) * width] = tmp[i];\n'
                           '    }')],
 'height and size helper': [('    s32 size;\n', '    s32 height;\n    s32 size;\n'),
                            ('    size = width * GXGetTexObjHeight(texObj);\n',
                             '    height = GXGetTexObjHeight(texObj);\n    size = width * height;\n')],
 'height and size plain': [('    s32 size;\n', '    s32 height;\n    s32 size;\n'),
                           ('    size = width * GXGetTexObjHeight(texObj);\n',
                            '    height = GXGetTexObjHeight(texObj);\n    size = width * height;\n'),
                           ('    for (i = 0; i < size; i++) {\n'
                            '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 '
                            '+ ((i / 32) / (width / 8)) * 4,\n'
                            '                  tmp + i);\n'
                            '    }',
                            '    for (i = 0; i < size; i++) {\n'
                            '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                            '(width / 8)) * 4) * width] = tmp[i];\n'
                            '    }')],
 'height size bound wh helper': [('    s32 size;\n', '    s32 height;\n    s32 size;\n'),
                                 ('    size = width * GXGetTexObjHeight(texObj);\n',
                                  '    height = GXGetTexObjHeight(texObj);\n    size = width * height;\n'),
                                 ('    for (i = 0; i < size; i++) {\n'
                                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % '
                                  '32) / 8 + ((i / 32) / (width / 8)) * 4,\n'
                                  '                  tmp + i);\n'
                                  '    }',
                                  '    for (i = 0; i < width * height; i++) {\n'
                                  '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % '
                                  '32) / 8 + ((i / 32) / (width / 8)) * 4,\n'
                                  '                  tmp + i);\n'
                                  '    }')],
 'size bound wh plain': [('    s32 size;\n', '    s32 height;\n    s32 size;\n'),
                         ('    size = width * GXGetTexObjHeight(texObj);\n',
                          '    height = GXGetTexObjHeight(texObj);\n    size = width * height;\n'),
                         ('    for (i = 0; i < size; i++) {\n'
                          '        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + '
                          '((i / 32) / (width / 8)) * 4,\n'
                          '                  tmp + i);\n'
                          '    }',
                          '    for (i = 0; i < width * height; i++) {\n'
                          '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                          '(width / 8)) * 4) * width] = tmp[i];\n'
                          '    }')],
 'u16 width plain x first': [('    s32 width;\n', '    u16 width;\n'),
                             ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);',
                              '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                              '(width / 8)) * 4) * width] = tmp[i];')],
 'u16 width plain y first': [('    s32 width;\n', '    u16 width;\n'),
                             ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);',
                              '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i '
                              '/ 32) % (width / 8)) * 8] = tmp[i];')],
 's16 width plain x first': [('    s32 width;\n', '    s16 width;\n'),
                             ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);',
                              '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                              '(width / 8)) * 4) * width] = tmp[i];')],
 's16 width plain y first': [('    s32 width;\n', '    s16 width;\n'),
                             ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);',
                              '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i '
                              '/ 32) % (width / 8)) * 8] = tmp[i];')],
 'u32 width plain x first': [('    s32 width;\n', '    u32 width;\n'),
                             ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);',
                              '        data[(i % 32) % 8 + ((i / 32) % (width / 8)) * 8 + ((i % 32) / 8 + ((i / 32) / '
                              '(width / 8)) * 4) * width] = tmp[i];')],
 'u32 width plain y first': [('    s32 width;\n', '    u32 width;\n'),
                             ('        CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);',
                              '        data[((i % 32) / 8 + ((i / 32) / (width / 8)) * 4) * width + (i % 32) % 8 + ((i '
                              '/ 32) % (width / 8)) * 8] = tmp[i];')],
 'helper params src first': [('static inline void CopyTexel(u8* dst, s32 width, s32 x, s32 y, u8* src) {\n'
                              '    dst[y * width + x] = *src;\n'
                              '}',
                              'static inline void CopyTexel(u8* src, u8* dst, s32 width, s32 x, s32 y) {\n'
                              '    dst[y * width + x] = *src;\n'
                              '}'),
                             ('CopyTexel(data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / 8 + ((i '
                              '/ 32) / (width / 8)) * 4,\n'
                              '                  tmp + i);',
                              'CopyTexel(tmp + i, data, width, (i % 32) % 8 + ((i / 32) % (width / 8)) * 8, (i % 32) / '
                              '8 + ((i / 32) / (width / 8)) * 4);')],
 'x reused y pixel first no tile': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                                     '    s32 x;\n    s32 y;\n'),
                                    ('        tile = i / 32;\n'
                                     '        pixel = i % 32;\n'
                                     '        x = tile % (width / 8);\n'
                                     '        x = pixel % 8 + x * 8;\n'
                                     '        y = tile / (width / 8);\n'
                                     '        y = pixel / 8 + y * 4;\n'
                                     '        data[y * width + x] = tmp[i];\n',
                                     '        x = (i / 32) % (width / 8);\n'
                                     '        x = (i % 32) % 8 + x * 8;\n'
                                     '        y = (i % 32) / 8;\n'
                                     '        y += ((i / 32) / (width / 8)) * 4;\n'
                                     '        data[y * width + x] = tmp[i];\n')],
 'x tile column times 8 then pixel plus x': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                                              '    s32 x;\n    s32 y;\n'),
                                             ('        tile = i / 32;\n'
                                              '        pixel = i % 32;\n'
                                              '        x = tile % (width / 8);\n'
                                              '        x = pixel % 8 + x * 8;\n'
                                              '        y = tile / (width / 8);\n'
                                              '        y = pixel / 8 + y * 4;\n'
                                              '        data[y * width + x] = tmp[i];\n',
                                              '        x = (i / 32) % (width / 8) * 8;\n'
                                              '        x = (i % 32) % 8 + x;\n'
                                              '        y = (i % 32) / 8;\n'
                                              '        y += (i / 32) / (width / 8) * 4;\n'
                                              '        data[y * width + x] = tmp[i];\n')],
 'x plus-equals pixel (swapped add)': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                                        '    s32 x;\n    s32 y;\n'),
                                       ('        tile = i / 32;\n'
                                        '        pixel = i % 32;\n'
                                        '        x = tile % (width / 8);\n'
                                        '        x = pixel % 8 + x * 8;\n'
                                        '        y = tile / (width / 8);\n'
                                        '        y = pixel / 8 + y * 4;\n'
                                        '        data[y * width + x] = tmp[i];\n',
                                        '        x = ((i / 32) % (width / 8)) * 8;\n'
                                        '        x += (i % 32) % 8;\n'
                                        '        y = (i % 32) / 8;\n'
                                        '        y += ((i / 32) / (width / 8)) * 4;\n'
                                        '        data[y * width + x] = tmp[i];\n')],
 'tile without pixel': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                         '    s32 x;\n    s32 y;\n    s32 tile;\n'),
                        ('        tile = i / 32;\n'
                         '        pixel = i % 32;\n'
                         '        x = tile % (width / 8);\n'
                         '        x = pixel % 8 + x * 8;\n'
                         '        y = tile / (width / 8);\n'
                         '        y = pixel / 8 + y * 4;\n'
                         '        data[y * width + x] = tmp[i];\n',
                         '        tile = i / 32;\n'
                         '        x = tile % (width / 8);\n'
                         '        x = (i % 32) % 8 + x * 8;\n'
                         '        y = tile / (width / 8);\n'
                         '        y = (i % 32) / 8 + y * 4;\n'
                         '        data[y * width + x] = tmp[i];\n')],
 'tile and pixel without reuse': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                                   '    s32 x;\n'
                                   '    s32 y;\n'
                                   '    s32 tile;\n'
                                   '    s32 pixel;\n'
                                   '    s32 col;\n'
                                   '    s32 row;\n'),
                                  ('        tile = i / 32;\n'
                                   '        pixel = i % 32;\n'
                                   '        x = tile % (width / 8);\n'
                                   '        x = pixel % 8 + x * 8;\n'
                                   '        y = tile / (width / 8);\n'
                                   '        y = pixel / 8 + y * 4;\n'
                                   '        data[y * width + x] = tmp[i];\n',
                                   '        tile = i / 32;\n'
                                   '        pixel = i % 32;\n'
                                   '        col = tile % (width / 8);\n'
                                   '        row = tile / (width / 8);\n'
                                   '        x = pixel % 8 + col * 8;\n'
                                   '        y = pixel / 8 + row * 4;\n'
                                   '        data[y * width + x] = tmp[i];\n')],
 'y first': [('        tile = i / 32;\n'
              '        pixel = i % 32;\n'
              '        x = tile % (width / 8);\n'
              '        x = pixel % 8 + x * 8;\n'
              '        y = tile / (width / 8);\n'
              '        y = pixel / 8 + y * 4;\n'
              '        data[y * width + x] = tmp[i];\n',
              '        tile = i / 32;\n'
              '        pixel = i % 32;\n'
              '        y = tile / (width / 8);\n'
              '        y = pixel / 8 + y * 4;\n'
              '        x = tile % (width / 8);\n'
              '        x = pixel % 8 + x * 8;\n'
              '        data[y * width + x] = tmp[i];\n')],
 'y reused with times 4 first': [('        tile = i / 32;\n'
                                  '        pixel = i % 32;\n'
                                  '        x = tile % (width / 8);\n'
                                  '        x = pixel % 8 + x * 8;\n'
                                  '        y = tile / (width / 8);\n'
                                  '        y = pixel / 8 + y * 4;\n'
                                  '        data[y * width + x] = tmp[i];\n',
                                  '        tile = i / 32;\n'
                                  '        pixel = i % 32;\n'
                                  '        x = tile % (width / 8);\n'
                                  '        x = pixel % 8 + x * 8;\n'
                                  '        y = tile / (width / 8) * 4;\n'
                                  '        y = pixel / 8 + y;\n'
                                  '        data[y * width + x] = tmp[i];\n')],
 'types int int int int': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                            '    int x;\n    int y;\n    int tile;\n    int pixel;\n')],
 'order tile pixel x y': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                           '    s32 tile;\n    s32 pixel;\n    s32 x;\n    s32 y;\n')],
 'order pixel tile y x': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                           '    s32 pixel;\n    s32 tile;\n    s32 y;\n    s32 x;\n')],
 'block decls': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n', ''),
                 ('        tile = i / 32;\n',
                  '        s32 x;\n        s32 y;\n        s32 tile;\n        s32 pixel;\n\n        tile = i / 32;\n')],
 'block tile pixel': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n', '    s32 x;\n    s32 y;\n'),
                      ('        tile = i / 32;\n',
                       '        s32 tile;\n        s32 pixel;\n\n        tile = i / 32;\n')],
 'tiles per row local': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                          '    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n    s32 tilesPerRow;\n'),
                         ('    memcpy(tmp, data, size);\n',
                          '    memcpy(tmp, data, size);\n    tilesPerRow = width / 8;\n'),
                         ('        tile = i / 32;\n'
                          '        pixel = i % 32;\n'
                          '        x = tile % (width / 8);\n'
                          '        x = pixel % 8 + x * 8;\n'
                          '        y = tile / (width / 8);\n'
                          '        y = pixel / 8 + y * 4;\n'
                          '        data[y * width + x] = tmp[i];\n',
                          '        tile = i / 32;\n'
                          '        pixel = i % 32;\n'
                          '        x = tile % tilesPerRow;\n'
                          '        x = pixel % 8 + x * 8;\n'
                          '        y = tile / tilesPerRow;\n'
                          '        y = pixel / 8 + y * 4;\n'
                          '        data[y * width + x] = tmp[i];\n')],
 'x times 8 first': [('        tile = i / 32;\n'
                      '        pixel = i % 32;\n'
                      '        x = tile % (width / 8);\n'
                      '        x = pixel % 8 + x * 8;\n'
                      '        y = tile / (width / 8);\n'
                      '        y = pixel / 8 + y * 4;\n'
                      '        data[y * width + x] = tmp[i];\n',
                      '        tile = i / 32;\n'
                      '        pixel = i % 32;\n'
                      '        x = tile % (width / 8);\n'
                      '        x = x * 8 + pixel % 8;\n'
                      '        y = tile / (width / 8);\n'
                      '        y = pixel / 8 + y * 4;\n'
                      '        data[y * width + x] = tmp[i];\n')],
 'y times 4 first': [('        tile = i / 32;\n'
                      '        pixel = i % 32;\n'
                      '        x = tile % (width / 8);\n'
                      '        x = pixel % 8 + x * 8;\n'
                      '        y = tile / (width / 8);\n'
                      '        y = pixel / 8 + y * 4;\n'
                      '        data[y * width + x] = tmp[i];\n',
                      '        tile = i / 32;\n'
                      '        pixel = i % 32;\n'
                      '        x = tile % (width / 8);\n'
                      '        x = pixel % 8 + x * 8;\n'
                      '        y = tile / (width / 8);\n'
                      '        y = y * 4 + pixel / 8;\n'
                      '        data[y * width + x] = tmp[i];\n')],
 'both scaled first': [('        tile = i / 32;\n'
                        '        pixel = i % 32;\n'
                        '        x = tile % (width / 8);\n'
                        '        x = pixel % 8 + x * 8;\n'
                        '        y = tile / (width / 8);\n'
                        '        y = pixel / 8 + y * 4;\n'
                        '        data[y * width + x] = tmp[i];\n',
                        '        tile = i / 32;\n'
                        '        pixel = i % 32;\n'
                        '        x = tile % (width / 8);\n'
                        '        x = x * 8 + pixel % 8;\n'
                        '        y = tile / (width / 8);\n'
                        '        y = y * 4 + pixel / 8;\n'
                        '        data[y * width + x] = tmp[i];\n')],
 'store x first': [('        tile = i / 32;\n'
                    '        pixel = i % 32;\n'
                    '        x = tile % (width / 8);\n'
                    '        x = pixel % 8 + x * 8;\n'
                    '        y = tile / (width / 8);\n'
                    '        y = pixel / 8 + y * 4;\n'
                    '        data[y * width + x] = tmp[i];\n',
                    '        tile = i / 32;\n'
                    '        pixel = i % 32;\n'
                    '        x = tile % (width / 8);\n'
                    '        x = pixel % 8 + x * 8;\n'
                    '        y = tile / (width / 8);\n'
                    '        y = pixel / 8 + y * 4;\n'
                    '        data[x + y * width] = tmp[i];\n')],
 'store width y': [('        tile = i / 32;\n'
                    '        pixel = i % 32;\n'
                    '        x = tile % (width / 8);\n'
                    '        x = pixel % 8 + x * 8;\n'
                    '        y = tile / (width / 8);\n'
                    '        y = pixel / 8 + y * 4;\n'
                    '        data[y * width + x] = tmp[i];\n',
                    '        tile = i / 32;\n'
                    '        pixel = i % 32;\n'
                    '        x = tile % (width / 8);\n'
                    '        x = pixel % 8 + x * 8;\n'
                    '        y = tile / (width / 8);\n'
                    '        y = pixel / 8 + y * 4;\n'
                    '        data[x + width * y] = tmp[i];\n')],
 'row pointer': [('        tile = i / 32;\n'
                  '        pixel = i % 32;\n'
                  '        x = tile % (width / 8);\n'
                  '        x = pixel % 8 + x * 8;\n'
                  '        y = tile / (width / 8);\n'
                  '        y = pixel / 8 + y * 4;\n'
                  '        data[y * width + x] = tmp[i];\n',
                  '        tile = i / 32;\n'
                  '        pixel = i % 32;\n'
                  '        x = tile % (width / 8);\n'
                  '        x = pixel % 8 + x * 8;\n'
                  '        y = tile / (width / 8);\n'
                  '        y = pixel / 8 + y * 4;\n'
                  '        (data + y * width)[x] = tmp[i];\n')],
 'pixel unsigned char': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                          '    s32 x;\n    s32 y;\n    s32 tile;\n    s8 pixel;\n')],
 'loop do while': [('    for (i = 0; i < size; i++) {\n'
                    '        tile = i / 32;\n'
                    '        pixel = i % 32;\n'
                    '        x = tile % (width / 8);\n'
                    '        x = pixel % 8 + x * 8;\n'
                    '        y = tile / (width / 8);\n'
                    '        y = pixel / 8 + y * 4;\n'
                    '        data[y * width + x] = tmp[i];\n'
                    '    }\n',
                    '    i = 0;\n'
                    '    while (i < size) {\n'
                    '        tile = i / 32;\n'
                    '        pixel = i % 32;\n'
                    '        x = tile % (width / 8);\n'
                    '        x = pixel % 8 + x * 8;\n'
                    '        y = tile / (width / 8);\n'
                    '        y = pixel / 8 + y * 4;\n'
                    '        data[y * width + x] = tmp[i];\n'
                    '        i++;\n'
                    '    }\n')],
 'y pixel first plus-equals tile row': [('        y = tile / (width / 8);\n        y = pixel / 8 + y * 4;\n',
                                         '        y = pixel / 8;\n        y += tile / (width / 8) * 4;\n')],
 'y scaled plus-equals': [('        y = tile / (width / 8);\n        y = pixel / 8 + y * 4;\n',
                           '        y = tile / (width / 8) * 4;\n        y += pixel / 8;\n')],
 'y operand order': [('        y = tile / (width / 8);\n        y = pixel / 8 + y * 4;\n',
                      '        y = tile / (width / 8);\n        y = y * 4 + pixel / 8;\n')],
 'src postinc': [('    s32 pixel;\n', '    s32 pixel;\n    u8* src;\n'),
                 ('    for (i = 0; i < size; i++) {\n', '    src = tmp;\n    for (i = 0; i < size; i++) {\n'),
                 ('= tmp[i];', '= *src++;')],
 'pixel minus tile times 32': [('        pixel = i % 32;\n', '        pixel = i - tile * 32;\n')],
 'pixel i and 31': [('        pixel = i % 32;\n', '        pixel = i & 31;\n')],
 'xC no tile': [('        tile = i / 32;\n'
                 '        pixel = i % 32;\n'
                 '        x = pixel % 8;\n'
                 '        x += tile % (width / 8) * 8;\n'
                 '        y = tile / (width / 8);\n'
                 '        y = pixel / 8 + y * 4;\n',
                 '        pixel = i % 32;\n'
                 '        x = pixel % 8;\n'
                 '        x += (i / 32) % (width / 8) * 8;\n'
                 '        y = (i / 32) / (width / 8);\n'
                 '        y = pixel / 8 + y * 4;\n')],
 'xC no pixel': [('        tile = i / 32;\n'
                  '        pixel = i % 32;\n'
                  '        x = pixel % 8;\n'
                  '        x += tile % (width / 8) * 8;\n'
                  '        y = tile / (width / 8);\n'
                  '        y = pixel / 8 + y * 4;\n',
                  '        tile = i / 32;\n'
                  '        x = (i % 32) % 8;\n'
                  '        x += tile % (width / 8) * 8;\n'
                  '        y = tile / (width / 8);\n'
                  '        y = (i % 32) / 8 + y * 4;\n')],
 'xC no tile no pixel': [('        tile = i / 32;\n'
                          '        pixel = i % 32;\n'
                          '        x = pixel % 8;\n'
                          '        x += tile % (width / 8) * 8;\n'
                          '        y = tile / (width / 8);\n'
                          '        y = pixel / 8 + y * 4;\n',
                          '        x = (i % 32) % 8;\n'
                          '        x += (i / 32) % (width / 8) * 8;\n'
                          '        y = (i / 32) / (width / 8);\n'
                          '        y = (i % 32) / 8 + y * 4;\n')],
 'xC pixel then tile': [('        tile = i / 32;\n'
                         '        pixel = i % 32;\n'
                         '        x = pixel % 8;\n'
                         '        x += tile % (width / 8) * 8;\n'
                         '        y = tile / (width / 8);\n'
                         '        y = pixel / 8 + y * 4;\n',
                         '        pixel = i % 32;\n'
                         '        tile = i / 32;\n'
                         '        x = pixel % 8;\n'
                         '        x += tile % (width / 8) * 8;\n'
                         '        y = tile / (width / 8);\n'
                         '        y = pixel / 8 + y * 4;\n')],
 'xC pixel before x tile before y': [('        tile = i / 32;\n'
                                      '        pixel = i % 32;\n'
                                      '        x = pixel % 8;\n'
                                      '        x += tile % (width / 8) * 8;\n'
                                      '        y = tile / (width / 8);\n'
                                      '        y = pixel / 8 + y * 4;\n',
                                      '        pixel = i % 32;\n'
                                      '        x = pixel % 8;\n'
                                      '        tile = i / 32;\n'
                                      '        x += tile % (width / 8) * 8;\n'
                                      '        y = tile / (width / 8);\n'
                                      '        y = pixel / 8 + y * 4;\n')],
 'xC tile pixel then x2 first': [('        tile = i / 32;\n'
                                  '        pixel = i % 32;\n'
                                  '        x = pixel % 8;\n'
                                  '        x += tile % (width / 8) * 8;\n'
                                  '        y = tile / (width / 8);\n'
                                  '        y = pixel / 8 + y * 4;\n',
                                  '        tile = i / 32;\n'
                                  '        pixel = i % 32;\n'
                                  '        x = pixel % 8;\n'
                                  '        y = tile / (width / 8);\n'
                                  '        x += tile % (width / 8) * 8;\n'
                                  '        y = pixel / 8 + y * 4;\n')],
 'xC store x plus y times w': [('data[y * width + x]', 'data[x + y * width]')],
 'xC store w times y': [('data[y * width + x]', 'data[width * y + x]')],
 'xC width over 8 as tiles local': [('    s32 pixel;\n', '    s32 pixel;\n    s32 tilesPerRow;\n'),
                                    ('    for (i = 0; i < size; i++) {\n',
                                     '    tilesPerRow = width / 8;\n    for (i = 0; i < size; i++) {\n'),
                                    ('        x += tile % (width / 8) * 8;\n        y = tile / (width / 8);\n',
                                     '        x += tile % tilesPerRow * 8;\n        y = tile / tilesPerRow;\n')],
 'xC int locals': [('    s32 i;\n    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n',
                    '    int i;\n    int x;\n    int y;\n    int tile;\n    int pixel;\n')],
 'xC int width size': [('    s32 width;\n', '    int width;\n'), ('    s32 size;\n', '    int size;\n')],
 'xC memcpy to tmp from data via texobj': [('memcpy(tmp, data, size);', 'memcpy(tmp, data, (u32)size);')],
 'xC i lt width times height': [('i < size; i++', 'i < width * GXGetTexObjHeight(texObj); i++')],
 'x one statement pixel first': [('        x = pixel % 8;\n        x += tile % (width / 8) * 8;\n',
                                  '        x = pixel % 8 + tile % (width / 8) * 8;\n')],
 'x one statement tile first': [('        x = pixel % 8;\n        x += tile % (width / 8) * 8;\n',
                                 '        x = tile % (width / 8) * 8 + pixel % 8;\n')],
 'y one statement pixel first': [('        y = tile / (width / 8);\n        y = pixel / 8 + y * 4;\n',
                                  '        y = pixel / 8 + tile / (width / 8) * 4;\n')],
 'y one statement tile first': [('        y = tile / (width / 8);\n        y = pixel / 8 + y * 4;\n',
                                 '        y = tile / (width / 8) * 4 + pixel / 8;\n')],
 'y pixel first then plus-equals unscaled': [('        y = tile / (width / 8);\n        y = pixel / 8 + y * 4;\n',
                                              '        y = tile / (width / 8);\n'
                                              '        y *= 4;\n'
                                              '        y += pixel / 8;\n')],
 'x plus-equals shift': [('        x = pixel % 8;\n        x += tile % (width / 8) * 8;\n',
                          '        x = pixel % 8;\n        x += (tile % (width / 8)) << 3;\n')],
 'row first then column by subtraction': [('        x = pixel % 8;\n'
                                           '        x += tile % (width / 8) * 8;\n'
                                           '        y = tile / (width / 8);\n'
                                           '        y = pixel / 8 + y * 4;\n',
                                           '        y = tile / (width / 8);\n'
                                           '        x = pixel % 8;\n'
                                           '        x += (tile - y * (width / 8)) * 8;\n'
                                           '        y = pixel / 8 + y * 4;\n')],
 'row first then column by subtraction y4 first': [('        x = pixel % 8;\n'
                                                    '        x += tile % (width / 8) * 8;\n'
                                                    '        y = tile / (width / 8);\n'
                                                    '        y = pixel / 8 + y * 4;\n',
                                                    '        y = tile / (width / 8);\n'
                                                    '        x = pixel % 8;\n'
                                                    '        x += (tile - y * (width / 8)) * 8;\n'
                                                    '        y = y * 4 + pixel / 8;\n')],
 'row first modulo kept': [('        x = pixel % 8;\n'
                            '        x += tile % (width / 8) * 8;\n'
                            '        y = tile / (width / 8);\n'
                            '        y = pixel / 8 + y * 4;\n',
                            '        y = tile / (width / 8);\n'
                            '        x = pixel % 8;\n'
                            '        x += tile % (width / 8) * 8;\n'
                            '        y = pixel / 8 + y * 4;\n')],
 'column by subtraction x first': [('        x = pixel % 8;\n'
                                    '        x += tile % (width / 8) * 8;\n'
                                    '        y = tile / (width / 8);\n'
                                    '        y = pixel / 8 + y * 4;\n',
                                    '        x = pixel % 8;\n'
                                    '        x += (tile - tile / (width / 8) * (width / 8)) * 8;\n'
                                    '        y = tile / (width / 8);\n'
                                    '        y = pixel / 8 + y * 4;\n')],
 'row first subtraction tile reused': [('        x = pixel % 8;\n'
                                        '        x += tile % (width / 8) * 8;\n'
                                        '        y = tile / (width / 8);\n'
                                        '        y = pixel / 8 + y * 4;\n',
                                        '        y = tile / (width / 8);\n'
                                        '        tile -= y * (width / 8);\n'
                                        '        x = pixel % 8;\n'
                                        '        x += tile * 8;\n'
                                        '        y = pixel / 8 + y * 4;\n')],
 'row first modulo tile reused': [('        x = pixel % 8;\n'
                                   '        x += tile % (width / 8) * 8;\n'
                                   '        y = tile / (width / 8);\n'
                                   '        y = pixel / 8 + y * 4;\n',
                                   '        y = tile / (width / 8);\n'
                                   '        tile %= width / 8;\n'
                                   '        x = pixel % 8;\n'
                                   '        x += tile * 8;\n'
                                   '        y = pixel / 8 + y * 4;\n')],
 'y first x after': [('        x = pixel % 8;\n'
                      '        x += tile % (width / 8) * 8;\n'
                      '        y = tile / (width / 8);\n'
                      '        y = pixel / 8 + y * 4;\n',
                      '        y = tile / (width / 8);\n'
                      '        y = pixel / 8 + y * 4;\n'
                      '        x = pixel % 8;\n'
                      '        x += tile % (width / 8) * 8;\n')],
 'i lt size store via index local': [('        data[y * width + x] = tmp[i];\n',
                                      '        x += y * width;\n        data[x] = tmp[i];\n')],
 'index helper init decls': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n', ''),
                             ('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                              '// fabricated\n'
                              'static inline s32 LinearTexelIndex(s32 i, s32 width) {\n'
                              '    s32 tile = i / 32;\n'
                              '    s32 pixel = i % 32;\n'
                              '    s32 x;\n'
                              '    s32 y;\n'
                              '\n'
                              '    x = pixel % 8;\n'
                              '    x += tile % (width / 8) * 8;\n'
                              '    y = tile / (width / 8);\n'
                              '    y = pixel / 8 + y * 4;\n'
                              '    return y * width + x;\n'
                              '}\n'
                              '\n'
                              'void WaveLinearizeTexData(GXTexObj* texObj) {\n'),
                             ('        tile = i / 32;\n'
                              '        pixel = i % 32;\n'
                              '        x = pixel % 8;\n'
                              '        x += tile % (width / 8) * 8;\n'
                              '        y = tile / (width / 8);\n'
                              '        y = pixel / 8 + y * 4;\n'
                              '        data[y * width + x] = tmp[i];\n',
                              '        data[LinearTexelIndex(i, width)] = tmp[i];\n')],
 'index helper stmt decls': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n', ''),
                             ('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                              '// fabricated\n'
                              'static inline s32 LinearTexelIndex(s32 i, s32 width) {\n'
                              '    s32 tile;\n'
                              '    s32 pixel;\n'
                              '    s32 x;\n'
                              '    s32 y;\n'
                              '\n'
                              '    tile = i / 32;\n'
                              '    pixel = i % 32;\n'
                              '    x = pixel % 8;\n'
                              '    x += tile % (width / 8) * 8;\n'
                              '    y = tile / (width / 8);\n'
                              '    y = pixel / 8 + y * 4;\n'
                              '    return y * width + x;\n'
                              '}\n'
                              '\n'
                              'void WaveLinearizeTexData(GXTexObj* texObj) {\n'),
                             ('        tile = i / 32;\n'
                              '        pixel = i % 32;\n'
                              '        x = pixel % 8;\n'
                              '        x += tile % (width / 8) * 8;\n'
                              '        y = tile / (width / 8);\n'
                              '        y = pixel / 8 + y * 4;\n'
                              '        data[y * width + x] = tmp[i];\n',
                              '        data[LinearTexelIndex(i, width)] = tmp[i];\n')],
 'index helper with offset local': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n', '    s32 offset;\n'),
                                    ('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                                     '// fabricated\n'
                                     'static inline s32 LinearTexelIndex(s32 i, s32 width) {\n'
                                     '    s32 tile;\n'
                                     '    s32 pixel;\n'
                                     '    s32 x;\n'
                                     '    s32 y;\n'
                                     '\n'
                                     '    tile = i / 32;\n'
                                     '    pixel = i % 32;\n'
                                     '    x = pixel % 8;\n'
                                     '    x += tile % (width / 8) * 8;\n'
                                     '    y = tile / (width / 8);\n'
                                     '    y = pixel / 8 + y * 4;\n'
                                     '    return y * width + x;\n'
                                     '}\n'
                                     '\n'
                                     'void WaveLinearizeTexData(GXTexObj* texObj) {\n'),
                                    ('        tile = i / 32;\n'
                                     '        pixel = i % 32;\n'
                                     '        x = pixel % 8;\n'
                                     '        x += tile % (width / 8) * 8;\n'
                                     '        y = tile / (width / 8);\n'
                                     '        y = pixel / 8 + y * 4;\n'
                                     '        data[y * width + x] = tmp[i];\n',
                                     '        offset = LinearTexelIndex(i, width);\n        data[offset] = tmp[i];\n')],
 'copy helper two statement': [('    s32 x;\n    s32 y;\n    s32 tile;\n    s32 pixel;\n', ''),
                               ('void WaveLinearizeTexData(GXTexObj* texObj) {\n',
                                '// fabricated\n'
                                'static inline void CopyTexel(u8* dst, u8* src, s32 i, s32 width) {\n'
                                '    s32 tile;\n'
                                '    s32 pixel;\n'
                                '    s32 x;\n'
                                '    s32 y;\n'
                                '\n'
                                '    tile = i / 32;\n'
                                '    pixel = i % 32;\n'
                                '    x = pixel % 8;\n'
                                '    x += tile % (width / 8) * 8;\n'
                                '    y = tile / (width / 8);\n'
                                '    y = pixel / 8 + y * 4;\n'
                                '    dst[y * width + x] = src[i];\n'
                                '}\n'
                                '\n'
                                'void WaveLinearizeTexData(GXTexObj* texObj) {\n'),
                               ('        tile = i / 32;\n'
                                '        pixel = i % 32;\n'
                                '        x = pixel % 8;\n'
                                '        x += tile % (width / 8) * 8;\n'
                                '        y = tile / (width / 8);\n'
                                '        y = pixel / 8 + y * 4;\n'
                                '        data[y * width + x] = tmp[i];\n',
                                '        CopyTexel(data, tmp, i, width);\n')]}

TRIED = {'deref_tmp': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'size_gt_i': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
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
 'u32 width': "2026-12-17: 358/18 against the source's 354/4",
 'tiles local': "2026-12-05: 347/19 against the source's 354/4",
 'row distributed': "2026-12-05: 413/92 against the source's 354/4",
 'xy_ptr_x_yw_xy_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_xy_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_xy_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_xy_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_xy_block_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_yx_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_yx_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_yx_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_yx_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_x_yw_yx_block_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_xy_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_xy_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_xy_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_xy_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_xy_block_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_yx_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_yx_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_yx_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_yx_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_x_yw_yx_block_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_xy_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_xy_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_xy_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_xy_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_xy_block_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_yx_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_yx_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_yx_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_yx_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_yw_x_yx_block_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_ptr_yw_x_xy_top_ixy': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_xy_top_xyi': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_xy_top_iyx': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_xy_top_yxi': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_xy_block_ixy': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_yx_top_ixy': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_yx_top_xyi': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_yx_top_iyx': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_yx_top_yxi': "2026-12-09: 312/330 against the source's 309/4",
 'xy_ptr_yw_x_yx_block_iyx': "2026-12-09: 312/330 against the source's 309/4",
 'xy_idx_wy_x_xy_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_xy_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_xy_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_xy_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_xy_block_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_yx_top_ixy': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_yx_top_xyi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_yx_top_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_yx_top_yxi': "2026-12-09: 297/239 against the source's 309/4",
 'xy_idx_wy_x_yx_block_iyx': "2026-12-09: 297/239 against the source's 309/4",
 'y_ptr_iy': "2026-12-09: 314/9 against the source's 309/4",
 'y_ptr_yi': "2026-12-09: 314/9 against the source's 309/4",
 'y_idx_iy': "2026-12-09: 314/9 against the source's 309/4",
 'y_idx_yi': "2026-12-09: 314/9 against the source's 309/4",
 'y_idx_yfirst_iy': "2026-12-09: 345/98 against the source's 309/4",
 'y_idx_yfirst_yi': "2026-12-09: 345/98 against the source's 309/4",
 'off_xyw_ptr': "2026-12-09: 304/281 against the source's 309/4",
 'off_xyw_idx': "2026-12-09: 304/281 against the source's 309/4",
 'off_xyw_ywx': "2026-12-09: 304/281 against the source's 309/4",
 'ptr_fn': "2026-12-09: 312/255 against the source's 309/4",
 'ptr_fn2': "2026-12-09: 307/287 against the source's 309/4",
 'row_fn': "2026-12-09: 336/174 against the source's 309/4",
 'tp_itp_tp': "2026-12-09: 309/4 against the source's 309/4",
 'tp_itp_pt': "2026-12-09: 327/52 against the source's 309/4",
 't_itp': "2026-12-09: 329/4 against the source's 309/4",
 'p_itp': "2026-12-09: 312/52 against the source's 309/4",
 'tp_ipt_tp': "2026-12-09: 309/4 against the source's 309/4",
 'tp_ipt_pt': "2026-12-09: 327/52 against the source's 309/4",
 'tp_tip_tp': "2026-12-09: 309/4 against the source's 309/4",
 'tp_tip_pt': "2026-12-09: 327/52 against the source's 309/4",
 't_tip': "2026-12-09: 329/4 against the source's 309/4",
 'tp_tpi_tp': "2026-12-09: 309/4 against the source's 309/4",
 'tp_tpi_pt': "2026-12-09: 327/52 against the source's 309/4",
 'p_tpi': "2026-12-09: 312/52 against the source's 309/4",
 'tp_pit_tp': "2026-12-09: 309/4 against the source's 309/4",
 'tp_pit_pt': "2026-12-09: 327/52 against the source's 309/4",
 'tp_pti_tp': "2026-12-09: 309/4 against the source's 309/4",
 'tp_pti_pt': "2026-12-09: 327/52 against the source's 309/4",
 'tpq_itpq': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_itqp': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_iptq': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_ipqt': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_iqtp': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_iqpt': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_tipq': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_tiqp': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_tpiq': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_tpqi': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_tqip': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_tqpi': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_pitq': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_piqt': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_ptiq': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_ptqi': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_pqit': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_pqti': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_qitp': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_qipt': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_qtip': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_qtpi': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_qpit': "2026-12-09: 321/10 against the source's 309/4",
 'tpq_qpti': "2026-12-09: 321/10 against the source's 309/4",
 'memcpy1': "2026-12-09: 264/232 against the source's 309/4",
 'memcpy1b': "2026-12-09: 264/232 against the source's 309/4",
 'dxywv': "2026-12-09: 297/239 against the source's 309/4",
 'dvxyw': "2026-12-09: 297/239 against the source's 309/4",
 'dxywv_ptr': "2026-12-09: 297/239 against the source's 309/4",
 'dvxyw_ptr': "2026-12-09: 297/239 against the source's 309/4",
 'pv': "2026-12-09: 297/239 against the source's 309/4",
 'vp': "2026-12-09: 297/239 against the source's 309/4",
 'pq': "2026-12-09: 297/239 against the source's 309/4",
 'qp': "2026-12-09: 297/239 against the source's 309/4",
 'srcpp': "2026-12-09: 423/121 against the source's 309/4",
 'srcpp_idx': "2026-12-09: 423/121 against the source's 309/4",
 'tiles_local_init': "2026-12-09: 351/19 against the source's 309/4",
 'tiles_local_stmt': "2026-12-09: 351/19 against the source's 309/4",
 'tiles_local_stmt2': "2026-12-09: 351/19 against the source's 309/4",
 'tiles_param': "2026-12-09: 309/4 against the source's 309/4",
 'tiles_param2': "2026-12-09: 309/4 against the source's 309/4",
 'block_i': "2026-12-10: 354/4 against the source's 354/4",
 'print_off_before': "2026-12-10: 356/178 against the source's 354/4",
 'register_i': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'register_all': "2026-12-10: 354/4 against the source's 354/4",
 'while_loop': "2026-12-10: 354/4 against the source's 354/4",
 'unsigned_char_tmp_index': "2026-12-10: 317/14 against the source's 354/4",
 'struct_cast': "2026-12-10: 342/14 against the source's 354/4",
 'struct_idx': "2026-12-10: 303/7 against the source's 354/4",
 'struct_bf': "2026-12-10: 342/14 against the source's 354/4",
 'y_reg': "2026-12-10: 359/9 against the source's 354/4",
 'y_muleq': "2026-12-10: 366/169 against the source's 354/4",
 'int_i': "2026-12-10: 356/7 against the source's 354/4",
 'int_w': "2026-12-10: 354/4 against the source's 354/4",
 'int_s': "2026-12-10: 356/7 against the source's 354/4",
 'int_all': "2026-12-10: 354/4 against the source's 354/4",
 'int_iw': "2026-12-10: 356/7 against the source's 354/4",
 'int_is': "2026-12-10: 354/4 against the source's 354/4",
 'u32_s': "2026-12-17: 279/240 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'u32_s_int_i': "2026-12-10: 310/240 against the source's 354/4",
 'phys': "2026-12-10: 354/4 against the source's 354/4",
 'u16_w_int_i': "2026-12-10: 368/9 against the source's 354/4",
 's16_w': "2026-12-17: 358/11 against the source's 354/4",
 'u16_w': "2026-12-17: 318/2 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'web_height': "2026-12-10: 354/4 against the source's 354/4",
 'web_fmt': "2026-12-10: 354/4 against the source's 354/4",
 'imemcpy': "2026-12-10: 294/239 against the source's 354/4",
 'imemcpy_amp': "2026-12-10: 311/281 against the source's 354/4",
 'ne': "2026-12-10: 307/240 against the source's 354/4",
 'dowhile': "2026-12-10: 259/235 against the source's 354/4",
 'dowhile_guard': "2026-12-10: 258/235 against the source's 354/4",
 'le': "2026-12-10: 359/12 against the source's 354/4",
 'for_init_decl_order': "2026-12-10: 354/4 against the source's 354/4",
 'pxy': "2026-12-10: 328/103 against the source's 354/4; fakematch",
 'px': "2026-12-10: 350/103 against the source's 354/4; fakematch",
 'py': "2026-12-10: 353/174 against the source's 354/4; fakematch",
 'ptx': "2026-12-10: 359/4 against the source's 354/4; fakematch",
 'ptile': "2026-12-10: 359/4 against the source's 354/4; fakematch",
 'pxy_after': "2026-12-10: 319/4 against the source's 354/4; fakematch",
 'no_helper': "2026-12-17: 354/4 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
              'CopyTexel source',
 'y_local': "2026-12-17: 359/9 against the source's 354/4; 2026-12-17: helper and row-local spellings on the CopyTexel "
            'source',
 'y_local_muleq': "2026-12-17: 366/169 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                  'CopyTexel source',
 'xy_locals': "2026-12-17: 310/239 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
              'CopyTexel source',
 'body_ptr_xy': "2026-12-17: 354/4 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                'CopyTexel source',
 'body_arr_xy': "2026-12-17: 354/4 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                'CopyTexel source',
 'body_ptr_yx': "2026-12-17: 378/162 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                'CopyTexel source',
 'body_src0': "2026-12-17: 354/4 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
              'CopyTexel source',
 'body_dst_add': "2026-12-17: 375/139 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                 'CopyTexel source',
 'body_dst_row': "2026-12-17: 347/297 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                 'CopyTexel source',
 'body_postinc': "2026-12-17: 349/155 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                 'CopyTexel source',
 'src_index': "2026-12-17: 354/4 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
              'CopyTexel source',
 'value_param': "2026-12-17: 359/9 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                'CopyTexel source',
 'struct_texel': "2026-12-17: 342/14 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                 'CopyTexel source',
 'addr_helper': "2026-12-17: 313/328 against the source's 354/4; 2026-12-17: helper and row-local spellings on the "
                'CopyTexel source',
 'tiles in loop': "2026-12-17: 359/9 against the source's 354/4",
 'tile pix in loop': "2026-12-17: 354/4 against the source's 354/4",
 'tile in loop': "2026-12-17: 355/4 against the source's 354/4",
 'pix in loop': "2026-12-17: 358/52 against the source's 354/4",
 'tile pix tiles in loop': "2026-12-17: 359/9 against the source's 354/4",
 'x y in loop': "2026-12-17: 310/239 against the source's 354/4",
 'src in loop': "2026-12-17: 359/9 against the source's 354/4",
 'i declared in a block around the loop': "2026-12-17: 354/4 against the source's 354/4",
 'width reused as tiles per row after size': "2026-12-17: 356/11 against the source's 354/4",
 'fresh flat x plus y times w': "2026-12-17: 354/4 against the source's 354/4",
 'fresh flat y times w plus x': "2026-12-17: 327/4 against the source's 354/4",
 'fresh flat w times y plus x': "2026-12-17: 327/4 against the source's 354/4",
 'fresh flat x plus w times y': "2026-12-17: 354/4 against the source's 354/4",
 'fresh ptr deref': "2026-12-17: 354/4 against the source's 354/4",
 'fresh countdown n': "2026-12-17: 310/240 against the source's 354/4",
 'fresh i lt size swapped': "2026-12-17: 354/4 against the source's 354/4",
 'fresh texel local u8': "2026-12-17: 359/9 against the source's 354/4",
 'height no size helper': "2026-12-17: 365/4 against the source's 354/4",
 'height no size plain': "2026-12-17: 365/4 against the source's 354/4",
 'height and size helper': "2026-12-17: 354/4 against the source's 354/4",
 'height and size plain': "2026-12-17: 354/4 against the source's 354/4",
 'height size bound wh helper': "2026-12-17: 372/5 against the source's 354/4",
 'size bound wh plain': "2026-12-17: 372/5 against the source's 354/4",
 'u16 width plain x first': "2026-12-17: 366/6 against the source's 354/4",
 'u16 width plain y first': "2026-12-17: 339/6 against the source's 354/4",
 's16 width plain x first': "2026-12-17: 366/6 against the source's 354/4",
 's16 width plain y first': "2026-12-17: 339/6 against the source's 354/4",
 'u32 width plain x first': "2026-12-17: 354/18 against the source's 354/4",
 'u32 width plain y first': "2026-12-17: 327/18 against the source's 354/4",
 'helper params src first': "2026-12-17: 354/4 against the source's 354/4",
 'x reused y pixel first no tile': "2026-12-17: 344/0 against the source's 339/0; 2026-12-17 wt3 x/y reuse sweep",
 'x tile column times 8 then pixel plus x': "2026-12-17: 306/0 against the source's 339/0; 2026-12-17 wt3 x/y reuse "
                                            'sweep',
 'x plus-equals pixel (swapped add)': "2026-12-17: 306/0 against the source's 339/0; 2026-12-17 wt3 x/y reuse sweep",
 'tile without pixel': "2026-12-17: 324/0 against the source's 339/0; 2026-12-17 wt3 x/y reuse sweep",
 'tile and pixel without reuse': "2026-12-17: 297/239 against the source's 339/0; 2026-12-17 wt3 x/y reuse sweep",
 'y first': "2026-12-17: 311/76 against the source's 339/0; 2026-12-17 wt3 x/y reuse sweep",
 'y reused with times 4 first': "2026-12-17: 319/6 against the source's 339/0; 2026-12-17 wt3 x/y reuse sweep",
 'types int int int int': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 types and declaration orders "
                          'of the new locals',
 'order tile pixel x y': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 types and declaration orders of "
                         'the new locals',
 'order pixel tile y x': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 types and declaration orders of "
                         'the new locals',
 'block decls': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 types and declaration orders of the new "
                'locals',
 'block tile pixel': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 types and declaration orders of the "
                     'new locals',
 'tiles per row local': "2026-12-17: 350/15 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'x times 8 first': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'y times 4 first': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'both scaled first': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'store x first': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'store width y': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'row pointer': "2026-12-17: 340/0 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'pixel unsigned char': "2026-12-17: 382/92 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'loop do while': "2026-12-17: 339/0 against the source's 339/0; 2026-12-17 wt3 on the tile and pixel shape",
 'y pixel first plus-equals tile row': "2026-12-17: 308/0 against the source's 296/0; 2026-12-17 wt3 on the "
                                       'texel-first x shape',
 'y scaled plus-equals': "2026-12-17: 428/6 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'y operand order': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'src postinc': "2026-12-17: 345/156 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'pixel minus tile times 32': "2026-12-17: 346/87 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                              'shape',
 'pixel i and 31': "2026-12-17: 338/139 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC no tile': "2026-12-17: 376/103 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC no pixel': "2026-12-17: 302/5 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC no tile no pixel': "2026-12-17: 376/103 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC pixel then tile': "2026-12-17: 310/50 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC pixel before x tile before y': "2026-12-17: 325/98 against the source's 296/0; 2026-12-17 wt3 on the texel-first "
                                    'x shape',
 'xC tile pixel then x2 first': "2026-12-17: 305/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                                'shape',
 'xC store x plus y times w': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC store w times y': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC width over 8 as tiles local': "2026-12-17: 348/15 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                                   'shape',
 'xC int locals': "2026-12-17: 298/3 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC int width size': "2026-12-17: 298/3 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'xC memcpy to tmp from data via texobj': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the "
                                          'texel-first x shape',
 'xC i lt width times height': "2026-12-17: 271/235 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                               'shape',
 'x one statement pixel first': "2026-12-17: 372/98 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                                'shape',
 'x one statement tile first': "2026-12-17: 372/98 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                               'shape',
 'y one statement pixel first': "2026-12-17: 324/5 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                                'shape',
 'y one statement tile first': "2026-12-17: 324/5 against the source's 296/0; 2026-12-17 wt3 on the texel-first x "
                               'shape',
 'y pixel first then plus-equals unscaled': "2026-12-17: 428/6 against the source's 296/0; 2026-12-17 wt3 on the "
                                            'texel-first x shape',
 'x plus-equals shift': "2026-12-17: 296/0 against the source's 296/0; 2026-12-17 wt3 on the texel-first x shape",
 'row first then column by subtraction': "2026-12-17: 322/6 against the source's 296/0",
 'row first then column by subtraction y4 first': "2026-12-17: 322/6 against the source's 296/0",
 'row first modulo kept': "2026-12-17: 322/0 against the source's 296/0",
 'column by subtraction x first': "2026-12-17: 332/11 against the source's 296/0",
 'row first subtraction tile reused': "2026-12-17: 322/6 against the source's 296/0",
 'row first modulo tile reused': "2026-12-17: 323/0 against the source's 296/0",
 'y first x after': "2026-12-17: 339/83 against the source's 296/0",
 'i lt size store via index local': "2026-12-17: 296/16 against the source's 296/0",
 'index helper init decls': "2026-12-17: 435/27 against the source's 296/0",
 'index helper stmt decls': "2026-12-17: 435/27 against the source's 296/0",
 'index helper with offset local': "2026-12-17: 435/27 against the source's 296/0",
 'copy helper two statement': "2026-12-17: 320/0 against the source's 296/0"}
