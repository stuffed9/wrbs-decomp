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

void InitWindowViewportsAndScissors(void);
void SelectWindowViewportTable(void);
void SetupWindowViewportAndCamera(void);

#endif // WR_WRVIEWPORT_H
