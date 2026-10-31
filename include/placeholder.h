#ifndef PLACEHOLDER_H
#define PLACEHOLDER_H

// Stand-ins for code we don't know (from melee's placeholder.h).

// Reserves stack space that the original function has but our code doesn't, probably unused locals.
// Use it after the declarations. When the padding has to be at a given stack position, declare
// `u8 _[bytes];` among the locals instead (the first local declared gets the highest address).
// To find every use, grep for `PAD_STACK\|u8 _\[`.
#define PAD_STACK(bytes)                                                      \
    do {                                                                      \
        unsigned char _[(bytes)];                                             \
    } while (0)

#endif // PLACEHOLDER_H
