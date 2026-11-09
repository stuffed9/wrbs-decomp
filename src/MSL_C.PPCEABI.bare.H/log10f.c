#include <dolphin/types.h>

// TODO: the file name is a guess; no reference decomp has log10f.
// TODO: log10f doesn't match yet (operand order of the fmadds, and the order of the int-to-float stack slots).

extern f32 __float_nan[];
extern f32 __float_huge[];

#define HX(x) (*(s32*)&(x))

f32 sin__Ff(f32);
f32 cos__Ff(f32);

f32 tanf(f32 x) {
    return sin__Ff(x) / cos__Ff(x);
}

f32 log10f(f32 x) {
    static const f32 coeff[] = { 0.868589f, 0.28953087f, 0.17356925f, 0.13072406f };
    f32 adjust;
    f32 zsq;
    f32 result;
    int exp;
    int whole;

    switch (HX(x) & 0xFF800000) {
    default:
        adjust = 0.150515f;
        if (HX(x) & 0x80000000) {
            return *__float_nan;
        }
        exp = (*(u32*)&x >> 23) - 126;
        if (HX(x) &= 0x007FFFFF) {
            HX(x) |= 0x3F000000;
        } else {
            return 0.30103f * --exp;
        }
        if (HX(x) < 0x3F3504F3) {
            x = 0.41421357f * x + x;
        } else {
            adjust = 0.0f;
        }
        x = 1.0f - 2.0f / (1.0f + x);
        zsq = x * x;
        result = x * (coeff[0] + zsq * (coeff[1] + zsq * (coeff[2] + coeff[3] * zsq)));
        whole = result;
        return 0.30103f * exp + whole + ((result - whole) - adjust);
    case 0x7F800000:
    case 0xFF800000:
        if (HX(x) & 0x007FFFFF) {
            return x;
        }
        if (HX(x) & 0x80000000) {
            return *__float_nan;
        }
        return *__float_huge;
    case 0:
    case 0x80000000:
        return -*__float_huge;
    }
}
