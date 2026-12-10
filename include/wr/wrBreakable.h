#ifndef WR_WRBREAKABLE_H
#define WR_WRBREAKABLE_H

// Functions of wrBreakable.c.

#include <dolphin.h>

typedef struct Breakable Breakable;

void InitBreakableFragments(void);
void ApplyImpactVelocityToFragmentsMaybe(f32 velX, f32 velY, f32 velZ, Breakable* breakable);
void UpdateBreakableFragments(void);
void BuildFallingChunkMatricesMaybe_80091948(void);
void DrawAnimatedBreakableGeometry(void);

extern s16 NumActiveBreakableFragments;

#endif // WR_WRBREAKABLE_H
