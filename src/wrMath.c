#include <dolphin.h>
#include <math.h>
#include <wr/wrMath.h>

// Sine lookup table: 4096 entries for a full turn, filled by InitSinTable.
f32 SinTable[4096];
#include "wrMathData.h"

s32 randNext = 1;

// The original's pi has 10 decimals: 2 * M_PI is 0x401921FB54411744 in .sdata2.
#define M_PI 3.1415926535

// Angle in degrees to a SinTable index.
#define SIN_IDX_PER_DEG (4096 / 360.0f)

#define SIN(deg) SIN_IDX((int)(SIN_IDX_PER_DEG * (deg)))
#define COS(deg) COS_IDX((int)(SIN_IDX_PER_DEG * (deg)))
#define SIN_IDX(i) SinTable[(i) & 0xFFF]
#define COS_IDX(i) SinTable[((i) + 0x400) & 0xFFF]

void InitSinTable(void) {
    int i;
    s32 k;
    f64 x;
    f64 negX2;
    f64 sum;
    f64 num;
    f64 den;

    for (i = 0; i < 4096; i++) {
        x = 2 * M_PI * i / 4096.0;
        negX2 = -x * x;
        sum = x;
        num = x * negX2;
        den = 6.0;
        for (k = 2; k <= 13; k++) {
            sum += num / den;
            num *= negX2;
            den *= k * (4 * k + 2);
        }
        SinTable[i] = sum;
    }
}

f32 acos(f32 x) {
    int outside = x < -1.0f || x > 1.0f;

    if (outside) {
        return 0.0f;
    }
    if (x >= 0.0f) {
        return ARCCOS_TABLE[(int)(511.0f * x)];
    }
    return 180.0f - ARCCOS_TABLE[(int)(511.0f * -x)];
}

int roundToInt(f32 x) {
    if (x < 0.0f) {
        return (int)(x - 0.5f);
    }
    return (int)(0.5f + x);
}

f32 atan2(f32 y, f32 x) {
    f32 absX;
    f32 absY;
    int negX;
    int negY;
    f32 len;
    f32 angle;

    if (0.0f == x && 0.0f == y) {
        return 0.0f;
    }
    absX = x < 0.0f ? -x : x;
    negX = x < 0.0f ? 1 : 0;
    absY = y < 0.0f ? -y : y;
    negY = y < 0.0f ? 1 : 0;
    len = sqrtf(absX * absX + absY * absY);
    if (absY >= absX) {
        angle = ARCCOS_TABLE[(int)(511.0f * (absX / len))];
    } else {
        angle = 90.0f - ARCCOS_TABLE[(int)(511.0f * (absY / len))];
    }
    if ((negX && !negY) != 0) {
        return 180.0f - angle;
    }
    if ((negX && negY) != 0) {
        return 180.0f + angle;
    }
    if ((!negX && negY) != 0) {
        return 360.0f - angle;
    }
    return angle;
}

void anotherSRand(s32 seed) {
    randNext = seed;
}

s32 anotherRand(void) {
    randNext = randNext * 0x41C64E6D + 0x3039;
    return randNext;
}

s32 anotherRandNoAdvance(void) {
    return randNext;
}

// Rotation by three angles in degrees, then translation.
void MakeTRMtx(Mtx m, f32 rotX, f32 rotY, f32 rotZ, f32 tx, f32 ty, f32 tz) {
    f32 sinX = SIN(rotX);
    f32 sinY = SIN(rotY);
    f32 sinZ = SIN(rotZ);
    f32 cosX = COS(rotX);
    f32 cosY = COS(rotY);
    f32 cosZ = COS(rotZ);

    m[0][0] = sinZ * (sinX * sinY) + cosY * cosZ;
    m[0][1] = cosZ * (sinX * sinY) - cosY * sinZ;
    m[0][2] = cosX * sinY;
    m[0][3] = tx;
    m[1][0] = cosX * sinZ;
    m[1][1] = cosX * cosZ;
    m[1][2] = -sinX;
    m[1][3] = ty;
    m[2][0] = sinZ * (sinX * cosY) - sinY * cosZ;
    m[2][1] = cosZ * (sinX * cosY) + sinY * sinZ;
    m[2][2] = cosX * cosY;
    m[2][3] = tz;
}

// Rotation of angle degrees around the axis, then translation. Leaves m alone if the axis is zero.
void BuildAxisAngleRotationMtx(Mtx m, f32 angle, f32 x, f32 y, f32 z, f32 tx, f32 ty, f32 tz) {
    f32 lenSq;
    f32 len;
    f32 zz;
    f32 yy;
    f32 xx;
    f32 s;
    f32 c;
    f32 t;
    f32 xy;
    f32 yz;
    f32 zx;

    if (0.0f != (lenSq = x * x + y * y + z * z)) {
        len = sqrtf(lenSq);
        len = 1.0f / len;
        x *= len;
        y *= len;
        z *= len;
        s = SIN_IDX((int)(SIN_IDX_PER_DEG * angle));
        c = COS_IDX((int)(SIN_IDX_PER_DEG * angle));
        t = 1.0f - c;
        xx = x * x;
        yy = y * y;
        zz = z * z;
        xy = t * (x * y);
        yz = t * (y * z);
        zx = t * (z * x);
        m[0][3] = tx;
        m[1][3] = ty;
        m[2][3] = tz;
        m[0][0] = xx + c * (1.0f - xx);
        m[1][2] = yz - x * s;
        m[2][1] = yz + x * s;
        m[1][1] = yy + c * (1.0f - yy);
        m[0][2] = zx + y * s;
        m[2][0] = zx - y * s;
        m[2][2] = zz + c * (1.0f - zz);
        m[0][1] = xy - z * s;
        m[1][0] = xy + z * s;
    }
}

// Look-at matrix with the forward vector given directly (not target - eye).
void MTXLookAt2(Mtx m, f32 fwdX, f32 fwdY, f32 fwdZ, f32 upX, f32 upY, f32 upZ, f32 tx, f32 ty, f32 tz) {
    f32 lenSq;
    f32 len;
    Vec right;

    if (0.0f != (lenSq = fwdX * fwdX + fwdY * fwdY + fwdZ * fwdZ)) {
        len = sqrtf(lenSq);
        len = 1.0f / len;
        fwdX *= len;
        fwdY *= len;
        fwdZ *= len;
        m[0][2] = fwdX;
        m[1][2] = fwdY;
        m[2][2] = fwdZ;
        right.x = upY * fwdZ - upZ * fwdY;
        right.y = upZ * fwdX - upX * fwdZ;
        right.z = upX * fwdY - upY * fwdX;
        if (0.0f != (lenSq = right.x * right.x + right.y * right.y + right.z * right.z)) {
            len = sqrtf(lenSq);
            len = 1.0f / len;
            right.x *= len;
            right.y *= len;
            right.z *= len;
            m[0][0] = right.x;
            m[1][0] = right.y;
            m[2][0] = right.z;
            m[0][1] = fwdY * right.z - fwdZ * right.y;
            m[1][1] = fwdZ * right.x - fwdX * right.z;
            m[2][1] = fwdX * right.y - fwdY * right.x;
            m[0][3] = tx;
            m[1][3] = ty;
            m[2][3] = tz;
        }
    }
}

// fabricated: an inline with a return value fills 8 bytes of Camera_MTXPerspectiveOffset's frame
static f32 TanIdx(int i) {
    return SIN_IDX(i) / COS_IDX(i);
}

void Camera_MTXPerspectiveOffset(f32 fov, f32 aspect, f32 nearZ, f32 farZ, f32 offX, f32 offY, Mtx44 out) {
    int i = roundToInt((SIN_IDX_PER_DEG / 2) * fov);
    f32 top = nearZ * TanIdx(i);
    f32 t = offY + top;
    f32 b = offY - top;
    f32 r = offX + top * aspect;
    f32 l = offX - top * aspect;

    MTXFrustum(out, t, b, l, r, nearZ, farZ);
}

// MTXLookAt with the eye, target and up vectors passed as floats (gluLookAt order).
void MTXLookAtFromFloats(Mtx m, f32 eyeX, f32 eyeY, f32 eyeZ, f32 targetX, f32 targetY, f32 targetZ, f32 upX,
                         f32 upY, f32 upZ) {
    Point3d eye;
    Point3d target;
    Vec up;

    eye.x = eyeX;
    eye.y = eyeY;
    eye.z = eyeZ;
    target.x = targetX;
    target.y = targetY;
    target.z = targetZ;
    up.x = upX;
    up.y = upY;
    up.z = upZ;
    C_MTXLookAt(m, &eye, &up, &target);
}
