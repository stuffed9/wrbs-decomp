#include <dolphin.h>
#include <math.h>

// Sine lookup table: 4096 entries for a full turn, filled by InitSinTable.
extern f32 SinTable[4096];
// Arccosine in degrees, for x in [0, 1] in 511 steps.
extern f32 ARCCOS_TABLE[512];

extern s32 randNext;

#define M_PI 3.14159265358979323846

// Angle in degrees to a SinTable index.
#define SIN_IDX_PER_DEG 11.377778f

#define SIN(deg) SIN_IDX((int)(SIN_IDX_PER_DEG * (deg)))
#define COS(deg) COS_IDX((int)(SIN_IDX_PER_DEG * (deg)))
#define SIN_IDX(i) SinTable[(i) & 0xFFF]
#define COS_IDX(i) SinTable[((i) + 0x400) & 0xFFF]

// TODO: the original keeps a k <= 13 check before the unrolled loop; ours folds it away.
void InitSinTable(void) {
    int i;
    int k;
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

// TODO: frame-only difference (ours 0x30, original 0x28).
// The int flags are a guess: the original tests are flag values, as in acos.
f32 atan2(f32 y, f32 x) {
    f32 absX;
    f32 absY;
    int negX;
    int negY;
    f32 len;
    f32 angle;
    int q;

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
    q = negX && !negY;
    if (q) {
        return 180.0f - angle;
    }
    q = negX && negY;
    if (q) {
        return 180.0f + angle;
    }
    q = !negX && negY;
    if (q) {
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
// TODO: the original loads the table with lfsx and keeps two values in saved registers; ours doesn't.
void MakeTRMtx(Mtx m, f32 rotX, f32 rotY, f32 rotZ, f32 tx, f32 ty, f32 tz) {
    f32 sinX = SIN(rotX);
    f32 sinY = SIN(rotY);
    f32 sinZ = SIN(rotZ);
    f32 cosY = COS(rotY);
    f32 cosZ = COS(rotZ);
    f32 cosX = COS(rotX);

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

// TODO: registers differ; lenSq and the sqrtf argument share a register in the original.
// Rotation of angle degrees around the axis, then translation. Leaves m alone if the axis is zero.
void BuildAxisAngleRotationMtx(Mtx m, f32 angle, f32 axisX, f32 axisY, f32 axisZ, f32 tx, f32 ty, f32 tz) {
    f32 lenSq = axisX * axisX + axisY * axisY + axisZ * axisZ;
    f32 len;
    f32 x;
    f32 y;
    f32 z;
    f32 c;
    f32 s;
    f32 t;

    if (0.0f != lenSq) {
        len = sqrtf(lenSq);
        len = 1.0f / len;
        x = axisX * len;
        y = axisY * len;
        z = axisZ * len;
        c = COS_IDX((int)(SIN_IDX_PER_DEG * angle));
        s = SIN_IDX((int)(SIN_IDX_PER_DEG * angle));
        t = 1.0f - c;
        m[0][0] = x * x + c * (1.0f - x * x);
        m[0][1] = t * (x * y) - z * s;
        m[0][2] = t * (z * x) + y * s;
        m[0][3] = tx;
        m[1][0] = t * (x * y) + z * s;
        m[1][1] = y * y + c * (1.0f - y * y);
        m[1][2] = t * (y * z) - x * s;
        m[1][3] = ty;
        m[2][0] = t * (z * x) - y * s;
        m[2][1] = t * (y * z) + x * s;
        m[2][2] = z * z + c * (1.0f - z * z);
        m[2][3] = tz;
    }
}

// TODO: same as BuildAxisAngleRotationMtx, and the frame is 8 bytes smaller.
// Look-at matrix with the forward vector given directly (not target - eye).
void MTXLookAt2(Mtx m, f32 fwdX, f32 fwdY, f32 fwdZ, f32 upX, f32 upY, f32 upZ, f32 tx, f32 ty, f32 tz) {
    f32 lenSq = fwdX * fwdX + fwdY * fwdY + fwdZ * fwdZ;
    f32 len;
    f32 rx;
    f32 ry;
    f32 rz;

    if (0.0f != lenSq) {
        len = sqrtf(lenSq);
        len = 1.0f / len;
        fwdX *= len;
        fwdY *= len;
        fwdZ *= len;
        m[0][2] = fwdX;
        m[1][2] = fwdY;
        m[2][2] = fwdZ;
        rx = upY * fwdZ - upZ * fwdY;
        ry = upZ * fwdX - upX * fwdZ;
        rz = upX * fwdY - upY * fwdX;
        lenSq = rx * rx + ry * ry + rz * rz;
        if (0.0f != lenSq) {
            len = sqrtf(lenSq);
            len = 1.0f / len;
            rx *= len;
            ry *= len;
            rz *= len;
            m[0][0] = rx;
            m[1][0] = ry;
            m[2][0] = rz;
            m[0][1] = fwdY * rz - fwdZ * ry;
            m[1][1] = fwdZ * rx - fwdX * rz;
            m[2][1] = fwdX * ry - fwdY * rx;
            m[0][3] = tx;
            m[1][3] = ty;
            m[2][3] = tz;
        }
    }
}

// TODO: the original copies nearZ, farZ and the half sizes to temps before MTXFrustum (an inlined helper?).
void Camera_MTXPerspectiveOffset(f32 fov, f32 aspect, f32 nearZ, f32 farZ, f32 offX, f32 offY, Mtx44 out) {
    int i = roundToInt(5.688889f * fov);
    f32 top = nearZ * (SIN_IDX(i) / COS_IDX(i));
    f32 right = top * aspect;

    MTXFrustum(out, offY + top, offY - top, offX - right, offX + right, nearZ, farZ);
}
