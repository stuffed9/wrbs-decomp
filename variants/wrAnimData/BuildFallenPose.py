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
                 '    anim = RiderAnimSets[skeleton][1];\n')],
 'anim_js_sk': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'anim_sk_js': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    jetSki = &JetSkis[playerId];\n')],
 'sk_anim_js': [('    jetSki = &JetSkis[playerId];\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    jetSki = &JetSkis[playerId];\n')],
 'sk_anim_js_b': [('    jetSki = &JetSkis[playerId];\n'
                   '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                   '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                   '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                   '    anim = RiderAnimSets[skeleton][1];\n'
                   '    jetSki = &JetSkis[playerId];\n')],
 'anim_js_sk_JS': [('    jetSki = &JetSkis[playerId];\n'
                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                    '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                    '    anim = RiderAnimSets[JetSkis[playerId].e00_riderOrSkeletonIndexMaybe][1];\n'
                    '    jetSki = &JetSkis[playerId];\n'
                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'dx_minuseq': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                 '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x;\n    dx -= jetSki->position.x;\n')],
 'all_minuseq': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
                  '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
                  '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
                  '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                  '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                  '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'
                  '    dx -= jetSki->position.x;\n'
                  '    dy -= jetSki->position.y;\n'
                  '    dz -= jetSki->position.z;\n')],
 'all_minuseq_inter': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
                        '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
                        '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
                        '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                        '    dx -= jetSki->position.x;\n'
                        '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y;\n'
                        '    dy -= jetSki->position.y;\n'
                        '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z;\n'
                        '    dz -= jetSki->position.z;\n')],
 'pos_first_neg': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
                    '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
                    '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
                    '    dx = jetSki->position.x;\n'
                    '    dy = jetSki->position.y;\n'
                    '    dz = jetSki->position.z;\n'
                    '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n'
                    '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - dy;\n'
                    '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - dz;\n')],
 'sum_t': [('    t = sqrt(dx * dx + dy * dy + dz * dz);\n',
            '    t = dx * dx + dy * dy + dz * dz;\n    t = sqrt(t);\n')],
 'sqrtf': [('    t = sqrt(dx * dx + dy * dy + dz * dz);\n', '    t = sqrtf(dx * dx + dy * dy + dz * dz);\n')],
 'register skeleton': [('    s32 skeleton;\n    int i;\n    f32 dx;',
                        '    register s32 skeleton;\n    int i;\n    f32 dx;')],
 'register skeleton, one read': [('    s32 skeleton;\n    int i;\n    f32 dx;',
                                  '    register s32 skeleton;\n    int i;\n    f32 dx;'),
                                 ('    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                                  '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]',
                                  '    anim = RiderAnimSets[skeleton][1];\n'
                                  '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]')],
 'register jetSki': [('    JetSki* jetSki;\n    RiderJoint* joint;\n    s32 skeleton;\n    int i;\n    f32 dx;',
                      '    register JetSki* jetSki;\n'
                      '    RiderJoint* joint;\n'
                      '    s32 skeleton;\n'
                      '    int i;\n'
                      '    f32 dx;')],
 'loop': [('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, &slot->bones[BONE_JETSKI]);\n'
           '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
           '&slot->bones[BONE_STEERING_COLUMN]);\n'
           '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
           '&slot->bones[BONE_HANDLEBAR]);\n',
           '    for (i = BONE_JETSKI; i >= BONE_HANDLEBAR; i--) {\n'
           '        JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[i]->frames, &slot->bones[i]);\n'
           '    }\n')],
 'loop_plain': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[skeleton][1];\n'),
                ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                 '&slot->bones[BONE_JETSKI]);\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                 '&slot->bones[BONE_STEERING_COLUMN]);\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                 '&slot->bones[BONE_HANDLEBAR]);\n',
                 '    for (i = BONE_JETSKI; i >= BONE_HANDLEBAR; i--) {\n'
                 '        JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[i]->frames, &slot->bones[i]);\n'
                 '    }\n')],
 'loop_lookup_plain': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                        '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'),
                       ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                        '&slot->bones[BONE_JETSKI]);\n'
                        '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                        '&slot->bones[BONE_STEERING_COLUMN]);\n'
                        '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                        '&slot->bones[BONE_HANDLEBAR]);\n',
                        '    for (i = BONE_JETSKI; i >= BONE_HANDLEBAR; i--) {\n'
                        '        JetSkiLocalToWorldForAnimation(jetSki, RiderAnimSets[skeleton][1]->tracks[i]->frames, '
                        '&slot->bones[i]);\n'
                        '    }\n')],
 'loop_lookup_js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                     '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
                    ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                     '&slot->bones[BONE_JETSKI]);\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                     '&slot->bones[BONE_STEERING_COLUMN]);\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                     '&slot->bones[BONE_HANDLEBAR]);\n',
                     '    for (i = BONE_JETSKI; i >= BONE_HANDLEBAR; i--) {\n'
                     '        JetSkiLocalToWorldForAnimation(jetSki, RiderAnimSets[skeleton][1]->tracks[i]->frames, '
                     '&slot->bones[i]);\n'
                     '    }\n')],
 'loop_up': [('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
              '&slot->bones[BONE_JETSKI]);\n'
              '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
              '&slot->bones[BONE_STEERING_COLUMN]);\n'
              '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
              '&slot->bones[BONE_HANDLEBAR]);\n',
              '    for (i = BONE_HANDLEBAR; i <= BONE_JETSKI; i++) {\n'
              '        JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[i]->frames, &slot->bones[i]);\n'
              '    }\n')],
 'iloop': [('    for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {\n',
            '    for (i = JOINT_RIGHT_TOE; i >= 0; i--) {\n        joint = &jetSki->riderJoints[i];\n')],
 'iloop_i_lookup': [('    for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) '
                     '{\n',
                     '    for (i = JOINT_RIGHT_TOE; i >= 0; i--) {\n        joint = &jetSki->riderJoints[i];\n'),
                    ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                     '    i = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                     '    anim = RiderAnimSets[i][1];\n'
                     '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'iloop_i_lookup2': [('    for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) '
                      '{\n',
                      '    for (i = JOINT_RIGHT_TOE; i >= 0; i--) {\n        joint = &jetSki->riderJoints[i];\n'),
                     ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                      '    i = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[i][1];\n'
                      '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'iloop_plain': [('    for (joint = &jetSki->riderJoints[JOINT_RIGHT_TOE]; joint >= jetSki->riderJoints; joint--) {\n',
                  '    for (i = JOINT_RIGHT_TOE; i >= 0; i--) {\n        joint = &jetSki->riderJoints[i];\n'),
                 ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[skeleton][1];\n')],
 'track': [('    RiderJoint* joint;\n', '    RiderJoint* joint;\n    AnimTrack* track;\n'),
           ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
            '&slot->bones[BONE_JETSKI]);\n'
            '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
            '&slot->bones[BONE_STEERING_COLUMN]);\n'
            '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
            '&slot->bones[BONE_HANDLEBAR]);\n',
            '    track = anim->tracks[BONE_JETSKI];\n'
            '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_JETSKI]);\n'
            '    track = anim->tracks[BONE_STEERING_COLUMN];\n'
            '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_STEERING_COLUMN]);\n'
            '    track = anim->tracks[BONE_HANDLEBAR];\n'
            '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_HANDLEBAR]);\n')],
 'skfirst': [('    AnimData* anim;\n    JetSki* jetSki;\n    RiderJoint* joint;\n    s32 skeleton;\n',
              '    s32 skeleton;\n    AnimData* anim;\n    JetSki* jetSki;\n    RiderJoint* joint;\n')],
 'skfirst_track': [('    AnimData* anim;\n    JetSki* jetSki;\n    RiderJoint* joint;\n    s32 skeleton;\n',
                    '    s32 skeleton;\n    AnimData* anim;\n    JetSki* jetSki;\n    RiderJoint* joint;\n'),
                   ('    RiderJoint* joint;\n', '    RiderJoint* joint;\n    AnimTrack* track;\n'),
                   ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                    '&slot->bones[BONE_JETSKI]);\n'
                    '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                    '&slot->bones[BONE_STEERING_COLUMN]);\n'
                    '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                    '&slot->bones[BONE_HANDLEBAR]);\n',
                    '    track = anim->tracks[BONE_JETSKI];\n'
                    '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_JETSKI]);\n'
                    '    track = anim->tracks[BONE_STEERING_COLUMN];\n'
                    '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_STEERING_COLUMN]);\n'
                    '    track = anim->tracks[BONE_HANDLEBAR];\n'
                    '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_HANDLEBAR]);\n')],
 'skfirst_track2': [('    AnimData* anim;\n    JetSki* jetSki;\n    RiderJoint* joint;\n    s32 skeleton;\n',
                     '    s32 skeleton;\n    AnimData* anim;\n    JetSki* jetSki;\n    RiderJoint* joint;\n'),
                    ('    s32 skeleton;\n    AnimData* anim;\n',
                     '    s32 skeleton;\n    AnimTrack* track;\n    AnimData* anim;\n'),
                    ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                     '&slot->bones[BONE_JETSKI]);\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                     '&slot->bones[BONE_STEERING_COLUMN]);\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                     '&slot->bones[BONE_HANDLEBAR]);\n',
                     '    track = anim->tracks[BONE_JETSKI];\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_JETSKI]);\n'
                     '    track = anim->tracks[BONE_STEERING_COLUMN];\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_STEERING_COLUMN]);\n'
                     '    track = anim->tracks[BONE_HANDLEBAR];\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_HANDLEBAR]);\n')],
 'cur_a0': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
             '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
             '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
             '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'),
            ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
             '&slot->bones[BONE_HANDLEBAR]);\n',
             '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
             '&slot->bones[BONE_HANDLEBAR]);\n'
             '    anim = RiderAnimSets[skeleton][0];\n')],
 'cur_a0js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
               '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'),
              ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
               '&slot->bones[BONE_HANDLEBAR]);\n',
               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
               '&slot->bones[BONE_HANDLEBAR]);\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][0];\n')],
 'js_a0': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
            '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
            '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
            '    anim = RiderAnimSets[skeleton][1];\n'),
           ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
            '&slot->bones[BONE_HANDLEBAR]);\n',
            '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
            '&slot->bones[BONE_HANDLEBAR]);\n'
            '    anim = RiderAnimSets[skeleton][0];\n')],
 'js_a0js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
              '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
              '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
              '    anim = RiderAnimSets[skeleton][1];\n'),
             ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
              '&slot->bones[BONE_HANDLEBAR]);\n',
              '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
              '&slot->bones[BONE_HANDLEBAR]);\n'
              '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][0];\n')],
 'plain_a0': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
               '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[skeleton][1];\n'),
              ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
               '&slot->bones[BONE_HANDLEBAR]);\n',
               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
               '&slot->bones[BONE_HANDLEBAR]);\n'
               '    anim = RiderAnimSets[skeleton][0];\n')],
 'plain_a0js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[skeleton][1];\n'),
                ('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                 '&slot->bones[BONE_HANDLEBAR]);\n',
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                 '&slot->bones[BONE_HANDLEBAR]);\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][0];\n')],
 'inl1_js': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
              'static inline AnimData* GetRiderAnim(s32 skeleton, s32 i) {\n'
              '    return RiderAnimSets[skeleton][i];\n'
              '}\n'
              '\n'
              '// fabricated: puts the joint at len from its parent, in the same direction\n'),
             ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
              '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
              '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
              '    anim = GetRiderAnim(jetSki->e00_riderOrSkeletonIndexMaybe, 1);\n')],
 'inl1_sk': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
              'static inline AnimData* GetRiderAnim(s32 skeleton, s32 i) {\n'
              '    return RiderAnimSets[skeleton][i];\n'
              '}\n'
              '\n'
              '// fabricated: puts the joint at len from its parent, in the same direction\n'),
             ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
              '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
              '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = GetRiderAnim(skeleton, 1);\n')],
 'inl1_skJS': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
                'static inline AnimData* GetRiderAnim(s32 skeleton, s32 i) {\n'
                '    return RiderAnimSets[skeleton][i];\n'
                '}\n'
                '\n'
                '// fabricated: puts the joint at len from its parent, in the same direction\n'),
               ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = GetRiderAnim(skeleton, 1);\n')],
 'inl1_first': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
                 'static inline AnimData* GetRiderAnim(s32 skeleton, s32 i) {\n'
                 '    return RiderAnimSets[skeleton][i];\n'
                 '}\n'
                 '\n'
                 '// fabricated: puts the joint at len from its parent, in the same direction\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    anim = GetRiderAnim(jetSki->e00_riderOrSkeletonIndexMaybe, 1);\n'
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'inl1_firstJS': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
                   'static inline AnimData* GetRiderAnim(s32 skeleton, s32 i) {\n'
                   '    return RiderAnimSets[skeleton][i];\n'
                   '}\n'
                   '\n'
                   '// fabricated: puts the joint at len from its parent, in the same direction\n'),
                  ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                   '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                   '    anim = GetRiderAnim(JetSkis[playerId].e00_riderOrSkeletonIndexMaybe, 1);\n'
                   '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'inl2': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
           'static inline AnimData* GetJetSkiAnim(JetSki* jetSki, s32 i) {\n'
           '    return RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][i];\n'
           '}\n'
           '\n'
           '// fabricated: puts the joint at len from its parent, in the same direction\n'),
          ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
           '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
           '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n    anim = GetJetSkiAnim(jetSki, 1);\n')],
 'inl2_first': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
                 'static inline AnimData* GetJetSkiAnim(JetSki* jetSki, s32 i) {\n'
                 '    return RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][i];\n'
                 '}\n'
                 '\n'
                 '// fabricated: puts the joint at len from its parent, in the same direction\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    anim = GetJetSkiAnim(jetSki, 1);\n    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'inl2_firstJS': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
                   'static inline AnimData* GetJetSkiAnim(JetSki* jetSki, s32 i) {\n'
                   '    return RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][i];\n'
                   '}\n'
                   '\n'
                   '// fabricated: puts the joint at len from its parent, in the same direction\n'),
                  ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                   '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                   '    anim = GetJetSkiAnim(jetSki, 1);\n'
                   '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'inl3': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
           'static inline s32 GetSkeleton(JetSki* jetSki) {\n'
           '    return jetSki->e00_riderOrSkeletonIndexMaybe;\n'
           '}\n'
           '\n'
           '// fabricated: puts the joint at len from its parent, in the same direction\n'),
          ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
           '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
           '    skeleton = GetSkeleton(jetSki);\n    anim = RiderAnimSets[skeleton][1];\n')],
 'inl3b': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
            'static inline s32 GetSkeleton(JetSki* jetSki) {\n'
            '    return jetSki->e00_riderOrSkeletonIndexMaybe;\n'
            '}\n'
            '\n'
            '// fabricated: puts the joint at len from its parent, in the same direction\n'),
           ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
            '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
            '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
            '    anim = RiderAnimSets[GetSkeleton(jetSki)][1];\n')],
 'inl3c': [('// fabricated: puts the joint at len from its parent, in the same direction\n',
            'static inline s32 GetSkeleton(JetSki* jetSki) {\n'
            '    return jetSki->e00_riderOrSkeletonIndexMaybe;\n'
            '}\n'
            '\n'
            '// fabricated: puts the joint at len from its parent, in the same direction\n'),
           ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
            '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
            '    anim = RiderAnimSets[GetSkeleton(jetSki)][1];\n    skeleton = GetSkeleton(jetSki);\n')],
 'nat_JS_int': [('    s32 skeleton;\n', '    int skeleton;\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[skeleton][1];\n')],
 'nat_js_int': [('    s32 skeleton;\n', '    int skeleton;\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[skeleton][1];\n')],
 'cur_int': [('    s32 skeleton;\n', '    int skeleton;\n')],
 'nat_JS_u32': [('    s32 skeleton;\n', '    u32 skeleton;\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[skeleton][1];\n')],
 'nat_js_u32': [('    s32 skeleton;\n', '    u32 skeleton;\n'),
                ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                 '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[skeleton][1];\n')],
 'cur_u32': [('    s32 skeleton;\n', '    u32 skeleton;\n')],
 'nat_JS_long': [('    s32 skeleton;\n', '    long skeleton;\n'),
                 ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[skeleton][1];\n')],
 'nat_js_long': [('    s32 skeleton;\n', '    long skeleton;\n'),
                 ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                  '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    anim = RiderAnimSets[skeleton][1];\n')],
 'cur_long': [('    s32 skeleton;\n', '    long skeleton;\n')],
 'nat_JS_unsigned': [('    s32 skeleton;\n', '    unsigned int skeleton;\n'),
                     ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                      '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[skeleton][1];\n')],
 'nat_js_unsigned': [('    s32 skeleton;\n', '    unsigned int skeleton;\n'),
                     ('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n',
                      '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                      '    anim = RiderAnimSets[skeleton][1];\n')],
 'cur_unsigned': [('    s32 skeleton;\n', '    unsigned int skeleton;\n')],
 'anim_in_arg_sk': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                     '&slot->bones[BONE_JETSKI]);\n',
                     '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, (anim = '
                     'RiderAnimSets[skeleton][1])->tracks[BONE_JETSKI]->frames, &slot->bones[BONE_JETSKI]);\n')],
 'anim_in_arg_js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                     '&slot->bones[BONE_JETSKI]);\n',
                     '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, (anim = '
                     'RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1])->tracks[BONE_JETSKI]->frames, '
                     '&slot->bones[BONE_JETSKI]);\n')],
 'anim_in_arg_both': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                       '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                       '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                       '&slot->bones[BONE_JETSKI]);\n',
                       '    JetSkiLocalToWorldForAnimation(jetSki, (anim = RiderAnimSets[skeleton = '
                       'jetSki->e00_riderOrSkeletonIndexMaybe][1])->tracks[BONE_JETSKI]->frames, '
                       '&slot->bones[BONE_JETSKI]);\n')],
 'jsplus': [('    jetSki = &JetSkis[playerId];\n', '    jetSki = JetSkis + playerId;\n')],
 'ptrarith': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
               '&slot->bones[BONE_JETSKI]);\n',
               '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = *(RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe] + 1);\n'
               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
               '&slot->bones[BONE_JETSKI]);\n')],
 'nat_ptrarith': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                   '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                   '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                   '&slot->bones[BONE_JETSKI]);\n',
                   '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                   '    anim = *(RiderAnimSets[skeleton] + 1);\n'
                   '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                   '&slot->bones[BONE_JETSKI]);\n')],
 'nat_flat': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
               '&slot->bones[BONE_JETSKI]);\n',
               '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
               '    anim = RiderAnimSets[0][skeleton * 26 + 1];\n'
               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
               '&slot->bones[BONE_JETSKI]);\n')],
 'nat_flat_js': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                  '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                  '&slot->bones[BONE_JETSKI]);\n',
                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                  '    anim = RiderAnimSets[0][jetSki->e00_riderOrSkeletonIndexMaybe * 26 + 1];\n'
                  '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                  '&slot->bones[BONE_JETSKI]);\n')],
 'flat_sk_after': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                    '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                    '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                    '&slot->bones[BONE_JETSKI]);\n',
                    '    anim = RiderAnimSets[0][jetSki->e00_riderOrSkeletonIndexMaybe * 26 + 1];\n'
                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                    '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                    '&slot->bones[BONE_JETSKI]);\n')],
 'pair_after': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                 '&slot->bones[BONE_JETSKI]);\n',
                 '    anim = *(RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe] + 1);\n'
                 '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                 '&slot->bones[BONE_JETSKI]);\n')],
 'sk_after_call1': [('    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                     '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                     '&slot->bones[BONE_JETSKI]);\n',
                     '    anim = RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][1];\n'
                     '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                     '&slot->bones[BONE_JETSKI]);\n'
                     '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'pos_vec': [('    f32 t;\n', '    f32 t;\n    Vec pos;\n'),
             ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
              '    pos = jetSki->position;\n'
              '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - pos.x;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - pos.y;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - pos.z;\n')],
 'pelvis_vec': [('    f32 t;\n', '    f32 t;\n    Vec pelvis;\n'),
                ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
                 '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
                 '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
                 '    pelvis = jetSki->riderJoints[JOINT_PELVIS].pos;\n'
                 '    dx = pelvis.x - jetSki->position.x;\n'
                 '    dy = pelvis.y - jetSki->position.y;\n'
                 '    dz = pelvis.z - jetSki->position.z;\n')],
 'vec_sub': [('    f32 t;\n', '    f32 t;\n    Vec d;\n'),
             ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
              '    VEC3_SUB(d, jetSki->riderJoints[JOINT_PELVIS].pos, jetSki->position);\n'
              '    dx = d.x;\n'
              '    dy = d.y;\n'
              '    dz = d.z;\n')],
 'pos_ptr': [('    f32 t;\n', '    f32 t;\n    Vec* pos;\n'),
             ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
              '    pos = &jetSki->position;\n'
              '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - pos->x;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - pos->y;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - pos->z;\n')],
 'dx_first_load': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
                    '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
                    '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
                    '    dx = -jetSki->position.x;\n'
                    '    dx += jetSki->riderJoints[JOINT_PELVIS].pos.x;\n'
                    '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
                    '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n')],
 'in_sqrt': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n'
              '    t = sqrt(dx * dx + dy * dy + dz * dz);\n',
              '    t = sqrt((jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x) * '
              '(jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x) + '
              '(jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y) * '
              '(jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y) + '
              '(jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z) * '
              '(jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z));\n')],
 'zyx': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
          '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
          '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
          '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n'
          '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
          '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n')],
 'sum_order_xyz': [('    t = sqrt(dx * dx + dy * dy + dz * dz);\n', '    t = sqrt(dx * dx + (dy * dy + dz * dz));\n')],
 'sum_order_zyx': [('    t = sqrt(dx * dx + dy * dy + dz * dz);\n', '    t = sqrt(dz * dz + dy * dy + dx * dx);\n')],
 'x_two': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
            '    dx = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n')],
 'x_t': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
          '    t = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - t;\n')],
 'unsigned_cast': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                    '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - (f32)jetSki->position.x;\n')],
 'double_cast': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                  '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - (f64)jetSki->position.x;\n')],
 'all_two': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
              '    dx = jetSki->position.x;\n'
              '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n'
              '    dy = jetSki->position.y;\n'
              '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - dy;\n'
              '    dz = jetSki->position.z;\n'
              '    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - dz;\n')],
 'xy_two': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
             '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - jetSki->position.y;\n',
             '    dx = jetSki->position.x;\n'
             '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n'
             '    dy = jetSki->position.y;\n'
             '    dy = jetSki->riderJoints[JOINT_PELVIS].pos.y - dy;\n')],
 'xz_two': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    dx = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n'),
            ('    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - jetSki->position.z;\n',
             '    dz = jetSki->position.z;\n    dz = jetSki->riderJoints[JOINT_PELVIS].pos.z - dz;\n')],
 'pre_dy': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    dy = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dy;\n')],
 'pre_dz': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    dz = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dz;\n')],
 'pre_mx': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    mx = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - mx;\n')],
 'pre_my': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    my = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - my;\n')],
 'pre_mz': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    mz = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - mz;\n')],
 'pre_sx': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    sx = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - sx;\n')],
 'pre_sy': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    sy = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - sy;\n')],
 'pre_sz': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    sz = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - sz;\n')],
 'x_two_dydx': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                 '    dx = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n'),
                ('    f32 dx;\n    f32 dy;\n', '    f32 dy;\n    f32 dx;\n')],
 'x_two_sum': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                '    dx = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n'),
               ('    t = sqrt(dx * dx + dy * dy + dz * dz);\n',
                '    t = dx * dx + dy * dy;\n    t = sqrt(t + dz * dz);\n')],
 'x_two_dydx_sum': [('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                     '    dx = jetSki->position.x;\n    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - dx;\n'),
                    ('    f32 dx;\n    f32 dy;\n', '    f32 dy;\n    f32 dx;\n'),
                    ('    t = sqrt(dx * dx + dy * dy + dz * dz);\n',
                     '    t = dx * dx + dy * dy;\n    t = sqrt(t + dz * dz);\n')],
 'p_posx': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
            ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
             '    DEBUG_PRINT("pos %f\\n", jetSki->position.x);\n'
             '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n')],
 'p_posxyz': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
              ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
               '    DEBUG_PRINT("pos %f %f %f\\n", jetSki->position.x, jetSki->position.y, jetSki->position.z);\n'
               '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n')],
 'p_posx_after': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
                  ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                   '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n'
                   '    DEBUG_PRINT("pos %f\\n", jetSki->position.x);\n')],
 'px_after_skeleton': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
                       ('    s32 skeleton;\n', '    s32 skeleton;\n    f32 px;\n'),
                       ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                        '    px = jetSki->position.x;\n'
                        '    DEBUG_PRINT("%f\\n", px);\n'
                        '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - px;\n')],
 'px_after_anim': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
                   ('    AnimData* anim;\n', '    AnimData* anim;\n    f32 px;\n'),
                   ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                    '    px = jetSki->position.x;\n'
                    '    DEBUG_PRINT("%f\\n", px);\n'
                    '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - px;\n')],
 'px_after_i': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
                ('    int i;\n', '    int i;\n    f32 px;\n'),
                ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                 '    px = jetSki->position.x;\n'
                 '    DEBUG_PRINT("%f\\n", px);\n'
                 '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - px;\n')],
 'px_after_dx': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
                 ('    f32 dx;\n', '    f32 dx;\n    f32 px;\n'),
                 ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                  '    px = jetSki->position.x;\n'
                  '    DEBUG_PRINT("%f\\n", px);\n'
                  '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - px;\n')],
 'px_after_t': [('#include <wr/vecmacros.h>\n', '#include <wr/vecmacros.h>\n#include <wr/debugprint.h>\n'),
                ('    f32 t;\n', '    f32 t;\n    f32 px;\n'),
                ('    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - jetSki->position.x;\n',
                 '    px = jetSki->position.x;\n'
                 '    DEBUG_PRINT("%f\\n", px);\n'
                 '    dx = jetSki->riderJoints[JOINT_PELVIS].pos.x - px;\n')]}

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
 'JS_JS_jas': "2026-12-05: 696/2 against the source's 150/2",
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
 'pJS_sk_sja': "2026-12-04: 698/3 against the source's 150/2; seeded from an earlier agent's scratch file",
 'anim_js_sk': "2026-12-05: 698/3 against the source's 150/2",
 'anim_sk_js': "2026-12-05: 698/3 against the source's 150/2",
 'sk_anim_js': "2026-12-05: 698/3 against the source's 150/2",
 'sk_anim_js_b': "2026-12-05: 698/3 against the source's 150/2",
 'anim_js_sk_JS': "2026-12-05: 698/3 against the source's 150/2",
 'dx_minuseq': "2026-12-05: 150/2 against the source's 150/2",
 'all_minuseq': "2026-12-05: 158/2 against the source's 150/2",
 'all_minuseq_inter': "2026-12-05: 158/2 against the source's 150/2",
 'pos_first_neg': "2026-12-05: 160/5 against the source's 150/2",
 'sum_t': "2026-12-05: 544/392 against the source's 150/2",
 'sqrtf': "2026-12-17: 7/7 against the source's 2/2",
 'register skeleton': "2026-12-05: 150/2 against the source's 150/2",
 'register skeleton, one read': "2026-12-05: 696/2 against the source's 150/2",
 'register jetSki': "2026-12-05: 150/2 against the source's 150/2",
 'loop': "2026-12-09: 564/413 against the source's 150/2",
 'loop_plain': "2026-12-09: 422/413 against the source's 150/2",
 'loop_lookup_plain': "2026-12-09: 569/415 against the source's 150/2",
 'loop_lookup_js': "2026-12-09: 567/414 against the source's 150/2",
 'loop_up': "2026-12-09: 564/413 against the source's 150/2",
 'iloop': "2026-12-09: 479/311 against the source's 150/2",
 'iloop_i_lookup': "2026-12-09: 924/311 against the source's 150/2",
 'iloop_i_lookup2': "2026-12-09: 328/311 against the source's 150/2",
 'iloop_plain': "2026-12-09: 924/311 against the source's 150/2",
 'track': "2026-12-09: 150/2 against the source's 150/2",
 'skfirst': "2026-12-09: 696/2 against the source's 150/2",
 'skfirst_track': "2026-12-09: 696/2 against the source's 150/2",
 'skfirst_track2': "2026-12-09: 696/2 against the source's 150/2",
 'cur_a0': "2026-12-09: 150/2 against the source's 150/2",
 'cur_a0js': "2026-12-09: 150/2 against the source's 150/2",
 'js_a0': "2026-12-09: 696/2 against the source's 150/2",
 'js_a0js': "2026-12-09: 696/2 against the source's 150/2",
 'plain_a0': "2026-12-09: 696/2 against the source's 150/2",
 'plain_a0js': "2026-12-09: 696/2 against the source's 150/2",
 'inl1_js': "2026-12-09: 215/67 against the source's 150/2",
 'inl1_sk': "2026-12-09: 756/62 against the source's 150/2",
 'inl1_skJS': "2026-12-09: 756/62 against the source's 150/2",
 'inl1_first': "2026-12-09: 761/67 against the source's 150/2",
 'inl1_firstJS': "2026-12-09: 761/67 against the source's 150/2",
 'inl2': "2026-12-09: 210/62 against the source's 150/2",
 'inl2_first': "2026-12-09: 761/67 against the source's 150/2",
 'inl2_firstJS': "2026-12-09: 756/62 against the source's 150/2",
 'inl3': "2026-12-09: 696/2 against the source's 150/2",
 'inl3b': "2026-12-09: 210/62 against the source's 150/2",
 'inl3c': "2026-12-09: 761/67 against the source's 150/2",
 'nat_JS_int': "2026-12-10: 696/2 against the source's 150/2",
 'nat_js_int': "2026-12-10: 696/2 against the source's 150/2",
 'cur_int': "2026-12-10: 150/2 against the source's 150/2",
 'nat_JS_u32': "2026-12-10: 696/2 against the source's 150/2",
 'nat_js_u32': "2026-12-10: 696/2 against the source's 150/2",
 'cur_u32': "2026-12-10: 150/2 against the source's 150/2",
 'nat_JS_long': "2026-12-10: 696/2 against the source's 150/2",
 'nat_js_long': "2026-12-10: 696/2 against the source's 150/2",
 'cur_long': "2026-12-10: 150/2 against the source's 150/2",
 'nat_JS_unsigned': "2026-12-10: 696/2 against the source's 150/2",
 'nat_js_unsigned': "2026-12-10: 696/2 against the source's 150/2",
 'cur_unsigned': "2026-12-10: 150/2 against the source's 150/2",
 'anim_in_arg_sk': "2026-12-10: 150/2 against the source's 150/2",
 'anim_in_arg_js': "2026-12-10: 150/2 against the source's 150/2",
 'anim_in_arg_both': "2026-12-10: 150/2 against the source's 150/2",
 'jsplus': "2026-12-10: 150/2 against the source's 150/2",
 'ptrarith': "2026-12-10: 150/2 against the source's 150/2",
 'nat_ptrarith': "2026-12-10: 696/2 against the source's 150/2",
 'nat_flat': "2026-12-10: 696/2 against the source's 150/2",
 'nat_flat_js': "2026-12-10: 150/2 against the source's 150/2",
 'flat_sk_after': "2026-12-10: 696/2 against the source's 150/2",
 'pair_after': "2026-12-10: 696/2 against the source's 150/2",
 'sk_after_call1': "2026-12-10: 10/3 against the source's 150/2",
 'pos_vec': "2026-12-17: 718/16 against the source's 2/2",
 'pelvis_vec': "2026-12-17: 718/17 against the source's 2/2",
 'vec_sub': "2026-12-17: 7/7 against the source's 2/2",
 'pos_ptr': "2026-12-17: 2/2 against the source's 2/2",
 'dx_first_load': "2026-12-17: 13/7 against the source's 2/2",
 'in_sqrt': "2026-12-17: 11/6 against the source's 2/2",
 'zyx': "2026-12-17: 1045/10 against the source's 2/2",
 'sum_order_xyz': "2026-12-17: 14/6 against the source's 2/2",
 'sum_order_zyx': "2026-12-17: 13/6 against the source's 2/2",
 'x_two': "2026-12-17: 3/0 against the source's 2/2",
 'x_t': "2026-12-17: 2/2 against the source's 2/2",
 'unsigned_cast': "2026-12-17: 2/2 against the source's 2/2",
 'double_cast': "2026-12-17: 15/9 against the source's 2/2",
 'all_two': "2026-12-17: 12/5 against the source's 2/2",
 'xy_two': "2026-12-17: 10/2 against the source's 2/2",
 'xz_two': "2026-12-17: 10/4 against the source's 2/2",
 'pre_dy': "2026-12-17: 111/6 against the source's 2/2",
 'pre_dz': "2026-12-17: 167/6 against the source's 2/2",
 'pre_mx': "2026-12-17: 2/2 against the source's 2/2",
 'pre_my': "2026-12-17: 11/2 against the source's 2/2",
 'pre_mz': "2026-12-17: 14/2 against the source's 2/2",
 'pre_sx': "2026-12-17: 60/2 against the source's 2/2",
 'pre_sy': "2026-12-17: 60/2 against the source's 2/2",
 'pre_sz': "2026-12-17: 104/2 against the source's 2/2",
 'x_two_dydx': "2026-12-17: 3/0 against the source's 2/2",
 'x_two_sum': "2026-12-17: 4/0 against the source's 2/2",
 'x_two_dydx_sum': "2026-12-17: 4/0 against the source's 2/2",
 'p_posx': "2026-12-17: 2/2 against the source's 2/2; fakematch",
 'p_posxyz': "2026-12-17: 2/2 against the source's 2/2; fakematch",
 'p_posx_after': "2026-12-17: 2/2 against the source's 2/2; fakematch",
 'px_after_skeleton': "2026-12-17: 2/2 against the source's 2/2; fakematch",
 'px_after_anim': "2026-12-17: 2/2 against the source's 2/2; fakematch",
 'px_after_i': "2026-12-17: 2/2 against the source's 2/2; fakematch",
 'px_after_dx': "2026-12-17: 2/2 against the source's 2/2; fakematch",
 'px_after_t': "2026-12-17: 2/2 against the source's 2/2; fakematch"}
