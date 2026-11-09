#ifndef WR_WRLOADER_H
#define WR_WRLOADER_H

// Functions of wrLoader.c.

#include <dolphin.h>

void LoaderAddFile(char* name, void** bufPtr, u32* sizePtr, u32 arg3);
BOOL LoaderIsQueueEmpty(void);

#endif // WR_WRLOADER_H
