# Spellings tried on wrMainMenu:CourseSelectMultiplayerUpdate, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'zero_after': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                 '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = 0.0f;\n'),
                ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                 '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'zero_before': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                 ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                  '        THPMovieUpdate();\n        zero = 0.0f;\n        buttons = ButtonDownBitfield;\n'),
                 ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                  '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'zero_top': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero = 0.0f;\n'),
              ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
               '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'buttons_top': [('    s32* buttons;\n', '    s32* buttons = ButtonDownBitfield;\n'),
                 ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n', '        THPMovieUpdate();\n')],
 'buttons_before_thp': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                         '        buttons = ButtonDownBitfield;\n        THPMovieUpdate();\n')],
 'int0': [('            lbl_806917C4 = 0.0f;\n', '            lbl_806917C4 = 0;\n')],
 'dbl': [('    s32* buttons;\n', '    s32* buttons;\n    f64 zero;\n'),
         ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
          '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = 0.0;\n'),
         ('            lbl_806917C4 = 0.0f;\n', '            lbl_806917C4 = zero;\n')],
 'zero_before_thp': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                     ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                      '        zero = 0.0f;\n        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n'),
                     ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {',
                      '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {')],
 'zero_const': [('    s32* buttons;\n', '    s32* buttons;\n    const f32 zero = 0.0f;\n'),
                ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {',
                 '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {')],
 'static_const': [('    s32* buttons;\n', '    s32* buttons;\n    static const f32 zero = 0.0f;\n'),
                  ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {',
                   '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {')],
 'zero_both_buttons': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                       ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                        '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = 0.0f;\n'),
                       ('            lbl_806917C4 = 0.0f;\n', '            lbl_806917C4 = zero;\n'),
                       ('        MenuArrowTransparencyVal = 0.0f;\n'
                        '    } else if (MenuTransitionState == 2) {\n'
                        '        MenuExitDelay--;\n'
                        '        if (MenuExitDelay == 0) {\n'
                        '            MenuTransitionState = 4;\n'
                        '            WentForwardBackwardInMenus = 1;\n'
                        '        }\n'
                        '    } else if (MenuTransitionState == 5) {\n'
                        '        kind->course',
                        '        MenuArrowTransparencyVal = zero = 0.0f;\n'
                        '    } else if (MenuTransitionState == 2) {\n'
                        '        MenuExitDelay--;\n'
                        '        if (MenuExitDelay == 0) {\n'
                        '            MenuTransitionState = 4;\n'
                        '            WentForwardBackwardInMenus = 1;\n'
                        '        }\n'
                        '    } else if (MenuTransitionState == 5) {\n'
                        '        kind->course')],
 'cmp_c4': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
             '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        lbl_806917C4 == 0.0f;\n')],
 'cmp_arrow': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                '        THPMovieUpdate();\n'
                '        buttons = ButtonDownBitfield;\n'
                '        MenuArrowTransparencyVal == 0.0f;\n')],
 'add_c4': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
             '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        lbl_806917C4 + 0.0f;\n')],
 'names_c4': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
               '        THPMovieUpdate();\n'
               '        buttons = ButtonDownBitfield;\n'
               '        WeatherDebugNames[(s32)lbl_806917C4];\n')],
 'conv_zero': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        (s32)0.0f;\n')],
 'gt_c4': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
            '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        lbl_806917C4 > 0.0f;\n')],
 'names_gt': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
               '        THPMovieUpdate();\n'
               '        buttons = ButtonDownBitfield;\n'
               '        WeatherDebugNames[lbl_806917C4 > 0.0f];\n')],
 'names_eq_arrow': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                     '        THPMovieUpdate();\n'
                     '        buttons = ButtonDownBitfield;\n'
                     '        WeatherDebugNames[MenuArrowTransparencyVal == 0.0f];\n')],
 'names_conv_add': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                     '        THPMovieUpdate();\n'
                     '        buttons = ButtonDownBitfield;\n'
                     '        WeatherDebugNames[(s32)(lbl_806917C4 + 0.0f)];\n')],
 'register_zero': [('    s32* buttons;\n', '    s32* buttons;\n    register f32 zero;\n'),
                   ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                    '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = 0.0f;\n'),
                   ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                    '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'register_zero_top': [('    s32* buttons;\n', '    s32* buttons;\n    register f32 zero = 0.0f;\n'),
                       ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                        '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'block_zero': [('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                 '        THPMovieUpdate();\n'
                 '        {\n'
                 '        f32 zero = 0.0f;\n'
                 '        buttons = ButtonDownBitfield;\n'),
                ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                 '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n'),
                ('        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);\n'
                 '        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);\n'
                 '    }\n'
                 '}\n'
                 '\n'
                 'void CourseSelectExhibitionUpdate',
                 '        }\n'
                 '        MenuItemsHighlightUpdate(CourseIconAnims, 10, state->courseSelection, 0x1A);\n'
                 '        MenuItemsHighlightUpdate(WeatherIconAnims, 10, WeatherOrRaceIndex, -1);\n'
                 '    }\n'
                 '}\n'
                 '\n'
                 'void CourseSelectExhibitionUpdate')],
 'zero_dbl_lit': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                  ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                   '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = 0.0;\n'),
                  ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                   '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'zero_int_lit': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                  ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                   '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = 0;\n'),
                  ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                   '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'zero_cast': [('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
               ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = (f32)0;\n'),
               ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'zero_s32': [('    s32* buttons;\n', '    s32* buttons;\n    s32 zero;\n'),
              ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
               '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = 0;\n'),
              ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
               '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'extern_const_local': [('void CourseSelectMultiplayerUpdate(void) {\n',
                         'extern const f32 TestZeroF;\nvoid CourseSelectMultiplayerUpdate(void) {\n'),
                        ('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                        ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                         '        THPMovieUpdate();\n'
                         '        buttons = ButtonDownBitfield;\n'
                         '        zero = TestZeroF;\n'),
                        ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                         '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'extern_const_direct': [('void CourseSelectMultiplayerUpdate(void) {\n',
                          'extern const f32 TestZeroF;\nvoid CourseSelectMultiplayerUpdate(void) {\n'),
                         ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                          '            lbl_806917C4 = TestZeroF;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'extern_first': [('void CourseSelectMultiplayerUpdate(void) {\n',
                   'extern const f32 TestZeroF;\nvoid CourseSelectMultiplayerUpdate(void) {\n    f32 zero;\n'),
                  ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                   '        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n        zero = TestZeroF;\n'),
                  ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                   '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')],
 'extern_before_buttons': [('void CourseSelectMultiplayerUpdate(void) {\n',
                            'extern const f32 TestZeroF;\nvoid CourseSelectMultiplayerUpdate(void) {\n'),
                           ('    s32* buttons;\n', '    s32* buttons;\n    f32 zero;\n'),
                           ('        THPMovieUpdate();\n        buttons = ButtonDownBitfield;\n',
                            '        THPMovieUpdate();\n'
                            '        zero = TestZeroF;\n'
                            '        buttons = ButtonDownBitfield;\n'),
                           ('            lbl_806917C4 = 0.0f;\n            if (*buttons & PAD_BUTTON_LEFT) {\n',
                            '            lbl_806917C4 = zero;\n            if (*buttons & PAD_BUTTON_LEFT) {\n')]}

TRIED = {'zero_after': "2026-12-04: 7/7 against the source's 2/2; seeded from an earlier agent's scratch file",
 'zero_before': "2026-12-04: 7/7 against the source's 2/2; seeded from an earlier agent's scratch file",
 'zero_top': "2026-12-04: 7/7 against the source's 2/2; seeded from an earlier agent's scratch file",
 'buttons_top': "2026-12-04: 6/6 against the source's 2/2; seeded from an earlier agent's scratch file",
 'buttons_before_thp': "2026-12-04: 6/6 against the source's 2/2; seeded from an earlier agent's scratch file",
 'int0': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'dbl': "2026-12-04: 9/9 against the source's 2/2; seeded from an earlier agent's scratch file",
 'zero_before_thp': "2026-12-04: 7/7 against the source's 2/2; seeded from an earlier agent's scratch file",
 'zero_const': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'static_const': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'zero_both_buttons': "2026-12-05: 2/2 against the source's 2/2",
 'cmp_c4': "2026-12-05: 2/2 against the source's 2/2; fakematch",
 'cmp_arrow': "2026-12-05: 2/2 against the source's 2/2; fakematch",
 'add_c4': "2026-12-05: 2/2 against the source's 2/2; fakematch",
 'names_c4': "2026-12-05: 10/10 against the source's 2/2; fakematch",
 'conv_zero': "2026-12-05: 2/2 against the source's 2/2; fakematch",
 'gt_c4': "2026-12-05: 2/2 against the source's 2/2; fakematch",
 'names_gt': "2026-12-05: 2/2 against the source's 2/2; fakematch",
 'names_eq_arrow': "2026-12-05: 2/2 against the source's 2/2; fakematch",
 'names_conv_add': "2026-12-05: 10/10 against the source's 2/2; fakematch",
 'register_zero': "2026-12-08: 7/7 against the source's 2/2",
 'register_zero_top': "2026-12-08: 7/7 against the source's 2/2",
 'block_zero': "2026-12-08: 7/7 against the source's 2/2",
 'zero_dbl_lit': "2026-12-08: 7/7 against the source's 2/2",
 'zero_int_lit': "2026-12-08: 7/7 against the source's 2/2",
 'zero_cast': "2026-12-08: 7/7 against the source's 2/2",
 'zero_s32': "2026-12-08: 7/7 against the source's 2/2",
 'extern_const_local': "2026-12-08: 6/0 against the source's 2/2; diagnostic: an extern const object, not the unit's "
                       'literal',
 'extern_const_direct': "2026-12-08: 2/2 against the source's 2/2; diagnostic: an extern const object, not the unit's "
                        'literal',
 'extern_first': "2026-12-08: 6/0 against the source's 2/2; diagnostic: an extern const object, not the unit's literal",
 'extern_before_buttons': "2026-12-08: 6/0 against the source's 2/2; diagnostic: an extern const object, not the "
                          "unit's literal"}
