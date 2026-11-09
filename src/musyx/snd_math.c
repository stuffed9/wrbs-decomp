#include <musyx_internal.h>

// The MSL sqrtf of MusyX's library build: Newton-Raphson steps on the frsqrte estimate,
// the result stored through a volatile float, no NaN handling.
// Same shape as the one in refs/pkmn-colosseum.
static inline f32 sqrtf(f32 x) {
    volatile f32 y;

    if (x > 0.0f) {
        f64 guess = __frsqrte((f64)x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        y = (f32)(x * guess);
        return y;
    }
    return x;
}

void SalApplyMatrix(const SND_FMATRIX* mat, const SND_FVECTOR* in, SND_FVECTOR* out) {
    out->x = mat->m[0][0] * in->x + mat->m[0][1] * in->y + mat->m[0][2] * in->z + mat->t[0];
    out->y = mat->m[1][0] * in->x + mat->m[1][1] * in->y + mat->m[1][2] * in->z + mat->t[1];
    out->z = mat->m[2][0] * in->x + mat->m[2][1] * in->y + mat->m[2][2] * in->z + mat->t[2];
}

// TODO: same instructions as the original, but the registers rotate (the original keeps the sum in f1 through the sqrt).
void SalNormalizeVector(SND_FVECTOR* vec) {
    f32 l = sqrtf(vec->x * vec->x + vec->y * vec->y + vec->z * vec->z);

    vec->x /= l;
    vec->y /= l;
    vec->z /= l;
}
