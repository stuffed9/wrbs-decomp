#ifndef WR_WRMAINMENU_H
#define WR_WRMAINMENU_H

// Functions of wrMainMenu.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>

// The highlight animation of one item of a menu list.
typedef struct MenuItemAnim {
    s32 state; // 0x0: 0 selected, 2 not selected
    s32 sfxPlayed; // 0x4
    f32 speed; // 0x8
    f32 value; // 0xC
    f32 progress; // 0x10
    s16 shakeWaterPending; // 0x14
    u8 unk16[0x18 - 0x16];
    s16 unk18; // 0x18
    u8 unk1A[0x1C - 0x1A];
} MenuItemAnim; // 0x1C

void MenuItemsHighlightInit(MenuItemAnim* items, s16 count, s16 selected);
void ExitCurrentMenu(void);
void ExitMainMenu(void);
void ExitCharacterSelectMenu(void);
void ExitCharacterCustomizeMenu(void);
void GoToMultiplayerPlayerCountMenuMaybe(void);
void ExitMultiplayerPlayerCountMenuMaybe(void);
void ExitCourseSelectMenu(void);
s32 HasUnlockedCourseVariantForWeatherMaybe(s32 course);
s32 IsWeatherAvailableForCourse(s32 course, u8 weather);
void SetNextMenu(s32 menu, s32 unused);
void MenuMovieStartFadeOut(void);
s32 RecordsCycleCourse(s16 dir);
void ExitRecordsMenu(void);
void GoToOptionsMenu(void);
void ExitOptionsMenu(void);
void GoToMemoryCardMenu(void);
void ExitMemoryCardMenu(void);
void MemoryCardMenuUpdate(void);
void GoToRumbleFeatureMenu(void);
void ExitRumbleFeatureMenu(void);
void GoToPasswordMenu(void);
void PasswordMenuUpdate(void);
void InitMaskTexture(TEXPalettePtr pal);

// Not decompiled yet: these signatures come from their callers.
void GetCourseSfxEnvIdsMaybe_8009b9e0(s16 race, s16* waves, s16* weather);
void UpdateButtonBitmasks(void);
void MenuUpdate(void);
void MenuDraw(void);
void ResetGameModeMenuSettings(void);
void ResetCharacterAndControllerMenuSettings(void);

#endif // WR_WRMAINMENU_H
