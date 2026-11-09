#ifndef WR_WRLIGHTHOUSE_H
#define WR_WRLIGHTHOUSE_H

// Functions of wrLighthouse.c.

#include <dolphin.h>

typedef struct FileContents FileContents;

void InitLighthouse(FileContents* lightBin);
void InitLighthouseEnabled(void);
void UpdateLighthouseBeam(void);
void DrawLighthouse(void);
void DrawLighthouseGlare(void);

#endif // WR_WRLIGHTHOUSE_H
