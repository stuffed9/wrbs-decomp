#ifndef WR_WRTUTORIAL_H
#define WR_WRTUTORIAL_H

// Functions of wrTutorial.c.

#include <dolphin.h>
#include <wr/sprite.h>

void LoadTutorialTPLs(void);
void InitTutorial(void);
void UpdateRaceTutorial(void);
void DrawTutorialMenu(void);
void FreeTutorial(void);
void ResetTutorialLessonProgress(void);
void MarkTutorialLessonCleared(void);
void Setup2DUIRendering(void);
void SetTutorialTexObjs(GXTexObj* texObjs);
void DrawTexturedQuad(SpriteDrawEntry* sprite);

extern s32 TutorialPhase;
extern s32 PassiveTurboRechargeEnabled;
extern s32 TutorialPhaseRequest;
extern s32 TutorialReplayDemoFromPause;
extern u8 TutorialLessonCleared[8][8];

extern Mtx TutorialPosMtx;

#endif // WR_WRTUTORIAL_H
