#ifndef WR_WRINTROMOVIE_H
#define WR_WRINTROMOVIE_H

// Functions of wrIntroMovie.c.

#include <dolphin.h>

void IntroMovieInit(void);
void IntroMovieEnd(void);
void IntroMovieUpdate(void);
void IntroMovieDraw(void);

extern BOOL MovieFinished;

#endif // WR_WRINTROMOVIE_H
