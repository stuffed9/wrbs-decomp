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
#include <wr/staticcollision.h>
#include <wr/wavezone.h>

// Collision of the jet skis with the course: the static walls and terrain of the .env file (looked up in a grid
// of cells), the oriented boxes of ramps and posts, buoys, animals, course-out buoys and breakables.

#define JETSKI_SPHERE_RADIUS 12.0f

extern FileContents courseEnvFileContents[];
extern WorldOBB WorldOBBs[];
extern WorldOBB BuoyOBBs[];
extern WorldOBB AnimalOBBs[];
extern AnimalPrism AnimalPrisms[];
extern AnimalStruct Animals[];
extern AnimalDefinition AnimalDefinitions[];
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
extern f32 lbl_806914D8;
extern f32 lbl_806914DC;
extern const f32 lbl_80692FC0;

void TranslateHullPoints(f32 x, f32 y, f32 z, JetSki* jetSki);
void ApplyImpactVelocityToFragmentsMaybe(f32 x, f32 y, f32 z, Breakable* breakable);
void SoundStackPushAtPosition(f32 maxDist, f32 minDist, f32* emitterX, f32* emitterZ, f32* offsetX, f32* offsetZ,
                              u16 sfxId, u32 flags);
s32 GetCourseOutBuoyGridCell(f32 x, f32 z, u8** cell);

void InitStaticCollisionFromEnvFile(void);
void InitWallCollisionGrid(CollisionGridDesc* grid);
void InitTerrainCollisionGrid(CollisionGridDesc* grid);
void AppendRecPipesToWorldOBBs(RecPipesHeader* block, WorldOBB* obbs, s16* numObbs, s16 maxObbs);
void CollideHullWithStaticWalls(JetSki* jetSki, JetSki* hull);
void CollideHullWithStaticTerrain(JetSki* jetSki, JetSki* hull);
f32 ProbeTerrainTriangle(HullPoint* probe);
void CollideHullWithWorldOBBs(JetSki* jetSki, WorldOBB* obbs, s16 n);
void CollideHullWithAnimalOBBs(f32 impactScale, JetSki* jetSki, WorldOBB* obbs, s16 n);
void CollideJetSkiWithBuoys(JetSki* jetSki);
void CollideProbeWithBuoys(JetSki* jetSki, JetSkiCollisionProbes* probe);
void CollideHullWithAnimalPrisms(JetSki* jetSki);
void CollideJetSkiWithAnimals(JetSki* jetSki);
void CollideProbeWithAnimalSpheres(JetSki* jetSki, JetSkiCollisionProbes* probe);
void CollideJetSkiWithCourseOutBuoys(JetSki* jetSki);
void CollideProbeWithCourseOutBuoys(s32 last, u8* cell, JetSki* jetSki, JetSkiCollisionProbes* probe);
void CollideProbesWithBreakables(s16 playerId);
void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe);
void CollideProbeWithBreakableSpheres(s16 playerId, JetSki* jetSki, JetSkiCollisionProbes* probe);
f32 GetPointPenetrationInWalls(f32 x, f32 z, f32* outNormalX, f32* outNormalZ);
f32 GetPointPenetrationInTerrain(f32 x, f32 y, f32 z, f32* outNormalX, f32* outNormalY, f32* outNormalZ);
f32 GetPointPenetrationInWorldOBBs(f32 x, f32 y, f32 z, f32* outNormalX, f32* outNormalY, f32* outNormalZ);
s16 SegmentsIntersect2D(Vec2* a0, Vec2* a1, Vec2* b0, Vec2* b1);
void PredictWallHitAhead(s32 playerId, s32 steps);

extern u8 WallHitPredictedAhead[];
u8 WallHitPredictedAhead[8];

// TODO: name these two. The first is set per course from lbl_802C9968 and read by wrjetski.c; the second is the
// share of a push that goes to the jet ski when it hits a buoy or a breakable (the rest moves the object)
f32 lbl_806908B8 = 1.0f;
f32 lbl_806908BC = 0.3f;

u8 lbl_8069167C; // set when a small ring is broken in Strongwater Keep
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
    CourseEnvHeader* header;
    StaticCollisionBlock* block;
    s32 count;
    u32 terrainGridOffset;
    f32 r;

    header = courseEnvFileContents[0].addr;
    block = (StaticCollisionBlock*)((u8*)header + header->staticCollisionOffset);
    count = block->count;
    terrainGridOffset = block->terrainGridOffset;
    InitWallCollisionGrid((CollisionGridDesc*)((u8*)block + block->wallGridOffset));
    InitTerrainCollisionGrid((CollisionGridDesc*)((u8*)block + terrainGridOffset));
    NumEnvFileOBBs = 0;
    if (count > 2) {
        AppendRecPipesToWorldOBBs((RecPipesHeader*)((u8*)block + block->recPipesOffset), WorldOBBs, &NumEnvFileOBBs,
                                  128);
        NumWorldOBBs += NumEnvFileOBBs;
    }
    JetSkiBuoyCollisionDistSqr = (JETSKI_SPHERE_RADIUS + lbl_806914DC) * (JETSKI_SPHERE_RADIUS + lbl_806914DC);
    StartLinePoleHeight = StartLineCollisionInfoPerCourse[CourseId][IsPractice].poleHeight;
    LineBuoyPoleHeightMaybe = 270.0f;
    JetSkiCourseOutBuoyCollisionDistSqr =
        (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) * (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius);
    StartLinePoleRadius = StartLineCollisionInfoPerCourse[CourseId][IsPractice].poleRadius;
    r = JETSKI_SPHERE_RADIUS + StartLinePoleRadius;
    JetSkiStartLinePoleCollisionDistSqr = r * r;
}

// TODO: the original reads all four offsets before the first store; locals for them didn't match either
void InitWallCollisionGrid(CollisionGridDesc* grid) {
    WallGrid = (WallGridHeader*)((u8*)grid + grid->headerOffset);
    WallSegments = (WallSegment*)((u8*)grid + grid->primitivesOffset);
    WallGridIndexList = (u16*)((u8*)grid + grid->indexListsOffset);
    WallGridCells = (u16*)((u8*)grid + grid->cellsOffset);
}

void InitTerrainCollisionGrid(CollisionGridDesc* grid) {
    TerrainGrid = (TerrainGridHeader*)((u8*)grid + grid->headerOffset);
    TerrainTriangles = (TerrainTriangle*)((u8*)grid + grid->primitivesOffset);
    TerrainGridIndexList = (u16*)((u8*)grid + grid->indexListsOffset);
    TerrainGridCells = (u16*)((u8*)grid + grid->cellsOffset);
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
// TODO: frame-only: ours is 8 bytes bigger, with the float-to-int slot at 0x18 instead of 0x10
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
    f32 nx;
    f32 nz;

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
                        nx = wall->normal.x;
                        nz = wall->normal.y;
                        for (q = hull->hullPointsPtr; q < &hull->hullPointsPtr[12]; q++) {
                            q->pos.x += dist * nx;
                            q->pos.z += dist * nz;
                        }
                    }
                }
            }
        }
    }
}

void CollideHullWithStaticTerrain(JetSki* jetSki, JetSki* hull) {
    s16 i;
    s16 j;
    s16 speed;
    HullPoint* p;
    HullPoint* q;
    s32 x;
    s32 z;
    u16* cell;
    u16* idx;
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

    speed = 2.7f * jetSki->curSpeed;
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
        for (; (n = *idx) != 0; idx++) {
            tri = &TerrainTriangles[n];
            dx = tri->point.x - p->pos.x;
            dy = tri->point.y - p->pos.y;
            dz = tri->point.z - p->pos.z;
            if (dx * tri->edge1.x + dy * tri->edge1.y + dz * tri->edge1.z < 0.0f) {
                continue;
            }
            if (dx * tri->edge2.x + dy * tri->edge2.y + dz * tri->edge2.z < 0.0f) {
                continue;
            }
            if (dx * tri->edge3.x + dy * tri->edge3.y + dz * tri->edge3.z < tri->edge3Dist) {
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
            if (dist < 0.0f || dist > 16.0f) {
                continue;
            }
            impact = -p->vel.x * tri->normal.x - p->vel.y * tri->normal.y - p->vel.z * tri->normal.z;
            if (impact <= 0.0f) {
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
        }
    }
}

// Looks up the terrain triangle under a point and stores its distance, normal and surface in the point.
// Returns the absolute distance, or -1 when no triangle is under the point.
f32 ProbeTerrainTriangle(HullPoint* probe) {
    f32 px;
    f32 pz;
    s32 x;
    s32 z;
    u16* cell;
    u16* idx;
    s32 n;
    TerrainTriangle* tri;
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
    for (; (n = *idx) != 0; idx++) {
        tri = &TerrainTriangles[n];
        dx = tri->point.x - px;
        dy = tri->point.y - probe->pos.y;
        dz = tri->point.z - pz;
        if (dx * tri->edge1.x + dy * tri->edge1.y + dz * tri->edge1.z < 0.0f) {
            continue;
        }
        if (dx * tri->edge2.x + dy * tri->edge2.y + dz * tri->edge2.z < 0.0f) {
            continue;
        }
        if (dx * tri->edge3.x + dy * tri->edge3.y + dz * tri->edge3.z < tri->edge3Dist) {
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
    s32 i;
    s32 j;
    HullPoint* p;
    HullPoint* q;
    f32 r;
    f32 cx;
    f32 cz;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 d0;
    f32 d1;
    f32 d2;
    f32 depth;
    f32 t;
    f32 nx;
    f32 ny;
    f32 nz;
    f32 impact;
    f32 mag;
    f32 px;
    f32 py;
    f32 pz;

    for (i = 0; i < n; i++, obbs++) {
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
        for (j = jetSki->lastHullPointIdx; j >= 0; j--) {
            p = &jetSki->hullPoints[j];
            dx = obbs->corner.x - p->pos.x;
            dy = obbs->corner.y - p->pos.y;
            dz = obbs->corner.z - p->pos.z;
            d0 = dx * obbs->axes[0].x + dy * obbs->axes[0].y + dz * obbs->axes[0].z;
            if (d0 < 0.0f || d0 >= obbs->extents[0]) {
                continue;
            }
            d1 = dx * obbs->axes[1].x + dy * obbs->axes[1].y + dz * obbs->axes[1].z;
            if (d1 < 0.0f || d1 >= obbs->extents[1]) {
                continue;
            }
            d2 = dx * obbs->axes[2].x + dy * obbs->axes[2].y + dz * obbs->axes[2].z;
            if (d2 < 0.0f || d2 >= obbs->extents[2]) {
                continue;
            }
            p->flags |= 8;
            depth = d0;
            t = obbs->extents[0] - d0;
            if (depth <= t) {
                nx = obbs->axes[0].x;
                ny = obbs->axes[0].y;
                nz = obbs->axes[0].z;
            } else {
                nx = -obbs->axes[0].x;
                ny = -obbs->axes[0].y;
                nz = -obbs->axes[0].z;
                depth = t;
            }
            if (d1 < depth) {
                nx = obbs->axes[1].x;
                ny = obbs->axes[1].y;
                nz = obbs->axes[1].z;
                depth = d1;
            }
            t = obbs->extents[1] - d1;
            if (t < depth) {
                nx = -obbs->axes[1].x;
                ny = -obbs->axes[1].y;
                nz = -obbs->axes[1].z;
                depth = t;
            }
            if (d2 < depth) {
                nx = obbs->axes[2].x;
                ny = obbs->axes[2].y;
                nz = obbs->axes[2].z;
                depth = d2;
            }
            t = obbs->extents[2] - d2;
            if (t < depth) {
                nx = -obbs->axes[2].x;
                ny = -obbs->axes[2].y;
                nz = -obbs->axes[2].z;
                depth = t;
            }
            // TODO: hull points 1, 8 and 11 are only pushed upwards; find out which points they are
            if (ny > 0.0f || (j != 1 && j != 8 && j != 11)) {
                impact = -nx * p->vel.x - ny * p->vel.y - nz * p->vel.z;
                if (obbs->isRamp == 0) {
                    mag = impact;
                } else {
                    jetSki->onRampMaybe = 1;
                    mag = 0.4f * impact;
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
                px = nx * depth;
                py = ny * depth;
                pz = nz * depth;
                for (q = jetSki->hullPoints; q < &jetSki->hullPoints[12]; q++) {
                    q->pos.x += px;
                    q->pos.y += py;
                    q->pos.z += pz;
                }
            }
        }
    }
}

// The same as CollideHullWithWorldOBBs, with a scale for the impact of boxes that are not ramps.
void CollideHullWithAnimalOBBs(f32 impactScale, JetSki* jetSki, WorldOBB* obbs, s16 n) {
    s32 i;
    s32 j;
    HullPoint* p;
    HullPoint* q;
    f32 r;
    f32 cx;
    f32 cz;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 d0;
    f32 d1;
    f32 d2;
    f32 depth;
    f32 t;
    f32 nx;
    f32 ny;
    f32 nz;
    f32 impact;
    f32 scale;
    f32 px;
    f32 py;
    f32 pz;

    for (i = 0; i < n; i++, obbs++) {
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
        for (j = jetSki->lastHullPointIdx; j >= 0; j--) {
            p = &jetSki->hullPoints[j];
            dx = obbs->corner.x - p->pos.x;
            dy = obbs->corner.y - p->pos.y;
            dz = obbs->corner.z - p->pos.z;
            d0 = dx * obbs->axes[0].x + dy * obbs->axes[0].y + dz * obbs->axes[0].z;
            if (d0 < 0.0f || d0 >= obbs->extents[0]) {
                continue;
            }
            d1 = dx * obbs->axes[1].x + dy * obbs->axes[1].y + dz * obbs->axes[1].z;
            if (d1 < 0.0f || d1 >= obbs->extents[1]) {
                continue;
            }
            d2 = dx * obbs->axes[2].x + dy * obbs->axes[2].y + dz * obbs->axes[2].z;
            if (d2 < 0.0f || d2 >= obbs->extents[2]) {
                continue;
            }
            p->flags |= 8;
            depth = d0;
            t = obbs->extents[0] - d0;
            if (depth <= t) {
                nx = obbs->axes[0].x;
                ny = obbs->axes[0].y;
                nz = obbs->axes[0].z;
            } else {
                nx = -obbs->axes[0].x;
                ny = -obbs->axes[0].y;
                nz = -obbs->axes[0].z;
                depth = t;
            }
            if (d1 < depth) {
                nx = obbs->axes[1].x;
                ny = obbs->axes[1].y;
                nz = obbs->axes[1].z;
                depth = d1;
            }
            t = obbs->extents[1] - d1;
            if (t < depth) {
                nx = -obbs->axes[1].x;
                ny = -obbs->axes[1].y;
                nz = -obbs->axes[1].z;
                depth = t;
            }
            if (d2 < depth) {
                nx = obbs->axes[2].x;
                ny = obbs->axes[2].y;
                nz = obbs->axes[2].z;
                depth = d2;
            }
            t = obbs->extents[2] - d2;
            if (t < depth) {
                nx = -obbs->axes[2].x;
                ny = -obbs->axes[2].y;
                nz = -obbs->axes[2].z;
                depth = t;
            }
            if (ny > 0.0f || (j != 1 && j != 8 && j != 11)) {
                impact = -nx * p->vel.x - ny * p->vel.y - nz * p->vel.z;
                scale = impactScale;
                if (obbs->isRamp != 0) {
                    jetSki->onRampMaybe = 1;
                    scale = 0.4f;
                }
                if (scale * impact > jetSki->impactMagWithRamps) {
                    jetSki->impactMagWithRamps = scale * impact;
                    jetSki->collNormal.x = nx;
                    jetSki->collNormal.y = ny;
                    jetSki->collNormal.z = nz;
                    jetSki->lastObjContactType = obbs->surfaceType;
                }
                p->vel.x += impact * nx;
                p->vel.y += impact * ny;
                p->vel.z += impact * nz;
                px = nx * depth;
                py = ny * depth;
                pz = nz * depth;
                for (q = jetSki->hullPoints; q < &jetSki->hullPoints[12]; q++) {
                    q->pos.x += px;
                    q->pos.y += py;
                    q->pos.z += pz;
                }
            }
        }
    }
}

void CollideJetSkiWithBuoys(JetSki* jetSki) {
    CollideProbeWithBuoys(jetSki, &jetSki->collisionProbesMaybe[0]);
    CollideProbeWithBuoys(jetSki, &jetSki->collisionProbesMaybe[2]);
    CollideHullWithWorldOBBs(jetSki, BuoyOBBs, NumBuoyOBBs);
}

// Buoys are spheres that the jet ski pushes away (and that push back), the poles of the start line and of the
// other line buoys are cylinders that don't move. At most one buoy is handled per call.
void CollideProbeWithBuoys(JetSki* jetSki, JetSkiCollisionProbes* probe) {
    f32 x;
    f32 y;
    f32 z;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    s32 i;
    Buoy* buoy;
    f32 dx;
    f32 dz;
    f32 dist;
    f32 inv;
    f32 nx;
    f32 nz;
    f32 pen;
    f32 share;
    f32 vx;
    f32 vy;
    f32 vz;
    f32 px;
    f32 py;
    f32 pz;
    f32 impact;

    x = probe->pos.x;
    y = probe->pos.y;
    z = probe->pos.z;
    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (i = NumBuoys - 1; i >= 0; i--) {
        buoy = &TrackBuoyArray[i];
        if (buoy->isLine == 0) {
            if (buoy->isCollidable == 0 || y - buoy->position.y > lbl_806914D8) {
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
            nx = dx * inv;
            nz = dz * inv;
            pen = (JETSKI_SPHERE_RADIUS + lbl_806914DC) - dist;
            share = pen * lbl_806908BC;
            pen -= share;
            px = share * nx;
            py = share * 0.0f;
            pz = share * nz;
            vx = pen * nx;
            vy = pen * 0.0f;
            vz = pen * nz;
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
            impact = -nx * apex->vel.x - 0.0f * apex->vel.y - nz * apex->vel.z;
            if (impact > jetSki->impactMagWithBuoys) {
                jetSki->impactMagWithBuoys = impact;
                jetSki->collNormal.x = nx;
                jetSki->collNormal.y = 0.0f;
                jetSki->collNormal.z = nz;
            }
        } else if (buoy->type == START_FINISH_LINE) {
            if (StartLinePoleRadius == 0.0f) {
                continue;
            }
            dx = x - buoy->linePoint1.x;
            dz = z - buoy->linePoint1.z;
            dist = dx * dx + dz * dz;
            if (!(dist < JetSkiStartLinePoleCollisionDistSqr && y - buoy->linePoint1.y < StartLinePoleHeight)) {
                dx = x - buoy->linePoint2.x;
                dz = z - buoy->linePoint2.z;
                dist = dx * dx + dz * dz;
                if (!(dist < JetSkiStartLinePoleCollisionDistSqr && y - buoy->linePoint2.y < StartLinePoleHeight)) {
                    continue;
                }
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            nx = dx * inv;
            nz = dz * inv;
            pen = (JETSKI_SPHERE_RADIUS + StartLinePoleRadius) - dist;
            px = pen * nx;
            py = pen * 0.0f;
            pz = pen * nz;
            impact = -nx * apex->vel.x - 0.0f * apex->vel.y - nz * apex->vel.z;
            if (impact > jetSki->impactMagWithCourseOutBuoys) {
                if (jetSki->impactMagWithRamps == 0.0f) {
                    jetSki->lastObjContactType = 2;
                }
                jetSki->impactMagWithCourseOutBuoys = impact;
                jetSki->collNormal.x = nx;
                jetSki->collNormal.y = 0.0f;
                jetSki->collNormal.z = nz;
            }
        } else {
            dx = x - buoy->linePoint1.x;
            dz = z - buoy->linePoint1.z;
            dist = dx * dx + dz * dz;
            if (!(dist < 62.0f * 62.0f && y - buoy->linePoint1.y < LineBuoyPoleHeightMaybe)) {
                dx = x - buoy->linePoint2.x;
                dz = z - buoy->linePoint2.z;
                dist = dx * dx + dz * dz;
                if (!(dist < 62.0f * 62.0f && y - buoy->linePoint2.y < LineBuoyPoleHeightMaybe)) {
                    continue;
                }
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            nx = dx * inv;
            pen = 62.0f - dist;
            nz = dz * inv;
            px = pen * nx;
            py = pen * 0.0f;
            pz = pen * nz;
            impact = -nx * apex->vel.x - 0.0f * apex->vel.y - nz * apex->vel.z;
            if (impact > jetSki->impactMagWithCourseOutBuoys) {
                if (jetSki->impactMagWithRamps == 0.0f) {
                    jetSki->lastObjContactType = 3;
                }
                jetSki->impactMagWithCourseOutBuoys = impact;
                jetSki->collNormal.x = nx;
                jetSki->collNormal.y = 0.0f;
                jetSki->collNormal.z = nz;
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
        prism = AnimalPrisms;
        for (i = 0; i < NumAnimalPrisms; i++, prism++) {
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
            impact = -p->vel.x * prism->normal.x - p->vel.y * prism->normal.y - p->vel.z * prism->normal.z;
            if (impact <= 0.0f) {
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
    s16 i;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 r;
    f32 rr;
    f32 inv;
    f32 pen;
    f32 px;
    f32 py;
    f32 pz;

    animal = Animals;
    i = 0;
    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (; i < NumAnimals; i++, animal++) {
        if (animal->collisionType != 2) {
            continue;
        }
        dx = probe->pos.x - animal->position.x;
        dz = probe->pos.z - animal->position.z;
        dist = dx * dx + dz * dz;
        r = JETSKI_SPHERE_RADIUS + animal->sphereRadius;
        rr = r * r;
        if (dist > rr) {
            continue;
        }
        dy = probe->pos.y - animal->position.y;
        dist += dy * dy;
        if (dist >= rr) {
            continue;
        }
        dist = sqrtf(dist);
        inv = 1.0f / dist;
        dx *= inv;
        dy *= inv;
        jetSki->impactSfxMaybe = AnimalDefinitions[animal->type].impactSfx;
        dz *= inv;
        pen = (JETSKI_SPHERE_RADIUS + animal->sphereRadius) - dist;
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

    last = GetCourseOutBuoyGridCell(jetSki->position.x, jetSki->position.z, &cell) - 1;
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
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 inv;
    f32 nx;
    f32 ny;
    f32 nz;
    f32 pen;
    f32 px;
    f32 py;
    f32 pz;
    f32 impact;

    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (i = last; i >= 0; i--) {
        buoy = &CourseOutBuoys[cell[i]];
        dx = probe->pos.x - buoy->position.x;
        dz = probe->pos.z - buoy->position.z;
        dist = dx * dx + dz * dz;
        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {
            continue;
        }
        dy = probe->pos.y - buoy->position.y;
        if (buoy->type == 4) {
            if (dy > 0.0f) {
                continue;
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            ny = 0.0f;
            nx = dx * inv;
            nz = dz * inv;
            pen = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;
        } else {
            dist += dy * dy;
            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {
                continue;
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            nx = dx * inv;
            ny = dy * inv;
            pen = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;
            nz = dz * inv;
        }
        px = pen * nx;
        py = pen * ny;
        pz = pen * nz;
        impact = -nx * apex->vel.x - ny * apex->vel.y - nz * apex->vel.z;
        if (impact > jetSki->impactMagWithCourseOutBuoys) {
            jetSki->impactMagWithCourseOutBuoys = impact;
            jetSki->collNormal.x = nx;
            jetSki->collNormal.y = ny;
            jetSki->collNormal.z = nz;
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
    s8 zone;

    breakable->ringCollectedMask = 1;
    ApplyImpactVelocityToFragmentsMaybe(p->vel.x, p->vel.y, p->vel.z, breakable);
    breakable->objIdx++;
    jetSki->impactMagWithBreakables = 0.0001f;
    if (CourseId == 3 && breakable->type == 0) { // Strongwater Keep, small ring
        lbl_8069167C = 1;
    }
    zone = BreakableToWaveZoneIdx[breakable - BreakableArray];
    if (zone >= 0) {
        WaveZones[zone].flags &= ~0x700;
    }
}

// The breakables (kind 12). Kind 2 is a sphere, 3 a thin wall (crossed segments for the CPU racers), 4 a cylinder.
// The jet ski breaks them when it is fast enough or in turbo, otherwise they are solid.
void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {
    s16 i;
    Breakable* breakable;
    f32 x;
    f32 y;
    f32 z;
    s16 speed;
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    HullPoint* p;
    HullPoint* q;
    s16 type;
    s16 k;
    BreakableDefinition* def;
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
    f32 bx;
    f32 bz;
    f32 dirX;
    f32 dirZ;
    f32 half;
    f32 side;
    f32 absSide;
    f32 ex;
    f32 ez;
    f32 along;
    f32 across;
    Vec2 prevPos;
    Vec2 pos;
    Vec2 end0;
    Vec2 end1;

    i = 0;
    breakable = BreakableArray;
    x = probe->pos.x;
    y = probe->pos.y;
    z = probe->pos.z;
    speed = 2.7f * jetSki->curSpeed;
    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (; i < NumBreakables; i++, breakable++) {
        if (breakable->kind != 12 || breakable->ringCollectedMask != 0) {
            continue;
        }
        type = breakable->type;
        def = &BreakableDefinitions[type];
        if (breakable->field14_0x54 == 2) {
            dx = x - breakable->position.x;
            dz = z - breakable->position.z;
            rr = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) * (JETSKI_SPHERE_RADIUS + breakable->sphereRadius);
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
            impact = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;
            px = pen * dx;
            py = pen * dy;
            pz = pen * dz;
            if (impact > jetSki->impactMagWithBreakables) {
                if (speed > def->unk12 || jetSki->turboFramesLeft > 0) {
                    BreakBreakable(jetSki, breakable, apex);
                    jetSki->impactSfxMaybe = def->breakSfx;
                    if (def->unkC <= 0.0f) {
                        return;
                    }
                    impact *= def->unkC;
                } else {
                    jetSki->impactSfxMaybe = def->hitSfx;
                }
                jetSki->impactMagWithBreakables = impact;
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
            if (jetSki->isCpuControlled == 0) {
                for (k = 0; k < 3; k++) {
                    if (k == 2) {
                        p = probe->rightBottomPoint;
                    } else if (k == 1) {
                        p = probe->leftBottomPoint;
                    } else {
                        p = probe->hullApexPoint;
                    }
                    bx = breakable->position.x;
                    bz = breakable->position.z;
                    dirX = breakable->quat.x;
                    dirZ = breakable->quat.y;
                    half = def->unk8;
                    side = (p->pos.x - bx) * dirX + (p->pos.z - bz) * dirZ;
                    if (side < 0.0f) {
                        absSide = -side;
                    } else {
                        absSide = side;
                    }
                    if (absSide > half) {
                        continue;
                    }
                    if (side <= 0.0f) {
                        dirX = -dirX;
                        dirZ = -dirZ;
                    }
                    ex = bx + dirX * half - p->pos.x;
                    ez = bz + dirZ * half - p->pos.z;
                    along = ex * dirX + ez * dirZ;
                    if (along < 0.0f || along > half) {
                        continue;
                    }
                    across = ex * breakable->quat.z + ez * breakable->quat.w;
                    if (across < 0.0f) {
                        across = -across;
                    }
                    if (across > breakable->sphereRadius) {
                        continue;
                    }
                    dy = breakable->position.y - p->pos.y;
                    if (dy < 0.0f) {
                        dy = -dy;
                    }
                    if (dy > breakable->float_0x44) {
                        continue;
                    }
                    impact = -p->vel.x * dirX - p->vel.z * dirZ;
                    if (impact < 0.0f) {
                        continue;
                    }
                    speed = 2.7f * jetSki->curSpeed;
                    if (speed > def->unk12 || jetSki->turboFramesLeft > 0) {
                        BreakBreakable(jetSki, breakable, p);
                        jetSki->impactSfxMaybe = def->breakSfx;
                        if (def->unkC <= 0.0f) {
                            return;
                        }
                        impact *= def->unkC;
                    } else {
                        jetSki->impactSfxMaybe = def->hitSfx;
                    }
                    jetSki->impactMagWithBreakables = impact;
                    jetSki->collNormal.x = dirX;
                    jetSki->collNormal.y = 0.0f;
                    jetSki->collNormal.z = dirZ;
                    p->vel.x += impact * dirX;
                    p->vel.z += impact * dirZ;
                    px = along * dirX;
                    pz = along * dirZ;
                    for (q = jetSki->hullPoints; q < &jetSki->hullPoints[12]; q++) {
                        q->pos.x += px;
                        q->pos.z += pz;
                    }
                    return;
                }
            } else {
                dx = probe->pos.x - breakable->position.x;
                dz = probe->pos.z - breakable->position.z;
                if (dx * dx + dz * dz > breakable->sphereRadius * breakable->sphereRadius) {
                    continue;
                }
                dy = breakable->position.y - probe->pos.y;
                if (dy < 0.0f) {
                    dy = -dy;
                }
                if (dy > breakable->float_0x44) {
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
            }
        } else if (breakable->field14_0x54 == 4) {
            dx = x - breakable->position.x;
            dz = z - breakable->position.z;
            rr = (JETSKI_SPHERE_RADIUS + def->unk0) * (JETSKI_SPHERE_RADIUS + def->unk0);
            dist = dx * dx + dz * dz;
            if (dist > rr) {
                continue;
            }
            dy = y - breakable->position.y;
            if (dy < 0.0f) {
                dy = -dy;
            }
            if (dy > def->unk4) {
                continue;
            }
            dist = sqrtf(dist);
            inv = 1.0f / dist;
            dx *= inv;
            dz *= inv;
            pen = (JETSKI_SPHERE_RADIUS + def->unk0) - dist;
            px = pen * dx;
            py = pen * 0.0f;
            pz = pen * dz;
            impact = -dx * apex->vel.x - 0.0f * apex->vel.y - dz * apex->vel.z;
            if (impact > jetSki->impactMagWithBreakables) {
                if (speed > def->unk12 || jetSki->turboFramesLeft > 0) {
                    BreakBreakable(jetSki, breakable, apex);
                    jetSki->impactSfxMaybe = def->breakSfx;
                    if (def->unkC <= 0.0f) {
                        return;
                    }
                    impact *= def->unkC;
                } else {
                    jetSki->impactSfxMaybe = def->hitSfx;
                }
                jetSki->impactMagWithBreakables = impact;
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
    HullPoint* apex;
    HullPoint* left;
    HullPoint* right;
    s32 i;
    Breakable* breakable;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 dist;
    f32 rr;
    f32 inv;
    f32 pen;
    f32 push;
    f32 px;
    f32 py;
    f32 pz;

    apex = probe->hullApexPoint;
    left = probe->leftBottomPoint;
    right = probe->rightBottomPoint;
    for (i = NumBreakables - 1; i >= 0; i--) {
        breakable = &BreakableArray[i];
        if (breakable->kind == 12 || breakable->ringCollectedMask != 0 || breakable->field14_0x54 != 2) {
            continue;
        }
        dx = probe->pos.x - breakable->position.x;
        dz = probe->pos.z - breakable->position.z;
        rr = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) * (JETSKI_SPHERE_RADIUS + breakable->sphereRadius);
        dist = dx * dx + dz * dz;
        if (dist > rr) {
            continue;
        }
        dy = probe->pos.y - breakable->position.y;
        dist += dy * dy;
        if (dist >= rr) {
            continue;
        }
        dist = sqrtf(dist);
        inv = 1.0f / dist;
        dx *= inv;
        dy *= inv;
        pen = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) - dist;
        dz *= inv;
        if (breakable->kind == 10) {
            jetSki->impactSfxMaybe = 0x40000034;
            push = pen;
        } else {
            jetSki->impactSfxMaybe = breakable->kind == 9 ? 0xA6 : 0xD;
            push = pen * lbl_806908BC;
            pen -= push;
            breakable->position.x -= pen * dx;
            breakable->position.y -= pen * dy;
            breakable->position.z -= pen * dz;
            breakable->velocity.x -= pen * dx;
            breakable->velocity.y -= pen * dy;
            breakable->velocity.z -= pen * dz;
        }
        px = push * dx;
        py = push * dy;
        pz = push * dz;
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
    s32 cx;
    s32 cz;
    u16* cell;
    u16* idx;
    s32 n;
    TerrainTriangle* tri;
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
    for (; (n = *idx) != 0; idx++) {
        tri = &TerrainTriangles[n];
        dx = tri->point.x - x;
        dy = tri->point.y - y;
        dz = tri->point.z - z;
        if (dx * tri->edge1.x + dy * tri->edge1.y + dz * tri->edge1.z < 0.0f) {
            continue;
        }
        if (dx * tri->edge2.x + dy * tri->edge2.y + dz * tri->edge2.z < 0.0f) {
            continue;
        }
        if (dx * tri->edge3.x + dy * tri->edge3.y + dz * tri->edge3.z < tri->edge3Dist) {
            continue;
        }
        nx = tri->normal.x;
        dist = dx * nx + dy * tri->normal.y + dz * tri->normal.z;
        if (dist < 0.0f || dist > 16.0f) {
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
    s32 i;
    WorldOBB* obb;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 ax;
    f32 ay;
    f32 az;
    f32 bx;
    f32 by;
    f32 bz;
    f32 cx;
    f32 cy;
    f32 cz;
    f32 d0;
    f32 d1;
    f32 d2;
    f32 t;

    for (i = NumWorldOBBs - 1; i >= 0; i--) {
        obb = &WorldOBBs[i];
        dx = obb->corner.x - x;
        dy = obb->corner.y - y;
        ax = obb->axes[0].x;
        ay = obb->axes[0].y;
        dz = obb->corner.z - z;
        az = obb->axes[0].z;
        d0 = dx * ax + dy * ay + dz * az;
        if (d0 < 0.0f || d0 >= obb->extents[0]) {
            continue;
        }
        bx = obb->axes[1].x;
        by = obb->axes[1].y;
        bz = obb->axes[1].z;
        d1 = dx * bx + dy * by + dz * bz;
        if (d1 < 0.0f || d1 >= obb->extents[1]) {
            continue;
        }
        cx = obb->axes[2].x;
        cy = obb->axes[2].y;
        cz = obb->axes[2].z;
        d2 = dx * cx + dy * cy + dz * cz;
        if (d2 < 0.0f || d2 >= obb->extents[2]) {
            continue;
        }
        t = obb->extents[0] - d0;
        if (t < d0) {
            ax = -ax;
            ay = -ay;
            az = -az;
            d0 = t;
        }
        if (d1 < d0) {
            d0 = d1;
            ax = bx;
            ay = by;
            az = bz;
        }
        t = obb->extents[1] - d1;
        if (t < d0) {
            ax = -bx;
            ay = -by;
            az = -bz;
            d0 = t;
        }
        if (d2 < d0) {
            d0 = d2;
            ax = cx;
            ay = cy;
            az = cz;
        }
        t = obb->extents[2] - d2;
        if (t < d0) {
            ax = -cx;
            ay = -cy;
            az = -cz;
            d0 = t;
        }
        *outNormalX = ax;
        *outNormalY = ay;
        *outNormalZ = az;
        return d0;
    }
    return 0.0f;
}

// Whether the segments a0-a1 and b0-b1 cross, in the XZ plane.
// TODO: every instruction matches, the float registers don't. Declaration order, an assignment in the det
// condition and compilers 1.0 to 1.2.5 change nothing. IsLineOccludedByCullWalls (wrCourseCull) has the same problem.
s16 SegmentsIntersect2D(Vec2* a0, Vec2* a1, Vec2* b0, Vec2* b1) {
    f32 ady;
    f32 bdx;
    f32 adx;
    f32 bdy;
    f32 det;
    f32 ox;
    f32 oy;
    f32 t;

    ady = a1->y - a0->y;
    bdx = b1->x - b0->x;
    adx = a1->x - a0->x;
    bdy = b1->y - b0->y;
    det = ady * bdx - adx * bdy;
    if (det == 0.0) {
        return 0;
    }
    ox = a0->x - b0->x;
    oy = a0->y - b0->y;
    t = (ox * bdy - oy * bdx) / det;
    if (t < 0.0f || t > 1.0f) {
        return 0;
    }
    t = (ox * ady - oy * adx) / det;
    if (t < 0.0f || t > 1.0f) {
        return 0;
    }
    return 1;
}

// Extrapolates the jet ski's turn of the last frame for `steps` frames and sets WallHitPredictedAhead[playerId]
// if the path crosses a wall head on.
void PredictWallHitAhead(s32 playerId, s32 steps) {
    s32 i;
    u16* idx;
    s32 n;
    WallSegment* wall;
    s32 cx;
    s32 cz;
    f32 len;
    f32 cosA;
    f32 sinA;
    f32 step;
    Vec2 prevDir;
    Vec2 dir;
    Vec2 pos;
    Vec2 prevPos;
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
    len = prevDir.x * prevDir.x + prevDir.y * prevDir.y;
    if (len < 0.0001f) {
        return;
    }
    step = dir.x * dir.x + dir.y * dir.y;
    if (step < 0.0001f) {
        return;
    }
    len = 1.0f / sqrtf(len);
    prevDir.x *= len;
    prevDir.y *= len;
    step = 1.0f / sqrtf(step);
    dir.x *= step;
    dir.y *= step;
    prevPos.x = JetSkis[playerId].prevPos.x;
    prevPos.y = JetSkis[playerId].prevPos.z;
    pos.x = JetSkis[playerId].position.x;
    cosA = dir.x * prevDir.x + dir.y * prevDir.y;
    pos.y = JetSkis[playerId].position.z;
    sinA = dir.x * prevDir.y + dir.y * -prevDir.x;
    prevPos.x -= pos.x;
    prevPos.y -= pos.y;
    step = sqrtf(prevPos.x * prevPos.x + prevPos.y * prevPos.y);
    for (i = 0; i < steps; i++) {
        dir.x = prevDir.y * sinA + prevDir.x * cosA;
        dir.y = -prevDir.x * sinA + prevDir.y * cosA;
        prevDir.x = dir.x;
        prevDir.y = dir.y;
        prevPos.x = pos.x;
        prevPos.y = pos.y;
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
        for (; (n = *idx) != 0; idx++) {
            wall = &WallSegments[n];
            start.x = wall->start.x;
            start.y = wall->start.y;
            end.x = start.x + wall->length * wall->direction.x;
            end.y = start.y + wall->length * wall->direction.y;
            if (SegmentsIntersect2D(&start, &end, &prevPos, &pos) != 0
                && wall->normal.x * prevDir.x + wall->normal.y * prevDir.y < lbl_80692FC0) {
                WallHitPredictedAhead[playerId] = 1;
                return;
            }
        }
    }
}
