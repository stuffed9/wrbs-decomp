#include <dolphin.h>
#include <placeholder.h>
#include <wr/course.h>
#include <wr/binView.h>
#include <wr/wrCourseCull.h>

// The course is a 32x32 grid of 2048-unit cells, with a scene object per cell. Each frame, this decides per
// player which cells are visible, from a list of cells around the camera, the course's level per cell, the
// frustum and its portals. The rest of the game asks it whether a point is worth drawing.

extern s16 CourseId;
extern s16 CourseDifficulty;
extern s16 GameKind_80690fe6;
extern s16 NumHumanPlayers;
extern s16 IsDrawingReflection;
extern s32 NextGameState;
extern Camera Cameras[];
extern f32 SinTable[4096];

// Declared without a size first, so that they stay in .data even when they are 8 bytes or less.
#define CULL_CELLS(name) extern u8 name[][2]; u8 name[][2] ATTRIBUTE_ALIGN(4)

#include "wrCourseCullData.h"

VisibleCells VisibleCellGrid_Main[5];
VisibleCells VisibleCellGrid_Reflection[5];
s32 CullCellOffsetsDir[4]; // per player: the best of the 16 lists of CullCellOffsets
FrustumPlanes FrustumPlanesPerCam[4];

// Globals are laid out in reverse declaration order.
VisibleCells* VisibleCellGrid;
s16 NumCullLevels;
u8* CullGridCells;
CullWallSegment* CullWallSegments;
s16 NumCullPortals;
CullPortal* CullPortals;
s16 NumCullWallSegments;

void InitCourseCulling(void) {
    CullGrid* grid;

    memset(VisibleCellGrid_Main, 0, sizeof(VisibleCellGrid_Main));
    memset(VisibleCellGrid_Reflection, 0, sizeof(VisibleCellGrid_Reflection));
    VisibleCellGrid = VisibleCellGrid_Main;
    if (GameKind_80690fe6 == 4) {
        grid = CullGridsPerCourse[CourseId][3];
        NumCullLevels = grid->numLevels;
        CullGridCells = grid->cells;
    } else {
        grid = CullGridsPerCourse[CourseId][CourseDifficulty];
        NumCullLevels = grid->numLevels;
        CullGridCells = grid->cells;
    }
    CullWallSegments = CullWallsPerCourse[CourseId];
    NumCullWallSegments = 0;
    if (CullWallSegments != NULL) {
        while (CullWallSegments[NumCullWallSegments].x0 != 0.0f && CullWallSegments[NumCullWallSegments].z0 != 0.0f &&
               CullWallSegments[NumCullWallSegments].x1 != 0.0f && CullWallSegments[NumCullWallSegments].z1 != 0.0f) {
            NumCullWallSegments++;
        }
    }
    if (GameKind_80690fe6 == 4) {
        CullPortals = CullPortalsPerCourse[CourseId][3];
    } else {
        CullPortals = CullPortalsPerCourse[CourseId][CourseDifficulty];
    }
    NumCullPortals = 0;
    if (CullPortals != NULL) {
        while (CullPortals[NumCullPortals].x != 0 && CullPortals[NumCullPortals].z != 0 &&
               CullPortals[NumCullPortals].count != 0 && CullPortals[NumCullPortals].cells != NULL) {
            NumCullPortals++;
        }
    }
}

void UpdateCourseCulling_80090044(void) {
    s32 i;
    s32 j;
    s32 k;
    s32 cellX;
    s32 cellZ;
    s32 x;
    s32 z;
    u8 level;
    s16 c;

    for (i = 0; i < NumHumanPlayers; i++) {
        Camera* cam = &Cameras[i];
        f32 best = 0.0f;
        Vec pos;
        Vec forward;
        Vec up;

        for (j = CullCellOffsetsDir[i] = 0; j < 16; j++) {
            s32 angle = (j * 0x1000) / 16;
            f32 dot = cam->camForward.x * SinTable[angle & 0xFFF] + cam->camForward.z * SinTable[(angle + 0x400) & 0xFFF];

            if (best < dot) {
                best = dot;
                CullCellOffsetsDir[i] = j;
            }
        }
        pos.x = cam->camPos.x;
        pos.y = cam->camPos.y;
        pos.z = cam->camPos.z;
        forward.x = cam->camForward.x;
        forward.y = cam->camForward.y;
        forward.z = cam->camForward.z;
        up.x = cam->camUp.x;
        up.y = cam->camUp.y;
        up.z = cam->camUp.z;
        GetFrustumPlanes(cam->currentFov, 1.33333f, cam->nearZ, cam->farZ, &FrustumPlanesPerCam[i], &pos, &forward, &up);
        cellX = 16.0f + (cam->camPos.x - CourseCenterXZ) / 2048.0f;
        cellZ = 16.0f + (cam->camPos.z - CourseCenterZ) / 2048.0f;
        level = CullGridCells[(cellZ << 5) + cellX];
        for (j = 0; j < 32; j++) {
            VisibleCellGrid[i][j] = 0;
        }
        if (level == 0x62 || level >= NumCullLevels || NextGameState == 9 || (GameKind_80690fe6 == 4 && CourseId != 6)) {
            for (j = 0; j < 75; j++) {
                x = cellX + CullCellOffsets[CullCellOffsetsDir[i]][j][0];
                z = cellZ + CullCellOffsets[CullCellOffsetsDir[i]][j][1];
                if (x >= 0 && z >= 0 && x <= 31 && z <= 31) {
                    if (IsDrawingReflection != 0 || IsCullCellInFrustum(i, x, z, 1) != 0) {
                        VisibleCellGrid[i][z] |= 1 << x;
                    }
                }
            }
        } else {
            for (j = 0; j < 75; j++) {
                x = cellX + CullCellOffsets[CullCellOffsetsDir[i]][j][0];
                z = cellZ + CullCellOffsets[CullCellOffsetsDir[i]][j][1];
                if (x >= 0 && z >= 0 && x <= 31 && z <= 31) {
                    if (CheckCullGridCellMaybe(x, z, level) != 0) {
                        if (IsDrawingReflection != 0 || IsCullCellInFrustum(i, x, z, 1) != 0) {
                            VisibleCellGrid[i][z] |= 1 << x;
                        }
                    }
                }
            }
        }
        for (j = 0; j < NumCullPortals; j++) {
            if (cellX == CullPortals[j].x && cellZ == CullPortals[j].z) {
                for (c = 0; c < CullPortals[j].count; c++) {
                    u8* cell = CullPortals[j].cells[c];

                    x = cell[0];
                    z = cell[1];
                    if (IsCullCellInFrustum(i, x, z, 1) != 0) {
                        VisibleCellGrid[i][z] |= 1 << x;
                    }
                }
                break;
            }
        }
    }
    for (j = 0; j < 32; j++) {
        VisibleCellGrid[4][j] = 0;
        for (k = 0; k < NumHumanPlayers; k++) {
            VisibleCellGrid[4][j] |= VisibleCellGrid[k][j];
        }
    }
}

#define ABS(x) ((x) >= 0 ? (x) : -(x))

// True when a cell is near enough to `level`, wrapping around between the first and the last levels.
s16 CheckCullGridCellMaybe(s32 x, s32 z, u8 level) {
    u8 cell = CullGridCells[(z << 5) + x];
    s16 diff = level - cell;
    s16 dist = ABS(diff);
    s16 left;

    if (dist <= 2 || cell == 0x32) {
        return 1;
    }
    left = NumCullLevels - 1 - level;
    if (level < 2) {
        s16 wrapped = ABS(NumCullLevels - cell);

        if (wrapped <= 2 - level) {
            return 1;
        }
    } else if (left < 2 && cell < 2 - left) {
        return 1;
    }
    return 0;
}

// TODO: 6 wrong lines: ours computes minX and minZ in f3/f4 and copies them to f9/f10 with `fmr`. mwcc_whatif.py:
// the IR optimizer propagates minX's and minZ's expressions into maxX and maxZ (each is read once in the block),
// and with both propagations reversed the function matches. The 0x30 bytes of frame are unexplained.
// Tried: `Vec min, max` locals (kept on the stack, 62-78 lines), `f32` arrays for the bounds (62-78), subtracting
// the 64 after computing max (27), `minX -= 64.0f` as its own statement (8, the base goes straight into f9),
// locals for the cell's corner (26), an inline returning it (27), one writing the bounds through pointers (same),
// a dead `sizeX = maxX - minX` (no change), rewrite_search (nothing), maxX before maxZ or each max after its min,
// `maxX = minX + 2048.0f; maxX += 128.0f;`, minX and minZ declared first (all worse).
// A second read of minX anywhere in the first block (up to `if (useObjectBounds != 0)`) would block the propagation,
// but a dead one doesn't (`nx = maxX - minX` changed nothing; the IR optimizer removes it as a dead assignment).
// The copies go when the bounds are temps: `AABB3 bounds` (its members are scalarized into temps) removes them and
// fills 0x18 of the frame, but colours the minimums before nz, nx, d (36 lines; the colouring wants maxX, maxZ, then
// nz, nx, d, then the minimums, so nz, nx, d would have to be temps made between them). The plane loop as an inline
// with nz, nx, d as its locals gives the minimums f9/f10 but moves maxX/maxZ (47 lines at best, frame 0x58).
s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {
    f32 maxX;
    f32 maxZ;
    f32 nz;
    f32 nx;
    f32 d;
    f32 minX;
    f32 minZ;
    Plane* plane;
    s32 i;
    s32 c;
    PAD_STACK(0x30);

    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;
    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;
    maxX = minX + 2048.0f + 128.0f;
    maxZ = minZ + 2048.0f + 128.0f;
    if (useObjectBounds != 0) {
        s32 idx = CourseSpatialGrid[0][x + (z << 5)];

        if (idx != -1) {
            GeomStruct* obj = (GeomStruct*)CourseSceneQvStruct[0].scenePtr->objectPtrArray[idx];

            if (obj->aabb.minX < minX) {
                minX = obj->aabb.minX;
            }
            if (obj->aabb.minZ < minZ) {
                minZ = obj->aabb.minZ;
            }
            if (obj->aabb.maxX > maxX) {
                maxX = obj->aabb.maxX;
            }
            if (obj->aabb.maxZ > maxZ) {
                maxZ = obj->aabb.maxZ;
            }
        }
    }
    plane = FrustumPlanesPerCam[player].sides;
    for (i = 0; i < 5; plane++, i++) {
        if (i == 0 || i == 2) {
            nz = plane->normal.z;
            nx = plane->normal.x;
            d = plane->d;
            for (c = 0; c < 4; c++) {
                f32 px = (c & 1) ? maxX : minX;
                f32 pz = (c & 2) ? maxZ : minZ;

                if (px * nx + pz * nz + d < 0.0f) {
                    break;
                }
            }
            if (c == 4) {
                break;
            }
        }
    }
    return i < 5 ? 0 : 1;
}

// TODO: float registers only. The original colours denom, wallDx, dx, dz, z0, x0, camX, camZ in that order (f4 to
// f11), nearly the reverse of ours, where camX and camZ are CSE temps coloured first. Declaration order, block
// scope, statement order, locals for the camera position, compilers 1.0 to 1.2.5, reversing every expression
// propagation (mwcc_whatif.py) and a segment intersection inline change nothing or worse; the permuter found only
// noise. SegmentsIntersect2D (wrCollision) matched with its differences written as expressions (CSE temps) instead
// of locals; here, dx and dz locals with the wall terms as expressions go from 40 to 28 on the try_variants scale
// but load x1 before x0, and the same with x0, z0 and camX, camZ locals also gives 28.
s16 IsLineOccludedByCullWalls(Camera* cam, f32 x, f32 z) {
    f32 camX;
    f32 camZ;
    f32 dx;
    f32 dz;
    s16 i;

    if (CullWallSegments == NULL) {
        return 0;
    }
    if (cam->camPos.y > CullWallMaxCamYPerCourse[CourseId]) {
        return 0;
    }
    camX = cam->camPos.x;
    camZ = cam->camPos.z;
    dx = x - camX;
    dz = z - camZ;
    for (i = 0; i < NumCullWallSegments; i++) {
        f32 x0 = CullWallSegments[i].x0;
        f32 z0 = CullWallSegments[i].z0;
        f32 wallDx = CullWallSegments[i].x1 - x0;
        f32 wallDz = CullWallSegments[i].z1 - z0;
        f32 denom = dz * wallDx - dx * wallDz;
        f32 t;

        if (denom == 0.0f) {
            continue;
        }
        x0 = camX - x0;
        z0 = camZ - z0;
        t = (x0 * wallDz - z0 * wallDx) / denom;
        if (t < 0.0f || t > 1.0f) {
            continue;
        }
        t = (x0 * dz - z0 * dx) / denom;
        if (t < 0.0f || t > 1.0f) {
            continue;
        }
        return 1;
    }
    return 0;
}

#define IS_IN_VISIBLE_CELL(player, px, pz)     (VisibleCellGrid[player][(s32)(32768.0f + ((pz) - CourseCenterZ)) >> 11] & (1 << ((s32)(32768.0f + ((px) - CourseCenterXZ)) >> 11)))

s16 IsPointCulledForPlayer_XZ(s16 player, f32 x, f32 z) {
    Camera* cam = &Cameras[player];

    if (!IS_IN_VISIBLE_CELL(player, x, z)) {
        return 1;
    }
    if (cam->camForward.x * (x - cam->camPos.x) + cam->camForward.z * (z - cam->camPos.z) < 0.0f) {
        return 1;
    }
    return IsLineOccludedByCullWalls(cam, x, z);
}

s16 IsPointCulledForPlayer_XYZ(s16 player, f32 x, f32 y, f32 z) {
    Camera* cam = &Cameras[player];
    PAD_STACK(8);

    if (!IS_IN_VISIBLE_CELL(player, x, z)) {
        return 1;
    }
    if (cam->camForward.x * (x - cam->camPos.x) + cam->camForward.z * (z - cam->camPos.z) < 0.0f) {
        return 1;
    }
    if (y > CullWallMaxCamYPerCourse[CourseId]) {
        return 0;
    }
    return IsLineOccludedByCullWalls(cam, x, z);
}

s16 IsPointBehindCamera(s16 player, f32 x, f32 z) {
    Camera* cam = &Cameras[player];

    if (cam->camForward.x * (x - cam->camPos.x) + cam->camForward.z * (z - cam->camPos.z) < 0.0f) {
        return 1;
    }
    return 0;
}

s16 IsPointCulledForPlayer_XZNoFacing(s16 player, f32 x, f32 z) {
    Camera* cam = &Cameras[player];

    if (!IS_IN_VISIBLE_CELL(player, x, z)) {
        return 1;
    }
    return IsLineOccludedByCullWalls(cam, x, z);
}

s16 IsPointCulledForPlayer_XYZNoFacing(s16 player, f32 x, f32 y, f32 z) {
    Camera* cam = &Cameras[player];

    if (!IS_IN_VISIBLE_CELL(player, x, z)) {
        return 1;
    }
    if (y > CullWallMaxCamYPerCourse[CourseId]) {
        return 0;
    }
    return IsLineOccludedByCullWalls(cam, x, z);
}

s16 AreBothPointsCulledForPlayer(s16 player, f32 x0, f32 z0, f32 x1, f32 z1) {
    if (IS_IN_VISIBLE_CELL(player, x0, z0)) {
        return 0;
    }
    if (IS_IN_VISIBLE_CELL(player, x1, z1)) {
        return 0;
    }
    return 1;
}

s16 AreAllBoxCornersCulledForPlayer(s16 player, GeomStruct* obj, Mtx mtx) {
    Vec corner0;
    Vec corner1;
    Vec corner2;
    Vec corner3;

    corner1.x = obj->aabb.maxX;
    corner1.y = obj->aabb.minY;
    corner1.z = obj->aabb.minZ;
    corner2.x = obj->aabb.minX;
    corner2.y = obj->aabb.maxY;
    corner2.z = obj->aabb.maxZ;
    MTXMultVec(mtx, (Vec*)&obj->aabb.minX, &corner0);
    MTXMultVec(mtx, (Vec*)&obj->aabb.maxX, &corner3);
    MTXMultVec(mtx, &corner1, &corner1);
    MTXMultVec(mtx, &corner2, &corner2);
    if (IS_IN_VISIBLE_CELL(player, corner0.x, corner0.z)) {
        return 0;
    }
    if (IS_IN_VISIBLE_CELL(player, corner1.x, corner1.z)) {
        return 0;
    }
    if (IS_IN_VISIBLE_CELL(player, corner2.x, corner2.z)) {
        return 0;
    }
    if (IS_IN_VISIBLE_CELL(player, corner3.x, corner3.z)) {
        return 0;
    }
    return 1;
}

s16 AreFourPointsInHiddenCells(s16 player, Vec* a, Vec* b, Vec* c, Vec* d) {
    if (VisibleCellGrid[player][(s32)(32768.0f + (a->z - CourseCenterZ)) >> 11] & (1 << ((s32)(32768.0f + (a->x - CourseCenterXZ)) >> 11))) {
        return 0;
    }
    if (VisibleCellGrid[player][(s32)(32768.0f + (b->z - CourseCenterZ)) >> 11] & (1 << ((s32)(32768.0f + (b->x - CourseCenterXZ)) >> 11))) {
        return 0;
    }
    if (VisibleCellGrid[player][(s32)(32768.0f + (c->z - CourseCenterZ)) >> 11] & (1 << ((s32)(32768.0f + (c->x - CourseCenterXZ)) >> 11))) {
        return 0;
    }
    if (VisibleCellGrid[player][(s32)(32768.0f + (d->z - CourseCenterZ)) >> 11] & (1 << ((s32)(32768.0f + (d->x - CourseCenterXZ)) >> 11))) {
        return 0;
    }
    return 1;
}
