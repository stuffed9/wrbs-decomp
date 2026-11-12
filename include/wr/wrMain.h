#ifndef WR_WRMAIN_H
#define WR_WRMAIN_H

// Functions of wrMain.c.

#include <dolphin.h>

typedef struct FileContents FileContents;
typedef struct AramFile AramFile;

void BootInit(void);

// Not decompiled yet: these signatures come from their callers.
void SystemAndGraphicsInit(s32 arg);
void BeginFrameGX(void);
void EndFrameAndPresent(void);
void LoadFileCallback(s32 result, DVDFileInfo* fileInfo);
void LoadFileAsync(char* filename, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void CopyFileFragmentFromDVDToSRAM(FileContents* fragment, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void CopyToARAMSync(void* src, AramFile* dest);
void* CopyARAMToSRAM(u32 aramAddr, u32 length);
void HandleDiscError(void);
void ResetGXDrawState(void);

#endif // WR_WRMAIN_H
