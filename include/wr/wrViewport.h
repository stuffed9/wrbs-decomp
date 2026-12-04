#ifndef WR_WRVIEWPORT_H
#define WR_WRVIEWPORT_H

// Functions of wrViewport.c.

#include <dolphin.h>

typedef struct WindowViewport {
    f32 left;
    f32 top;
    f32 width;
    f32 height;
    f32 nearZ;
    f32 farZ;
} WindowViewport; // 0x18

// fabricated: added to match UpdateCameraShotsAndProjection, where the cast stops the compiler from reusing the
// index of an earlier access; also used in WavePatch_ComputeRefractionTexCoordsAndTangents (88 to 96 wrong lines there).
// TODO: check whether the cast is real; the macro needs CurWindowViewports declared.
#define WINDOW_ASPECT(w) (CurWindowViewports[(int)(w)].width / CurWindowViewports[(int)(w)].height)

void InitWindowViewportsAndScissors(void);
void SelectWindowViewportTable(void);
void SetupWindowViewportAndCamera(void);

#endif // WR_WRVIEWPORT_H
