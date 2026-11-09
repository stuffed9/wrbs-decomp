#ifndef WR_THPDRAW_H
#define WR_THPDRAW_H

// Functions of THPDraw.c.

#include <dolphin.h>

void THPGXRestore(void);
void THPGXYuv2RgbSetup(GXColor color);
void THPGXYuv2RgbDraw(u8* y_data, u8* u_data, u8* v_data, s16 x, s16 y, s16 textureWidth, s16 textureHeight, s16 polygonWidth, s16 polygonHeight);

#endif // WR_THPDRAW_H
