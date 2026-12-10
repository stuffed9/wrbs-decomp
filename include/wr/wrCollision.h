#ifndef WR_WRCOLLISION_H
#define WR_WRCOLLISION_H

// Functions of wrCollision.c.

#include <dolphin.h>

typedef struct CollisionGridDesc CollisionGridDesc;
typedef struct HullPoint HullPoint;
typedef struct JetSki JetSki;
typedef struct JetSkiCollisionProbes JetSkiCollisionProbes;
typedef struct RecPipesHeader RecPipesHeader;
typedef struct Vec2 Vec2;
typedef struct WorldOBB WorldOBB;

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

extern s8 WallHitPredictedAhead[];
extern f32 CourseGroundSpeedFactor;
extern s16 NumEnvFileOBBs;
extern s8 StrongwaterKeepWindowBroken;

#endif // WR_WRCOLLISION_H
