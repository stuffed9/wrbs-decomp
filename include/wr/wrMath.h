#ifndef WR_WRMATH_H
#define WR_WRMATH_H

// Functions of wrMath.c.

#include <dolphin.h>

void InitSinTable(void);
f32 acos(f32 x);
int roundToInt(f32 x);
f32 atan2(f32 y, f32 x);
void anotherSRand(s32 seed);
s32 anotherRand(void);
s32 anotherRandNoAdvance(void);
void MakeTRMtx(Mtx m, f32 rotX, f32 rotY, f32 rotZ, f32 tx, f32 ty, f32 tz);
void BuildAxisAngleRotationMtx(Mtx m, f32 angle, f32 axisX, f32 axisY, f32 axisZ, f32 tx, f32 ty, f32 tz);
void MTXLookAt2(Mtx m, f32 fwdX, f32 fwdY, f32 fwdZ, f32 upX, f32 upY, f32 upZ, f32 tx, f32 ty, f32 tz);
void Camera_MTXPerspectiveOffset(f32 fov, f32 aspect, f32 nearZ, f32 farZ, f32 offX, f32 offY, Mtx44 out);
void MTXLookAtFromFloats(Mtx m, f32 eyeX, f32 eyeY, f32 eyeZ, f32 targetX, f32 targetY, f32 targetZ, f32 upX, f32 upY, f32 upZ);

extern f32 SinTable[4096];

#endif // WR_WRMATH_H
