#include <dolphin.h>

// The intro movie that plays before the title screen. Pressing A fades it out.

void LoadSoundStateStack(s32 a, s32 b);
void PlayMusicStream(s32 stream, s32 a, s32 b, s32 flags);
void UpdateMusicStream(void);
BOOL IsMusicStreamPaused(void);
void ResumeMusicStream(void);
void FadeOutMusic(s32 frames);
void SndSilence(void);
void LoadTPHMovie(char* path, s32 a);
void StartTHPMoviePlayback(void);
void StopTHPVideoAndFree(void);
void THPMovieUpdate(void);
BOOL IsTHPMovieReadyToStart(void);
BOOL IsTHPMovieInLast30Frames(void);
void DrawTHPMovie(GXColor color);

extern s32 NextGameState;
extern s32 lbl_80690FF0;
extern s16 TransitionStateMaybe;
extern u32 ButtonDownBitfield[];

static s32 lbl_80691A08;
static s16 IntroMovieBrightness;
static s16 IntroMovieFadeStep; // added to the brightness every frame
BOOL MovieFinished; // set by MTHPMain when a movie that doesn't loop reaches its last frame

void IntroMovieInit(void) {
    LoadSoundStateStack(2, -1);
    lbl_80691A08 = 0;
    PlayMusicStream(3, -1, 0, 0x4001);
    MovieFinished = FALSE;
    LoadTPHMovie("Movies/wrmovie.mvm", 0x84);
    IntroMovieFadeStep = 0;
    IntroMovieBrightness = 255;
}

void IntroMovieEnd(void) {
    StopTHPVideoAndFree();
    FadeOutMusic(0);
    SndSilence();
    PlayMusicStream(1, -1, 0, 1);
}

void IntroMovieUpdate(void) {
    IsTHPMovieInLast30Frames();
    UpdateMusicStream();
    if (IsTHPMovieReadyToStart() && IsMusicStreamPaused()) {
        StartTHPMoviePlayback();
        ResumeMusicStream();
    }
    THPMovieUpdate();

    IntroMovieBrightness += IntroMovieFadeStep;
    if (IntroMovieBrightness < 0) {
        IntroMovieBrightness = 0;
        NextGameState = 0;
    }

    if (TransitionStateMaybe == 12) {
        NextGameState = lbl_80690FF0;
        TransitionStateMaybe = -1;
    } else if (MovieFinished) {
        NextGameState = 0;
    } else if (ButtonDownBitfield[0] & PAD_BUTTON_A) {
        IntroMovieFadeStep = -15;
        FadeOutMusic(255 / -IntroMovieFadeStep);
    }
}

void IntroMovieDraw(void) {
    GXColor color = { 255, 255, 255, 255 };

    color.r = color.g = color.b = IntroMovieBrightness;
    DrawTHPMovie(color);
}
