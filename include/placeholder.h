#ifndef PLACEHOLDER_H
#define PLACEHOLDER_H

// Stand-ins for code we don't know (from melee's placeholder.h).

// Reserves stack space that the original function has but our code doesn't, probably unused locals.
// Use it after the declarations. When the padding has to be at a given stack position, declare
// `u8 _[bytes];` among the locals instead (the first local declared gets the highest address),
// with a `// TODO: unexplained frame space, like PAD_STACK` comment on its line.
// To find every use, grep for `PAD_STACK\|u8 _\[`.
#define PAD_STACK(bytes)                                                      \
    do {                                                                      \
        unsigned char _[(bytes)];                                             \
    } while (0)

// PAD_STACK for a static function that the compiler inlines into its callers. An inlined function's
// locals get a slot in the caller's frame only when its code names them: unused ones, like PAD_STACK's,
// vanish, but a local that is only written, or read once and folded away, keeps its slot. So the
// unknown bytes here are locals of that kind, and the `(void)_;` names the array to keep its slot.
// In a function that is not inlined it reserves the same space as PAD_STACK.
#define PAD_STACK_INLINED(bytes)                                              \
    do {                                                                      \
        unsigned char _[(bytes)];                                             \
        (void)_;                                                              \
    } while (0)

#endif // PLACEHOLDER_H
