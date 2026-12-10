#ifndef WR_WRSETCOURSE_H
#define WR_WRSETCOURSE_H

// Functions of wrSetCourse.c.

#include <dolphin.h>
#include <wr/qvstruct.h>

typedef struct Breakable Breakable;
typedef struct Buoy Buoy;
typedef struct JumpRecord JumpRecord;
typedef struct JumpsObjectsBlockHeader JumpsObjectsBlockHeader;
typedef struct LayoutObjectRecord LayoutObjectRecord;
typedef struct QvStruct QvStruct;
typedef struct StuntLayoutBlockHeader StuntLayoutBlockHeader;
typedef struct StuntRingRecord StuntRingRecord;

s16 GetBuoyTypeFromSubtype(s16 subtype);
s16 GetBuoyChainGroupFromSubtype(s16 subtype);
void InitRaceLayoutFromEnvFile(void);
void LoadRaceBuoysFromBlock(s16* block);
void LoadRaceBreakablesFromBlock(JumpsObjectsBlockHeader* block);
void InitStuntLayoutFromEnvFile(void);
void LoadStuntLayoutFromBlock(StuntLayoutBlockHeader* block);
JumpRecord* LoadJumpsFromBlock(s16 count, JumpRecord* rec);
StuntRingRecord* LoadStuntRingsFromBlock(s16 count, StuntRingRecord* rec);
LayoutObjectRecord* LoadObjectsFromBlock(s16 count, LayoutObjectRecord* rec);
void InitCourseOutBuoyArray(void);
void AddCourseOutBuoys_ByDifficulty(void);
void AddCourseOutBuoys_ByType5(void);
void AddCourseOutBuoys_OuterRed(void);
void InitCourseAABBListsAndStartGridSide(void);
void InitBuoyArray(Buoy* buoys, s16 numBuoys);
void AssignBuoyTypesAndChainGroups(Buoy* buoys, s16 numBuoys);
void InitBreakables(void);
void DecodeObjectCode(Breakable* b);
void LoadJumpsOldFile(void);
void InitJumpQv(void);
void FreeJumpQv(void);
void AdvanceQvTexAnim(QvStruct* qv, s16 step);
void BuildCourseOutBuoyGrid(void);
s32 GetCourseOutBuoyGridCell(u8** indices, f32 x, f32 z);
s16 CheckPosIsOutOfCourse(f32 x, f32 z);
void FindAABBsContainingXZ(s16* first, s16* second, f32 x, f32 z);
s16 SmthAABBCheck_800c232c(f32 x, f32 z);
s16 CheckPosIsInsideSlowdownDeformableObject(f32 x, f32 z);
void FreeJumps(void);

extern QvStruct JumpGeometryQvStruct;
extern QvStruct ObjectGeometryQvStruct;
extern QvStruct BreakableGeometryQvStruct;
extern QvStruct StuntGeometryQvStruct;
extern QvStruct BuoyGeometryQvStruct;

#endif // WR_WRSETCOURSE_H
