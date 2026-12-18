#ifndef WR_WRMAIN_H
#define WR_WRMAIN_H

// Functions of wrMain.c.

#include <dolphin.h>
#include <version.h>
#include <wr/filecontents.h>
#include <wr/gamestate.h>

typedef struct FileContents FileContents;
typedef struct AramFile AramFile;

void main(void);
void RunGameState(void);
void RenderEmptyFrame(void);
void BootInit(void);
void WaveRaceHWInit(void);
void SystemAndGraphicsInit(s32 tvMode);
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

extern Mtx IdentityMtx;
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern u32 ButtonPressedBitfield[PAD_MAX_CONTROLLERS];
extern u32 PreviousButtonBitfield[PAD_MAX_CONTROLLERS];
extern s32 ButtonDownBitfield[PAD_MAX_CONTROLLERS];
extern u32 ButtonUpBitfield[PAD_MAX_CONTROLLERS];
extern DVDFileInfo courseEnvFileInfo[12];
extern AramFile TextureBinAramFiles[8];
extern Mtx44 ScreenOrthoProjMtx; // orthographic projection for the HUD
extern Mtx CurViewMtx;
extern FileContents courseEnvFileContents[12];
extern u16 RiderDrawnDrawSyncTokens[4]; // one per player window
extern u32 AramAllocCursor;
extern s32 ClearEFBOnCopy; // 1: clear the EFB when copying it out
extern s16 NumHumanPlayers;
extern s16 TransitionStateMaybe;
extern GXColor WhiteColor;
extern GXColor BlackColor; // black
extern GXColor GrayColor;
extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 CourseDifficulty;
extern s16 PlayerWindowToRender;
#if VERSION == VERSION_JPN
extern s16 DolphinModeAllowed;
#endif
extern s8 FirstChampionshipRace; // the next championship race is the first (or a demo): reset the grid
extern s16 GameKind_80690fe6;
extern s32 lbl_80690FE8; // TODO: written (0, or RESULT_STATE) but never read
extern s32 RaceEndGameState; // UpdateRaceEnd's next state for the other modes; 0, or RESULT_STATE after a replay
extern s32 GameStateAfterTransition; // NextGameState when a transition with flag 0x40000000 ends
// wrMain.c leaves this one out: its main declares NextGameState const in its own scope, above the definition.
#ifndef WRMAIN_OWN_NEXT_GAME_STATE
extern GameState NextGameState;
#endif
extern u32 GameStateFrameCounter;
extern s32 LoadFileInProgress;
extern void* XfbToShow;
extern void* XfbA;
extern void* XfbB;
extern OSHeapHandle MainHeap;
extern GXRenderModeObj* pRenderMode;

// The height of the frame that the game draws, for its viewports, scissors and 2D projections: the XFB's in
// the US and JP builds, whose render modes have an XFB as tall as the EFB, and the EFB's in PAL, whose XFB is
// taller; the demo, built after the US build, already reads the EFB's (name fabricated)
#if VERSION >= VERSION_DEMO
#define RENDER_HEIGHT (pRenderMode->efbHeight)
#else
#define RENDER_HEIGHT (pRenderMode->xfbHeight)
#endif

#endif // WR_WRMAIN_H
