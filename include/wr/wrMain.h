#ifndef WR_WRMAIN_H
#define WR_WRMAIN_H

// Functions of wrMain.c.

#include <dolphin.h>

typedef struct FileContents FileContents;
typedef struct AramFile AramFile;

void main(void);
void RunGameState(void);
void RenderEmptyFrame(void);
void BootInit(void);
void WaveRaceHWInit(void);
void SystemAndGraphicsInit(s32 unused);
void BeginFrameGX(void);
void EndFrameAndPresent(void);
void LoadFileCallback(s32 result, DVDFileInfo* fileInfo);
void LoadFileAsync(char* filename, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void CopyFileFragmentFromDVDToSRAM(FileContents* fragment, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void LoadFileAsyncIntoPrivateHeap(char* filename, FileContents* dest, DVDFileInfo* fileInfo, FileContents* heap, s32* used,
                                  DVDCallback callback);
void LoadFileHeaderAsyncIntoPrivateHeap(char* filename, FileContents* dest, DVDFileInfo* fileInfo, FileContents* heap,
                                        s32* used, DVDCallback callback);
void LoadAnimalsAllHeaderAsync(char* filename, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback);
void CopyFromSRAMToARAM(FileContents* src, AramFile* dest);
void CopyToARAMSync(void* src, AramFile* dest);
void* CopyARAMToSRAM(u32 aramAddr, u32 length);
void DiscErrorSeekCallback(s32 result, DVDFileInfo* fileInfo);
void HandleDiscError(void);
void InitDiscErrorMsgTextures(void);
void DrawDiscErrorScreen(GXTexObj* tex, s32 x, s32 y);
void DrawTexturedQuad2D(f32 x, f32 y, f32 width, f32 height);
void ResetGXDrawState(void);

#endif // WR_WRMAIN_H
