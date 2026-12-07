#include <dolphin.h>
#include <math.h>
#include <string.h>
#include "placeholder.h"
#include <wr/animal.h>
#include <wr/breakable.h>
#include <wr/buoy.h>
#include <wr/course.h>
#include <wr/coursecollision.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/macros.h>
#include <wr/staticcollision.h>
#include <wr/wavezone.h>
#include <wr/wrBreakable.h>
#include <wr/wrCollision.h>
#include <wr/wrSetCourse.h>
#include <wr/wrSpatialSound.h>
#include <wr/wrjetski.h>

// Collision of the jet skis with the course: the static walls and terrain of the .env file (looked up in a grid
// of cells), the oriented boxes of ramps and posts, buoys, animals, course-out buoys and breakables.

#define JETSKI_SPHERE_RADIUS 12.0f

extern FileContents courseEnvFileContents[];
extern WorldOBB WorldOBBs[];
extern WorldOBB BuoyOBBs[];
extern WorldOBB AnimalOBBs[];
extern AnimalPrism AnimalPrisms[];
extern AnimalStruct Animals[];
extern AnimalDefinition* AnimalDefinitions;
extern Buoy TrackBuoyArray[];
extern CourseOutBuoy CourseOutBuoys[];
extern Breakable BreakableArray[];
extern s8 BreakableToWaveZoneIdx[];
extern WaveZone WaveZones[];
extern JetSki JetSkis[];
extern StartLineCollisionInfo StartLineCollisionInfoPerCourse[][2];

extern s16 CourseId;
extern s16 IsPractice;
extern s32 NumCharactersInRace;
extern s16 NumWorldOBBs;
extern s16 NumBuoyOBBs;
extern s16 NumAnimalOBBs;
extern s16 NumAnimalPrisms;
extern s16 NumAnimals;
extern s16 NumBuoys;
extern s16 NumBreakables;
extern f32 CourseOutBuoyRadius;
extern f32 BuoyHeight;
extern f32 BuoyRadius;
extern const f32 HeadOnWallHitCos;

extern u8 WallHitPredictedAhead[];
u8 WallHitPredictedAhead[8];

// TODO: name these two. The first is set per course from lbl_802C9968 and read by wrjetski.c; the second is the
// share of a push that goes to the jet ski when it hits a buoy or a breakable (the rest moves the object)
f32 lbl_806908B8 = 1.0f;
f32 lbl_806908BC = 0.3f;

u8 StrongwaterKeepWindowBroken;
WallGridHeader* WallGrid;
WallSegment* WallSegments;
u16* WallGridIndexList;
u16* WallGridCells;
TerrainGridHeader* TerrainGrid;
TerrainTriangle* TerrainTriangles;
u16* TerrainGridIndexList;
u16* TerrainGridCells;
s16 NumEnvFileOBBs;
f32 JetSkiCourseOutBuoyCollisionDistSqr;
f32 LineBuoyPoleHeightMaybe;
f32 StartLinePoleHeight;
f32 StartLinePoleRadius;
f32 JetSkiStartLinePoleCollisionDistSqr;
f32 JetSkiBuoyCollisionDistSqr;

static f32 lbl_802C9968[10] = {
    0.05f, 0.1f, 0.25f, 0.08f, 0.08f, 0.25f, 0.15f, 0.18f, 0.8f, 0.25f,
};

void InitStaticCollisionFromEnvFile(void) {
    u32 wallGridOffset;
    u32* offset;
    StaticCollisionBlock* block;
    s32 count;
    u32 terrainGridOffset;
    CourseEnvHeader* header;
    PAD_STACK(16);

    header = courseEnvFileContents[0].addr;
    block = (StaticCollisionBlock*)((u8*)header + header->staticCollisionOffset);
    count = block->count;
    offset = &block->wallGridOffset;
    wallGridOffset = *offset;
    terrainGridOffset = *++offset;
    InitWallCollisionGrid((CollisionGridDesc*)((u8*)block + wallGridOffset));
    InitTerrainCollisionGrid((CollisionGridDesc*)((u8*)block + terrainGridOffset));
    NumEnvFileOBBs = 0;
    if (count > 2) {
        AppendRecPipesToWorldOBBs((RecPipesHeader*)((u8*)block + *++offset), WorldOBBs, &NumEnvFileOBBs,
                                  128);
        NumWorldOBBs += NumEnvFileOBBs;
    }
    JetSkiBuoyCollisionDistSqr = (JETSKI_SPHERE_RADIUS + BuoyRadius) * (JETSKI_SPHERE_RADIUS + BuoyRadius);
    StartLinePoleHeight = StartLineCollisionInfoPerCourse[CourseId][IsPractice].poleHeight;
    StartLinePoleRadius = StartLineCollisionInfoPerCourse[CourseId][IsPractice].poleRadius;
    LineBuoyPoleHeightMaybe = 270.0f;
    JetSkiCourseOutBuoyCollisionDistSqr =
        (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) * (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius);
    JetSkiStartLinePoleCollisionDistSqr =
        (JETSKI_SPHERE_RADIUS + StartLinePoleRadius) * (JETSKI_SPHERE_RADIUS + StartLinePoleRadius);
}

// TODO: one register left: the original has prims and its sum in r5, ours prims in r4 (no declaration order fixes
// it, mwcc_explain). The dead check on `header` is a guess, probably left by stripped debug code like the one in
// AppendRecPipesToWorldOBBs: with a single use, the IR propagates the header load into the WallGrid store, after
// the other loads (9 wrong lines without it, 2 with it). `header < 32`, `header == prims` and other compares
// give 2 too; `!header`, a check on `grid` and checks on two locals are worse.
// Also tried before: pointer locals, a CollisionGridDesc copy, the 24 orders of the stores, the sums as arguments
// of an inline that stores them, and a 3-minute permuter run (only noise).
// Also no better: the 24 store orders with the check on each local or none, `header != 0`, `(void)(header == 0)`,
// `||`/`&&` checks (they leave a branch), an `OffsetPtr(base, offset)` inline, a `u8* base` local. In the original,
// r4 is taken when prims is coloured; `--replay "link"` of prims and the lists sum fixes prims but moves lists to r4.
// Linking the lists sum to both prims and lists gives every register: a value in r4 lives across both loads and
// dies before the lists sum, with no instruction in the asm (perhaps one the peephole deletes after colouring,
// see register-allocation.md). Also no change: an unused second parameter, the loads through a `desc` copy of
// grid, `u32* offsets` indexed 0/2/4/6.
// The hidden value is a dead carry-writing instruction defining a named local declared first or second: a
// diagnostic `s32 x = (s32)header / 4;` (or `>> 1`, `% 4`) declared after header, checked by `if (x == 0) {}`,
// matches (0), its dead `srawi` surviving until after colouring. Not kept: nothing calls for such a local, and no
// other check form, field or declaration position does it (variants/wrCollision/InitWallCollisionGrid.py).
// No local is needed: the empty check written `if ((s32)prims / 4 == 0) {}`, `if ((s32)grid % 32 == 0) {}`, or
// with s32 locals `if (prims % 4 == 0) {}` or `if (!(prims % 4 == 0)) {}` (an alignment assert), matches (0).
// Not kept: the game's other empty checks test the error case, and `prims % 4 != 0` gives 4 (two dead values);
// InitTerrainCollisionGrid, the same code, gets worse with the same check (15 to 16).
// A DEBUG_PRINT in place of the header check also matches (0), with s32 locals and a signed `/` or `%` of prims or
// cells by a constant that is not a power of two (5, 10, 12, 24, 100, 1000): `DEBUG_PRINT("%d", prims / 1000);`.
// Not with u32 locals, `/ 3` (no srawi), a power of two, header, lists or a difference such as the wall count
// `(lists - prims) / 32` (2 to 10), or a print after the stores. Not kept: no meaning found for such a value.
// Also worse (2026-12-07): the header check nested around an empty `if` that reads a global, which keeps a dead
// compare (`if (header == 0) { if (CourseId == 0) {} }`, 10 outer conditions, 2 inner): 6 to 12.
// Best candidate (2026-12-07), shared with InitTerrainCollisionGrid: a triangle count computed from the offset,
// `DEBUG_PRINT("%d triangles\n", (s32)prims / (s32)sizeof(TerrainTriangle));` in place of the header check (0):
// an offset where the buffer size belongs (`lists - prims`), and the terrain struct in the wall function (a
// copy-paste); a plain `sizeof` makes it unsigned (no srawi), and `/ sizeof(WallSegment)` (32) gives 10.
// Not kept: the user has not ruled on such slips.
void InitWallCollisionGrid(CollisionGridDesc* grid) {
    u32 header = grid->headerOffset;
    u32 prims = grid->primitivesOffset;
    u32 lists = grid->indexListsOffset;
    u32 cells = grid->cellsOffset;

    if (header == 0) {
    }
    WallGrid = (WallGridHeader*)((u8*)grid + header);
    WallSegments = (WallSegment*)((u8*)grid + prims);
    WallGridIndexList = (u16*)((u8*)grid + lists);
    WallGridCells = (u16*)((u8*)grid + cells);
}

// TODO: the dead check on `header` is the guess of InitWallCollisionGrid (16 wrong lines without it, 15 with it):
// the header load now comes first like the original's, but ours builds the lbl_802C9968 address at cycle 0,
// the only integer instruction ready there, while the original's `lis` comes after the last use of grid and
// takes its r3. mwcc_whatif finds no single decision. `if (grid == NULL || header == 0) {}` moves the `lis`
// late (13) but leaves its `cmplwi`. Also no better: checks on grid or CourseId, the lookup at each place among
// the stores, in a static inline helper, through a local static/const table, `*(table + CourseId)`, a CourseId
// or table pointer local (at the top too), an `if (header == 0) return;` (13 masked), the 25 subsets of locals
// written as `grid->...` in place (13), `#pragma scheduling once` (19, so the original's first run did schedule).
// Two dead carry-writing values match (0), the way InitWallCollisionGrid matches with one: s32 locals,
// `DEBUG_PRINT("%d", prims / 1000);` in place of the header check (or `prims / 68`, `prims % 1000`,
// `(s32)grid / 1000`, `if (prims / 3 == 0) {}`), which lengthens the loads' chains so the first run puts the
// `lis` late and every instruction in the original's order (raw 11, 6 masked alone), and an empty
// `if (lists % 4 != 0) {}` (or `cells`, `== 0`, `% 2`, `/ 2`, `>> 1`) between the TerrainGridCells store and the
// lookup, which frees r3 for the `lis`. Not kept: no meaning found for the printed value, and an alignment check
// placed after the stores is odd. Alone, or as a DEBUG_PRINT at that place, the second value does nothing;
// `(s32)grid / 4` in the top print instead gives 4 (the `lis` and `slwi` registers swapped); alignment checks
// (`% 4`, `% 32` of grid or the offsets) at the top in place of the print give 9 at best.
// Ledger: variants/wrCollision/InitTerrainCollisionGrid.py.
// Best candidate (2026-12-07): the triangle count of InitWallCollisionGrid's candidate,
// `DEBUG_PRINT("%d triangles\n", (s32)prims / (s32)sizeof(TerrainTriangle));` in place of the header check, plus
// `DEBUG_PRINT("%d\n", (s32)lists % 32 == 0);` (or `% 4`, `% 2`, cells) between the TerrainGridCells store and
// the lookup: 0. An index count there (`lists / 2`, `(cells - lists) / 2`) gives 9 to 12. Not kept: the
// second value has no clear meaning.
void InitTerrainCollisionGrid(CollisionGridDesc* grid) {
    u32 header = grid->headerOffset;
    u32 prims = grid->primitivesOffset;
    u32 lists = grid->indexListsOffset;
    u32 cells = grid->cellsOffset;

    if (header == 0) {
    }
    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);
    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);
    TerrainGridIndexList = (u16*)((u8*)grid + lists);
    TerrainGridCells = (u16*)((u8*)grid + cells);
    lbl_806908B8 = lbl_802C9968[CourseId];
}

void AppendRecPipesToWorldOBBs(RecPipesHeader* block, WorldOBB* obbs, s16* numObbs, s16 maxObbs) {
    WorldOBB* src;
    s16 i;
    s16 count;

    // TODO: an empty check, probably left by stripped debug code; only its dead compare gives addi r26, r4, 0
    if (block == NULL) {
    }
    i = 0;
    count = block->count;
    src = (WorldOBB*)((u8*)block + block->obbsOffset);
    for (; i < count; i++) {
        memcpy(&obbs[*numObbs], src, sizeof(WorldOBB));
        (*numObbs)++;
        if (*numObbs >= maxObbs) {
            OSReport("TOO MANY RECPIPES (%d, Max %d)\n", *numObbs, maxObbs);
            return;
        }
        src++;
    }
}

// TODO: the second parameter is the same JetSki at the only call site; it may be the physics part of it (the
// fields before hullPoints) with its own type.
void CollideHullWithStaticWalls(JetSki* jetSki, JetSki* hull) {
    s16 i;
    HullPoint* p;
    HullPoint* q;
    s32 x;
    s32 z;
    u16* cell;
    u16* idx;
    s32 n;
    WallSegment* wall;
    f32 dist;
    f32 along;
    f32 impact;
    f32 mag;
    f32 pushX;
    f32 pushZ;

    for (i = 0; i < hull->lastHullPointIdx; i++) {
        p = &hull->hullPointsPtr[i];
        x = (s32)p->pos.x - WallGrid->minX;
        if (x < 0 || x >= WallGrid->sizeX) {
            continue;
        }
        z = (s32)p->pos.z - WallGrid->minZ;
        if (z < 0 || z >= WallGrid->sizeZ) {
            continue;
        }
        if (WallGrid->columnMajor != 0) {
            cell = &WallGridCells[(z >> WallGrid->cellShiftZ) | ((x >> WallGrid->cellShiftX) << WallGrid->altRowShift)];
        } else {
            cell = &WallGridCells[(x >> WallGrid->cellShiftX) | ((z >> WallGrid->cellShiftZ) << WallGrid->rowShift)];
        }
        idx = &WallGridIndexList[*cell];
        for (; (n = *idx) != 0; idx++) {
            wall = &WallSegments[n];
            dist = wall->normal.x * (wall->start.x - p->pos.x) + wall->normal.y * (wall->start.y - p->pos.z);
            if (dist > 0.0f && dist < 16.0f) {
                along = wall->direction.x * (p->pos.x - wall->start.x) + wall->direction.y * (p->pos.z - wall->start.y);
                if (along > 0.0f && along < wall->length) {
                    p->flags |= 2;
                    if ((impact = -p->vel.x * wall->normal.x - p->vel.z * wall->normal.y) > 0.0f) {
                        if (CourseId == 6) { // La Razza
                            mag = 0.6f * impact;
                        } else {
                            mag = impact;
                        }
                        if (mag > jetSki->impactMagWithWallsMaybe) {
                            jetSki->impactMagWithWallsMaybe = mag;
                            jetSki->collNormal.x = wall->normal.x;
                            jetSki->collNormal.y = 0.0f;
                            jetSki->collNormal.z = wall->normal.y;
                            jetSki->lastWallContactType = wall->surface;
                        }
                        p->vel.x += impact * wall->normal.x;
                        p->vel.z += impact * wall->normal.y;
                        pushX = dist * wall->normal.x;
                        pushZ = dist * wall->normal.y;
                        for (q = hull->hullPointsPtr; q < &hull->hullPointsPtr[12]; q++) {
                            q->pos.x += pushX;
                            q->pos.z += pushZ;
                        }
                    }
                }
            }
        }
    }
}

void CollideHullWithStaticTerrain(JetSki* jetSki, JetSki* hull) {
    s16 j;
    s16 speed;
    HullPoint* p;
    HullPoint* q;
    int x;
    int z;
    u16* cell;
    u16* idx;
    s16 i;
    s32 n;
    TerrainTriangle* tri;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 impact;
    f32 px;
    f32 py;
    f32 pz;

    speed = UNITS_TO_KMH(jetSki->curSpeed);
    for (i = hull->lastHullPointIdx; i >= 0; i--) {
        p = &hull->hullPointsPtr[i];
        x = (s32)p->pos.x - TerrainGrid->minX;
        if (x < 0 || x >= TerrainGrid->sizeX) {
            continue;
        }
        z = (s32)p->pos.z - TerrainGrid->minZ;
        if (z < 0 || z >= TerrainGrid->sizeZ) {
            continue;
        }
        if (TerrainGrid->columnMajor != 0) {
            cell = &TerrainGridCells[(z >> TerrainGrid->cellShiftZ) | ((x >> TerrainGrid->cellShiftX) << TerrainGrid->altRowShift)];
        } else {
            cell = &TerrainGridCells[(x >> TerrainGrid->cellShiftX) | ((z >> TerrainGrid->cellShiftZ) << TerrainGrid->rowShift)];
        }
        idx = &TerrainGridIndexList[*cell];
        while ((n = *idx) != 0) {
            tri = &TerrainTriangles[n];
            dx = tri->point.x - p->pos.x;
            dy = tri->point.y - p->pos.y;
            dz = tri->point.z - p->pos.z;
            if (dx * tri->edge1.x + dy * tri->edge1.y + dz * tri->edge1.z < 0.0f) {
                idx++;
                continue;
            }
            if (dx * tri->edge2.x + dy * tri->edge2.y + dz * tri->edge2.z < 0.0f) {
                idx++;
                continue;
            }
            if (dx * tri->edge3.x + dy * tri->edge3.y + dz * tri->edge3.z < tri->edge3Dist) {
                idx++;
                continue;
            }
            dist = dx * tri->normal.x + dy * tri->normal.y + dz * tri->normal.z;
            if (!(p->flags & 4)) {
                p->groundDistMaybe = dist;
                p->groundNormalMaybe.x = tri->normal.x;
                p->groundNormalMaybe.y = tri->normal.y;
                p->groundNormalMaybe.z = tri->normal.z;
                p->groundSurfaceType = tri->surface;
            }
            if (dist < 0.0f) {
                idx++;
                continue;
            }
            if (dist > 16.0f) {
                idx++;
                continue;
            }
            if ((impact = -p->vel.x * tri->normal.x - p->vel.y * tri->normal.y - p->vel.z * tri->normal.z) <= 0.0f) {
                idx++;
                continue;
            }
            p->flags |= 4;
            p->groundDistMaybe = dist;
            p->groundNormalMaybe.x = tri->normal.x;
            p->groundNormalMaybe.y = tri->normal.y;
            p->groundNormalMaybe.z = tri->normal.z;
            p->groundSurfaceType = tri->surface;
            if (impact > jetSki->impactMagWithCourseGround) {
                jetSki->impactMagWithCourseGround = impact;
                jetSki->collNormal.x = tri->normal.x;
                jetSki->collNormal.y = tri->normal.y;
                jetSki->collNormal.z = tri->normal.z;
                jetSki->lastGroundSurfaceType = tri->surface;
            }
            if (jetSki->isCpuControlled != 0) {
                impact *= 0.25f;
                dist *= 0.25f;
            } else if (i >= 3 && i <= 5 && speed > 30) {
                impact *= 2.5f;
            }
            p->vel.x += impact * tri->normal.x;
            p->vel.y += impact * tri->normal.y;
            p->vel.z += impact * tri->normal.z;
            px = dist * tri->normal.x;
            py = dist * tri->normal.y;
            pz = dist * tri->normal.z;
            if (speed < 30) {
                for (q = hull->hullPointsPtr; q < &hull->hullPointsPtr[12]; q++) {
                    q->pos.x += px;
                    q->pos.y += py;
                    q->pos.z += pz;
                }
            } else {
                for (j = 0; j < 12; j++) {
                    q = &hull->hullPointsPtr[j];
                    if (j >= 3 && j <= 5) {
                        q->pos.x += 2.0f * px;
                        q->pos.y += 2.0f * py;
                        q->pos.z += 2.0f * pz;
                    } else if (j >= 6 && j <= 8) {
                        q->pos.x += 1.5f * px;
                        q->pos.y += 1.5f * py;
                        q->pos.z += 1.5f * pz;
                    } else {
                        q->pos.x += px;
                        q->pos.y += py;
                        q->pos.z += pz;
                    }
                }
            }
            idx++;
        }
    }
}

// Looks up the terrain triangle under a point and stores its distance, normal and surface in the point.
// Returns the absolute distance, or -1 when no triangle is under the point.
f32 ProbeTerrainTriangle(HullPoint* probe) {
    f32 px;
    f32 pz;
    int x;
    int z;
    u16* cell;
    s32 n;
    TerrainTriangle* tri;
    u16* idx;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;

    px = probe->pos.x;
    x = (s32)px - TerrainGrid->minX;
    if (x < 0 || x >= TerrainGrid->sizeX) {
        return -1.0f;
    }
    pz = probe->pos.z;
    z = (s32)pz - TerrainGrid->minZ;
    if (z < 0 || z >= TerrainGrid->sizeZ) {
        return -1.0f;
    }
    if (TerrainGrid->columnMajor != 0) {
        cell = &TerrainGridCells[(z >> TerrainGrid->cellShiftZ) | ((x >> TerrainGrid->cellShiftX) << TerrainGrid->altRowShift)];
    } else {
        cell = &TerrainGridCells[(x >> TerrainGrid->cellShiftX) | ((z >> TerrainGrid->cellShiftZ) << TerrainGrid->rowShift)];
    }
    idx = &TerrainGridIndexList[*cell];
    while ((n = *idx) != 0) {
        tri = &TerrainTriangles[n];
        dx = tri->point.x - px;
        dy = tri->point.y - probe->pos.y;
        dz = tri->point.z - pz;
        if (dx * tri->edge1.x + dy * tri->edge1.y + dz * tri->edge1.z < 0.0f) {
            idx++;
            continue;
        }
        if (dx * tri->edge2.x + dy * tri->edge2.y + dz * tri->edge2.z < 0.0f) {
            idx++;
            continue;
        }
        if (dx * tri->edge3.x + dy * tri->edge3.y + dz * tri->edge3.z < tri->edge3Dist) {
            idx++;
            continue;
        }
        dist = dx * tri->normal.x + dy * tri->normal.y + dz * tri->normal.z;
        probe->groundDistMaybe = dist;
        probe->groundNormalMaybe.x = tri->normal.x;
        probe->groundNormalMaybe.y = tri->normal.y;
        probe->groundNormalMaybe.z = tri->normal.z;
        probe->groundSurfaceType = tri->surface;
        if (dist >= 0.0f) {
            return dist;
        }
        return -dist;
    }
    return -1.0f;
}

// Pushes the hull points out of the boxes, through the face that they are the least deep behind.
void CollideHullWithWorldOBBs(JetSki* jetSki, WorldOBB* obbs, s16 n) {
    HullPoint* p;
    HullPoint* q;
    s32 j;
    s32 i;
    f32 r;
    f32 cx;
    f32 cz;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 d0;
    f32 d1;
    f32 d2;
    f32 t;
    f32 nx;
    f32 nz;
    f32 impact;
    f32 ny;
    f32 mag;
    f32 depth;

    for (i = 0; i < n; obbs++, i++) {
        r = obbs->extents[2];
        cx = obbs->corner.x
             + 0.5f * (-obbs->axes[0].x * obbs->extents[0] - obbs->axes[1].x * obbs->extents[1] - obbs->axes[2].x * r)
             - jetSki->position.x;
        cz = obbs->corner.z
             + 0.5f * (-obbs->axes[0].z * obbs->extents[0] - obbs->axes[1].z * obbs->extents[1] - obbs->axes[2].z * r)
             - jetSki->position.z;
        if (cx * cx + cz * cz > r * r) {
            continue;
        }
        j = jetSki->lastHullPointIdx;
        for (p = &jetSki->hullPoints[j]; p >= jetSki->hullPoints; p--, j--) {
            dx = obbs->corner.x - p->pos.x;
            dy = obbs->corner.y - p->pos.y;
            dz = obbs->corner.z - p->pos.z;
            d0 = dx * obbs->axes[0].x + dy * obbs->axes[0].y + dz * obbs->axes[0].z;
            if (d0 < 0.0f || d0 >= obbs->extents[0]) {
                continue;
            }
            depth = d0;
            d1 = dx * obbs->axes[1].x + dy * obbs->axes[1].y + dz * obbs->axes[1].z;
            if (d1 < 0.0f || d1 >= obbs->extents[1]) {
                continue;
            }
            d2 = dx * obbs->axes[2].x + dy * obbs->axes[2].y + dz * obbs->axes[2].z;
            if (d2 < 0.0f || d2 >= obbs->extents[2]) {
                continue;
            }
            p->flags |= 8;
            if (d0 > (t = obbs->extents[0] - d0)) {
                nx = -obbs->axes[0].x;
                ny = -obbs->axes[0].y;
                nz = -obbs->axes[0].z;
                depth = t;
            } else {
                nx = obbs->axes[0].x;
                ny = obbs->axes[0].y;
                nz = obbs->axes[0].z;
            }
            if (depth > d1) {
                nx = obbs->axes[1].x;
                ny = obbs->axes[1].y;
                nz = obbs->axes[1].z;
                depth = d1;
            }
            if (depth > (t = obbs->extents[1] - d1)) {
                nx = -obbs->axes[1].x;
                ny = -obbs->axes[1].y;
                nz = -obbs->axes[1].z;
                depth = t;
            }
            if (depth > d2) {
                nx = obbs->axes[2].x;
                ny = obbs->axes[2].y;
                nz = obbs->axes[2].z;
                depth = d2;
            }
            if (depth > (t = obbs->extents[2] - d2)) {
                nx = -obbs->axes[2].x;
                ny = -obbs->axes[2].y;
                nz = -obbs->axes[2].z;
                depth = t;
            }
            // TODO: hull points 1, 8 and 11 are only pushed upwards; find out which points they are
            if (ny <= 0.0f && (j == 1 || j == 8 || j == 11)) {
                continue;
            }
            impact = -nx * p->vel.x - ny * p->vel.y - nz * p->vel.z;
            if (obbs->isRamp != 0) {
                jetSki->onRampMaybe = 1;
                mag = 0.4f * impact;
            } else {
                mag = impact;
            }
            if (mag > jetSki->impactMagWithRamps) {
                jetSki->impactMagWithRamps = mag;
                jetSki->collNormal.x = nx;
                jetSki->collNormal.y = ny;
                jetSki->collNormal.z = nz;
                jetSki->lastObjContactType = obbs->surfaceType;
            }
            p->vel.x += impact * nx;
            p->vel.y += impact * ny;
            p->vel.z += impact * nz;
            nx *= depth;
            ny *= depth;
            nz *= depth;
            for (q = jetSki->hullPoints; q < &jetSki->hullPoints[12]; q++) {
                q->pos.x += nx;
                q->pos.y += ny;
                q->pos.z += nz;
            }
        }
    }
}

// The same as CollideHullWithWorldOBBs, with a scale for the impact of boxes that are not ramps.
void CollideHullWithAnimalOBBs(f32 impactScale, JetSki* jetSki, WorldOBB* obbs, s16 n) {
    HullPoint* p;
    HullPoint* q;
    s32 j;
    s32 i;
    f32 r;
    f32 cx;
    f32 cz;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 d0;
    f32 d1;
    f32 d2;
    f32 t;
    f32 nx;
    f32 nz;
    f32 impact;
    f32 ny;
    f32 mag;
    f32 depth;

    for (i = 0; i < n; obbs++, i++) {
        r = obbs->extents[2];
        cx = obbs->corner.x
             + 0.5f * (-obbs->axes[0].x * obbs->extents[0] - obbs->axes[1].x * obbs->extents[1] - obbs->axes[2].x * r)
             - jetSki->position.x;
        cz = obbs->corner.z
             + 0.5f * (-obbs->axes[0].z * obbs->extents[0] - obbs->axes[1].z * obbs->extents[1] - obbs->axes[2].z * r)
             - jetSki->position.z;
        if (cx * cx + cz * cz > r * r) {
            continue;
        }
        j = jetSki->lastHullPointIdx;
        for (p = &jetSki->hullPoints[j]; p >= jetSki->hullPoints; p--, j--) {
            dx = obbs->corner.x - p->pos.x;
            dy = obbs->corner.y - p->pos.y;
            dz = obbs->corner.z - p->pos.z;
            d0 = dx * obbs->axes[0].x + dy * obbs->axes[0].y + dz * obbs->axes[0].z;
            if (d0 < 0.0f || d0 >= obbs->extents[0]) {
                continue;
            }
            depth = d0;
            d1 = dx * obbs->axes[1].x + dy * obbs->axes[1].y + dz * obbs->axes[1].z;
            if (d1 < 0.0f || d1 >= obbs->extents[1]) {
                continue;
            }
            d2 = dx * obbs->axes[2].x + dy * obbs->axes[2].y + dz * obbs->axes[2].z;
            if (d2 < 0.0f || d2 >= obbs->extents[2]) {
                continue;
            }
            p->flags |= 8;
            if (d0 > (t = obbs->extents[0] - d0)) {
                nx = -obbs->axes[0].x;
                ny = -obbs->axes[0].y;
                nz = -obbs->axes[0].z;
                depth = t;
            } else {
                nx = obbs->axes[0].x;
                ny = obbs->axes[0].y;
                nz = obbs->axes[0].z;
            }
            if (depth > d1) {
                nx = obbs->axes[1].x;
                ny = obbs->axes[1].y;
                nz = obbs->axes[1].z;
                depth = d1;
            }
            if (depth > (t = obbs->extents[1] - d1)) {
                nx = -obbs->axes[1].x;
                ny = -obbs->axes[1].y;
                nz = -obbs->axes[1].z;
                depth = t;
            }
            if (depth > d2) {
                nx = obbs->axes[2].x;
                ny = obbs->axes[2].y;
                nz = obbs->axes[2].z;
                depth = d2;
            }
            if (depth > (t = obbs->extents[2] - d2)) {
                nx = -obbs->axes[2].x;
                ny = -obbs->axes[2].y;
                nz = -obbs->axes[2].z;
                depth = t;
            }
            // TODO: hull points 1, 8 and 11 are only pushed upwards; find out which points they are
            if (ny <= 0.0f && (j == 1 || j == 8 || j == 11)) {
                continue;
            }
            impact = -nx * p->vel.x - ny * p->vel.y - nz * p->vel.z;
            if (obbs->isRamp != 0) {
                jetSki->onRampMaybe = 1;
                mag = 0.4f * impact;
            } else {
                mag = impactScale * impact;
            }
            if (mag > jetSki->impactMagWithRamps) {
                jetSki->impactMagWithRamps = mag;
                jetSki->collNormal.x = nx;
                jetSki->collNormal.y = ny;
                jetSki->collNormal.z = nz;
                jetSki->lastObjContactType = obbs->surfaceType;
            }
            p->vel.x += impact * nx;
            p->vel.y += impact * ny;
            p->vel.z += impact * nz;
            nx *= depth;
            ny *= depth;
            nz *= depth;
            for (q = jetSki->hullPoints; q < &jetSki->hullPoints[12]; q++) {
                q->pos.x += nx;
                q->pos.y += ny;
                q->pos.z += nz;
            }
        }
    }
}

void CollideJetSkiWithBuoys(JetSki* jetSki) {
    CollideProbeWithBuoys(jetSki, &jetSki->collisionProbesMaybe[0]);
    CollideProbeWithBuoys(jetSki, &jetSki->collisionProbesMaybe[2]);
    CollideHullWithWorldOBBs(jetSki, BuoyOBBs, NumBuoyOBBs);
}

// Pushes the jet ski out of a pole of a line buoy, (dx, dz) away from it at a squared distance dist.
// fabricated: the original has this code for each of the four poles in CollideProbeWithBuoys, with the radius
// computed after the divide, so it is a macro and not an inline function
#define PUSH_PROBE_FROM_POLE(radius, contactType)                                  \
    do {                                                                            \
        dist = sqrtf(dist);                                                         \
        inv = 1.0f / dist;                                                          \
        dx *= inv;                                                              \
        dy = 0.0f;                                                                  \
        dz *= inv;                                                              \
        pen = (radius) - dist;                                                      \
        px = pen * dx;                                                              \
        py = pen * dy;                                                              \
        pz = pen * dz;                                                              \
        impact = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;           \
        if (impact > jetSki->impactMagWithCourseOutBuoys) {                         \
            if (jetSki->impactMagWithRamps == 0.0f) {                               \
                jetSki->lastObjContactType = (contactType);                         \
            }                                                                       \
            jetSki->impactMagWithCourseOutBuoys = impact;                           \
            jetSki->collNormal.x = dx;                                              \
            jetSki->collNormal.y = 0.0f;                                            \
            jetSki->collNormal.z = dz;                                              \
        }                                                                           \
        apex->vel.x += px;                                                          \
        apex->vel.y += py;                                                          \
        apex->vel.z += pz;                                                          \
        left->vel.x += px;                                                          \
        left->vel.y += py;                                                          \
        left->vel.z += pz;                                                          \
        right->vel.x += px;                                                         \
        right->vel.y += py;                                                         \
        right->vel.z += pz;                                                         \
        TranslateHullPoints(px, py, pz, jetSki);                                    \
    } while (0)

// Buoys are spheres that the jet ski pushes away (and that push back), the poles of the start line and of the
// other line buoys are cylinders that don't move. At most one buoy is handled per call.
void CollideProbeWithBuoys(JetSki* jetSki, JetSkiCollisionProbes* probe) {
    f32 x;
    f32 y;
    f32 z;
    Buoy* buoy;
    Buoy* buoys;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 inv;
    f32 pen;
    f32 share;
    f32 vx;
    f32 vy;
    f32 vz;
    f32 px;
    f32 py;
    f32 pz;
    f32 impact;
    PAD_STACK(8);

    x = probe->pos.x;
    y = probe->pos.y;
    z = probe->pos.z;
    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    buoys = TrackBuoyArray;
    for (buoy = &buoys[NumBuoys - 1]; buoy >= buoys; buoy--) {
        if (buoy->isLine == 0) {
            if (buoy->isCollidable == 0 || y - buoy->position.y > BuoyHeight) {
                continue;
            }
            dx = x - buoy->position.x;
            dz = z - buoy->position.z;
            dist = dx * dx + dz * dz;
            if (dist > JetSkiBuoyCollisionDistSqr) {
                continue;
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            dx *= inv;
            dy = 0.0f;
            dz *= inv;
            pen = (JETSKI_SPHERE_RADIUS + BuoyRadius) - dist;
            share = pen * lbl_806908BC;
            pen -= share;
            px = share * dx;
            py = share * dy;
            pz = share * dz;
            vx = pen * dx;
            vy = pen * dy;
            vz = pen * dz;
            buoy->position.x -= vx;
            buoy->position.y -= vy;
            buoy->position.z -= vz;
            buoy->velocity.x -= vx;
            buoy->velocity.y -= vy;
            buoy->velocity.z -= vz;
            buoy->linePoint1.x -= vx;
            buoy->linePoint1.y -= vy;
            buoy->linePoint1.z -= vz;
            buoy->linePoint1Vel.x -= vx;
            buoy->linePoint1Vel.y -= vy;
            buoy->linePoint1Vel.z -= vz;
            buoy->linePoint2.x -= vx;
            buoy->linePoint2.y -= vy;
            buoy->linePoint2.z -= vz;
            buoy->linePoint2Vel.x -= vx;
            buoy->linePoint2Vel.y -= vy;
            buoy->linePoint2Vel.z -= vz;
            buoy->linePoint3.x -= vx;
            buoy->linePoint3.y -= vy;
            buoy->linePoint3.z -= vz;
            buoy->linePoint3Vel.x -= vx;
            buoy->linePoint3Vel.y -= vy;
            buoy->linePoint3Vel.z -= vz;
            impact = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;
            if (impact > jetSki->impactMagWithBuoys) {
                jetSki->impactMagWithBuoys = impact;
                jetSki->collNormal.x = dx;
                jetSki->collNormal.y = 0.0f;
                jetSki->collNormal.z = dz;
            }
            apex->vel.x += px;
            apex->vel.y += py;
            apex->vel.z += pz;
            left->vel.x += px;
            left->vel.y += py;
            left->vel.z += pz;
            right->vel.x += px;
            right->vel.y += py;
            right->vel.z += pz;
            TranslateHullPoints(px, py, pz, jetSki);
            return;
        } else if (buoy->type == START_FINISH_LINE) {
            if (StartLinePoleRadius == 0.0f) {
                continue;
            }
            dx = x - buoy->linePoint1.x;
            dz = z - buoy->linePoint1.z;
            dist = dx * dx + dz * dz;
            if (dist < JetSkiStartLinePoleCollisionDistSqr && y - buoy->linePoint1.y < StartLinePoleHeight) {
                PUSH_PROBE_FROM_POLE(JETSKI_SPHERE_RADIUS + StartLinePoleRadius, 2);
                return;
            }
            dx = x - buoy->linePoint2.x;
            dz = z - buoy->linePoint2.z;
            dist = dx * dx + dz * dz;
            if (dist < JetSkiStartLinePoleCollisionDistSqr && y - buoy->linePoint2.y < StartLinePoleHeight) {
                PUSH_PROBE_FROM_POLE(JETSKI_SPHERE_RADIUS + StartLinePoleRadius, 2);
                return;
            }
        } else {
            dx = x - buoy->linePoint1.x;
            dz = z - buoy->linePoint1.z;
            dist = dx * dx + dz * dz;
            if (dist < 62.0f * 62.0f && y - buoy->linePoint1.y < LineBuoyPoleHeightMaybe) {
                PUSH_PROBE_FROM_POLE(62.0f, 3);
                return;
            }
            dx = x - buoy->linePoint2.x;
            dz = z - buoy->linePoint2.z;
            dist = dx * dx + dz * dz;
            if (dist < 62.0f * 62.0f && y - buoy->linePoint2.y < LineBuoyPoleHeightMaybe) {
                PUSH_PROBE_FROM_POLE(62.0f, 3);
                return;
            }
        }
    }
}

void CollideHullWithAnimalPrisms(JetSki* jetSki) {
    HullPoint* p;
    HullPoint* q;
    AnimalPrism* prism;
    s32 i;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 impact;
    f32 nx;
    f32 ny;
    f32 nz;

    for (p = &jetSki->hullPointsPtr[jetSki->lastHullPointIdx]; p >= jetSki->hullPointsPtr; p--) {
        for (i = 0; i < NumAnimalPrisms; i++) {
            prism = &AnimalPrisms[i];
            dx = prism->point.x - p->pos.x;
            dy = prism->point.y - p->pos.y;
            dz = prism->point.z - p->pos.z;
            if (dx * prism->edge1.x + dy * prism->edge1.y + dz * prism->edge1.z < 0.0f) {
                continue;
            }
            if (dx * prism->edge2.x + dy * prism->edge2.y + dz * prism->edge2.z < 0.0f) {
                continue;
            }
            if (dx * prism->edge3.x + dy * prism->edge3.y + dz * prism->edge3.z < prism->edge3Dist) {
                continue;
            }
            dist = dx * prism->normal.x + dy * prism->normal.y + dz * prism->normal.z;
            p->groundDistMaybe = dist;
            p->groundNormalMaybe.x = prism->normal.x;
            p->groundNormalMaybe.y = prism->normal.y;
            p->groundNormalMaybe.z = prism->normal.z;
            p->groundSurfaceType = prism->surface;
            if (dist < 0.0f || dist > 16.0f) {
                continue;
            }
            if ((impact = -p->vel.x * prism->normal.x - p->vel.y * prism->normal.y - p->vel.z * prism->normal.z) <= 0.0f) {
                continue;
            }
            p->flags |= 4;
            if (impact > jetSki->impactMagWithCourseGround) {
                jetSki->impactMagWithCourseGround = impact;
                jetSki->collNormal.x = prism->normal.x;
                jetSki->collNormal.y = prism->normal.y;
                jetSki->collNormal.z = prism->normal.z;
                jetSki->lastGroundSurfaceType = prism->surface;
            }
            if (jetSki->isCpuControlled != 0) {
                impact *= 0.25f;
                dist *= 0.25f;
            }
            p->vel.x += impact * prism->normal.x;
            p->vel.y += impact * prism->normal.y;
            p->vel.z += impact * prism->normal.z;
            nx = prism->normal.x;
            ny = prism->normal.y;
            nz = prism->normal.z;
            for (q = jetSki->hullPointsPtr; q < &jetSki->hullPointsPtr[12]; q++) {
                q->pos.x += dist * nx;
                q->pos.y += dist * ny;
                q->pos.z += dist * nz;
            }
        }
    }
}

void CollideJetSkiWithAnimals(JetSki* jetSki) {
    if (NumAnimalPrisms != 0) {
        CollideHullWithAnimalPrisms(jetSki);
    }
    if (NumAnimalOBBs != 0) {
        CollideHullWithAnimalOBBs(0.75f, jetSki, AnimalOBBs, NumAnimalOBBs);
    }
    CollideProbeWithAnimalSpheres(jetSki, &jetSki->collisionProbesMaybe[0]);
    CollideProbeWithAnimalSpheres(jetSki, &jetSki->collisionProbesMaybe[2]);
}

void CollideProbeWithAnimalSpheres(JetSki* jetSki, JetSkiCollisionProbes* probe) {
    AnimalStruct* animal;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    s16 i;
    f32 distSq;
    f32 x;
    f32 y;
    f32 z;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 rr;
    f32 inv;
    f32 pen;
    f32 px;
    f32 py;
    f32 pz;

    x = probe->pos.x;
    y = probe->pos.y;
    z = probe->pos.z;
    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (i = 0; i < NumAnimals; i++) {
        animal = &Animals[i];
        if (animal->collisionType != 2) {
            continue;
        }
        dx = x - animal->position.x;
        dz = z - animal->position.z;
        rr = JETSKI_SPHERE_RADIUS + animal->sphereRadius;
        rr *= rr;
        if ((dist = dx * dx + dz * dz) > rr) {
            continue;
        }
        dy = y - animal->position.y;
        if ((distSq = dist + dy * dy) >= rr) {
            continue;
        }
        dist = sqrtf(distSq);
        inv = 1.0f / dist;
        dx *= inv;
        dy *= inv;
        pen = (JETSKI_SPHERE_RADIUS + animal->sphereRadius) - dist;
        jetSki->impactSfxMaybe = AnimalDefinitions[animal->type].impactSfx;
        dz *= inv;
        px = pen * dx;
        py = pen * dy;
        pz = pen * dz;
        if (-dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z > jetSki->impactMagWithBreakables) {
            jetSki->impactMagWithBreakables = 0.0001f;
            jetSki->collNormal.x = dx;
            jetSki->collNormal.y = dy;
            jetSki->collNormal.z = dz;
        }
        apex->vel.x += px;
        apex->vel.y += py;
        apex->vel.z += pz;
        left->vel.x += px;
        left->vel.y += py;
        left->vel.z += pz;
        right->vel.x += px;
        right->vel.y += py;
        right->vel.z += pz;
        TranslateHullPoints(px, py, pz, jetSki);
        return;
    }
}

void CollideJetSkiWithCourseOutBuoys(JetSki* jetSki) {
    u8* cell;
    s32 last;

    last = GetCourseOutBuoyGridCell(&cell, jetSki->position.x, jetSki->position.z) - 1;
    CollideProbeWithCourseOutBuoys(last, cell, jetSki, &jetSki->collisionProbesMaybe[0]);
    CollideProbeWithCourseOutBuoys(last, cell, jetSki, &jetSki->collisionProbesMaybe[2]);
}

// Course-out buoys of type 4 are cylinders with their top at the buoy's position, the others are spheres.
void CollideProbeWithCourseOutBuoys(s32 last, u8* cell, JetSki* jetSki, JetSkiCollisionProbes* probe) {
    s32 i;
    CourseOutBuoy* buoy;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    f32 dist;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 t;
    f32 pen;
    f32 px;
    f32 py;
    f32 pz;
    f32 x = probe->pos.x;
    f32 y = probe->pos.y;
    f32 z = probe->pos.z;

    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (i = last; i >= 0; i--) {
        buoy = &CourseOutBuoys[cell[i]];
        dx = x - buoy->position.x;
        dz = z - buoy->position.z;
        t = dx * dx + dz * dz;
        if (t > JetSkiCourseOutBuoyCollisionDistSqr) {
            continue;
        }
        dy = y - buoy->position.y;
        if (buoy->type == 4) {
            if (dy > 0.0f) {
                continue;
            }
            dist = sqrtf(t);
            t = 1.0f / dist;
            dy = 0.0f;
            dx *= t;
            dz *= t;
            pen = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;
        } else {
            t += dy * dy;
            if (t > JetSkiCourseOutBuoyCollisionDistSqr) {
                continue;
            }
            dist = sqrtf(t);
            t = 1.0f / dist;
            dx *= t;
            dy *= t;
            pen = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;
            dz *= t;
        }
        px = pen * dx;
        py = pen * dy;
        pz = pen * dz;
        dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;
        if (dist > jetSki->impactMagWithCourseOutBuoys) {
            jetSki->impactMagWithCourseOutBuoys = dist;
            jetSki->collNormal.x = dx;
            jetSki->collNormal.y = dy;
            jetSki->collNormal.z = dz;
            if (jetSki->impactMagWithRamps == 0.0f) {
                if (buoy->type == 1) {
                    jetSki->lastObjContactType = 1;
                } else {
                    jetSki->lastObjContactType = 0;
                }
            }
        }
        apex->vel.x += px;
        apex->vel.y += py;
        apex->vel.z += pz;
        left->vel.x += px;
        left->vel.y += py;
        left->vel.z += pz;
        right->vel.x += px;
        right->vel.y += py;
        right->vel.z += pz;
        TranslateHullPoints(px, py, pz, jetSki);
        return;
    }
}

void CollideProbesWithBreakables(s16 playerId) {
    JetSki* jetSki = &JetSkis[playerId];

    CollideProbeWithBreakableSpheres(playerId, jetSki, &jetSki->collisionProbesMaybe[0]);
    CheckCollisionWithBreakables(jetSki, &jetSki->collisionProbesMaybe[0]);
    CollideProbeWithBreakableSpheres(playerId, jetSki, &jetSki->collisionProbesMaybe[2]);
    CheckCollisionWithBreakables(jetSki, &jetSki->collisionProbesMaybe[2]);
    CheckCollisionWithBreakables(jetSki, &jetSki->collisionProbesMaybe[3]);
}

// TODO: the 4 copies of this in CheckCollisionWithBreakables look like an inlined helper; the name is ours
static void BreakBreakable(JetSki* jetSki, Breakable* breakable, HullPoint* p) {
    s32 zone;

    breakable->ringCollectedMask = 1;
    ApplyImpactVelocityToFragmentsMaybe(p->vel.x, p->vel.y, p->vel.z, breakable);
    breakable->objIdx++;
    jetSki->impactMagWithBreakables = 0.0001f;
    if (CourseId == 3 && breakable->type == 0) { // Strongwater Keep, "window"
        StrongwaterKeepWindowBroken = 1;
    }
    zone = BreakableToWaveZoneIdx[breakable - BreakableArray];
    if (zone >= 0) {
        WaveZones[zone].flags &= ~0x700;
    }
}

// The breakables (kind 12). Kind 2 is a sphere, 3 a thin wall (crossed segments for the CPU racers), 4 a cylinder.
// The jet ski breaks them when it is fast enough or in turbo, otherwise they are solid.
// TODO: 19 masked wrong lines, 0 with registers masked: kind 4's px, py, pz and impact (`dist`) are in rotated
// saved registers (orig impact f24 below px f27; ours f29 above). mwcc_explain: the colouring matches if the kind 3
// later web of `dz` that holds quat.y is numbered below kind 4's later webs of px/py/pz, i.e. made after them; later
// webs are made in the order of their variables' first use, and dz is first used in kind 2 before px. Tried: impact
// in dist, impact, rr, inv, y, pen or dy, impact computed before px, px/py/pz in other orders; the kind 3 normal in
// its own nx/nz declared anywhere (80+ lines), or in later webs of ex/ez (33-63).
// --replay: the dz web must be numbered below pz's second later web too (after kind 2's pz), so it would have to
// be a later web of a float first used after kind 2's pz (half, impact, ex, ez, along). Kind 4's push in later
// webs of x, y, z (dead there, as kind 3 reuses x and z) makes the push webs first but gives 29.
void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {
    Breakable* breakable;
    f32 x;
    f32 y;
    f32 z;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    BreakableDefinition* def;
    s16 i;
    s16 speed;
    HullPoint* p;
    HullPoint* q;
    s16 type;
    s16 k;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 rr;
    f32 inv;
    f32 pen;
    f32 impact;
    f32 px;
    f32 py;
    f32 pz;
    f32 half;
    s16 front;
    f32 ex;
    f32 ez;
    f32 along;
    Vec2 prevPos;
    Vec2 pos;
    Vec2 end0;
    Vec2 end1;

    x = probe->pos.x;
    y = probe->pos.y;
    z = probe->pos.z;
    speed = UNITS_TO_KMH(jetSki->curSpeed);
    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (i = 0; i < NumBreakables; i++) {
        breakable = &BreakableArray[i];
        if (breakable->kind != 12 || breakable->ringCollectedMask != 0) {
            continue;
        }
        type = breakable->type;
        def = &BreakableDefinitions[type];
        if (breakable->field14_0x54 == 2) {
            dx = x - breakable->position.x;
            rr = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) * (JETSKI_SPHERE_RADIUS + breakable->sphereRadius);
            dz = z - breakable->position.z;
            dist = dx * dx + dz * dz;
            if (dist > rr) {
                continue;
            }
            dy = y - breakable->position.y;
            dist += dy * dy;
            if (dist >= rr) {
                continue;
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            dx *= inv;
            dy *= inv;
            dz *= inv;
            pen = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) - dist;
            dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;
            px = pen * dx;
            py = pen * dy;
            pz = pen * dz;
            if (dist > jetSki->impactMagWithBreakables) {
                if (speed > def->unk12 || jetSki->turboFramesLeft > 0) {
                    BreakBreakable(jetSki, breakable, apex);
                    jetSki->impactSfxMaybe = def->breakSfx;
                    if (def->unkC > 0.0f) {
                        dist *= def->unkC;
                    } else {
                        return;
                    }
                } else {
                    jetSki->impactSfxMaybe = def->hitSfx;
                }
                jetSki->impactMagWithBreakables = dist;
                jetSki->collNormal.x = dx;
                jetSki->collNormal.y = dy;
                jetSki->collNormal.z = dz;
            }
            apex->vel.x += px;
            apex->vel.y += py;
            apex->vel.z += pz;
            left->vel.x += px;
            left->vel.y += py;
            left->vel.z += pz;
            right->vel.x += px;
            right->vel.y += py;
            right->vel.z += pz;
            TranslateHullPoints(px, py, pz, jetSki);
            return;
        } else if (breakable->field14_0x54 == 3) {
            if (jetSki->isCpuControlled != 0) {
                dx = probe->pos.x - breakable->position.x;
                dz = probe->pos.z - breakable->position.z;
                if (dx * dx + dz * dz > breakable->sphereRadius * breakable->sphereRadius) {
                    continue;
                }
                if (ABS(breakable->position.y - probe->pos.y) > breakable->float_0x44) {
                    continue;
                }
                prevPos.x = probe->prevPos.x;
                prevPos.y = probe->prevPos.z;
                pos.x = probe->pos.x;
                pos.y = probe->pos.z;
                end0.x = breakable->position.x - breakable->quat.z * breakable->sphereRadius;
                end0.y = breakable->position.z - breakable->quat.w * breakable->sphereRadius;
                end1.x = breakable->position.x + breakable->quat.z * breakable->sphereRadius;
                end1.y = breakable->position.z + breakable->quat.w * breakable->sphereRadius;
                if (SegmentsIntersect2D(&prevPos, &pos, &end0, &end1) == 0) {
                    continue;
                }
                BreakBreakable(jetSki, breakable, probe->hullApexPoint);
                if ((def->breakSfx & 0x3FFFFFFF) == 0x4A) {
                    jetSki->impactSfxMaybe = 0xFFFFFFFF;
                    SoundStackPushAtPosition(3000.0f, 1000.0f, &breakable->position.x, &breakable->position.z,
                                             &breakable->velocity.x, &breakable->velocity.z, 0x4A, 0x109);
                    return;
                }
                jetSki->impactSfxMaybe = def->breakSfx;
                return;
            } else {
                for (k = 0; k < 3; k++) {
                    if (k == 2) {
                        p = probe->rightBottomPoint;
                    } else if (k == 1) {
                        p = probe->leftBottomPoint;
                    } else {
                        p = probe->hullApexPoint;
                    }
                    half = def->unk8;
                    dx = p->pos.x - breakable->position.x;
                    dz = p->pos.z - breakable->position.z;
                    dist = dx * breakable->quat.x + dz * breakable->quat.y;
                    if (ABS(dist) > half) {
                        continue;
                    }
                    front = dist > 0.0f ? 1 : 0;
                    if (front) {
                        dx = breakable->quat.x;
                        dz = breakable->quat.y;
                    } else {
                        dx = -breakable->quat.x;
                        dz = -breakable->quat.y;
                    }
                    // x and z are overwritten, so later breakables are tested against this face point, as in the game
                    x = breakable->position.x + dx * half;
                    z = breakable->position.z + dz * half;
                    ex = x - p->pos.x;
                    ez = z - p->pos.z;
                    along = ex * dx + ez * dz;
                    if (along < 0.0f || along > half) {
                        continue;
                    }
                    if (ABS(ex * breakable->quat.z + ez * breakable->quat.w) > breakable->sphereRadius) {
                        continue;
                    }
                    if (ABS(breakable->position.y - p->pos.y) > breakable->float_0x44) {
                        continue;
                    }
                    if ((impact = -p->vel.x * dx - p->vel.z * dz) < 0.0f) {
                        continue;
                    }
                    speed = UNITS_TO_KMH(jetSki->curSpeed);
                    if (speed > def->unk12 || jetSki->turboFramesLeft > 0) {
                        BreakBreakable(jetSki, breakable, p);
                        jetSki->impactSfxMaybe = def->breakSfx;
                        if (def->unkC > 0.0f) {
                            impact *= def->unkC;
                        } else {
                            return;
                        }
                    } else {
                        jetSki->impactSfxMaybe = def->hitSfx;
                    }
                    jetSki->impactMagWithBreakables = impact;
                    jetSki->collNormal.x = dx;
                    jetSki->collNormal.y = 0.0f;
                    jetSki->collNormal.z = dz;
                    p->vel.x += impact * dx;
                    p->vel.z += impact * dz;
                    px = along * dx;
                    pz = along * dz;
                    for (q = jetSki->hullPoints; q < &jetSki->hullPoints[12]; q++) {
                        q->pos.x += px;
                        q->pos.z += pz;
                    }
                    return;
                }
            }
        } else if (breakable->field14_0x54 == 4) {
            dx = x - breakable->position.x;
            dz = z - breakable->position.z;
            rr = JETSKI_SPHERE_RADIUS + def->unk0;
            rr *= rr;
            dist = dx * dx + dz * dz;
            if (dist > rr) {
                continue;
            }
            if (ABS(y - breakable->position.y) > def->unk4) {
                continue;
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            dx *= inv;
            dy = 0.0f;
            dz *= inv;
            pen = (JETSKI_SPHERE_RADIUS + def->unk0) - dist;
            px = pen * dx;
            py = pen * dy;
            pz = pen * dz;
            dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;
            if (dist > jetSki->impactMagWithBreakables) {
                if (speed > def->unk12 || jetSki->turboFramesLeft > 0) {
                    BreakBreakable(jetSki, breakable, apex);
                    jetSki->impactSfxMaybe = def->breakSfx;
                    if (def->unkC > 0.0f) {
                        dist *= def->unkC;
                    } else {
                        return;
                    }
                } else {
                    jetSki->impactSfxMaybe = def->hitSfx;
                }
                jetSki->impactMagWithBreakables = dist;
                jetSki->collNormal.x = dx;
                jetSki->collNormal.y = 0.0f;
                jetSki->collNormal.z = dz;
            }
            apex->vel.x += px;
            apex->vel.y += py;
            apex->vel.z += pz;
            left->vel.x += px;
            left->vel.y += py;
            left->vel.z += pz;
            right->vel.x += px;
            right->vel.y += py;
            right->vel.z += pz;
            TranslateHullPoints(px, py, pz, jetSki);
            return;
        }
    }
}

// The other objects (not breakables, rings or jumps) that have a collision sphere. Kind 10 doesn't move, the
// others are pushed away.
void CollideProbeWithBreakableSpheres(s16 playerId, JetSki* jetSki, JetSkiCollisionProbes* probe) {
    Breakable* breakable;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 distSq;
    f32 dist;
    f32 rr;
    f32 t;
    f32 pen;
    f32 vx;
    f32 vy;
    f32 vz;
    f32 px;
    f32 py;
    f32 pz;
    f32 x = probe->pos.x;
    f32 y = probe->pos.y;
    f32 z = probe->pos.z;

    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (breakable = &BreakableArray[NumBreakables - 1]; breakable >= BreakableArray; breakable--) {
        if (breakable->kind == 12 || breakable->ringCollectedMask != 0 || breakable->field14_0x54 != 2) {
            continue;
        }
        rr = JETSKI_SPHERE_RADIUS + breakable->sphereRadius;
        rr *= rr;
        dx = x - breakable->position.x;
        dz = z - breakable->position.z;
        if ((distSq = dx * dx + dz * dz) > rr) {
            continue;
        }
        dy = y - breakable->position.y;
        distSq += dy * dy;
        if (distSq >= rr) {
            continue;
        }
        dist = sqrtf(distSq);
        t = 1.0f / dist;
        dx *= t;
        dy *= t;
        pen = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) - dist;
        dz *= t;
        if (breakable->kind == 10) {
            jetSki->impactSfxMaybe = 0x40000034;
            t = pen;
        } else {
            jetSki->impactSfxMaybe = breakable->kind == 9 ? 0xA6 : 0xD;
            t = pen * lbl_806908BC;
            pen -= t;
            vx = pen * dx;
            vy = pen * dy;
            vz = pen * dz;
            breakable->position.x -= vx;
            breakable->position.y -= vy;
            breakable->position.z -= vz;
            breakable->velocity.x -= vx;
            breakable->velocity.y -= vy;
            breakable->velocity.z -= vz;
        }
        px = t * dx;
        py = t * dy;
        pz = t * dz;
        if (-dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z > jetSki->impactMagWithBreakables) {
            jetSki->impactMagWithBreakables = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;
            jetSki->collNormal.x = dx;
            jetSki->collNormal.y = dy;
            jetSki->collNormal.z = dz;
        }
        apex->vel.x += px;
        apex->vel.y += py;
        apex->vel.z += pz;
        left->vel.x += px;
        left->vel.y += py;
        left->vel.z += pz;
        right->vel.x += px;
        right->vel.y += py;
        right->vel.z += pz;
        TranslateHullPoints(px, py, pz, jetSki);
        return;
    }
}

// If (x, z) is less than 16 units behind a wall, returns the depth and the wall's normal. Otherwise returns 0.
f32 GetPointPenetrationInWalls(f32 x, f32 z, f32* outNormalX, f32* outNormalZ) {
    s32 cx;
    s32 cz;
    u16* cell;
    u16* idx;
    WallSegment* wall;
    f32 sx;
    f32 sz;
    f32 nx;
    f32 dist;
    f32 along;
    s32 n;

    cx = (s32)x - WallGrid->minX;
    if (cx < 0 || cx >= WallGrid->sizeX) {
        return 0.0f;
    }
    cz = (s32)z - WallGrid->minZ;
    if (cz < 0 || cz >= WallGrid->sizeZ) {
        return 0.0f;
    }
    if (WallGrid->columnMajor != 0) {
        cell = &WallGridCells[(cz >> WallGrid->cellShiftZ) | ((cx >> WallGrid->cellShiftX) << WallGrid->altRowShift)];
    } else {
        cell = &WallGridCells[(cx >> WallGrid->cellShiftX) | ((cz >> WallGrid->cellShiftZ) << WallGrid->rowShift)];
    }
    idx = &WallGridIndexList[*cell];
    for (; (n = *idx) != 0; idx++) {
        wall = &WallSegments[n];
        sx = wall->start.x;
        sz = wall->start.y;
        nx = wall->normal.x;
        dist = nx * (sx - x) + wall->normal.y * (sz - z);
        if (dist > 0.0f && dist < 16.0f) {
            along = wall->direction.x * (x - sx) + wall->direction.y * (z - sz);
            if (along > 0.0f && along < wall->length) {
                *outNormalX = nx;
                *outNormalZ = wall->normal.y;
                return dist;
            }
        }
    }
    return 0.0f;
}

// If the point is less than 16 units under a terrain triangle, returns the depth and the triangle's normal.
// Otherwise returns 0.
f32 GetPointPenetrationInTerrain(f32 x, f32 y, f32 z, f32* outNormalX, f32* outNormalY, f32* outNormalZ) {
    int cx;
    int cz;
    u16* cell;
    s32 n;
    TerrainTriangle* tri;
    u16* idx;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 nx;
    f32 dist;

    cx = (s32)x - TerrainGrid->minX;
    if (cx < 0 || cx >= TerrainGrid->sizeX) {
        return 0.0f;
    }
    cz = (s32)z - TerrainGrid->minZ;
    if (cz < 0 || cz >= TerrainGrid->sizeZ) {
        return 0.0f;
    }
    // Both branches use the column-major cell, as in the game
    if (TerrainGrid->columnMajor != 0) {
        cell = &TerrainGridCells[(cz >> TerrainGrid->cellShiftZ) | ((cx >> TerrainGrid->cellShiftX) << TerrainGrid->altRowShift)];
    } else {
        cell = &TerrainGridCells[(cz >> TerrainGrid->cellShiftZ) | ((cx >> TerrainGrid->cellShiftX) << TerrainGrid->altRowShift)];
    }
    idx = &TerrainGridIndexList[*cell];
    while ((n = *idx) != 0) {
        tri = &TerrainTriangles[n];
        dx = tri->point.x - x;
        dy = tri->point.y - y;
        dz = tri->point.z - z;
        if (dx * tri->edge1.x + dy * tri->edge1.y + dz * tri->edge1.z < 0.0f) {
            idx++;
            continue;
        }
        if (dx * tri->edge2.x + dy * tri->edge2.y + dz * tri->edge2.z < 0.0f) {
            idx++;
            continue;
        }
        if (dx * tri->edge3.x + dy * tri->edge3.y + dz * tri->edge3.z < tri->edge3Dist) {
            idx++;
            continue;
        }
        nx = tri->normal.x;
        dist = dx * nx + dy * tri->normal.y + dz * tri->normal.z;
        if (dist < 0.0f) {
            idx++;
            continue;
        }
        if (dist > 16.0f) {
            idx++;
            continue;
        }
        *outNormalX = nx;
        *outNormalY = tri->normal.y;
        *outNormalZ = tri->normal.z;
        return dist;
    }
    return 0.0f;
}

// If the point is inside one of the WorldOBBs, returns its depth behind the nearest face and that face's normal.
// Otherwise returns 0.
f32 GetPointPenetrationInWorldOBBs(f32 x, f32 y, f32 z, f32* outNormalX, f32* outNormalY, f32* outNormalZ) {
    WorldOBB* obb;
    f32 vx; // the offset to the corner, then the normal of the nearest face
    f32 vy;
    f32 vz;
    f32 d0;
    f32 d1;
    f32 d2;
    f32 t;
    f32 depth;

    for (obb = &WorldOBBs[NumWorldOBBs - 1]; obb >= WorldOBBs; obb--) {
        vx = obb->corner.x - x;
        vy = obb->corner.y - y;
        vz = obb->corner.z - z;
        d0 = vx * obb->axes[0].x + vy * obb->axes[0].y + vz * obb->axes[0].z;
        if (d0 < 0.0f || d0 >= obb->extents[0]) {
            continue;
        }
        depth = d0;
        d1 = vx * obb->axes[1].x + vy * obb->axes[1].y + vz * obb->axes[1].z;
        if (d1 < 0.0f || d1 >= obb->extents[1]) {
            continue;
        }
        d2 = vx * obb->axes[2].x + vy * obb->axes[2].y + vz * obb->axes[2].z;
        if (d2 < 0.0f || d2 >= obb->extents[2]) {
            continue;
        }
        vx = obb->axes[0].x;
        vy = obb->axes[0].y;
        vz = obb->axes[0].z;
        if (depth > (t = obb->extents[0] - d0)) {
            depth = t;
            vx = -vx;
            vy = -vy;
            vz = -vz;
        }
        if (depth > d1) {
            depth = d1;
            vx = obb->axes[1].x;
            vy = obb->axes[1].y;
            vz = obb->axes[1].z;
        }
        if (depth > (t = obb->extents[1] - d1)) {
            depth = t;
            vx = -obb->axes[1].x;
            vy = -obb->axes[1].y;
            vz = -obb->axes[1].z;
        }
        if (depth > d2) {
            depth = d2;
            vx = obb->axes[2].x;
            vy = obb->axes[2].y;
            vz = obb->axes[2].z;
        }
        if (depth > (t = obb->extents[2] - d2)) {
            depth = t;
            vx = -obb->axes[2].x;
            vy = -obb->axes[2].y;
            vz = -obb->axes[2].z;
        }
        *outNormalX = vx;
        *outNormalY = vy;
        *outNormalZ = vz;
        return depth;
    }
    return 0.0f;
}

// Whether the segments a0-a1 and b0-b1 cross, in the XZ plane.
// TODO: the products as locals are a guess. The differences must be written inline (as locals they give other
// float registers), and the function needs more than 15 statements to stay a call in PredictWallHitAhead: the
// cross products written in one line each match here but are inlined there. det in one line with p0, p1 for the
// two t, or det from two products with a `num` local for each t, match everywhere too.
s16 SegmentsIntersect2D(Vec2* a0, Vec2* a1, Vec2* b0, Vec2* b1) {
    f32 p0;
    f32 p1;
    f32 det;
    f32 t;

    p0 = (a1->y - a0->y) * (b1->x - b0->x);
    p1 = (a1->x - a0->x) * (b1->y - b0->y);
    det = p0 - p1;
    if (det == 0.0) {
        return 0;
    }
    p0 = (a0->x - b0->x) * (b1->y - b0->y);
    p1 = (a0->y - b0->y) * (b1->x - b0->x);
    t = (p0 - p1) / det;
    if (t < 0.0f || t > 1.0f) {
        return 0;
    }
    p0 = (a0->x - b0->x) * (a1->y - a0->y);
    p1 = (a0->y - b0->y) * (a1->x - a0->x);
    t = (p0 - p1) / det;
    if (t < 0.0f || t > 1.0f) {
        return 0;
    }
    return 1;
}

// fabricated, after the SDK's VECMag
static inline f32 Vec2Mag(Vec2* v) {
    return sqrtf(v->x * v->x + v->y * v->y);
}

// Extrapolates the jet ski's turn of the last frame for `steps` frames and sets WallHitPredictedAhead[playerId]
// if the path crosses a wall head on.
void PredictWallHitAhead(s32 playerId, s32 steps) {
    s32 i;
    u16* idx;
    WallSegment* wall;
    s32 cx;
    s32 cz;
    f32 len;
    f32 sinA;
    f32 cosA;
    f32 step;
    Vec2 prevPos;
    Vec2 pos;
    Vec2 prevDir;
    Vec2 dir;
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    Vec2 start;
    Vec2 end;

    if (playerId < 0 || playerId >= NumCharactersInRace || steps <= 0) {
        return;
    }
    WallHitPredictedAhead[playerId] = 0;
    prevDir.x = JetSkis[playerId].prevForwardDir.x;
    prevDir.y = JetSkis[playerId].prevForwardDir.z;
    dir.x = JetSkis[playerId].forwardDir.x;
    dir.y = JetSkis[playerId].forwardDir.z;
    if (prevDir.x * prevDir.x + prevDir.y * prevDir.y < 0.0001f) {
        return;
    }
    if (dir.x * dir.x + dir.y * dir.y < 0.0001f) {
        return;
    }
    len = 1.0f / Vec2Mag(&prevDir);
    prevDir.x *= len;
    prevDir.y *= len;
    len = 1.0f / Vec2Mag(&dir);
    dir.x *= len;
    dir.y *= len;
    sinA = dir.x * prevDir.y + dir.y * -prevDir.x;
    cosA = dir.x * prevDir.x + dir.y * prevDir.y;
    prevPos.x = JetSkis[playerId].prevPos.x;
    prevPos.y = JetSkis[playerId].prevPos.z;
    pos.x = JetSkis[playerId].position.x;
    pos.y = JetSkis[playerId].position.z;
    prevPos.x -= pos.x;
    prevPos.y -= pos.y;
    step = Vec2Mag(&prevPos);
    for (i = 0; i < steps; i++) {
        dir.x = prevDir.y * sinA + prevDir.x * cosA;
        dir.y = -prevDir.x * sinA + prevDir.y * cosA;
        prevDir = dir;
        prevPos = pos;
        pos.x += prevDir.x * step;
        pos.y += prevDir.y * step;
        cx = prevPos.x - WallGrid->minX;
        if (cx < 0 || cx >= WallGrid->sizeX) {
            continue;
        }
        cz = prevPos.y - WallGrid->minZ;
        if (cz < 0 || cz >= WallGrid->sizeZ) {
            continue;
        }
        if (WallGrid->columnMajor != 0) {
            idx = &WallGridIndexList[WallGridCells[(cz >> WallGrid->cellShiftZ) | ((cx >> WallGrid->cellShiftX) << WallGrid->altRowShift)]];
        } else {
            idx = &WallGridIndexList[WallGridCells[(cx >> WallGrid->cellShiftX) | ((cz >> WallGrid->cellShiftZ) << WallGrid->rowShift)]];
        }
        for (; *idx != 0; idx++) {
            wall = &WallSegments[*idx];
            start.x = wall->start.x;
            start.y = wall->start.y;
            end.x = start.x + wall->length * wall->direction.x;
            end.y = start.y + wall->length * wall->direction.y;
            if (SegmentsIntersect2D(&start, &end, &prevPos, &pos) != 0
                && wall->normal.x * prevDir.x + wall->normal.y * prevDir.y < HeadOnWallHitCos) {
                WallHitPredictedAhead[playerId] = 1;
                return;
            }
        }
    }
}
