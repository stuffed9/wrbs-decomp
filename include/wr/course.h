#ifndef WR_COURSE_H
#define WR_COURSE_H

// The loaded course scenes (wrCourse.c) and the grid of cells that decides what's visible (wrCourseCull.c).

#include <dolphin.h>
#include <wr/qvstruct.h>
#include <wr/scene.h>
#include <wr/camera.h>

// Offsets from the start of a course .env file, which come first in the file.
typedef struct CourseEnvHeader {
    u32 numOffsets; // 0x0
    u32 courseSceneOffset; // 0x4
    u32 reflectionSceneOffset; // 0x8
    u32 courseTexPaletteOffset; // 0xC: shared by course and reflection
    u32 staticCollisionOffset; // 0x10
    u32 deformableSceneOffset; // 0x14
    u32 deformableTexPaletteOffset; // 0x18
    u32 buoySceneOffset; // 0x1C
    u32 buoyTexPaletteOffset; // 0x20
    u32 breakableSceneOffset; // 0x24
    u32 breakableTexPaletteOffset; // 0x28
    u32 objectSceneOffset; // 0x2C
    u32 objectTexPaletteOffset; // 0x30
    u32 jumpSceneOffset; // 0x34: stunt .env only
    u32 jumpTexPaletteOffset; // 0x38: stunt .env only
    u32 stuntSceneOffset; // 0x3C: stunt .env only
    u32 stuntTexPaletteOffset; // 0x40: stunt .env only
} CourseEnvHeader;

// Which submeshes of an object belong to one draw pass, by Material flags bits 24-25.
typedef struct SubMeshRange {
    s16 first; // 0x0
    s16 count; // 0x2
} SubMeshRange;

typedef struct ObjPassRanges {
    SubMeshRange pass[4];
} ObjPassRanges;

// A textured billboard of a scene's SPRITE_LIST.
typedef struct SpriteListEntry {
    s32 flags; // 0x0: bits 0-3: quad display list, depth write only if 0; 4: Y axis billboard, else faces the
               // camera; 5-6: scale up with distance; 8: no fog
    s16 texRef; // 0x4: index into the scene's textureRefArray, <0 = none. SpriteInit makes it an index into
                // SpriteTexObjs
    s16 x; // 0x6
    s16 y; // 0x8
    s16 z; // 0xA
    s16 width; // 0xC
    s16 height; // 0xE
    u32 colors[4]; // 0x10: RGBA8 per corner, the CLR0 array
} SpriteListEntry;

typedef struct SpriteList {
    s32 count; // 0x0
    SpriteListEntry entries[1]; // 0x4: count entries
} SpriteList;

typedef struct QuadDisplayList {
    void* data;
    u32 size;
} QuadDisplayList;

typedef struct Plane {
    Vec normal;
    f32 d; // 0xC
} Plane;

typedef struct FrustumPlanes {
    Plane sides[4];
    Plane nearFar[2]; // 0x40
} FrustumPlanes;

// The level of each cell of a course's 32x32 cell grid.
typedef struct CullGrid {
    s16 numLevels; // 0x0
    u8 cells[32 * 32]; // 0x2: indexed by z * 32 + x. 0x32 is seen from every level, 0x62 sees everything
} CullGrid;

// A wall on the XZ plane that hides what's behind it. Lists end with an all-zero entry.
typedef struct CullWallSegment {
    f32 x0;
    f32 z0;
    f32 x1;
    f32 z1;
} CullWallSegment;

// Extra cells that are visible from one cell. Lists end with an all-zero entry.
typedef struct CullPortal {
    u8 x; // 0x0
    u8 z; // 0x1
    s16 count; // 0x2
    u8 (*cells)[2]; // 0x4: count pairs of x, z
} CullPortal;

// One bit per cell: VisibleCellGrid[player][z] & (1 << x). Row 4 is all the players together.
typedef u32 VisibleCells[32];

extern QvStruct CourseSceneQvStruct[2]; // 0: course, 1: reflection
extern f32 CourseCenterXZ; // x
extern f32 CourseCenterZ;
extern s16* CourseSpatialGrid[2]; // the object in each cell, or -1
extern ObjPassRanges* CourseObjPassRanges[2];
extern s8 CullCellOffsets[16][75][2];
extern s32 CullCellOffsetsDir[4];
extern VisibleCells* VisibleCellGrid;
extern VisibleCells VisibleCellGrid_Main[5];
extern CullPortal* CullPortals;
extern s16 NumCullPortals;

// wrCourse.c
void SpriteInit(void);
void FreeSpriteTexObjs(void);

// wrCourseCull.c
void InitCourseCulling(void);
void UpdateCourseCulling_80090044(void);

#endif // WR_COURSE_H
