#ifndef WR_WRJETSKI_H
#define WR_WRJETSKI_H

// Functions of wrjetski.c.

#include <dolphin.h>

typedef struct JetSki JetSki;

// Not decompiled yet: these signatures come from their callers.
void UpdateRaceJetSkis(void);
void TranslateHullPoints(f32 x, f32 y, f32 z, JetSki* jetSki);
void InitJetSkis(void);

#endif // WR_WRJETSKI_H
