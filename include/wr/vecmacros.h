#ifndef WR_VECMACROS_H
#define WR_VECMACROS_H

// fabricated: the game writes most vector math out per component, x then y then z, and these macros spell that out.
// The arguments are structs with x, y and z members (a Vec, or the pos, dir or up of a BoneFrame), not pointers.

// dst = src
#define VEC3_SET(dst, src) \
    do {                   \
        (dst).x = (src).x; \
        (dst).y = (src).y; \
        (dst).z = (src).z; \
    } while (0)

// dst = a - b
#define VEC3_SUB(dst, a, b)        \
    do {                           \
        (dst).x = (a).x - (b).x; \
        (dst).y = (a).y - (b).y; \
        (dst).z = (a).z - (b).z; \
    } while (0)

// dst = a + d * s, with s a scalar
#define VEC3_ADD_SCALED(dst, a, d, s)    \
    do {                                 \
        (dst).x = (a).x + (d).x * (s); \
        (dst).y = (a).y + (d).y * (s); \
        (dst).z = (a).z + (d).z * (s); \
    } while (0)

#endif
