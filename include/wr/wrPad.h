#ifndef WR_WRPAD_H
#define WR_WRPAD_H

// Functions of wrPad.c.

#include <dolphin.h>

void ResetControllerAssignments(void);
void PollPadsAndMapControllers(void);
void CopyPadsToPlayerInputs(s32 unused);

#endif // WR_WRPAD_H
