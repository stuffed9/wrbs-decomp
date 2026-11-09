#ifndef WR_WRTRANSITION_H
#define WR_WRTRANSITION_H

// Functions of wrTransition.c.

#include <dolphin.h>

void InitScreenTransitions(void);
void InvokeScreenTransitionFunction(void);
void ScreenTransition0_Fade(void);
void ScreenTransition1_GradientWipe(void);
void ScreenTransition2_ConvergingImages(void);
void ScreenTransition3_WaveWipe(void);
void ScreenTransition4_Instant(void);

#endif // WR_WRTRANSITION_H
