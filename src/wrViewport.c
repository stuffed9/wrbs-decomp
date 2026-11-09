#include <dolphin.h>
#include <wr/camera.h>
#include <wr/waveUnk_8001D2E0.h>
#include <wr/wrViewport.h>

// Viewport and scissor tables of the 1 to 4 player split screens and the replay.

typedef struct WindowViewport {
    f32 left;
    f32 top;
    f32 width;
    f32 height;
    f32 nearZ;
    f32 farZ;
} WindowViewport; // 0x18

typedef struct WindowScissor {
    s16 left;
    s16 top;
    s16 width;
    s16 height;
} WindowScissor; // 0x8

#define REPLAY_STATE 8
#define OPENING_STATE 9

extern s16 NumHumanPlayers;
extern s16 PlayerWindowToRender;
extern s32 NextGameState;
extern s8 WaterReflectionEnabled;
extern GXRenderModeObj* pRenderMode;
extern Camera Cameras[];
extern Mtx CurViewMtx;

// Globals are laid out in reverse declaration order.
WindowViewport* CurWindowViewports;
WindowScissor Scissors1P[1];

// One table of viewports and of scissors per player count (1 to 4), and one for the replay.
static WindowViewport* WindowViewportTables[5];
static WindowScissor* WindowScissorTables[5];
static WindowViewport Viewports1P[1];
static WindowViewport Viewports2P[2];
static WindowViewport Viewports3P[3];
static WindowViewport Viewports4P[4];
static WindowViewport ViewportsReplay[4];
static WindowScissor Scissors2P[2];
static WindowScissor Scissors3P[3];
static WindowScissor Scissors4P[4];
static WindowScissor ScissorsReplay[4];

void InitWindowViewportsAndScissors(void) {
    Viewports1P[0].left = 0.0f;
    Viewports1P[0].top = 0.0f;
    Viewports1P[0].width = pRenderMode->fbWidth;
    Viewports1P[0].height = pRenderMode->xfbHeight;
    Viewports1P[0].nearZ = 0.0f;
    Viewports1P[0].farZ = 1.0f;
    Viewports2P[0].left = 0.0f;
    Viewports2P[0].top = 0.0f;
    Viewports2P[0].width = pRenderMode->fbWidth;
    Viewports2P[0].height = pRenderMode->xfbHeight;
    Viewports2P[0].nearZ = 0.0f;
    Viewports2P[0].farZ = 1.0f;
    Viewports2P[1].left = 0.0f;
    Viewports2P[1].top = 0.0f;
    Viewports2P[1].width = pRenderMode->fbWidth;
    Viewports2P[1].height = pRenderMode->xfbHeight;
    Viewports2P[1].nearZ = 0.0f;
    Viewports2P[1].farZ = 1.0f;
    Viewports3P[0].left = 0.0f;
    Viewports3P[0].top = 0.0f;
    Viewports3P[0].width = pRenderMode->fbWidth >> 1;
    Viewports3P[0].height = pRenderMode->xfbHeight >> 1;
    Viewports3P[0].nearZ = 0.0f;
    Viewports3P[0].farZ = 1.0f;
    Viewports3P[1].left = pRenderMode->fbWidth >> 1;
    Viewports3P[1].top = 0.0f;
    Viewports3P[1].width = pRenderMode->fbWidth >> 1;
    Viewports3P[1].height = pRenderMode->xfbHeight >> 1;
    Viewports3P[1].nearZ = 0.0f;
    Viewports3P[1].farZ = 1.0f;
    Viewports3P[2].left = pRenderMode->fbWidth >> 2;
    Viewports3P[2].top = pRenderMode->xfbHeight >> 1;
    Viewports3P[2].width = pRenderMode->fbWidth >> 1;
    Viewports3P[2].height = pRenderMode->xfbHeight >> 1;
    Viewports3P[2].nearZ = 0.0f;
    Viewports3P[2].farZ = 1.0f;
    Viewports4P[0].left = 0.0f;
    Viewports4P[0].top = 0.0f;
    Viewports4P[0].width = pRenderMode->fbWidth >> 1;
    Viewports4P[0].height = pRenderMode->xfbHeight >> 1;
    Viewports4P[0].nearZ = 0.0f;
    Viewports4P[0].farZ = 1.0f;
    Viewports4P[1].left = pRenderMode->fbWidth >> 1;
    Viewports4P[1].top = 0.0f;
    Viewports4P[1].width = pRenderMode->fbWidth >> 1;
    Viewports4P[1].height = pRenderMode->xfbHeight >> 1;
    Viewports4P[1].nearZ = 0.0f;
    Viewports4P[1].farZ = 1.0f;
    Viewports4P[2].left = 0.0f;
    Viewports4P[2].top = pRenderMode->xfbHeight >> 1;
    Viewports4P[2].width = pRenderMode->fbWidth >> 1;
    Viewports4P[2].height = pRenderMode->xfbHeight >> 1;
    Viewports4P[2].nearZ = 0.0f;
    Viewports4P[2].farZ = 1.0f;
    Viewports4P[3].left = pRenderMode->fbWidth >> 1;
    Viewports4P[3].top = pRenderMode->xfbHeight >> 1;
    Viewports4P[3].width = pRenderMode->fbWidth >> 1;
    Viewports4P[3].height = pRenderMode->xfbHeight >> 1;
    Viewports4P[3].nearZ = 0.0f;
    Viewports4P[3].farZ = 1.0f;
    ViewportsReplay[0].left = 0.0f;
    ViewportsReplay[0].top = 0.0f;
    ViewportsReplay[0].width = pRenderMode->fbWidth;
    ViewportsReplay[0].height = pRenderMode->xfbHeight;
    ViewportsReplay[0].nearZ = 0.0f;
    ViewportsReplay[0].farZ = 1.0f;
    ViewportsReplay[1].left = 0.0f;
    ViewportsReplay[1].top = 0.0f;
    ViewportsReplay[1].width = pRenderMode->fbWidth;
    ViewportsReplay[1].height = pRenderMode->xfbHeight;
    ViewportsReplay[1].nearZ = 0.0f;
    ViewportsReplay[1].farZ = 1.0f;
    ViewportsReplay[2].left = 0.0f;
    ViewportsReplay[2].top = 0.0f;
    ViewportsReplay[2].width = pRenderMode->fbWidth;
    ViewportsReplay[2].height = pRenderMode->xfbHeight;
    ViewportsReplay[2].nearZ = 0.0f;
    ViewportsReplay[2].farZ = 1.0f;
    ViewportsReplay[3].left = 0.0f;
    ViewportsReplay[3].top = 0.0f;
    ViewportsReplay[3].width = pRenderMode->fbWidth;
    ViewportsReplay[3].height = pRenderMode->xfbHeight;
    ViewportsReplay[3].nearZ = 0.0f;
    ViewportsReplay[3].farZ = 1.0f;
    WindowViewportTables[0] = Viewports1P;
    WindowViewportTables[1] = Viewports2P;
    WindowViewportTables[2] = Viewports3P;
    WindowViewportTables[3] = Viewports4P;
    WindowViewportTables[4] = ViewportsReplay;
    Scissors1P[0].left = 0;
    Scissors1P[0].top = 0;
    Scissors1P[0].width = pRenderMode->fbWidth;
    Scissors1P[0].height = pRenderMode->xfbHeight;
    Scissors2P[0].left = 0;
    Scissors2P[0].top = pRenderMode->xfbHeight >> 2;
    Scissors2P[0].width = pRenderMode->fbWidth;
    Scissors2P[0].height = pRenderMode->xfbHeight >> 1;
    Scissors2P[1].left = 0;
    Scissors2P[1].top = pRenderMode->xfbHeight >> 2;
    Scissors2P[1].width = pRenderMode->fbWidth;
    Scissors2P[1].height = pRenderMode->xfbHeight >> 1;
    Scissors3P[0].left = 0;
    Scissors3P[0].top = 0;
    Scissors3P[0].width = pRenderMode->fbWidth >> 1;
    Scissors3P[0].height = pRenderMode->xfbHeight >> 1;
    Scissors3P[1].left = pRenderMode->fbWidth >> 1;
    Scissors3P[1].top = 0;
    Scissors3P[1].width = pRenderMode->fbWidth >> 1;
    Scissors3P[1].height = pRenderMode->xfbHeight >> 1;
    Scissors3P[2].left = pRenderMode->fbWidth >> 2;
    Scissors3P[2].top = pRenderMode->xfbHeight >> 1;
    Scissors3P[2].width = pRenderMode->fbWidth >> 1;
    Scissors3P[2].height = pRenderMode->xfbHeight >> 1;
    Scissors4P[0].left = 0;
    Scissors4P[0].top = 0;
    Scissors4P[0].width = pRenderMode->fbWidth >> 1;
    Scissors4P[0].height = pRenderMode->xfbHeight >> 1;
    Scissors4P[1].left = pRenderMode->fbWidth >> 1;
    Scissors4P[1].top = 0;
    Scissors4P[1].width = pRenderMode->fbWidth >> 1;
    Scissors4P[1].height = pRenderMode->xfbHeight >> 1;
    Scissors4P[2].left = 0;
    Scissors4P[2].top = pRenderMode->xfbHeight >> 1;
    Scissors4P[2].width = pRenderMode->fbWidth >> 1;
    Scissors4P[2].height = pRenderMode->xfbHeight >> 1;
    Scissors4P[3].left = pRenderMode->fbWidth >> 1;
    Scissors4P[3].top = pRenderMode->xfbHeight >> 1;
    Scissors4P[3].width = pRenderMode->fbWidth >> 1;
    Scissors4P[3].height = pRenderMode->xfbHeight >> 1;
    ScissorsReplay[0].left = 0;
    ScissorsReplay[0].top = 0;
    ScissorsReplay[0].width = pRenderMode->fbWidth;
    ScissorsReplay[0].height = pRenderMode->xfbHeight;
    ScissorsReplay[1].left = 0;
    ScissorsReplay[1].top = 0;
    ScissorsReplay[1].width = pRenderMode->fbWidth;
    ScissorsReplay[1].height = pRenderMode->xfbHeight;
    ScissorsReplay[2].left = 0;
    ScissorsReplay[2].top = 0;
    ScissorsReplay[2].width = pRenderMode->fbWidth;
    ScissorsReplay[2].height = pRenderMode->xfbHeight;
    ScissorsReplay[3].left = 0;
    ScissorsReplay[3].top = 0;
    ScissorsReplay[3].width = pRenderMode->fbWidth;
    ScissorsReplay[3].height = pRenderMode->xfbHeight;
    WindowScissorTables[0] = Scissors1P;
    WindowScissorTables[1] = Scissors2P;
    WindowScissorTables[2] = Scissors3P;
    WindowScissorTables[3] = Scissors4P;
    WindowScissorTables[4] = ScissorsReplay;
}

void SelectWindowViewportTable(void) {
    if (NextGameState == REPLAY_STATE || NextGameState == OPENING_STATE) {
        CurWindowViewports = WindowViewportTables[4];
    } else {
        CurWindowViewports = WindowViewportTables[NumHumanPlayers - 1];
    }
}

// Probably related to reflection; skipping it makes the camera be underwater
void SetupWindowViewportAndCamera(void) {
    WindowViewport* vp;
    WindowScissor* scissor;
    s32 yOff;

    if (NextGameState == REPLAY_STATE || NextGameState == OPENING_STATE) {
        CurWindowViewports = WindowViewportTables[4];
        scissor = WindowScissorTables[4] + PlayerWindowToRender;
    } else {
        CurWindowViewports = WindowViewportTables[NumHumanPlayers - 1];
        scissor = WindowScissorTables[NumHumanPlayers - 1] + PlayerWindowToRender;
    }
    vp = CurWindowViewports + PlayerWindowToRender;
    GXSetViewport(vp->left, vp->top, vp->width, vp->height, vp->nearZ, vp->farZ);
    GXSetScissor(scissor->left, scissor->top, scissor->width, scissor->height);
    if (NumHumanPlayers == 2 && NextGameState != REPLAY_STATE && NextGameState != OPENING_STATE) {
        if (PlayerWindowToRender == 0) {
            yOff = pRenderMode->xfbHeight >> 2;
        } else {
            yOff = -(pRenderMode->xfbHeight >> 2);
        }
        GXSetScissorBoxOffset(0, yOff);
    } else {
        GXSetScissorBoxOffset(0, 0);
    }
    GXSetProjection(Cameras[PlayerWindowToRender].projMtx, GX_PERSPECTIVE);
    MTXCopy(Cameras[PlayerWindowToRender].viewMtxMaybe, CurViewMtx);
    GXLoadPosMtxImm(CurViewMtx, 0);
    if (WaterReflectionEnabled != 0) {
        BuildWaterReflectionViewMtx();
    }
}
