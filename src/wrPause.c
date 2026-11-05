#include <dolphin.h>
#include <placeholder.h>
#include <wr/gamekind.h>
#include <wr/racecontext.h>
#include <wr/sprite.h>

// The pause menu. Each game kind has a list of entries (what A does) and a list of sprite descriptors (the
// text drawn for each line). A descriptor of -1 is a blank line, which doesn't count as a selectable entry.

// What A does on an entry
#define PAUSE_CONTINUE 0
#define PAUSE_QUIT 1
#define PAUSE_RESTART 3
#define PAUSE_RETIRE 4
#define PAUSE_CHANGE_CHARACTER 5
#define PAUSE_CHANGE_COURSE 6
#define PAUSE_TO_TUTORIAL 10
#define PAUSE_REPLAY_DEMO 11

#define PAUSE_LINE_X 220
#define PAUSE_LINE_COLOR 0x5F8AC5FF

#define TRANSITION_DONE (-1)
#define TRANSITION_FADING 12

#define MENU_STATE 4
#define TUTORIAL_STATE 14

#define MENU_MAIN 0
#define MENU_CHARACTER_SELECT 1
#define MENU_MULTIPLAYER_CHARACTER_SELECT 3
#define MENU_COURSE_SELECT 4

extern s16 GameKind_80690fe6;
extern s16 PlayerWindowToRender;
extern s16 NumHumanPlayers;
extern s16 TransitionStateMaybe;
extern s16 PasswordAcceptedOrDolphinMode;
extern s16 KeepCourseDataLoadedMaybe;
extern s16 RaceControlModeMaybe;
extern s16 lbl_80691812;
extern s32 NextGameState;
extern s32 lbl_80690FF0;
extern s32 lbl_80691284;
extern s32 ScreenTransitionNextMenu;
extern s32 ScreenTransitionNextMenuUnusedArg;
extern s32 FadeTransitionStartAlpha;
extern s32 TutorialPhaseRequest;
extern s32 TutorialReplayDemoFromPause;
extern u32 ScreenTransitionFlags;
extern char EndOfRacePhase;
extern GXRenderModeObj* pRenderMode;
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern u32 ButtonPressedBitfield[4];
extern u32 PreviousButtonBitfield[4];
extern u32 ButtonDownBitfield[4];
extern u32 ButtonUpBitfield[4];
extern RaceContext RaceContexts[];

void PauseAllSfxAndMusic(void);
void ResumeAllSfxAndMusic(void);
void PlayRetireMusic(void);
u32 PlaySfx(u16 fxId, s16 volume, u8 pan);
void PauseGame(void);
void ResumeRumbleAfterPause(void);
void UpdateButtonBitmasks(void);
void CopyPadsToPlayerInputs(void);
void SetEndOfRacePhase(s32 phase);
void FadeOutMusic(int frames);
void PlayMusicStream(s32 stream, s32 a, s32 b, s32 flags);
void SndSilence(void);
void RaceStateInit(void);
void ResetTutorialLessonProgress(void);
void Setup2DRenderState(void);
void SetupWindowViewportAndCamera(void);
s32 DrawSpriteTinted(Sprite* sprite, s32 x, s32 y);
s32 DrawSpriteUntinted(Sprite* sprite, f32 x, f32 y);

static const s16 PauseLineY[7] = { 0x95, 0xB1, 0xCD, 0xE9, 0x105, 0x121, 0x135 };

// Every object in .sbss must be global for the layout to match: wrStatus and wrTutorial use some of them
Sprite* PauseSpritePtr;
s32 lbl_80691844; // set by wrTutorial; while 1 in the tutorial state, Start doesn't pause
f32 PausePulse; // 0..1
s16 PausePulseValue; // 50..255
s16 PausePulseFalling;
s16 PauseConfirmationSelection; // 0 yes, 1 no
s16 IsChampionshipRetireConfirmation;
s16 IsChampionshipExitConfirmation;
s16 PlayerWhoPaused;
s16 PauseMenuNumEntries;
s16 PauseMenuSelection;
s16* PauseMenuEntries;
s32 lbl_80691828; // set to 1 on retiring, read by wrStatus

static s16 ChampionshipPauseEntries[4] = { PAUSE_CONTINUE, PAUSE_RETIRE, PAUSE_QUIT };
static s16 StuntCourse0PauseEntries[4] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_TO_TUTORIAL };
static s16 StuntShortPauseEntries[4] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_CHANGE_CHARACTER, PAUSE_QUIT };
static s16 TimeAttackShortPauseEntries[4] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_CHANGE_CHARACTER, PAUSE_QUIT };
static s16 OptionsPauseEntries[4] = { PAUSE_RESTART, PAUSE_QUIT };

static s16 StuntPauseEntries[6] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_CHANGE_CHARACTER, PAUSE_CHANGE_COURSE, PAUSE_QUIT };
static s16 TimeAttackPauseEntries[6] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_CHANGE_CHARACTER, PAUSE_CHANGE_COURSE, PAUSE_QUIT };
static s16 MultiplayerPauseEntries[6] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_CHANGE_CHARACTER, PAUSE_CHANGE_COURSE, PAUSE_QUIT };
static s16 TutorialPauseEntries[6] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_REPLAY_DEMO, PAUSE_TO_TUTORIAL, PAUSE_CHANGE_CHARACTER, PAUSE_QUIT };
static s16 FreeRoamPauseEntries[6] = { PAUSE_CONTINUE, PAUSE_RESTART, PAUSE_CHANGE_CHARACTER, PAUSE_CHANGE_COURSE, PAUSE_QUIT };

static const s8 ChampionshipPauseLines[5] = { -1, 2, 12, 6, -1 };
static const s8 OptionsPauseLines[5] = { -1, 5, -1, 6, -1 };
static const s8 StuntPauseLines[5] = { 3, 11, 14, 15, 6 };
static const s8 StuntCourse0PauseLines[5] = { -1, 3, 11, 18, -1 };
static const s8 TimeAttackPauseLines[5] = { 3, 11, 14, 15, 6 };
static const s8 StuntShortPauseLines[4] = { 3, 11, 14, 6 };
static const s8 TimeAttackShortPauseLines[4] = { 3, 11, 14, 6 };
static const s8 MultiplayerPauseLines[5] = { 3, 11, 14, 15, 6 };
static const s8 TutorialPauseLines[6] = { 3, 11, 13, 18, 14, 6 };
static const s8 FreeRoamPauseLines[5] = { 3, 11, 14, 15, 6 };
static const s8 ExitConfirmationLines[5] = { -1, 0, -1, 19, 7 };
static const s8 RetireConfirmationLines[5] = { -1, 0, -1, 19, 7 };

static u32 PauseSavedButtons[4];

// fabricated: its constants come before those of the draw functions
static void UpdatePausePulse(void) {
    if (PausePulseFalling != 0) {
        PausePulseValue -= 20;
        if (PausePulseValue <= 50) {
            PausePulseValue = 50;
            PausePulseFalling = 0;
        }
    } else {
        PausePulseValue += 20;
        if (PausePulseValue >= 255) {
            PausePulseValue = 255;
            PausePulseFalling = 1;
        }
    }
    PausePulse = (PausePulseValue - 50.0f) / 205.0f;
}

// fabricated: a helper explains the extsh on `delta` and the frame of UpdatePauseMenu
static void MovePauseSelection(s16 delta) {
    PauseMenuSelection += delta;
    if (PauseMenuSelection >= PauseMenuNumEntries) {
        PauseMenuSelection = 0;
    } else if (PauseMenuSelection < 0) {
        PauseMenuSelection = PauseMenuNumEntries - 1;
    }
}

void EnterPauseMenu(void) {
    TransitionStateMaybe = 0;
    PauseMenuSelection = 0;
    PlayerWhoPaused = PlayerWindowToRender;
    IsChampionshipRetireConfirmation = 0;
    IsChampionshipExitConfirmation = 0;
    switch (GameKind_80690fe6) {
    case 0:
        PauseMenuEntries = ChampionshipPauseEntries;
        PauseMenuNumEntries = 3;
        break;
    case 1:
        if (PasswordAcceptedOrDolphinMode == 0) {
            PauseMenuEntries = TimeAttackPauseEntries;
            PauseMenuNumEntries = 5;
        } else {
            PauseMenuEntries = TimeAttackShortPauseEntries;
            PauseMenuNumEntries = 4;
        }
        break;
    case 2:
        if (GameKind.kind == 2 && GameKind.course == 0) {
            PauseMenuEntries = StuntCourse0PauseEntries;
            PauseMenuNumEntries = 3;
        } else if (PasswordAcceptedOrDolphinMode == 0) {
            PauseMenuEntries = StuntPauseEntries;
            PauseMenuNumEntries = 5;
        } else {
            PauseMenuEntries = StuntShortPauseEntries;
            PauseMenuNumEntries = 4;
        }
        break;
    case 3:
        PauseMenuEntries = MultiplayerPauseEntries;
        PauseMenuNumEntries = 5;
        break;
    case 5:
        PauseMenuEntries = TutorialPauseEntries;
        PauseMenuNumEntries = 6;
        break;
    case 7:
        PauseMenuEntries = OptionsPauseEntries;
        PauseMenuNumEntries = 2;
        break;
    case 4:
        PauseMenuEntries = FreeRoamPauseEntries;
        PauseMenuNumEntries = 5;
        break;
    }
    PauseAllSfxAndMusic();
    PlaySfx(0x24, 0x7F, 0x40);
    PauseGame();
}

void UpdatePauseMenu(void) {
    if (PlayerWindowToRender != PlayerWhoPaused) {
        return;
    }
    UpdateButtonBitmasks();
    if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_START) {
        TransitionStateMaybe = TRANSITION_DONE;
        PlaySfx(0x24, 0x7F, 0x40);
        ResumeAllSfxAndMusic();
    } else if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_B) {
        TransitionStateMaybe = TRANSITION_DONE;
        PlaySfx(0x24, 0x7F, 0x40);
        ResumeAllSfxAndMusic();
        ResumeRumbleAfterPause();
    } else if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_A) {
        if (PauseMenuEntries[PauseMenuSelection] != PAUSE_RESTART) {
            PlaySfx(0x18, 0x7F, 0x40);
        }
        switch (PauseMenuEntries[PauseMenuSelection]) {
        case PAUSE_CONTINUE:
            TransitionStateMaybe = TRANSITION_DONE;
            ResumeAllSfxAndMusic();
            ResumeRumbleAfterPause();
            break;
        case PAUSE_QUIT:
            if (GameKind.kind == 0) {
                IsChampionshipExitConfirmation = 1;
                PauseConfirmationSelection = 1;
            } else {
                IsChampionshipExitConfirmation = 0;
                lbl_80690FF0 = MENU_STATE;
                ScreenTransitionNextMenu = MENU_MAIN;
                ScreenTransitionNextMenuUnusedArg = 1;
                TransitionStateMaybe = TRANSITION_FADING;
                ScreenTransitionFlags = 0x50000000;
                FadeTransitionStartAlpha = 0x80;
                GameKind.kind = 0;
                PlayerWhoPaused = 0;
                FadeOutMusic(0);
            }
            break;
        case 2: // no list has this entry
            TransitionStateMaybe = TRANSITION_DONE;
            NextGameState = 6;
            break;
        case PAUSE_TO_TUTORIAL:
            TransitionStateMaybe = TRANSITION_FADING;
            ScreenTransitionFlags = 0x10000000;
            FadeTransitionStartAlpha = 0x80;
            if (NextGameState == TUTORIAL_STATE) {
                TutorialPhaseRequest = 0;
            } else {
                ScreenTransitionFlags |= 0x40000000;
                lbl_80690FF0 = TUTORIAL_STATE;
                GameKind.kind = 5;
            }
            break;
        case PAUSE_REPLAY_DEMO:
            TransitionStateMaybe = TRANSITION_FADING;
            ScreenTransitionFlags = 0x10000000;
            FadeTransitionStartAlpha = 0x80;
            TutorialPhaseRequest = 0;
            TutorialReplayDemoFromPause = 1;
            break;
        case PAUSE_RETIRE:
            IsChampionshipRetireConfirmation = 1;
            PauseConfirmationSelection = 1;
            break;
        case PAUSE_RESTART:
            SetEndOfRacePhase(0);
            TransitionStateMaybe = TRANSITION_DONE;
            if (GameKind.kind == 7) {
                SetEndOfRacePhase(0);
                GameKind.kind = 0;
                GameKind.numCharacters = 8;
                ScreenTransitionFlags = 0xD0000000;
                FadeTransitionStartAlpha = 0x80;
                TransitionStateMaybe = TRANSITION_FADING;
                lbl_80690FF0 = 9;
                KeepCourseDataLoadedMaybe = 1;
                if (lbl_80691284 >= 0) {
                    FadeOutMusic(0);
                    PlayMusicStream(lbl_80691284, -1, 0, 1);
                }
                SndSilence();
                PlaySfx(0x18, 0x7F, 0x40);
            } else {
                FadeOutMusic(0);
                SndSilence();
                PlaySfx(0x18, 0x7F, 0x40);
                KeepCourseDataLoadedMaybe = 1;
                while (GXReadDrawSync() != 0xB000) {
                }
                RaceStateInit();
                ResumeRumbleAfterPause();
                if (GameKind_80690fe6 == 5) {
                    ResetTutorialLessonProgress();
                }
            }
            break;
        case PAUSE_CHANGE_CHARACTER:
            lbl_80690FF0 = MENU_STATE;
            ScreenTransitionNextMenu = GameKind.numPlayers == 1 ? MENU_CHARACTER_SELECT : MENU_MULTIPLAYER_CHARACTER_SELECT;
            ScreenTransitionNextMenuUnusedArg = 0;
            TransitionStateMaybe = TRANSITION_FADING;
            ScreenTransitionFlags = 0x70000000;
            FadeTransitionStartAlpha = 0x80;
            lbl_80691812 = 1;
            FadeOutMusic(10);
            break;
        case PAUSE_CHANGE_COURSE:
            lbl_80690FF0 = MENU_STATE;
            TransitionStateMaybe = TRANSITION_FADING;
            ScreenTransitionFlags = 0x70000000;
            FadeTransitionStartAlpha = 0x80;
            lbl_80691812 = 1;
            ScreenTransitionNextMenu = MENU_COURSE_SELECT;
            ScreenTransitionNextMenuUnusedArg = 1;
            FadeOutMusic(10);
            break;
        case 7: // no list has this entry
            lbl_80690FF0 = MENU_STATE;
            TransitionStateMaybe = TRANSITION_FADING;
            ScreenTransitionFlags = 0x70000000;
            FadeTransitionStartAlpha = 0x80;
            ScreenTransitionNextMenu = MENU_COURSE_SELECT;
            ScreenTransitionNextMenuUnusedArg = 1;
            if (GameKind_80690fe6 == 5) {
                GameKind.kind = 0;
            }
            break;
        case 9: // no list has this entry
            lbl_80690FF0 = MENU_STATE;
            ScreenTransitionNextMenu = MENU_MAIN;
            ScreenTransitionNextMenuUnusedArg = 1;
            TransitionStateMaybe = TRANSITION_FADING;
            ScreenTransitionFlags = 0x70000000;
            FadeTransitionStartAlpha = 0x80;
            break;
        }
    } else if (ButtonDownBitfield[PlayerWhoPaused] & (PAD_BUTTON_UP | PAD_BUTTON_DOWN)) {
        PlaySfx(0x92, 0x7F, 0x40);
        MovePauseSelection((ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_UP) ? -1 : 1);
    }
}

void UpdateChampionshipExitConfirmation(void) {
    if (PlayerWindowToRender != PlayerWhoPaused) {
        return;
    }
    UpdateButtonBitmasks();
    if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_START) {
        TransitionStateMaybe = TRANSITION_DONE;
        PlaySfx(0x24, 0x7F, 0x40);
        ResumeAllSfxAndMusic();
    } else if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_B) {
        IsChampionshipExitConfirmation = 0;
    } else if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_A) {
        PlaySfx(0x18, 0x7F, 0x40);
        if (PauseConfirmationSelection == 0) {
            lbl_80690FF0 = MENU_STATE;
            ScreenTransitionNextMenu = MENU_MAIN;
            ScreenTransitionNextMenuUnusedArg = 1;
            TransitionStateMaybe = TRANSITION_FADING;
            ScreenTransitionFlags = 0x50000000;
            FadeTransitionStartAlpha = 0x80;
            GameKind.kind = 0;
            GameKind.numPlayers = 1;
            PlayerWhoPaused = 0;
            FadeOutMusic(0);
        } else {
            IsChampionshipExitConfirmation = 0;
        }
    } else if (ButtonDownBitfield[PlayerWhoPaused] & (PAD_BUTTON_UP | PAD_BUTTON_DOWN)) {
        if (PauseConfirmationSelection == 0 && (ButtonDownBitfield[0] & PAD_BUTTON_DOWN)) {
            PauseConfirmationSelection = 1;
            PlaySfx(0x92, 0x7F, 0x40);
        } else if (PauseConfirmationSelection == 1 && (ButtonDownBitfield[0] & PAD_BUTTON_UP)) {
            PauseConfirmationSelection = 0;
            PlaySfx(0x92, 0x7F, 0x40);
        }
    }
}

void UpdateChampionshipRetireConfirmation(void) {
    if (PlayerWindowToRender != PlayerWhoPaused) {
        return;
    }
    UpdateButtonBitmasks();
    if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_START) {
        TransitionStateMaybe = TRANSITION_DONE;
        PlaySfx(0x24, 0x7F, 0x40);
        ResumeAllSfxAndMusic();
    } else if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_B) {
        IsChampionshipRetireConfirmation = 0;
        PlaySfx(0x24, 0x7F, 0x40);
    } else if (ButtonDownBitfield[PlayerWhoPaused] & PAD_BUTTON_A) {
        PlaySfx(0x18, 0x7F, 0x40);
        if (PauseConfirmationSelection == 0) {
            TransitionStateMaybe = TRANSITION_DONE;
            lbl_80691828 = 1;
            RaceContexts[0].retireStatus = 4;
            PlayRetireMusic();
            ResumeAllSfxAndMusic();
            ResumeRumbleAfterPause();
        } else {
            IsChampionshipRetireConfirmation = 0;
        }
    } else if (ButtonDownBitfield[PlayerWhoPaused] & (PAD_BUTTON_UP | PAD_BUTTON_DOWN)) {
        if (PauseConfirmationSelection == 0 && (ButtonDownBitfield[0] & PAD_BUTTON_DOWN)) {
            PauseConfirmationSelection = 1;
            PlaySfx(0x92, 0x7F, 0x40);
        } else if (PauseConfirmationSelection == 1 && (ButtonDownBitfield[0] & PAD_BUTTON_UP)) {
            PauseConfirmationSelection = 0;
            PlaySfx(0x92, 0x7F, 0x40);
        }
    }
}

void DrawPauseMenuDarkFilter(void) {
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetNumTexGens(0);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(0, 0);
    GXColor1u32(0x20202080);
    GXPosition2s16(640, 0);
    GXColor1u32(0x20202080);
    GXPosition2s16(640, 500);
    GXColor1u32(0x20202080);
    GXPosition2s16(0, 500);
    GXColor1u32(0x20202080);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// fabricated
static u32 PausePulseColor(void) {
    return ((s32)(255.0f * (1.0f - PausePulse) + 80.0f * PausePulse) << 24)
         | ((s32)(200.0f * (1.0f - PausePulse) + 80.0f * PausePulse) << 16)
         | ((s32)(0.0f * (1.0f - PausePulse) + 80.0f * PausePulse) << 8) | 0xFF;
}

void DrawChampionshipPauseMenuList(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    for (i = 0; i < 5; i++) {
        if (ChampionshipPauseLines[i] == -1) {
            skipped++;
            continue;
        }
        PauseSpritePtr->descriptor = ChampionshipPauseLines[i];
        if (PauseMenuSelection == i - skipped) {
            PauseSpritePtr->color1 = PausePulseColor();
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        } else {
            PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        }
    }
}

void DrawStuntModePauseMenuList(void) {
    int i;
    int skipped = 0;

    if (GameKind.kind == 2 && GameKind.course == 0) {
        for (i = 0; i < 5; i++) {
            if (StuntCourse0PauseLines[i] == -1) {
                skipped++;
                continue;
            }
            PauseSpritePtr->descriptor = StuntCourse0PauseLines[i];
            if (PauseMenuSelection == i - skipped) {
                PauseSpritePtr->color1 = PausePulseColor();
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            } else {
                PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            }
        }
    } else if (PasswordAcceptedOrDolphinMode == 0) {
        for (i = 0; i < 5; i++) {
            if (StuntPauseLines[i] == -1) {
                skipped++;
                continue;
            }
            PauseSpritePtr->descriptor = StuntPauseLines[i];
            if (PauseMenuSelection == i - skipped) {
                PauseSpritePtr->color1 = PausePulseColor();
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            } else {
                PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            }
        }
    } else {
        for (i = 0; i < 4; i++) {
            if (StuntShortPauseLines[i] == -1) {
                skipped++;
                continue;
            }
            PauseSpritePtr->descriptor = StuntShortPauseLines[i];
            if (PauseMenuSelection == i - skipped) {
                PauseSpritePtr->color1 = PausePulseColor();
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            } else {
                PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            }
        }
    }
}

void DrawTimeAttackPauseMenuList(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    if (PasswordAcceptedOrDolphinMode == 0) {
        for (i = 0; i < 5; i++) {
            if (TimeAttackPauseLines[i] == -1) {
                skipped++;
                continue;
            }
            PauseSpritePtr->descriptor = TimeAttackPauseLines[i];
            if (PauseMenuSelection == i - skipped) {
                PauseSpritePtr->color1 = PausePulseColor();
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            } else {
                PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            }
        }
    } else {
        for (i = 0; i < 4; i++) {
            if (TimeAttackShortPauseLines[i] == -1) {
                skipped++;
                continue;
            }
            PauseSpritePtr->descriptor = TimeAttackShortPauseLines[i];
            if (PauseMenuSelection == i - skipped) {
                PauseSpritePtr->color1 = PausePulseColor();
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            } else {
                PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
                DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
            }
        }
    }
}

void DrawMultiplayerPauseMenuList(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    for (i = 0; i < 5; i++) {
        if (MultiplayerPauseLines[i] == -1) {
            skipped++;
            continue;
        }
        PauseSpritePtr->descriptor = MultiplayerPauseLines[i];
        if (PauseMenuSelection == i - skipped) {
            PauseSpritePtr->color1 = PausePulseColor();
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        } else {
            PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        }
    }
}

void DrawFreeRoamPauseMenuList(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    for (i = 0; i < 5; i++) {
        if (FreeRoamPauseLines[i] == -1) {
            skipped++;
            continue;
        }
        PauseSpritePtr->descriptor = FreeRoamPauseLines[i];
        if (PauseMenuSelection == i - skipped) {
            PauseSpritePtr->color1 = PausePulseColor();
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        } else {
            PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        }
    }
}

void DrawPauseMenuOptions(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    for (i = 0; i < 5; i++) {
        if (OptionsPauseLines[i] == -1) {
            skipped++;
            continue;
        }
        PauseSpritePtr->descriptor = OptionsPauseLines[i];
        if (PauseMenuSelection == i - skipped) {
            PauseSpritePtr->color1 = PausePulseColor();
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        } else {
            PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        }
    }
}

void DrawTutorialPauseMenuList(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    for (i = 0; i < 6; i++) {
        if (TutorialPauseLines[i] == -1) {
            skipped++;
            continue;
        }
        PauseSpritePtr->descriptor = TutorialPauseLines[i];
        if (PauseMenuSelection == i - skipped) {
            PauseSpritePtr->color1 = PausePulseColor();
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        } else {
            PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
            DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
        }
    }
}

void DrawChampionshipExitConfirmationList(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    for (i = 0; i < 5; i++) {
        if (ExitConfirmationLines[i] == -1) {
            skipped++;
            continue;
        }
        PauseSpritePtr->descriptor = ExitConfirmationLines[i];
        PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
        DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
    }
    if (PauseConfirmationSelection != 0) {
        PauseSpritePtr->descriptor = 7;
        PauseSpritePtr->color1 = PausePulseColor();
        DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[4]);
    } else {
        PauseSpritePtr->descriptor = 19;
        PauseSpritePtr->color1 = PausePulseColor();
        DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[3]);
    }
    PauseSpritePtr->alpha = 0xFF;
}

void DrawChampionshipRetireConfirmationList(void) {
    int i;
    int skipped = 0;
    PAD_STACK(8);

    for (i = 0; i < 5; i++) {
        if (RetireConfirmationLines[i] == -1) {
            skipped++;
            continue;
        }
        PauseSpritePtr->descriptor = RetireConfirmationLines[i];
        PauseSpritePtr->color1 = PAUSE_LINE_COLOR;
        DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[i]);
    }
    if (PauseConfirmationSelection != 0) {
        PauseSpritePtr->descriptor = 7;
        PauseSpritePtr->color1 = PausePulseColor();
        DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[4]);
    } else {
        PauseSpritePtr->descriptor = 19;
        PauseSpritePtr->color1 = PausePulseColor();
        DrawSpriteTinted(PauseSpritePtr, PAUSE_LINE_X, PauseLineY[3]);
    }
    PauseSpritePtr->alpha = 0xFF;
}

// fabricated
static void RestoreButtonsAfterPause(void) {
    int i;

    for (i = 0; i < 4; i++) {
        ButtonPressedBitfield[i] = PadStatus[i].button;
        PreviousButtonBitfield[i] = PauseSavedButtons[i];
        ButtonDownBitfield[i] = ButtonPressedBitfield[i] & ~PreviousButtonBitfield[i];
        ButtonUpBitfield[i] = PreviousButtonBitfield[i] & ~ButtonPressedBitfield[i];
    }
}

// TODO: RestoreButtonsAfterPause's unrolled loop differs in registers and address temps: the original keeps `i` in r29
// (ours r30), never uses r10 or r11, and has `addi; stw` where ours has `stwu`. Its frame is 8 bytes bigger for the extra saved r29.
s32 UpdatePauseMenuAndInputsMaybe(void) {
    int i;

    if (TransitionStateMaybe == TRANSITION_FADING) {
        return 1;
    }
    if (NextGameState == 10) {
        return 0;
    }
    for (PlayerWindowToRender = 0; PlayerWindowToRender < NumHumanPlayers; PlayerWindowToRender++) {
        if (RaceContexts[PlayerWindowToRender].retireStatus == 0 && RaceContexts[PlayerWindowToRender].raceFinished == 0
            && RaceContexts[PlayerWindowToRender].totalMisses < 5
            && (ButtonDownBitfield[PlayerWindowToRender] & PAD_BUTTON_START) && TransitionStateMaybe == TRANSITION_DONE
            && RaceControlModeMaybe == 3 && NextGameState != 9 && (ScreenTransitionFlags & 0x80000000) == 0
            && EndOfRacePhase != 3 && (NextGameState != TUTORIAL_STATE || lbl_80691844 != 1)) {
            lbl_80691828 = 0;
            EnterPauseMenu();
            for (i = 0; i < 4; i++) {
                PauseSavedButtons[i] = PreviousButtonBitfield[i];
            }
            return 1;
        }
    }
    if (TransitionStateMaybe != TRANSITION_DONE) {
        UpdatePausePulse();
        for (i = 0; i < NumHumanPlayers; i++) {
            PlayerWindowToRender = i;
            if (IsChampionshipExitConfirmation != 0) {
                UpdateChampionshipExitConfirmation();
            } else if (IsChampionshipRetireConfirmation != 0) {
                UpdateChampionshipRetireConfirmation();
            } else {
                UpdatePauseMenu();
            }
        }
        PlayerWindowToRender = 0;
        if (TransitionStateMaybe != TRANSITION_DONE) {
            return 1;
        }
        RestoreButtonsAfterPause();
        CopyPadsToPlayerInputs();
    }
    return 0;
}

void DrawPauseMenu(void) {
    NumHumanPlayers = 1;
    PlayerWindowToRender = 0;
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
    GXSetScissorBoxOffset(0, 0);
    Setup2DRenderState();
    if (PauseSpritePtr != NULL) {
        DrawPauseMenuDarkFilter();
        PauseSpritePtr->descriptor = 1;
        DrawSpriteUntinted(PauseSpritePtr, 153.0f, 113.0f);
        PauseSpritePtr->flags |= 8;
        DrawSpriteUntinted(PauseSpritePtr, 320.0f, 113.0f);
        PauseSpritePtr->flags = 0;
        if (IsChampionshipExitConfirmation != 0) {
            DrawChampionshipExitConfirmationList();
        } else if (IsChampionshipRetireConfirmation != 0) {
            DrawChampionshipRetireConfirmationList();
        } else {
            switch (GameKind_80690fe6) {
            case 0:
                DrawChampionshipPauseMenuList();
                break;
            case 1:
                DrawTimeAttackPauseMenuList();
                break;
            case 2:
                DrawStuntModePauseMenuList();
                break;
            case 3:
                DrawMultiplayerPauseMenuList();
                break;
            case 5:
                DrawTutorialPauseMenuList();
                break;
            case 7:
                DrawPauseMenuOptions();
                break;
            case 4:
                DrawFreeRoamPauseMenuList();
                break;
            }
        }
    } else {
        DrawPauseMenuDarkFilter();
    }
    NumHumanPlayers = GameKind.numPlayers;
    SetupWindowViewportAndCamera();
}
