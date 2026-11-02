#ifndef WR_QVSTRUCT_H
#define WR_QVSTRUCT_H

#include <dolphin.h>
#include <charPipeline/texPalette.h>

typedef struct Scene Scene;

// A QuickView struct: a handle to a loaded 3D model/scene bin
typedef struct QvStruct {
    u8 unk0[0x4];
    u32 flags;        // 0x4, bit 0: texPalette is heap-owned and FreeQvStruct frees it
    Scene* scenePtr;  // 0x8
    u32 sceneSizeBytes;
    u32 totalSizeAligned32;
    TEXPalettePtr texPalette; // 0x14
    void* setupDLListP;
    s32 sizeOfSetupDLListP;
    s32 setupDLCount; // 0x20
} QvStruct;

#endif // WR_QVSTRUCT_H
