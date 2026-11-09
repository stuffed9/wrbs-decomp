#ifndef WR_WRANIMAL_H
#define WR_WRANIMAL_H

// Functions of wrAnimal.c.

#include <dolphin.h>

typedef struct GeomStruct GeomStruct;

f32 Normalize0_360(f32 angle);

// Not decompiled yet: these signatures come from their callers.
void InitAnimals(void);
void InitAndLoadAnimals(void);
void InitAnimalsFromMemInfo(void);
void FreeAnimals(void);
void UpdateAnimals(void);
void PrepareAnimalsForRender(void);
void DrawAnimals(void);
void DrawAnimalPart(GeomStruct* part);

#endif // WR_WRANIMAL_H
