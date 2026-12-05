#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <musyx.h>
#include <stdlib.h>
#include <wr/quickview.h>
#include "placeholder.h"
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/sprite.h>
#include <wr/MTHPMain.h>
#include <wr/wrCamera.h>
#include <wr/wrEffects.h>
#include <wr/wrjetski.h>
#include <wr/wrMain.h>
#include <wr/wrMemCard.h>
#include <wr/wrMusic.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrTransition.h>
#include <wr/wrTutorial.h>

// The tutorial: its menu of lessons, the demo movie of each lesson, and the checks that the player did what the lesson asked.
// Menu screen 0 is the top menu, screen 1 picks a group of lessons, and screens 2 to 6 list the lessons of a group.

// One control-hint sprite shown during a lesson's demo movie.
typedef struct TutorialControlHint {
    s32 startFrame; // 0x0: shown once TutorialMovieFrame >= this; -1 ends the list
    s32 x; // 0x4
    s32 y; // 0x8
    s32 spriteIdx; // 0xC: index into TutorialControlSprites
} TutorialControlHint;

#define NUM_TUTOR_TEXTURES 103
#define NUM_CONTROL_TEXTURES 23
#define NUM_LESSONS 23

// Not decompiled yet
void ClearRainDroplets(void);
void InitRaceTutorialHudState(void);

extern s32 MovieFinished;
extern s16 MemCardScreenActive;
extern s16 TransitionStateMaybe;
extern u32 ScreenTransitionFlags;
extern s32 NextGameState;
extern s32 GameStateAfterTransition;
extern s16 KeepCourseDataLoadedMaybe;
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern s32 ButtonDownBitfield[];
extern GXRenderModeObj* pRenderMode;
extern Mtx IdentityMtx;
extern Mtx44 ScreenOrthoProjMtx; // orthographic projection for the HUD
extern s32 TutorialPauseDisabled; // set when a lesson succeeds
extern JetSki JetSkis[];
extern s16 IsMeterTurboActive[];
extern u16 RiderAnimEventFrames[][21];

// x of the sprite of the selected lesson's description, per frame of its slide-in
static s16 TutorialSlideInOffsets[8] = { -220, -150, -100, -60, -20, 0, 15, 30 };

static SpriteDrawEntry TutorialMenuSprites[62] = {
    { 167, 0, 97, 0, 1, 0, { 255, 255, 255, 255 } },
    { 167, 0, 98, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 94, 0, 1, 0, { 255, 255, 255, 255 } },
    { 200, 316, 95, 0, 1, 0, { 255, 255, 255, 255 } },
    { 19, 73, 75, 0, 1, 0, { 255, 255, 255, 255 } },
    { 19, 73, 76, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 19, 73, 77, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 19, 73, 78, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 19, 213, 79, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 19, 213, 80, 0, 1, 0, { 255, 255, 255, 255 } },
    { 19, 213, 81, 0, 1, 0, { 255, 255, 255, 255 } },
    { 19, 213, 82, 0, 1, 0, { 255, 255, 255, 255 } },
    { 22, 81, 100, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 22, 121, 100, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 22, 161, 100, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 22, 221, 100, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 22, 261, 100, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 22, 301, 100, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 86, 83, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 126, 72, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 166, 102, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 226, 91, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 266, 96, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 306, 101, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 226, 96, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 27, 266, 101, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 558, 35, 93, 0, 1, 0, { 255, 255, 255, 255 } },
    { 27, 382, 92, 0, 1, 0, { 255, 255, 255, 255 } },
    { 257, 84, 69, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 257, 84, 70, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 257, 84, 71, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 44, 87, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 94, 87, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 144, 87, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 194, 87, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 244, 87, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 294, 87, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 44, 88, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 94, 88, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 144, 88, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 194, 88, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 244, 88, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 294, 88, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 44, 89, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 94, 89, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 144, 89, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 194, 89, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 244, 89, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 294, 89, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 44, 90, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 94, 90, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 144, 90, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 194, 90, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 244, 90, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 228, 294, 90, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 485, 411, 99, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 13, 35, 84, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 13, 35, 85, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 13, 35, 86, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 13, 35, 73, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 13, 35, 74, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { -1, -1, 0, 0, 1, 0, { 255, 255, 255, 255 } },
};

static SpriteDrawEntry TutorialScreen2Sprites[19] = {
    { 278, 50, 57, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 100, 66, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 150, 60, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 200, 39, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 250, 63, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 300, 33, 0, 1, 0, { 255, 255, 255, 255 } },
    { 30, 338, 58, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 67, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 61, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 40, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 64, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 34, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 59, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 68, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 62, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 41, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 65, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 35, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { -1, -1, 0, 0, 1, 0, { 255, 255, 255, 255 } },
};

static SpriteDrawEntry TutorialScreen3Sprites[19] = {
    { 278, 50, 24, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 100, 51, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 150, 45, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 200, 48, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 250, 42, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 300, 27, 0, 1, 0, { 255, 255, 255, 255 } },
    { 30, 338, 25, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 52, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 46, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 49, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 43, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 28, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 26, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 53, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 47, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 50, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 44, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 29, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { -1, -1, 0, 0, 1, 0, { 255, 255, 255, 255 } },
};

static SpriteDrawEntry TutorialScreen4Sprites[10] = {
    { 278, 50, 36, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 100, 54, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 150, 30, 0, 1, 0, { 255, 255, 255, 255 } },
    { 30, 338, 37, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 55, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 31, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 38, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 56, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 32, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { -1, -1, 0, 0, 1, 0, { 255, 255, 255, 255 } },
};

static SpriteDrawEntry TutorialScreen5Sprites[16] = {
    { 278, 50, 21, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 100, 18, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 150, 12, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 200, 15, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 250, 9, 0, 1, 0, { 255, 255, 255, 255 } },
    { 30, 338, 22, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 19, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 13, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 16, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 10, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 23, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 20, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 14, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 17, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 11, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { -1, -1, 0, 0, 1, 0, { 255, 255, 255, 255 } },
};

static SpriteDrawEntry TutorialScreen6Sprites[10] = {
    { 278, 50, 0, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 100, 6, 0, 1, 0, { 255, 255, 255, 255 } },
    { 278, 150, 3, 0, 1, 0, { 255, 255, 255, 255 } },
    { 30, 338, 1, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 7, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 30, 338, 4, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 2, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 8, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 28, 359, 5, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { -1, -1, 0, 0, 1, 0, { 255, 255, 255, 255 } },
};

static SpriteDrawEntry TutorialControlSprites[24] = {
    { 0, 0, 8, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 0, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 1, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 20, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 21, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 22, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 13, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 17, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 19, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 7, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 11, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 16, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 4, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 5, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 18, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 6, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 10, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 15, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 2, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 3, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 12, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 14, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { 0, 0, 9, 0, 1, SPRITE_HIDDEN, { 255, 255, 255, 255 } },
    { -1, -1, 0, 0, 1, 0, { 255, 255, 255, 255 } },
};

static TutorialControlHint TutorialControlHints[23][5] = {
    {
        { 0, 251, 382, 1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 10 },
        { 0, 304, 397, 21 },
        { 0, 329, 382, 11 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 12 },
        { 0, 304, 397, 21 },
        { 0, 329, 382, 13 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 6 },
        { 0, 304, 397, 21 },
        { 0, 329, 382, 7 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 5 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 2 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, 0 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 309, 382, 8 },
        { 0, 367, 382, 9 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 309, 382, 20 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 309, 382, 15 },
        { 0, 376, 423, 0 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 309, 382, 16 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 309, 382, 17 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 309, 382, 14 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 318, 423, 0 },
        { 0, 251, 382, 15 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 19 },
        { 0, 312, 423, 0 },
        { 0, 309, 382, 8 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 18 },
        { 0, 312, 423, 0 },
        { 0, 309, 382, 9 },
        { -1, -1, -1, -1 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 312, 423, 0 },
        { 0, 309, 382, 2 },
        { 0, 367, 382, 14 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 312, 423, 0 },
        { 0, 309, 382, 2 },
        { 0, 367, 382, 16 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 312, 423, 0 },
        { 0, 309, 382, 2 },
        { 0, 367, 382, 17 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 312, 423, 0 },
        { 0, 309, 382, 2 },
        { 0, 367, 382, 18 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 251, 382, 22 },
        { 0, 312, 423, 0 },
        { 0, 309, 382, 2 },
        { 0, 367, 382, 19 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 254, 423, 0 },
        { 0, 251, 382, 2 },
        { 0, 309, 382, 15 },
        { 0, 376, 423, 0 },
        { -1, -1, -1, -1 },
    },
    {
        { 0, 254, 423, 0 },
        { 0, 251, 382, 2 },
        { 0, 309, 382, 18 },
        { 0, 370, 423, 0 },
        { 0, 367, 382, 9 },
    },
    {
        { 0, 254, 423, 0 },
        { 0, 251, 382, 2 },
        { 0, 309, 382, 19 },
        { 0, 370, 423, 0 },
        { 0, 367, 382, 8 },
    },
};

// The demo movie of each lesson
static char* TutorialMovies[NUM_LESSONS] = {
    "movies/tut03.mvm", "movies/tut04.mvm", "movies/tut05.mvm", "movies/tut06.mvm", "movies/tut10.mvm",
    "movies/tut09.mvm", "movies/tut08.mvm", "movies/tut21.mvm", "movies/tut20.mvm", "movies/tut18.mvm",
    "movies/tut19.mvm", "movies/tut17.mvm", "movies/tut11.mvm", "movies/tut13.mvm", "movies/tut12.mvm",
    "movies/tut22.mvm", "movies/tut24.mvm", "movies/tut23.mvm", "movies/tut54.mvm", "movies/tut25.mvm",
    "movies/tut14.mvm", "movies/tut15.mvm", "movies/tut16.mvm",
};

// How many lessons each menu screen lists; only screens 2 to 6 have lessons.
static s32 TutorialLessonsPerGroup[8] = { 0, 0, 6, 6, 3, 5, 3, 0 };

// The voice clips of each lesson: its title, then its instructions
static const u8 TutorialLessonInstructionVoices[NUM_LESSONS + 1] = "\"#$%)('43120*,+576U8-./";
static const u8 TutorialLessonTitleVoices[NUM_LESSONS + 1] = ":;<=>H?@ABCDEFGMNOVPJKL";

static GXTexObj TutorTexObjs[NUM_TUTOR_TEXTURES];
static GXTexObj ControlTexObjs[NUM_CONTROL_TEXTURES];
static s32 TutorialMenuCursor[8]; // the selected line, per menu screen
static s16 TutorialTrickHistory[32]; // JetSkis[0].trickState of the last 32 frames
static s16 TutorialAirHistory[16]; // whether the jet ski was off a ramp in the air, the last 16 frames
static DVDFileInfo TutorialTplFileInfos[2];
static FileContents TutorialTplFiles[2]; // misc/tutor.tpl, misc/control.tpl

// Globals are laid out in reverse declaration order.
Mtx TutorialPosMtx;
u8 TutorialLessonCleared[8][8]; // [screen][lesson], saved to the memory card

s32 TutorialPhase = -1; // -1 not in the tutorial, 0 menu, 1 ?, 2 doing a lesson
s32 PassiveTurboRechargeEnabled = 1;
static GXColor TutorialHighlightColorA = { 255, 200, 0, 255 };
static GXColor TutorialHighlightColorB = { 80, 80, 80, 255 };
static u8 TutorialFadeInAlphaRamp[8] = { 0x00, 0x08, 0x10, 0x20, 0x30, 0x40, 0x46, 0x60 };
static s32 TutorialPraiseSprite = 28; // the TutorialMenuSprites shown when a lesson succeeds, 28 to 30
// TODO: the original has 0xC more bytes of zeros after this in .sdata, unreferenced

static TEXPalettePtr TutorTpl;
static TEXPalettePtr ControlTpl;
static GXTexObj* SpriteTexObjs;
// An enum, not an s32: a constant stored to it isn't forwarded to the next read.
enum TutorialMenuScreenId {
    TUTORIAL_SCREEN_TOP,
    TUTORIAL_SCREEN_GROUPS,
    TUTORIAL_SCREEN_LESSONS // 2 to 6: the lessons of one group
};
static enum TutorialMenuScreenId TutorialMenuScreen;
static char TutorialPrevStickX;
static char TutorialPrevStickY; // or the d-pad; 0 after a long hold, to repeat
static s32 TutorialStickHoldFrames; // signed by direction
static SpriteDrawEntry* TutorialCurrentLessonSprites;
static s32 TutorialMoviePlaying;
static s32 TutorialLastMovieLesson;
static s32 TutorialAllClearedPending; // the menu plays a jingle and moves the cursor to the new item
static s32 TutorialMovieSfxPlayed; // lesson 4's movie plays a sound at frame 316
static s32 TutorialReturnToMenuTimer;
static s16 TutorialLessonSucceeded;
static OSTick TutorialSuccessTick;
static s16 TutorialTrickHistoryPos;
static s16 TutorialAirHistoryPos;
static s32 TutorialCurrentLesson;
static s32 TutorialMovieFrame;
static s32 TutorialCurrentLessonGroup;
static s32 TutorialLessonEndState; // 1 while the praise voice plays, then -1
static GXColor TutorialHighlightColor;
static f32 TutorialHighlightBlend;
static f32 TutorialHighlightBlendStep;
static s8 TutorialMemCardChecked; // the save state machine ran on entering the tutorial
static s32 TutorialFadeInFrame;
static s32 TutorialSlideInFrame;
static s32 lbl_80691C74;
static s32 TutorialMovieFadeAlpha;
static s32 lbl_80691C7C;
static s32 TutorialLessonClearedTimer; // 8 frames after a lesson is first cleared
static s32 AllTutorialLessonsCleared;
static s32 TutorialMenuInputLock; // 130 frames after the last lesson is cleared
s32 TutorialPhaseRequest;
s32 TutorialReplayDemoFromPause;

static void ShowTutorialControlHints(s32 lesson);
static void HideAllTutorialLessonSprites(void);
static void UpdateTutorialMenu(void);
static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor);
static void ShowTutorialLessonClearedIcons(s32 screen);
static s32 GetTutorialLessonIndex(s32 screen, s32 cursor);
static void TutorialCheckSuccessConditionsMaybe_800e5298(void);

void LoadTutorialTPLs(void) {
    LoadFileAsync("misc/tutor.tpl", &TutorialTplFiles[0], &TutorialTplFileInfos[0], LoadFileCallback);
    LoadFileAsync("misc/control.tpl", &TutorialTplFiles[1], &TutorialTplFileInfos[1], LoadFileCallback);
}

// TODO: the original's frame is 8 bytes bigger, probably a missing inlined helper.
void InitTutorial(void) {
    s32 i;
    s32 group;
    s32 j;
    s32 total;
    s32 cleared;

    PAD_STACK(8);

    MovieFinished = 0;
    TutorTpl = TutorialTplFiles[0].addr;
    UnpackTexPalette(TutorTpl);
    ControlTpl = TutorialTplFiles[1].addr;
    UnpackTexPalette(ControlTpl);
    if (TutorTpl == NULL) {
        OSPanic(__FILE__, 231, "ERROR: unable to load tutor.tpl!\n");
    }
    if (TutorTpl->numDescriptors < NUM_TUTOR_TEXTURES) {
        OSPanic(__FILE__, 234, "ERROR: tutorial.tpl doesn't contain enough textures!\n");
    }
    for (i = 0; i < NUM_TUTOR_TEXTURES; i++) {
        TEXGetGXTexObjFromPalette(TutorTpl, &TutorTexObjs[i], i);
        GXInitTexObjLOD(&TutorTexObjs[i], GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    }
    SetTutorialTexObjs(TutorTexObjs);
    if (ControlTpl == NULL) {
        OSPanic(__FILE__, 255, "ERROR: unable to load control.tpl!\n");
    }
    if (ControlTpl->numDescriptors < NUM_CONTROL_TEXTURES) {
        OSPanic(__FILE__, 258, "ERROR: control.tpl doesn't contain enough textures!\n");
    }
    for (i = 0; i < NUM_CONTROL_TEXTURES; i++) {
        TEXGetGXTexObjFromPalette(ControlTpl, &ControlTexObjs[i], i);
        GXInitTexObjLOD(&ControlTexObjs[i], GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    }
    TutorialMenuScreen = 0;
    TutorialMenuCursor[0] = 0;
    TutorialMenuCursor[1] = 0;
    TutorialMenuCursor[2] = 0;
    TutorialMenuCursor[3] = 0;
    TutorialMenuCursor[4] = 0;
    TutorialMenuCursor[5] = 0;
    TutorialMenuCursor[6] = 0;
    HideAllTutorialLessonSprites();
    lbl_80691C74 = 0;
    TutorialLessonClearedTimer = 0;
    AllTutorialLessonsCleared = 0;
    TutorialMenuInputLock = 0;
    for (group = 0, total = 0, cleared = 0; group < 8; group++) {
        for (j = 0; j < TutorialLessonsPerGroup[group]; j++, total++) {
            if (TutorialLessonCleared[group][j] == 1) {
                cleared++;
            }
        }
    }
    if (cleared == total) {
        AllTutorialLessonsCleared = 1;
        TutorialMenuCursor[TutorialMenuScreen] = 2;
    }
    TutorialHighlightColor = TutorialHighlightColorA;
    TutorialHighlightBlend = 0.0f;
    TutorialHighlightBlendStep = 1.0f / 16;
    SetupTutorialMenuScreenSprites(0, TutorialMenuCursor[TutorialMenuScreen]);
    TutorialPhaseRequest = 0;
    TutorialPhase = 0;
    TutorialReplayDemoFromPause = 0;
    PassiveTurboRechargeEnabled = 1;
    ShowTutorialControlHints(-1);
    if (TutorialPhase != 1) {
        QueueVoiceSfx(0x20, 0, 0xFFFF, 0, 0, 4);
        QueueVoiceSfx(0x21, 0, 0xFFFE, 30, 0, 4);
    }
    SaveConfirmPopupInit();
    GameStateAfterTransition = 15;
    TutorialMemCardChecked = 0;
    if (TutorialPhase == 0) {
        SndVolume(0, 0, 4);
    } else {
        SndVolume(127, 0, 4);
    }
    TutorialAllClearedPending = 0;
    TutorialStickHoldFrames = 0;
    TutorialPauseDisabled = 0;
}

void UpdateRaceTutorial(void) {
    s32 i;
    s32 n;
    s32 count;

    if (GameStateAfterTransition != 15 && TutorialMemCardChecked == 0) {
        UpdateMemCardSaveStateMachine();
        if (MemCardScreenActive != 0) {
            return;
        }
        TutorialMemCardChecked = 1;
    }
    if (TransitionStateMaybe == 12 || (ScreenTransitionFlags & 0x80000000)) {
        return;
    }
    if (TutorialPhaseRequest != TutorialPhase || lbl_80691C7C == 1) {
        TutorialPhase = TutorialPhaseRequest;
        lbl_80691C7C = 0;
        if (TutorialPhase == 0) {
            SndVolume(0, 0, 4);
        } else {
            SndVolume(127, 0, 4);
        }
        switch (TutorialPhase) {
        case 0:
            TutorialHighlightColor = TutorialHighlightColorA;
            TutorialHighlightBlend = 0.0f;
            TutorialHighlightBlendStep = 1.0f / 16;
            if (TutorialReplayDemoFromPause != 0) {
                TutorialSlideInFrame = 7;
            }
            HideAllTutorialLessonSprites();
            SetupTutorialMenuScreenSprites(0, TutorialMenuCursor[0]);
            SetupTutorialMenuScreenSprites(1, TutorialMenuCursor[1]);
            SetupTutorialMenuScreenSprites(TutorialMenuScreen, TutorialMenuCursor[TutorialMenuScreen]);
            ScreenTransitionFlags = 0x80000001;
            if (TutorialReplayDemoFromPause == 0) {
                ShowTutorialControlHints(-1);
            } else {
                TutorialCurrentLesson = GetTutorialLessonIndex(TutorialMenuScreen, TutorialMenuCursor[TutorialMenuScreen]);
                ShowTutorialControlHints(TutorialCurrentLesson);
            }
            TutorialMovieFrame = -1;
            TutorialMoviePlaying = 0;
            TutorialMovieFadeAlpha = 255;
            PassiveTurboRechargeEnabled = 1;
            return;
        case 1:
            break;
        case 2:
            StopTHPVideoAndFree();
            for (i = 0; TutorialMenuSprites[i].x != -1 && TutorialMenuSprites[i].y != -1; i++) {
                TutorialMenuSprites[i].flags = SPRITE_HIDDEN;
            }
            TutorialMenuSprites[TutorialMenuScreen + 54].flags = 0;
            for (i = 0; i < TutorialLessonsPerGroup[TutorialMenuScreen] * 2; i++) {
                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;
            }
            count = TutorialLessonsPerGroup[TutorialMenuScreen];
            n = count * 2;
            for (i = n; i <= n + count - 1; i++) {
                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;
            }
            TutorialCurrentLessonSprites[n + TutorialMenuCursor[TutorialMenuScreen]].flags = 0;
            KeepCourseDataLoadedMaybe = 1;
            InitJetSkis();
            InitCameras();
            InitJetSkiWaterEffects();
            ClearRainDroplets();
            InitRaceTutorialHudState();
            SetTurboMeter(0, 0);
            KeepCourseDataLoadedMaybe = 0;
            ScreenTransitionFlags = 0x80000001;
            TutorialLessonEndState = 0;
            TutorialMoviePlaying = 0;
            TutorialReplayDemoFromPause = 0;
            TutorialReturnToMenuTimer = 0;
            TutorialPauseDisabled = 0;
            for (i = 0; i < 32; i++) {
                TutorialTrickHistory[i] = -1;
            }
            break;
        }
    }
    switch (TutorialPhase) {
    case 0:
        UpdateTutorialMenu();
        if (TutorialMoviePlaying != 0) {
            ShowTutorialControlHints(TutorialCurrentLesson);
        } else {
            ShowTutorialControlHints(-1);
        }
        break;
    case 1:
        break;
    case 2:
        TutorialCheckSuccessConditionsMaybe_800e5298();
        ShowTutorialControlHints(TutorialCurrentLesson);
        break;
    }
}

static void UpdateTutorialMenu(void) {
    s8 stickY;
    s32 lesson;
    f32 blend;
    f32 invBlend;

    if (TutorialLessonClearedTimer > 0) {
        TutorialLessonClearedTimer--;
        if (TutorialLessonClearedTimer == 2) {
            SndFXAssignVolGroup2FXId(0x90, 0xFE);
            PlaySfx(0x90, 127, 64);
            SndFXAssignVolGroup2FXId(0x90, 4);
            if (TutorialAllClearedPending != 0) {
                QueueVoiceSfx(0x39, 0, 0xFFFA, 38, 0, 4);
            }
        }
        return;
    }

    stickY = PadStatus[0].stickY;
    if (stickY == 0 && (PadStatus[0].button & PAD_BUTTON_UP)) {
        stickY = 127;
    } else if (stickY == 0 && (PadStatus[0].button & PAD_BUTTON_DOWN)) {
        stickY = -127;
    }
    if (TutorialMoviePlaying != 0) {
        THPMovieUpdate();
        TutorialMovieFrame++;
    }

    if (TutorialMenuScreen == 0) {
        if (stickY > 64 && TutorialPrevStickY < 64 && TutorialMenuInputLock == 0) {
            if (TutorialMenuCursor[TutorialMenuScreen] != 0) {
                PlaySfx(0x92, 127, 64);
            }
            if (TutorialMenuCursor[TutorialMenuScreen] == 1) {
                TutorialMenuCursor[1] = 0;
                TutorialMenuCursor[TutorialMenuScreen] = 0;
            } else if (TutorialMenuCursor[TutorialMenuScreen] == 2 && AllTutorialLessonsCleared != 0) {
                TutorialMenuCursor[1] = 1;
                TutorialMenuCursor[TutorialMenuScreen] = 1;
            }
            TutorialStickHoldFrames = 1;
        } else if (stickY < -64 && TutorialPrevStickY > -64 && TutorialMenuInputLock == 0) {
            if (AllTutorialLessonsCleared != 0 && TutorialMenuCursor[TutorialMenuScreen] != 2) {
                PlaySfx(0x92, 127, 64);
            } else if (AllTutorialLessonsCleared == 0 && TutorialMenuCursor[TutorialMenuScreen] != 1) {
                PlaySfx(0x92, 127, 64);
            }
            if (TutorialMenuCursor[TutorialMenuScreen] == 0) {
                TutorialMenuCursor[1] = 1;
                TutorialMenuCursor[TutorialMenuScreen] = 1;
            } else if (TutorialMenuCursor[TutorialMenuScreen] == 1 && AllTutorialLessonsCleared != 0) {
                TutorialMenuCursor[TutorialMenuScreen] = 2;
            }
            TutorialStickHoldFrames = -1;
        } else if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && TutorialMenuInputLock == 0) {
            PlaySfx(0x18, 127, 64);
            if (TutorialMenuCursor[0] != 2) {
                TutorialMenuScreen = 1;
                TutorialFadeInFrame = 0;
                if (TutorialMenuCursor[0] == 1 && TutorialMenuCursor[TutorialMenuScreen] == 0) {
                    TutorialMenuCursor[TutorialMenuScreen] = 1;
                }
            } else {
                TransitionStateMaybe = 12;
                ScreenTransitionFlags = 0x40000000;
                GameStateAfterTransition = 5;
                GameKind.course = 0;
                GameKind.difficulty = 0;
                GameKind.numPlayers = 1;
                GameKind.numCharacters = 1;
                GameKind.kind = 2;
                FadeOutMusic(15);
                StopSoundQueueHeadEntry();
                ResetSoundQueue();
            }
        } else if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && TutorialMenuInputLock == 0) {
            TransitionStateMaybe = 12;
            ScreenTransitionFlags = 0x40000000;
            GameStateAfterTransition = 4;
            SndSilence();
            ResetSoundQueue();
            PlaySfx(0x17, 127, 64);
            FadeOutMusic(15);
        }
    } else if (TutorialMenuScreen == 1) {
        if (stickY > 64 && TutorialPrevStickY < 64 && TutorialMenuInputLock == 0) {
            if (TutorialMenuCursor[TutorialMenuScreen] == 2) {
                PlaySfx(0x92, 127, 64);
                TutorialMenuCursor[TutorialMenuScreen] = 1;
                TutorialFadeInFrame = 0;
                TutorialStickHoldFrames = 1;
            } else if (TutorialMenuCursor[TutorialMenuScreen] == 1 && TutorialMenuCursor[0] != 1) {
                PlaySfx(0x92, 127, 64);
                TutorialMenuCursor[TutorialMenuScreen] = 0;
                TutorialFadeInFrame = 0;
                TutorialStickHoldFrames = 1;
            }
        } else if (stickY < -64 && TutorialPrevStickY > -64 && TutorialMenuInputLock == 0) {
            if (TutorialMenuCursor[TutorialMenuScreen] == 0) {
                PlaySfx(0x92, 127, 64);
                TutorialMenuCursor[TutorialMenuScreen] = 1;
                TutorialFadeInFrame = 0;
                TutorialStickHoldFrames = -1;
            } else if (TutorialMenuCursor[TutorialMenuScreen] == 1) {
                PlaySfx(0x92, 127, 64);
                TutorialMenuCursor[TutorialMenuScreen] = 2;
                TutorialFadeInFrame = 0;
                TutorialStickHoldFrames = -1;
            }
        } else if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && TutorialMenuInputLock == 0) {
            PlaySfx(0x18, 127, 64);
            if (TutorialMenuCursor[0] == 0) {
                if (TutorialMenuCursor[TutorialMenuScreen] == 0) {
                    TutorialMenuScreen = 2;
                } else if (TutorialMenuCursor[TutorialMenuScreen] == 1) {
                    TutorialMenuScreen = 3;
                } else {
                    TutorialMenuScreen = 4;
                }
            } else if (TutorialMenuCursor[TutorialMenuScreen] == 1) {
                TutorialMenuScreen = 5;
            } else {
                TutorialMenuScreen = 6;
            }
            TutorialCurrentLesson = GetTutorialLessonIndex(TutorialMenuScreen, TutorialMenuCursor[TutorialMenuScreen]);
            TutorialMovieFadeAlpha = 255;
            TutorialMovieFrame = -1;
        } else if (ButtonDownBitfield[0] & PAD_BUTTON_B) {
            TutorialMenuScreen = 0;
            PlaySfx(0x17, 127, 64);
        }
    } else {
        if (stickY > 64 && TutorialPrevStickY < 64 && TutorialMoviePlaying == 0 && TutorialMenuInputLock == 0 &&
            TutorialReplayDemoFromPause == 0) {
            TutorialMenuCursor[TutorialMenuScreen]--;
            if (TutorialMenuCursor[TutorialMenuScreen] < 0) {
                TutorialMenuCursor[TutorialMenuScreen] = TutorialLessonsPerGroup[TutorialMenuScreen] - 1;
            }
            TutorialStickHoldFrames = 1;
            PlaySfx(0x92, 127, 64);
        } else if (stickY < -64 && TutorialPrevStickY > -64 && TutorialMoviePlaying == 0 && TutorialMenuInputLock == 0 &&
                   TutorialReplayDemoFromPause == 0) {
            TutorialMenuCursor[TutorialMenuScreen]++;
            if (TutorialMenuCursor[TutorialMenuScreen] >= TutorialLessonsPerGroup[TutorialMenuScreen]) {
                TutorialMenuCursor[TutorialMenuScreen] = 0;
            }
            TutorialStickHoldFrames = -1;
            PlaySfx(0x92, 127, 64);
        }
        lesson = GetTutorialLessonIndex(TutorialMenuScreen, TutorialMenuCursor[TutorialMenuScreen]);
        TutorialCurrentLesson = lesson;
        if (((ButtonDownBitfield[0] & PAD_BUTTON_A) || TutorialReplayDemoFromPause != 0) && TutorialMoviePlaying == 0 &&
            TutorialMenuInputLock == 0) {
            SndSilence();
            ResetSoundQueue();
            if (TutorialReplayDemoFromPause == 0) {
                PlaySfx(0x18, 127, 64);
            } else {
                TutorialMovieFadeAlpha = 255;
            }
            QueueVoiceSfx(TutorialLessonTitleVoices[lesson], 0, 0xFFFF, 5, 0, 4);
            TutorialLastMovieLesson = lesson;
            QueueVoiceSfx(TutorialLessonInstructionVoices[lesson], 0, 0xFFFE, 40, 0, 0x24);
            StopTHPVideoAndFree();
            LoadTPHMovie(TutorialMovies[lesson], 0);
            TutorialMovieSfxPlayed = 0;
            TutorialMoviePlaying = 1;
            TutorialMovieFrame = 0;
            TutorialLessonSucceeded = 0;
            if (TutorialReplayDemoFromPause == 0) {
                TutorialSlideInFrame = 0;
            }
        } else if ((ButtonDownBitfield[0] & PAD_BUTTON_A) && TutorialMenuInputLock == 0) {
            MovieFinished = 1;
            SndSilence();
            ResetSoundQueue();
            PlaySfx(0x18, 127, 64);
        } else if ((ButtonDownBitfield[0] & PAD_BUTTON_B) && TutorialMenuInputLock == 0) {
            if (TutorialMoviePlaying != 0) {
                SndSilence();
                ResetSoundQueue();
                StopTHPVideoAndFree();
                TutorialMoviePlaying = 0;
                ShowTutorialControlHints(-1);
                TutorialReplayDemoFromPause = 0;
                TutorialMovieFrame = -1;
                TutorialMovieFadeAlpha = 255;
                SetupTutorialMenuScreenSprites(1, TutorialMenuCursor[1]);
            } else {
                TutorialMenuScreen = 1;
            }
            PlaySfx(0x17, 127, 64);
        }
    }

    SetupTutorialMenuScreenSprites(0, TutorialMenuCursor[0]);
    if (TutorialMenuScreen != 0) {
        SetupTutorialMenuScreenSprites(1, TutorialMenuCursor[1]);
    }
    if (TutorialMenuScreen != 0 && TutorialMenuScreen != 1) {
        SetupTutorialMenuScreenSprites(TutorialMenuScreen, TutorialMenuCursor[TutorialMenuScreen]);
    }

    if (MovieFinished == 1) {
        MovieFinished = 0;
        TutorialPhaseRequest = 2;
        ScreenTransitionFlags = 0x80000000;
        if (TutorialCurrentLesson == 4) {
            PassiveTurboRechargeEnabled = 1;
        } else {
            PassiveTurboRechargeEnabled = 0;
        }
        SndSilence();
        ResetSoundQueue();
        if (TutorialLastMovieLesson >= 15) {
            QueueVoiceSfx(0x52, rand() % 3, 0xFFFD, 30, 0, 4);
        } else {
            QueueVoiceSfx(0x51, rand() % 3, 0xFFFD, 30, 0, 4);
        }
    } else if (TutorialMoviePlaying != 0 && TutorialMovieSfxPlayed == 0 && TutorialCurrentLesson == 4 &&
               GetTHPMovieCurrentFrame() >= 316) {
        TutorialMovieSfxPlayed = 1;
        SndFXAssignVolGroup2FXId(0x60, 0xFE);
        PlaySfx(0x60, 127, 64);
        SndFXAssignVolGroup2FXId(0x60, 4);
    }

    TutorialPrevStickX = PadStatus[0].stickX;
    TutorialPrevStickY = stickY;
    if (TutorialStickHoldFrames > 0) {
        if (TutorialPrevStickY > 64) {
            TutorialStickHoldFrames++;
        }
        if (TutorialStickHoldFrames > 10) {
            TutorialPrevStickY = 0;
        }
    } else {
        if (TutorialPrevStickY < -64) {
            TutorialStickHoldFrames--;
        }
        if (TutorialStickHoldFrames < -10) {
            TutorialPrevStickY = 0;
        }
    }

    blend = TutorialHighlightBlend;
    invBlend = 1.0f - blend;
    TutorialHighlightColor.r = TutorialHighlightColorA.r * invBlend + TutorialHighlightColorB.r * blend;
    TutorialHighlightColor.g = TutorialHighlightColorA.g * invBlend + TutorialHighlightColorB.g * blend;
    TutorialHighlightColor.b = TutorialHighlightColorA.b * invBlend + TutorialHighlightColorB.b * blend;
    TutorialHighlightBlend += TutorialHighlightBlendStep;
    if (TutorialHighlightBlend >= 1.0f || TutorialHighlightBlend <= 0.0f) {
        TutorialHighlightBlendStep = -TutorialHighlightBlendStep;
    }
    if (TutorialFadeInFrame + 1 < 8) {
        TutorialFadeInFrame++;
    }
    if (TutorialSlideInFrame + 1 < 8) {
        TutorialSlideInFrame++;
    }
    if (TutorialMoviePlaying != 0) {
        if (TutorialMovieFadeAlpha - 16 > 0) {
            TutorialMovieFadeAlpha -= 16;
        } else {
            TutorialMovieFadeAlpha = 0;
        }
    }
    if (TutorialMenuInputLock > 0) {
        TutorialMenuInputLock--;
    }
}

// TODO: 14 wrong lines, registers only: r4 and r5 are swapped around the loop that hides the lesson descriptions.
// In the original the hoisted SPRITE_HIDDEN takes r4 and the loop's temps and the count r5.
// mwcc_whatif: it matches when the backend keeps the value numbering copy of the lesson loop's last count load into
// the CSE temp for `n`, so the count takes the temp's early number; mwcc_explain --replay confirms that the count
// numbered anywhere before the loop body gives every register. Only one spelling does that and matches:
// `for (i = 0; i < (n = TutorialLessonsPerGroup[group]); i++)` with the hide loop reading that `n`, an assignment
// in a loop condition that docs/matching/regalloc-case-log-3.md doesn't allow, so it is left out for the user.
// Tried: the order of the declarations, `n` and `group` declared in the blocks, the loop bound without `n`, the
// if/else of the loop body flipped, rewrite_search (a narrower `n` swaps them back but adds an extsh), `j` for
// either loop, `n` before the lesson loop, `n + (n - 1)`, `i < n + n`, `i <= n * 2 - 1`, `n = i`, continuing the
// hide loop from the lesson loop's `i`, `int` or `u32` for `n`, `i` or `group`, a cast on the lesson loop's bound,
// a `while` hide loop, `i = n = ...`, setting TutorialCurrentLessonGroup first, an inline that hides a range of
// sprites (like the `n + count - 1` loop above), an inline that returns the count,
// a pointer to the count, a `count` local.
// `i <= n + (n - 1)` (or `n - 1 + n`, `n * 2 - 1`) fixes these registers (7 masked wrong lines) but emits
// `add; subi` for the bound where the original has `subi; add`, as `n + n - 1` does.
static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {
    GXColor white = { 255, 255, 255, 255 };
    s32 group;
    s32 i;
    s32 n;

    if (screen == 0) {
        TutorialHighlightColor.a = 255;
        for (i = 0; TutorialMenuSprites[i].x != -1 && TutorialMenuSprites[i].y != -1; i++) {
            TutorialMenuSprites[i].flags = SPRITE_HIDDEN;
        }
        for (i = 0; TutorialControlSprites[i].x != -1 && TutorialControlSprites[i].y != -1; i++) {
            TutorialControlSprites[i].flags = SPRITE_HIDDEN;
        }
        TutorialMenuSprites[0].flags = 0;
        TutorialMenuSprites[2].flags = 0;
        TutorialMenuSprites[3].flags = 0;
        if (AllTutorialLessonsCleared == 1 && (TutorialAllClearedPending == 0 || IsSoundQueueEmpty() == TRUE) && TutorialLessonClearedTimer == 0 &&
            TutorialMenuInputLock <= 10) {
            if (TutorialAllClearedPending == 1) {
                SndFXAssignVolGroup2FXId(0xCC, 0xFE);
                PlaySfx(0xCC, 127, 64);
                SndFXAssignVolGroup2FXId(0xCC, 4);
                TutorialMenuScreen = 0;
                TutorialMenuCursor[TutorialMenuScreen] = 2;
            }
            TutorialAllClearedPending = 0;
            TutorialMenuSprites[6].flags = 0;
        } else {
            TutorialMenuSprites[4].flags = 0;
        }
        lbl_80691C74 = 16;
        if (cursor == 0) {
            TutorialMenuSprites[12].flags = 0;
            TutorialMenuSprites[18].flags = 0;
            if (TutorialMenuScreen == screen) {
                TutorialMenuSprites[18].color = TutorialHighlightColor;
            }
            TutorialMenuSprites[9].flags = 0;
        } else if (cursor == 1) {
            TutorialMenuSprites[13].flags = 0;
            TutorialMenuSprites[19].flags = 0;
            if (TutorialMenuScreen == screen) {
                TutorialMenuSprites[19].color = TutorialHighlightColor;
            }
            TutorialMenuSprites[11].flags = 0;
        } else {
            TutorialMenuSprites[14].flags = 0;
            TutorialMenuSprites[20].flags = 0;
            if (TutorialMenuScreen == screen) {
                TutorialMenuSprites[20].color = TutorialHighlightColor;
            }
        }
    } else if (screen == 1) {
        TutorialHighlightColor.a = 255;
        TutorialMenuSprites[26].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[27].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[0].flags = 0;
        TutorialMenuSprites[1].flags = SPRITE_HIDDEN;
        lbl_80691C74 = -16;
        TutorialMenuSprites[4].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[6].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[9].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[11].flags = SPRITE_HIDDEN;
        if (AllTutorialLessonsCleared == 1 && (TutorialAllClearedPending == 0 || IsSoundQueueEmpty() == TRUE) && TutorialLessonClearedTimer == 0 &&
            TutorialMenuInputLock <= 10) {
            if (TutorialAllClearedPending == 1) {
                SndFXAssignVolGroup2FXId(0xCC, 0xFE);
                PlaySfx(0xCC, 127, 64);
                SndFXAssignVolGroup2FXId(0xCC, 4);
            }
            TutorialAllClearedPending = 0;
            TutorialMenuSprites[7].flags = 0;
        } else {
            TutorialMenuSprites[5].flags = 0;
        }
        TutorialMenuSprites[15].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[16].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[17].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[21].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[22].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[23].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[24].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[25].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[27].x = 0;
        if (TutorialMenuCursor[0] == 0) {
            TutorialMenuSprites[8].flags = 0;
        } else {
            TutorialMenuSprites[10].flags = 0;
        }
        if (cursor == 0) {
            TutorialMenuSprites[15].flags = 0;
            TutorialMenuSprites[21].flags = 0;
            if (TutorialMenuScreen == screen) {
                TutorialMenuSprites[21].color = TutorialHighlightColor;
            }
            if (TutorialMenuCursor[0] == 0) {
                TutorialCurrentLessonSprites = TutorialScreen2Sprites;
                group = 2;
            }
        } else if (cursor == 1) {
            if (TutorialMenuCursor[0] == 0) {
                TutorialCurrentLessonSprites = TutorialScreen3Sprites;
                group = 3;
                TutorialMenuSprites[22].flags = 0;
                if (TutorialMenuScreen == screen) {
                    TutorialMenuSprites[22].color = TutorialHighlightColor;
                }
                TutorialMenuSprites[16].flags = 0;
            } else {
                TutorialCurrentLessonSprites = TutorialScreen5Sprites;
                group = 5;
                TutorialMenuSprites[24].flags = 0;
                if (TutorialMenuScreen == screen) {
                    TutorialMenuSprites[24].color = TutorialHighlightColor;
                }
                TutorialMenuSprites[15].flags = 0;
            }
        } else if (TutorialMenuCursor[0] == 0) {
            TutorialCurrentLessonSprites = TutorialScreen4Sprites;
            group = 4;
            TutorialMenuSprites[23].flags = 0;
            if (TutorialMenuScreen == screen) {
                TutorialMenuSprites[23].color = TutorialHighlightColor;
            }
            TutorialMenuSprites[17].flags = 0;
        } else {
            TutorialCurrentLessonSprites = TutorialScreen6Sprites;
            group = 6;
            TutorialMenuSprites[25].flags = 0;
            if (TutorialMenuScreen == screen) {
                TutorialMenuSprites[25].color = TutorialHighlightColor;
            }
            TutorialMenuSprites[16].flags = 0;
        }
        if (TutorialReplayDemoFromPause == 0) {
            ShowTutorialLessonClearedIcons(group);
        } else {
            ShowTutorialLessonClearedIcons(-1);
        }
        for (i = 0; i < TutorialLessonsPerGroup[group]; i++) {
            if (TutorialReplayDemoFromPause == 0) {
                TutorialCurrentLessonSprites[i].flags = 0;
                TutorialCurrentLessonSprites[i].color = white;
                TutorialCurrentLessonSprites[i].color.a = TutorialFadeInAlphaRamp[TutorialFadeInFrame];
            } else {
                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;
            }
        }
        n = TutorialLessonsPerGroup[group];
        for (i = n; i <= n + n - 1; i++) {
            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;
        }
        TutorialCurrentLessonGroup = group;
    } else {
        TutorialMenuSprites[0].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[1].flags = 0;
        TutorialMenuSprites[8].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[10].flags = SPRITE_HIDDEN;
        if (TutorialMenuCursor[0] == 0) {
            TutorialMenuSprites[9].flags = 0;
        } else {
            TutorialMenuSprites[11].flags = 0;
        }
        if (TutorialReplayDemoFromPause == 0) {
            ShowTutorialLessonClearedIcons(TutorialCurrentLessonGroup);
        }
        if (TutorialMoviePlaying != 0) {
            for (i = 0; i < TutorialLessonsPerGroup[screen]; i++) {
                TutorialCurrentLessonSprites[i].color.a = TutorialMovieFadeAlpha;
            }
            TutorialHighlightColor.a = TutorialMovieFadeAlpha;
            TutorialMenuSprites[1].color.a = TutorialMovieFadeAlpha;
            TutorialMenuSprites[26].flags = 0;
            TutorialMenuSprites[26].color.a = 255 - TutorialMovieFadeAlpha;
        } else {
            for (i = 0; i < TutorialLessonsPerGroup[screen]; i++) {
                TutorialCurrentLessonSprites[i].color = white;
            }
            TutorialHighlightColor.a = white.a;
            TutorialMenuSprites[1].color.a = 255;
            TutorialMenuSprites[26].flags = SPRITE_HIDDEN;
        }
        TutorialCurrentLessonSprites[cursor].color = TutorialHighlightColor;
        if (TutorialMoviePlaying != 0 || TutorialReplayDemoFromPause != 0) {
            n = TutorialLessonsPerGroup[screen];
            for (i = n; i <= n + n - 1; i++) {
                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;
            }
            TutorialCurrentLessonSprites[n + cursor].flags = 0;
            TutorialCurrentLessonSprites[n + cursor].x = TutorialSlideInOffsets[TutorialSlideInFrame];
            TutorialMenuSprites[27].flags = 0;
            if (TutorialMenuSprites[27].x != TutorialSlideInOffsets[7] - 3) {
                TutorialMenuSprites[27].x = TutorialSlideInOffsets[TutorialSlideInFrame] - 3;
            }
        }
    }
}

void DrawTutorialMenu(void) {
    Mtx trans;
    Mtx m;
    GXColor white = { 255, 255, 255, 255 };
    GXColor black = { 0, 0, 0, 255 };
    s32 i;
    s32 state;

    if (TutorialPhase == 1) {
        return;
    }
    if (TutorialMoviePlaying != 0) {
        DrawTHPMovie(white);
    }
    Setup2DUIRendering();
    for (i = 0; TutorialMenuSprites[i].x != -1 && TutorialMenuSprites[i].y != -1; i++) {
        DrawTexturedQuad(&TutorialMenuSprites[i]);
    }
    if (TutorialMenuScreen != 0) {
        for (i = 0; TutorialCurrentLessonSprites[i].x != -1 && TutorialCurrentLessonSprites[i].y != -1; i++) {
            if (i == TutorialLessonsPerGroup[TutorialCurrentLessonGroup] && TutorialPhase == 0) {
                GXLoadPosMtxImm(TutorialPosMtx, GX_PNMTX0);
            }
            DrawTexturedQuad(&TutorialCurrentLessonSprites[i]);
        }
        GXLoadPosMtxImm(TutorialPosMtx, GX_PNMTX0);
    }
    if (TutorialPhase == 2) {
        MTXTrans(trans, -224.0f, 0.0f, 0.0f);
        MTXConcat(TutorialPosMtx, trans, m);
        GXLoadPosMtxImm(m, GX_PNMTX0);
    }
    SetTutorialTexObjs(ControlTexObjs);
    for (i = 0; TutorialControlSprites[i].x != -1 && TutorialControlSprites[i].y != -1; i++) {
        DrawTexturedQuad(&TutorialControlSprites[i]);
    }
    SetTutorialTexObjs(TutorTexObjs);
    if (MemCardScreenActive != 0) {
        DrawSaveMenuScreen();
    } else if (TutorialPhase == 0 && (TransitionStateMaybe == 12 || (ScreenTransitionFlags & 0x80000000))) {
        state = NextGameState;
        InvokeScreenTransitionFunction();
        if (NextGameState != state) {
            GXSetCopyClear(black, 0xFFFFFF);
        }
    }
    GXSetCullMode(GX_CULL_FRONT);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

void FreeTutorial(void) {
    StopTHPVideoAndFree();
    if (TutorTpl != NULL) {
        TEXReleasePalette(&TutorTpl);
    }
    TutorTpl = NULL;
    if (ControlTpl != NULL) {
        TEXReleasePalette(&ControlTpl);
    }
    ControlTpl = NULL;
    PassiveTurboRechargeEnabled = 1;
    SaveConfirmPopupFree();
    TutorialPhase = -1;
    GXSetCullMode(GX_CULL_FRONT);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
}

static void ShowTutorialLessonClearedIcons(s32 screen) {
    s32 i;
    s32 idx;
    s32 menu;

    for (i = 0; i < 6; i++) {
        TutorialMenuSprites[31 + i].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[31 + i].color.a = 255;
        TutorialMenuSprites[37 + i].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[37 + i].color.a = 255;
        TutorialMenuSprites[43 + i].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[43 + i].color.a = 255;
        TutorialMenuSprites[49 + i].flags = SPRITE_HIDDEN;
        TutorialMenuSprites[49 + i].color.a = 255;
    }
    if (screen == -1) {
        return;
    }
    menu = TutorialMenuScreen;
    for (i = 0; i < TutorialLessonsPerGroup[screen]; i++) {
        if (menu == 1) {
            if (TutorialLessonCleared[screen][i] == 1) {
                idx = 49;
            } else {
                idx = 43;
            }
            TutorialMenuSprites[idx + i].flags = 0;
            TutorialMenuSprites[idx + i].color.a = TutorialFadeInAlphaRamp[TutorialFadeInFrame];
        } else {
            if (i == TutorialMenuCursor[menu]) {
                if (TutorialLessonCleared[screen][i] == 1 && TutorialLessonClearedTimer < 4) {
                    idx = 37;
                } else {
                    idx = 31;
                }
            } else if (TutorialLessonCleared[screen][i] == 1) {
                idx = 37;
            } else {
                idx = 31;
            }
            TutorialMenuSprites[idx + i].flags = 0;
            if (TutorialMoviePlaying != 0) {
                TutorialMenuSprites[idx + i].color.a = TutorialMovieFadeAlpha;
            }
        }
    }
}

static s32 GetTutorialLessonIndex(s32 screen, s32 cursor) {
    s32 i;

    for (i = 0; i < screen; i++) {
        cursor += TutorialLessonsPerGroup[i];
    }
    return cursor;
}

// Sets done if the tricks `first` and `second` were both done in the last 32 frames.
// fabricated: the original may have written each pair of loops out.
#define TRICK_THEN_TRICK(first, second)                                                                                \
    found = 0;                                                                                                         \
    for (i = 0; i < 32; i++) {                                                                                         \
        if (TutorialTrickHistory[i] == (first)) {                                                                      \
            found = 1;                                                                                                 \
        }                                                                                                              \
    }                                                                                                                  \
    for (i = 0; i < 32; i++) {                                                                                         \
        if (found && TutorialTrickHistory[i] == (second)) {                                                            \
            done = 1;                                                                                                  \
        }                                                                                                              \
    }

// The mix of `jetSki->` and `JetSkis[0].` follows the asm,
// which keeps &JetSkis[0] in a register only for the `switch` and rebuilds it in the branches that use JetSkis[0].
static void TutorialCheckSuccessConditionsMaybe_800e5298(void) {
    s32 found;
    s32 done;
    s32 seconds;
    s32 inAir;
    s32 i;
    s32 j;
    s32 total;
    s32 cleared;
    JetSki* jetSki;

    jetSki = &JetSkis[0];
    done = 0;
    seconds = OSTicksToSeconds(OSGetTick() - TutorialSuccessTick);
    if (TutorialReturnToMenuTimer == 0) {
        switch (TutorialCurrentLesson) {
        case 0:
            if (TutorialLessonSucceeded == 0 && UNITS_TO_KMH(jetSki->curSpeed) > 80.0f) {
                TutorialSuccessTick = OSGetTick();
                TutorialLessonSucceeded = 1;
                QueueVoiceSfx(0x8000007C, 0, 0xFFFC, 0, 0, 0x84);
                TutorialPraiseSprite = rand() % 3 + 28;
                TutorialMenuSprites[TutorialPraiseSprite].flags = 0;
                TutorialMenuSprites[TutorialPraiseSprite].color.a = 255;
                TutorialPauseDisabled = 1;
            } else if (TutorialLessonSucceeded != 0 && (seconds >= 3 || !(PadStatus[0].button & PAD_BUTTON_A))) {
                done = 1;
            }
            break;
        case 1:
            if (TutorialLessonSucceeded == 0 && jetSki->anim == ANIM_REGULAR && jetSki->numSubmergedHullPoints > 0 &&
                UNITS_TO_KMH(jetSki->curSpeed) > 45.0f &&
                ((jetSki->sideSlipMaybe < -0.7f && PadStatus[0].stickX < -64) ||
                 (jetSki->sideSlipMaybe > 0.7f && PadStatus[0].stickX > 64))) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
                QueueVoiceSfx(0x8000007C, 0, 0xFFFC, 0, 0, 0x84);
                TutorialPraiseSprite = rand() % 3 + 28;
                TutorialMenuSprites[TutorialPraiseSprite].flags = 0;
                TutorialMenuSprites[TutorialPraiseSprite].color.a = 255;
                TutorialPauseDisabled = 1;
            } else if (TutorialLessonSucceeded != 0 && (seconds >= 2 || !(PadStatus[0].button & PAD_BUTTON_A))) {
                done = 1;
            }
            break;
        case 2:
            if (TutorialLessonSucceeded == 0 && jetSki->anim == ANIM_REGULAR && jetSki->numSubmergedHullPoints > 0 &&
                UNITS_TO_KMH(jetSki->curSpeed) > 45.0f && PadStatus[0].stickY < -32 &&
                ((jetSki->sideSlipMaybe < -0.97f && PadStatus[0].stickX < -32) ||
                 (jetSki->sideSlipMaybe > 0.97f && PadStatus[0].stickX > 32))) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
                QueueVoiceSfx(0x8000007C, 0, 0xFFFC, 0, 0, 0x84);
                TutorialPraiseSprite = rand() % 3 + 28;
                TutorialMenuSprites[TutorialPraiseSprite].flags = 0;
                TutorialMenuSprites[TutorialPraiseSprite].color.a = 255;
                TutorialPauseDisabled = 1;
            } else if (TutorialLessonSucceeded != 0 && (seconds >= 2 || !(PadStatus[0].button & PAD_BUTTON_A))) {
                done = 1;
            }
            break;
        case 3:
            if (TutorialLessonSucceeded == 0 && jetSki->anim == ANIM_REGULAR && jetSki->numSubmergedHullPoints > 0 &&
                UNITS_TO_KMH(jetSki->curSpeed) > 45.0f &&
                ((jetSki->sideSlipMaybe < -0.97f && PadStatus[0].stickX < -32 && PadStatus[0].triggerLeft > 128) ||
                 (jetSki->sideSlipMaybe > 0.97f && PadStatus[0].stickX > 32 && PadStatus[0].triggerRight > 128))) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
                QueueVoiceSfx(0x8000007C, 0, 0xFFFC, 0, 0, 0x84);
                TutorialPraiseSprite = rand() % 3 + 28;
                TutorialMenuSprites[TutorialPraiseSprite].flags = 0;
                TutorialMenuSprites[TutorialPraiseSprite].color.a = 255;
                TutorialPauseDisabled = 1;
            } else if (TutorialLessonSucceeded != 0 && (seconds >= 2 || !(PadStatus[0].button & PAD_BUTTON_A))) {
                done = 1;
            }
            break;
        case 4:
            if (jetSki->turboFramesLeft > 0 && IsMeterTurboActive[0] != 0) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded == 1 && jetSki->turboFramesLeft <= 0 && seconds >= 1) {
                done = 1;
            }
            break;
        case 5:
            if (TutorialLessonSucceeded == 0 && jetSki->crouchBlend >= 1.75 && UNITS_TO_KMH(jetSki->curSpeed) > 80.0f &&
                jetSki->turboFramesLeft <= 0 && jetSki->anim == ANIM_REGULAR) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded != 0 && seconds >= 1) {
                done = 1;
            } else if (JetSkis[0].crouchBlend < 1.75 || UNITS_TO_KMH(JetSkis[0].curSpeed) < 80.0f ||
                       JetSkis[0].turboFramesLeft > 0 || JetSkis[0].anim != ANIM_REGULAR) {
                TutorialLessonSucceeded = 0;
            }
            break;
        case 6:
            found = 0;
            for (i = 0; i < 16; i++) {
                if (TutorialAirHistory[i] == 1) {
                    found = 1;
                }
            }
            if (found == 1 && JetSkis[0].onRampMaybe == 0 && JetSkis[0].numSubmergedHullPoints == 0 &&
                JetSkis[0].anim == ANIM_REGULAR && PadStatus[0].stickY < -64 && TutorialLessonSucceeded != 1) {
                if (TutorialLessonSucceeded == 0) {
                    TutorialLessonSucceeded = 1;
                } else {
                    done = 1;
                }
                for (i = 0; i < 16; i++) {
                    TutorialAirHistory[i] = 0;
                }
            }
            if (found == 1 && JetSkis[0].onRampMaybe == 0 && JetSkis[0].numSubmergedHullPoints == 0 &&
                JetSkis[0].anim == ANIM_REGULAR && PadStatus[0].stickY > 64 && TutorialLessonSucceeded != 2) {
                if (TutorialLessonSucceeded == 0) {
                    TutorialLessonSucceeded = 2;
                } else {
                    done = 1;
                }
                for (i = 0; i < 16; i++) {
                    TutorialAirHistory[i] = 0;
                }
            }
            if (JetSkis[0].trickState == 4 || JetSkis[0].trickState == 3 || JetSkis[0].trickState == 5) {
                TutorialLessonSucceeded = 0;
            }
            break;
        case 7:
            if (jetSki->numSubmergedHullPoints == 12 && jetSki->diveFrameCounter > 5 &&
                PadStatus[0].triggerLeft > 128 && PadStatus[0].triggerRight > 128) {
                done = 1;
            }
            break;
        case 8:
            if (jetSki->numSubmergedHullPoints == 12 && jetSki->diveFrameCounter > 35 &&
                PadStatus[0].triggerLeft < 16 && PadStatus[0].triggerRight < 16) {
                done = 1;
            }
            break;
        case 9:
            TRICK_THEN_TRICK(4, 6);
            break;
        case 10:
            TRICK_THEN_TRICK(3, 6);
            break;
        case 11:
            TRICK_THEN_TRICK(5, 6);
            break;
        case 12:
            if (TutorialLessonSucceeded == 0 && jetSki->trickState == 1 &&
                JetSkis[0].animFrame == RiderAnimEventFrames[jetSki->character][1]) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded == 1 && seconds >= 1) {
                done = 1;
            } else if (JetSkis[0].animFrame != RiderAnimEventFrames[jetSki->character][1]) {
                TutorialLessonSucceeded = 0;
            }
            break;
        case 13:
            if (TutorialLessonSucceeded == 0 && jetSki->trickState == 9 &&
                JetSkis[0].animFrame == RiderAnimEventFrames[jetSki->character][10]) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded == 1 && seconds >= 1) {
                done = 1;
            } else if (JetSkis[0].animFrame != RiderAnimEventFrames[jetSki->character][10]) {
                TutorialLessonSucceeded = 0;
            }
            break;
        case 14:
            if (TutorialLessonSucceeded == 0 && jetSki->trickState == 2 &&
                JetSkis[0].animFrame == RiderAnimEventFrames[jetSki->character][4]) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded == 1 && seconds >= 1) {
                done = 1;
            } else if (JetSkis[0].animFrame != RiderAnimEventFrames[jetSki->character][4]) {
                TutorialLessonSucceeded = 0;
            }
            break;
        case 15:
            TRICK_THEN_TRICK(20, 21);
            break;
        case 16:
            TRICK_THEN_TRICK(16, 17);
            break;
        case 17:
            TRICK_THEN_TRICK(14, 15);
            break;
        case 18:
            TRICK_THEN_TRICK(18, 19);
            break;
        case 19:
            TRICK_THEN_TRICK(12, 13);
            break;
        case 20:
            if (TutorialLessonSucceeded == 0 && jetSki->trickState == 24) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded == 1 && seconds >= 1) {
                done = 1;
            } else if (JetSkis[0].trickState == 0) {
                TutorialLessonSucceeded = 0;
            }
            break;
        case 21:
            if (TutorialLessonSucceeded == 0 && jetSki->trickState == 25) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded == 1 && seconds >= 1) {
                done = 1;
            } else if (JetSkis[0].trickState == 0) {
                TutorialLessonSucceeded = 0;
            }
            break;
        case 22:
            if (TutorialLessonSucceeded == 0 && jetSki->trickState == 22) {
                TutorialLessonSucceeded = 1;
                TutorialSuccessTick = OSGetTick();
            } else if (TutorialLessonSucceeded == 1 && seconds >= 1) {
                done = 1;
            } else if (JetSkis[0].trickState == 0) {
                TutorialLessonSucceeded = 0;
            }
            break;
        }
    }

    if (done == 1 && TutorialLessonEndState == 0) {
        if (TutorialCurrentLesson != 0 && TutorialCurrentLesson != 1 && TutorialCurrentLesson != 2 &&
            TutorialCurrentLesson != 3) {
            QueueVoiceSfx(0x8000007C, 0, 0xFFFC, 0, 0, 0x84);
            TutorialPraiseSprite = rand() % 3 + 28;
            TutorialMenuSprites[TutorialPraiseSprite].flags = 0;
            TutorialMenuSprites[TutorialPraiseSprite].color.a = 255;
            TutorialPauseDisabled = 1;
        }
        if (TutorialLastMovieLesson >= 15) {
            QueueVoiceSfx(0x54, rand() % 3, 0xFFFB, 0, 0, 4);
        } else {
            QueueVoiceSfx(0x53, rand() % 3, 0xFFFB, 0, 0, 4);
        }
        TutorialLessonEndState = 1;
        if (TutorialLessonCleared[TutorialMenuScreen][TutorialMenuCursor[TutorialMenuScreen]] == 0) {
            TutorialLessonClearedTimer = 8;
            TutorialLessonCleared[TutorialMenuScreen][TutorialMenuCursor[TutorialMenuScreen]] = 1;
            for (i = 0, total = 0, cleared = 0; i < 8; i++) {
                for (j = 0; j < TutorialLessonsPerGroup[i]; j++, total++) {
                    if (TutorialLessonCleared[i][j] == 1) {
                        cleared++;
                    }
                }
            }
            if (cleared == total) {
                TutorialAllClearedPending = 1;
                AllTutorialLessonsCleared = 1;
                TutorialMenuInputLock = 130;
            }
            setCardData(TutorialLessonCleared, 0x3336, 0x40);
        }
    }
    if (TutorialLessonEndState == 1 && IsSoundQueueEmpty()) {
        TutorialReturnToMenuTimer = 31;
        TutorialLessonEndState = -1;
    }
    if (TutorialReturnToMenuTimer > 1) {
        TutorialReturnToMenuTimer--;
    } else if (TutorialReturnToMenuTimer == 1) {
        SndVolume(0, 850, 4);
        TutorialPhaseRequest = 0;
        TutorialReturnToMenuTimer = 0;
        TransitionStateMaybe = 12;
        SndSilence();
    }

    TutorialTrickHistory[TutorialTrickHistoryPos] = JetSkis[0].trickState;
    TutorialTrickHistoryPos = ++TutorialTrickHistoryPos & 31;
    inAir = 0;
    if (JetSkis[0].onRampMaybe != 0 && JetSkis[0].numSubmergedHullPoints == 0) {
        inAir = 1;
    }
    TutorialAirHistory[TutorialAirHistoryPos++] = inAir;
    TutorialAirHistoryPos &= 15;
    if (TutorialMenuSprites[TutorialPraiseSprite].color.a - 4 > 0) {
        TutorialMenuSprites[TutorialPraiseSprite].color.a -= 4;
    } else {
        TutorialMenuSprites[TutorialPraiseSprite].color.a = 0;
    }
}

void ResetTutorialLessonProgress(void) {
    s32 i;

    if (TutorialPhase == 2) {
        TutorialReturnToMenuTimer = 0;
        TutorialLessonSucceeded = 0;
        TutorialLessonEndState = 0;
        TutorialMenuSprites[TutorialPraiseSprite].color.a = 0;
        TutorialMenuSprites[TutorialPraiseSprite].flags = SPRITE_HIDDEN;
        for (i = 0; i < 32; i++) {
            TutorialTrickHistory[i] = -1;
        }
    }
}

void MarkTutorialLessonCleared(void) {
    s32 i;
    s32 j;
    s32 total;
    s32 cleared;
    s32 succeeded;

    succeeded = 0;
    switch (TutorialCurrentLesson) {
    case 0:
        if (TutorialLessonSucceeded == 1) {
            succeeded = 1;
        }
        break;
    case 1:
        if (TutorialLessonSucceeded == 1) {
            succeeded = 1;
        }
        break;
    case 2:
        if (TutorialLessonSucceeded == 1) {
            succeeded = 1;
        }
        break;
    case 3:
        if (TutorialLessonSucceeded == 1) {
            succeeded = 1;
        }
        break;
    }
    if (succeeded == 1) {
        if (TutorialLessonCleared[TutorialMenuScreen][TutorialMenuCursor[TutorialMenuScreen]] == 0) {
            TutorialLessonClearedTimer = 8;
            TutorialLessonCleared[TutorialMenuScreen][TutorialMenuCursor[TutorialMenuScreen]] = 1;
            for (i = 0, total = 0, cleared = 0; i < 8; i++) {
                for (j = 0; j < TutorialLessonsPerGroup[i]; j++, total++) {
                    if (TutorialLessonCleared[i][j] == 1) {
                        cleared++;
                    }
                }
            }
            if (cleared == total) {
                TutorialAllClearedPending = 1;
                AllTutorialLessonsCleared = 1;
                TutorialMenuInputLock = 130;
            }
        }
        setCardData(TutorialLessonCleared, 0x3336, 0x40);
    }
}

void Setup2DUIRendering(void) {
    MTXCopy(IdentityMtx, TutorialPosMtx);
    GXLoadPosMtxImm(TutorialPosMtx, GX_PNMTX0);
    GXSetProjection(ScreenOrthoProjMtx, GX_ORTHOGRAPHIC);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetCullMode(GX_CULL_NONE);
}

void SetTutorialTexObjs(GXTexObj* texObjs) {
    SpriteTexObjs = texObjs;
}

void DrawTexturedQuad(SpriteDrawEntry* sprite) {
    GXTexObj* texObj;
    s16 x;
    s16 y;
    s16 w;
    s16 h;
    u8 r;
    u8 g;
    u8 b;
    u8 a;

    if (sprite->flags & SPRITE_HIDDEN) {
        return;
    }
    r = sprite->color.r;
    g = sprite->color.g;
    b = sprite->color.b;
    a = sprite->color.a;
    x = sprite->x;
    y = sprite->y;
    if (sprite->flags & SPRITE_REVERSE) {
        texObj = SpriteTexObjs + sprite->numFrames - sprite->frame + sprite->texIdx - 1;
    } else {
        texObj = SpriteTexObjs + sprite->frame + sprite->texIdx;
    }
    if (sprite->flags & SPRITE_MULTIPLY) {
        GXSetBlendMode(GX_BM_BLEND, GX_BL_DSTCLR, GX_BL_ZERO, GX_LO_NOOP);
    }
    w = GXGetTexObjWidth(texObj);
    h = GXGetTexObjHeight(texObj);
    GXLoadTexObj(texObj, GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(x, y);
    GXColor4u8(r, g, b, a);
    GXTexCoord2u8(0, 0);
    GXPosition2s16(x, y + h);
    GXColor4u8(r, g, b, a);
    GXTexCoord2u8(0, 1);
    GXPosition2s16(x + w, y + h);
    GXColor4u8(r, g, b, a);
    GXTexCoord2u8(1, 1);
    GXPosition2s16(x + w, y);
    GXColor4u8(r, g, b, a);
    GXTexCoord2u8(1, 0);
    GXEnd();
    if (sprite->flags & SPRITE_MULTIPLY) {
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    }
}

// TODO: 11 masked wrong lines (13 without `alpha`): registers, and ours has lbzu where the original has
// `addi r4, r9, 0x17; lbz r3, 0x17(r9)`. The addi of the stores' address is evidence for a pointer like `alpha`
// (addressing.md). How the original got its order (refs/mwcc): the IR did not propagate `alpha` into the load, so
// the scheduler saw `addi alpha; lbz 0(alpha)` (dependent, addi first), and after colouring the peephole's
// fold_addi_or_mr_reaching_def rewrote `lbz r3, 0(r4)` to `lbz r3, 0x17(r9)` (r4 still live), keeping the addi and
// the order (an in-place edit doesn't reschedule the block). Ours propagates `alpha` (it is read once in its block:
// mwcc_whatif exprprop on line `s32 a = *alpha + 16`), so lbz goes first by height and then becomes lbzu.
// Reversing that exprprop alone gives `lbzu` again, because `sprite` and `alpha` then share r4: the original also
// numbers the hint's x load before the index's mulli (x in r4, index in r3), which pushes `sprite` to r9.
// No source found that keeps `alpha` unpropagated: a second read in the block (`*alpha = *alpha + 16` reloads),
// an unreferenced label between def and read (removed), `(void)alpha`, a nested assignment, an inline accessor
// returning `&sprite->color.a`, an inline fade taking `(u8*, step)` (propagates into the stores too).
// Tried before: a static inline fade helper taking `u8*` (folded back), the pointer declared first, at the top, in
// the block or set before the stores or before the test, `*alpha` in the test and `+=`, a value local without the
// pointer, a ternary, a `GXColor*` local, `sprite`/`hint`/`frame`/`phase` declared in the inner blocks, no `sprite`
// local, the stores through TutorialControlSprites[...] (worse), the stores in other orders, an index local,
// reading the globals instead of `frame`/`phase`, stepping `hint`, a 3-minute permuter run and rewrite_search.
// Also tried: an `s32`/`s16 x` local read before `sprite` (copy-propagated), inline position helpers (worse),
// other compilers (GC/1.0, 1.1, 1.2.5n same). No pointer type keeps alpha: the propagation's type check takes any
// two pointer types as the same. Reversing the exprprop with mwcc_whatif, no other single decision helps.
static void ShowTutorialControlHints(s32 lesson) {
    TutorialControlHint* hint;
    SpriteDrawEntry* sprite;
    s32 i;
    s32 frame;
    s32 phase;

    for (i = 0; TutorialControlSprites[i].x != -1 && TutorialControlSprites[i].y != -1; i++) {
        TutorialControlSprites[i].flags = SPRITE_HIDDEN;
        if (lesson == -1) {
            TutorialControlSprites[i].color.a = 128;
        }
        if (TutorialReplayDemoFromPause != 0) {
            TutorialControlSprites[i].color.a = 255;
        }
    }
    if (lesson != -1) {
        frame = TutorialMovieFrame;
        phase = TutorialPhase;
        for (i = 0; i < 5; i++) {
            hint = &TutorialControlHints[lesson][i];
            if (hint->startFrame == -1) {
                break;
            }
            sprite = &TutorialControlSprites[hint->spriteIdx];
            sprite->x = hint->x;
            sprite->y = hint->y;
            sprite->flags = 0;
            if (hint->startFrame <= frame || phase != 0) {
                u8* alpha = &sprite->color.a;
                s32 a = *alpha + 16;
                if (a < 255) {
                    *alpha = a;
                } else {
                    *alpha = 255;
                }
            }
        }
    }
}

static void HideAllTutorialLessonSprites(void) {
    s32 i;

    for (i = 0; TutorialScreen2Sprites[i].x != -1 && TutorialScreen2Sprites[i].y != -1; i++) {
        TutorialScreen2Sprites[i].flags = SPRITE_HIDDEN;
    }
    for (i = 0; TutorialScreen3Sprites[i].x != -1 && TutorialScreen3Sprites[i].y != -1; i++) {
        TutorialScreen3Sprites[i].flags = SPRITE_HIDDEN;
    }
    for (i = 0; TutorialScreen4Sprites[i].x != -1 && TutorialScreen4Sprites[i].y != -1; i++) {
        TutorialScreen4Sprites[i].flags = SPRITE_HIDDEN;
    }
    for (i = 0; TutorialScreen5Sprites[i].x != -1 && TutorialScreen5Sprites[i].y != -1; i++) {
        TutorialScreen5Sprites[i].flags = SPRITE_HIDDEN;
    }
    for (i = 0; TutorialScreen6Sprites[i].x != -1 && TutorialScreen6Sprites[i].y != -1; i++) {
        TutorialScreen6Sprites[i].flags = SPRITE_HIDDEN;
    }
}
