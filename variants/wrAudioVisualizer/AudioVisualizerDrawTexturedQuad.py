# Spellings tried on wrAudioVisualizer:AudioVisualizerDrawTexturedQuad, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'init_first_same': [('    leftU = rightU = uvs[first][0];\n'
                      '    leftV = rightV = uvs[first][1];\n'
                      '    leftX = rightX = quad[first][0];\n',
                      ''),
                     ('    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n',
                      '    leftU = rightU = uvs[first][0];\n'
                      '    leftV = rightV = uvs[first][1];\n'
                      '    leftX = rightX = quad[first][0];\n'
                      '    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n')],
 'init_mid_same': [('    leftU = rightU = uvs[first][0];\n'
                    '    leftV = rightV = uvs[first][1];\n'
                    '    leftX = rightX = quad[first][0];\n',
                    ''),
                   ('    {\n        s32 leftDX',
                    '    leftU = rightU = uvs[first][0];\n'
                    '    leftV = rightV = uvs[first][1];\n'
                    '    leftX = rightX = quad[first][0];\n'
                    '    {\n'
                    '        s32 leftDX')],
 'swapLR': [('    left = (first + 1) & 3;\n    right = (first - 1) & 3;\n',
             '    right = (first - 1) & 3;\n    left = (first + 1) & 3;\n')],
 'swapH': [('    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n'
            '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n',
            '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n'
            '    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n')],
 'both': [('    left = (first + 1) & 3;\n    right = (first - 1) & 3;\n',
           '    right = (first - 1) & 3;\n    left = (first + 1) & 3;\n'),
          ('    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n'
           '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n',
           '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n'
           '    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n')],
 'interleave': [('    left = (first + 1) & 3;\n'
                 '    right = (first - 1) & 3;\n'
                 '    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n'
                 '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n',
                 '    left = (first + 1) & 3;\n'
                 '    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n'
                 '    right = (first - 1) & 3;\n'
                 '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n')],
 'interleave2': [('    left = (first + 1) & 3;\n'
                  '    right = (first - 1) & 3;\n'
                  '    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n'
                  '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n',
                  '    right = (first - 1) & 3;\n'
                  '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n'
                  '    left = (first + 1) & 3;\n'
                  '    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n')],
 'by side left XUV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n')],
 'by comp left XUV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n')],
 'by side right XUV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n')],
 'by comp right XUV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n')],
 'by side left XVU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n')],
 'by comp left XVU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n')],
 'by side right XVU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n')],
 'by comp right XVU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n')],
 'by side left UXV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n')],
 'by comp left UXV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n')],
 'by side right UXV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n')],
 'by comp right UXV': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n')],
 'by side left UVX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n')],
 'by comp left UVX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n')],
 'by side right UVX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n')],
 'by comp right UVX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n')],
 'by side left VXU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n')],
 'by comp left VXU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n')],
 'by side right VXU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n')],
 'by comp right VXU': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n')],
 'by side left VUX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n')],
 'by comp left VUX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n')],
 'by side right VUX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n')],
 'by comp right VUX': [('        s32 leftDX = quad[left][0] - quad[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                        '        s32 rightDV = uvs[right][1] - uvs[first][1];\n'
                        '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                        '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                        '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                        '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                        '        s32 leftDX = quad[left][0] - quad[first][0];\n')],
 'y top': [('    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n'
            '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n',
            '    y = quad[first][1];\n'
            '    leftHeight = (quad[left][1] - y) >> 14;\n'
            '    rightHeight = (quad[right][1] - y) >> 14;\n'),
           ('    y = quad[first][1] >> 14;\n', '    y >>= 14;\n')],
 'y top2': [('    leftHeight = (quad[left][1] - quad[first][1]) >> 14;\n'
             '    rightHeight = (quad[right][1] - quad[first][1]) >> 14;\n',
             '    y = quad[first][1];\n'
             '    leftHeight = (quad[left][1] - y) >> 14;\n'
             '    rightHeight = (quad[right][1] - y) >> 14;\n'),
            ('    y = quad[first][1] >> 14;\n', '    y = y >> 14;\n')],
 'deref': [('quad[left][0] - quad[first][0];\n        s32 rightDX',
            '*quad[left] - *quad[first];\n        s32 rightDX')],
 'plus3': [('    left = (first + 1) & 3;\n    right = (first - 1) & 3;\n',
            '    left = (first + 1) & 3;\n    right = (first + 3) & 3;\n')],
 'plus3_rf': [('    left = (first + 1) & 3;\n    right = (first - 1) & 3;\n',
               '    right = (first + 3) & 3;\n    left = (first + 1) & 3;\n')],
 'minus_neg': [('s32 leftDX = quad[left][0] - quad[first][0];', 's32 leftDX = -(quad[first][0] - quad[left][0]);')],
 'decl_top': [('    {\n'
               '        s32 leftDX = quad[left][0] - quad[first][0];\n'
               '        s32 rightDX = quad[right][0] - quad[first][0];\n'
               '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
               '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
               '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
               '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
               '    {\n'
               '        leftDX = quad[left][0] - quad[first][0];\n'
               '        rightDX = quad[right][0] - quad[first][0];\n'
               '        leftDU = uvs[left][0] - uvs[first][0];\n'
               '        leftDV = uvs[left][1] - uvs[first][1];\n'
               '        rightDU = uvs[right][0] - uvs[first][0];\n'
               '        rightDV = uvs[right][1] - uvs[first][1];\n'),
              ('    s32 minY = quad[0][1];\n',
               '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n    s32 minY = quad[0][1];\n')],
 'decl_after_first': [('    {\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '    {\n'
                       '        leftDX = quad[left][0] - quad[first][0];\n'
                       '        rightDX = quad[right][0] - quad[first][0];\n'
                       '        leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                      ('    int i;\n', '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n    int i;\n')],
 'decl_before_left': [('    {\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '    {\n'
                       '        leftDX = quad[left][0] - quad[first][0];\n'
                       '        rightDX = quad[right][0] - quad[first][0];\n'
                       '        leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                      ('    s32 left;\n',
                       '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n    s32 left;\n')],
 'decl_before_lh': [('    {\n'
                     '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                     '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                     '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                     '    {\n'
                     '        leftDX = quad[left][0] - quad[first][0];\n'
                     '        rightDX = quad[right][0] - quad[first][0];\n'
                     '        leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                    ('    int leftHeight;\n',
                     '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n    int leftHeight;\n')],
 'decl_before_lu': [('    {\n'
                     '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                     '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                     '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                     '    {\n'
                     '        leftDX = quad[left][0] - quad[first][0];\n'
                     '        rightDX = quad[right][0] - quad[first][0];\n'
                     '        leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                    ('    s32 leftU, leftV, stepLeftU, stepLeftV;\n',
                     '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n'
                     '    s32 leftU, leftV, stepLeftU, stepLeftV;\n')],
 'decl_before_ru': [('    {\n'
                     '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                     '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                     '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                     '    {\n'
                     '        leftDX = quad[left][0] - quad[first][0];\n'
                     '        rightDX = quad[right][0] - quad[first][0];\n'
                     '        leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                    ('    s32 rightU, rightV, stepRightU, stepRightV;\n',
                     '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n'
                     '    s32 rightU, rightV, stepRightU, stepRightV;\n')],
 'decl_before_lx': [('    {\n'
                     '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                     '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                     '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                     '    {\n'
                     '        leftDX = quad[left][0] - quad[first][0];\n'
                     '        rightDX = quad[right][0] - quad[first][0];\n'
                     '        leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                    ('    s32 leftX, stepLeftX, rightX, stepRightX;\n',
                     '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n'
                     '    s32 leftX, stepLeftX, rightX, stepRightX;\n')],
 'decl_before_y': [('    {\n'
                    '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                    '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                    '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                    '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                    '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                    '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                    '    {\n'
                    '        leftDX = quad[left][0] - quad[first][0];\n'
                    '        rightDX = quad[right][0] - quad[first][0];\n'
                    '        leftDU = uvs[left][0] - uvs[first][0];\n'
                    '        leftDV = uvs[left][1] - uvs[first][1];\n'
                    '        rightDU = uvs[right][0] - uvs[first][0];\n'
                    '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                   ('    s32 y;\n', '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n    s32 y;\n')],
 'decl_before_dx': [('    {\n'
                     '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                     '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                     '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                     '    {\n'
                     '        leftDX = quad[left][0] - quad[first][0];\n'
                     '        rightDX = quad[right][0] - quad[first][0];\n'
                     '        leftDU = uvs[left][0] - uvs[first][0];\n'
                     '        leftDV = uvs[left][1] - uvs[first][1];\n'
                     '        rightDU = uvs[right][0] - uvs[first][0];\n'
                     '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                    ('    s32 dx, du, dv;\n',
                     '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n    s32 dx, du, dv;\n')],
 'decl_before_prev': [('    {\n'
                       '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                       '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                       '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                       '    {\n'
                       '        leftDX = quad[left][0] - quad[first][0];\n'
                       '        rightDX = quad[right][0] - quad[first][0];\n'
                       '        leftDU = uvs[left][0] - uvs[first][0];\n'
                       '        leftDV = uvs[left][1] - uvs[first][1];\n'
                       '        rightDU = uvs[right][0] - uvs[first][0];\n'
                       '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                      ('    s32 prev;\n',
                       '    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n    s32 prev;\n')],
 'decl_after_prev': [('    {\n'
                      '        s32 leftDX = quad[left][0] - quad[first][0];\n'
                      '        s32 rightDX = quad[right][0] - quad[first][0];\n'
                      '        s32 leftDU = uvs[left][0] - uvs[first][0];\n'
                      '        s32 leftDV = uvs[left][1] - uvs[first][1];\n'
                      '        s32 rightDU = uvs[right][0] - uvs[first][0];\n'
                      '        s32 rightDV = uvs[right][1] - uvs[first][1];\n',
                      '    {\n'
                      '        leftDX = quad[left][0] - quad[first][0];\n'
                      '        rightDX = quad[right][0] - quad[first][0];\n'
                      '        leftDU = uvs[left][0] - uvs[first][0];\n'
                      '        leftDV = uvs[left][1] - uvs[first][1];\n'
                      '        rightDU = uvs[right][0] - uvs[first][0];\n'
                      '        rightDV = uvs[right][1] - uvs[first][1];\n'),
                     ('    s32 prev;\n',
                      '    s32 prev;\n    s32 leftDX, rightDX, leftDU, leftDV, rightDU, rightDV;\n')]}

TRIED = {'init_first_same': "2026-12-04: 85/34 against the source's 6/0; seeded from an earlier agent's scratch file",
 'init_mid_same': "2026-12-04: 89/33 against the source's 6/0; seeded from an earlier agent's scratch file",
 'swapLR': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'swapH': "2026-12-04: 54/28 against the source's 6/0; seeded from an earlier agent's scratch file",
 'both': "2026-12-04: 54/26 against the source's 6/0; seeded from an earlier agent's scratch file",
 'interleave': "2026-12-04: 106/22 against the source's 6/0; seeded from an earlier agent's scratch file",
 'interleave2': "2026-12-04: 54/26 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side left XUV': "2026-12-04: 15/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp left XUV': "2026-12-04: 7/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side right XUV': "2026-12-04: 41/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp right XUV': "2026-12-04: 41/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side left XVU': "2026-12-04: 12/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp left XVU': "2026-12-04: 19/4 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side right XVU': "2026-12-04: 41/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp right XVU': "2026-12-04: 41/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side left UXV': "2026-12-04: 22/4 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp left UXV': "2026-12-04: 20/3 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side right UXV': "2026-12-04: 51/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp right UXV': "2026-12-04: 55/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side left UVX': "2026-12-04: 21/3 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp left UVX': "2026-12-04: 25/4 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side right UVX': "2026-12-04: 54/15 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp right UVX': "2026-12-04: 57/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side left VXU': "2026-12-04: 20/5 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp left VXU': "2026-12-04: 20/5 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side right VXU': "2026-12-04: 47/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp right VXU': "2026-12-04: 44/13 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side left VUX': "2026-12-04: 25/5 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp left VUX': "2026-12-04: 23/5 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by side right VUX': "2026-12-04: 53/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'by comp right VUX': "2026-12-04: 58/17 against the source's 6/0; seeded from an earlier agent's scratch file",
 'y top': "2026-12-04: 73/18 against the source's 6/0; seeded from an earlier agent's scratch file",
 'y top2': "2026-12-04: 73/18 against the source's 6/0; seeded from an earlier agent's scratch file",
 'deref': "2026-12-04: 6/0 against the source's 6/0; seeded from an earlier agent's scratch file",
 'plus3': "2026-12-04: 7/1 against the source's 6/0; seeded from an earlier agent's scratch file",
 'plus3_rf': "2026-12-04: 7/1 against the source's 6/0; seeded from an earlier agent's scratch file",
 'minus_neg': "2026-12-04: 37/22 against the source's 6/0; seeded from an earlier agent's scratch file",
 'decl_top': "2026-12-04: 6/0 against the source's 6/0",
 'decl_after_first': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_left': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_lh': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_lu': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_ru': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_lx': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_y': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_dx': "2026-12-04: 6/0 against the source's 6/0",
 'decl_before_prev': "2026-12-04: 6/0 against the source's 6/0",
 'decl_after_prev': "2026-12-04: 6/0 against the source's 6/0"}
