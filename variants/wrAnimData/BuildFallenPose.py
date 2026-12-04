# Spellings tried on wrAnimData:BuildFallenPose, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'after_anim': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'after_anim_js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                    '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                    '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'after_anim_js3': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                     '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n'
                     '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'after_calls': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'),
                 ('&slot->bones[BONE_HANDLEBAR]);\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x',
                  '&slot->bones[BONE_HANDLEBAR]);\n'
                  '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                  '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x')],
 'before_loop': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'),
                 ('\n    // The joints fall; those very high up bounce down\n',
                  '\n'
                  '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                  '    // The joints fall; those very high up bounce down\n')],
 'before_neck': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'),
                 ('\n    // The neck and the shoulders\n',
                  '\n    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    // The neck and the shoulders\n')],
 'nolocal_js': [('    s32 skeleton;\n    int i;\n', '    int i;\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n', ''),
                ('void BuildFallenPose(s32 playerId, PoseSlot* slot) {',
                 '#undef DIMS\n'
                 '#define DIMS RiderSkeletonDims.dims[jetSki->e00_riderOrSkeletonIndexMaybe]\n'
                 'void BuildFallenPose(s32 playerId, PoseSlot* slot) {')],
 'nolocal_JS': [('    s32 skeleton;\n    int i;\n', '    int i;\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n', ''),
                ('void BuildFallenPose(s32 playerId, PoseSlot* slot) {',
                 '#undef DIMS\n'
                 '#define DIMS RiderSkeletonDims.dims[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe]\n'
                 'void BuildFallenPose(s32 playerId, PoseSlot* slot) {')],
 'nolocal_js_animJS': [('    s32 skeleton;\n    int i;\n', '    int i;\n'),
                       ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n', ''),
                       ('void BuildFallenPose(s32 playerId, PoseSlot* slot) {',
                        '#undef DIMS\n'
                        '#define DIMS RiderSkeletonDims.dims[jetSki->e00_riderOrSkeletonIndexMaybe]\n'
                        'void BuildFallenPose(s32 playerId, PoseSlot* slot) {'),
                       ('RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1]',
                        'RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1]')],
 'negadd': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    dx = -jetSki->position.x + jetSki->riderJoints[JOINT_PELVIS].pos.x;\n')],
 'negsub': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    dx = -(jetSki->position.x - jetSki->riderJoints[JOINT_PELVIS].pos.x);\n')],
 'JSpos': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
            '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - JetSkis[playerId].position.x;\n')],
 'JSpelv': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    dx = JetSkis[playerId].riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n')],
 'dbl': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
          '    dx = (f64)jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n')],
 'i_web': [('    s32 skeleton;\n    int i;\n', '    int i;\n'),
           ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
            '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
            '    i = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[i][1];\n'),
           ('void BuildFallenPose(s32 playerId, PoseSlot* slot) {',
            '#undef DIMS\n'
            '#define DIMS RiderSkeletonDims.dims[i]\n'
            'void BuildFallenPose(s32 playerId, PoseSlot* slot) {')],
 'i_web2': [('    s32 skeleton;\n    int i;\n', '    int i;\n'),
            ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
             '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
             '    i = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
             '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'),
            ('void BuildFallenPose(s32 playerId, PoseSlot* slot) {',
             '#undef DIMS\n'
             '#define DIMS RiderSkeletonDims.dims[i]\n'
             'void BuildFallenPose(s32 playerId, PoseSlot* slot) {')],
 'pid_web': [('    s32 skeleton;\n    int i;\n', '    int i;\n'),
             ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
              '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
              '    playerId = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
              '    anim = RiderAnimSets[playerId][1];\n'),
             ('void BuildFallenPose(s32 playerId, PoseSlot* slot) {',
              '#undef DIMS\n'
              '#define DIMS RiderSkeletonDims.dims[playerId]\n'
              'void BuildFallenPose(s32 playerId, PoseSlot* slot) {')],
 'pid_web2': [('    s32 skeleton;\n    int i;\n', '    int i;\n'),
              ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
               '    playerId = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'),
              ('void BuildFallenPose(s32 playerId, PoseSlot* slot) {',
               '#undef DIMS\n'
               '#define DIMS RiderSkeletonDims.dims[playerId]\n'
               'void BuildFallenPose(s32 playerId, PoseSlot* slot) {')],
 'skel_dead_first': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                      '    skeleton = playerId;\n'
                      '    jetSki = &JetSkis[skeleton];\n'
                      '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'noanim_skel': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
                 ('jetSki, anim->tracks[BONE_JETSKI]', 'jetSki, RiderAnimSets[skeleton][1]->tracks[BONE_JETSKI]'),
                 ('jetSki, anim->tracks[BONE_STEERING_COLUMN]',
                  'jetSki, RiderAnimSets[skeleton][1]->tracks[BONE_STEERING_COLUMN]'),
                 ('jetSki, anim->tracks[BONE_HANDLEBAR]',
                  'jetSki, RiderAnimSets[skeleton][1]->tracks[BONE_HANDLEBAR]')],
 'noanim_js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
               ('jetSki, anim->tracks[BONE_JETSKI]',
                'jetSki, RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1]->tracks[BONE_JETSKI]'),
               ('jetSki, anim->tracks[BONE_STEERING_COLUMN]',
                'jetSki, RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1]->tracks[BONE_STEERING_COLUMN]'),
               ('jetSki, anim->tracks[BONE_HANDLEBAR]',
                'jetSki, RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1]->tracks[BONE_HANDLEBAR]')],
 'js_js_jsa': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    jetSki = &JetSkis[playerId];\n'
                '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'js_JS_jsa': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    jetSki = &JetSkis[playerId];\n'
                '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n')],
 'js_pJS_jsa': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'js_pJS_jas': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'js_sk_jsa': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    jetSki = &JetSkis[playerId];\n'
                '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[skeleton][1];\n')],
 'JS_js_sja': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    jetSki = &JetSkis[playerId];\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'JS_JS_jsa': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n')],
 'JS_JS_sja': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    jetSki = &JetSkis[playerId];\n'
                '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n')],
 'JS_JS_jas': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    jetSki = &JetSkis[playerId];\n'
                '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'JS_pJS_jsa': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'JS_pJS_sja': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'JS_pJS_jas': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'JS_sk_jsa': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[skeleton][1];\n')],
 'JS_sk_sja': [('    jetSki = &JetSkis[playerId];\n'
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    jetSki = &JetSkis[playerId];\n'
                '    anim = RiderAnimSets[skeleton][1];\n')],
 'pJS_js_jsa': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'pJS_js_sja': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'pJS_js_jas': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n')],
 'pJS_JS_jsa': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n')],
 'pJS_JS_sja': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n')],
 'pJS_JS_jas': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n')],
 'pJS_pJS_jsa': [('    jetSki = &JetSkis[playerId];\n'
                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    jetSki = &JetSkis[playerId];\n'
                  '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'pJS_pJS_sja': [('    jetSki = &JetSkis[playerId];\n'
                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                  '    jetSki = &JetSkis[playerId];\n'
                  '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n')],
 'pJS_pJS_jas': [('    jetSki = &JetSkis[playerId];\n'
                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    jetSki = &JetSkis[playerId];\n'
                  '    anim = RiderAnimSets[(&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe][1];\n'
                  '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n')],
 'pJS_sk_jsa': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[skeleton][1];\n')],
 'pJS_sk_sja': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = (&JetSkis[playerId])->e00_riderOrSkeletonIndexMaybe;\n'
                 '    jetSki = &JetSkis[playerId];\n'
                 '    anim = RiderAnimSets[skeleton][1];\n')]}

TRIED = {'after_anim': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'after_anim_js': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'after_anim_js3': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'after_calls': "2026-12-04: 10/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'before_loop': "2026-12-04: 16/7 against the source's 150/2; seeded from an earlier agent's scratch file",
 'before_neck': "2026-12-04: 10/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'nolocal_js': "2026-12-04: 228/193 against the source's 150/2; seeded from an earlier agent's scratch file",
 'nolocal_JS': "2026-12-04: 931/207 against the source's 150/2; seeded from an earlier agent's scratch file",
 'nolocal_js_animJS': "2026-12-04: 228/193 against the source's 150/2; seeded from an earlier agent's scratch file",
 'negadd': "2026-12-04: 160/7 against the source's 150/2; seeded from an earlier agent's scratch file",
 'negsub': "2026-12-04: 163/7 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JSpos': "2026-12-04: 150/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JSpelv': "2026-12-04: 150/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'dbl': "2026-12-04: 163/9 against the source's 150/2; seeded from an earlier agent's scratch file",
 'i_web': "2026-12-04: 702/5 against the source's 150/2; seeded from an earlier agent's scratch file",
 'i_web2': "2026-12-04: 156/5 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pid_web': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pid_web2': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'skel_dead_first': "2026-12-04: 150/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'noanim_skel': "2026-12-04: 158/14 against the source's 150/2; seeded from an earlier agent's scratch file",
 'noanim_js': "2026-12-04: 709/19 against the source's 150/2; seeded from an earlier agent's scratch file",
 'js_js_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'js_JS_jsa': "2026-12-04: 150/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'js_pJS_jsa': "2026-12-04: 150/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'js_pJS_jas': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'js_sk_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_js_sja': "2026-12-04: 153/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_JS_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_JS_sja': "2026-12-04: 698/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_JS_jas': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_pJS_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_pJS_sja': "2026-12-04: 698/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_pJS_jas': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_sk_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'JS_sk_sja': "2026-12-04: 698/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_js_jsa': "2026-12-04: 150/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_js_sja': "2026-12-04: 153/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_js_jas': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_JS_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_JS_sja': "2026-12-04: 698/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_JS_jas': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_pJS_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_pJS_sja': "2026-12-04: 698/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_pJS_jas': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_sk_jsa': "2026-12-04: 696/2 against the source's 150/2; seeded from an earlier agent's scratch file",
 'pJS_sk_sja': "2026-12-04: 698/3 against the source's 150/2; seeded from an earlier agent's scratch file"}
