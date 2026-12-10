#include <dolphin.h>
#include <libc/math.h>
#include <string.h>
#include <wr/breakable.h>
#include <wr/buoy.h>
#include <wr/coursecollision.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <placeholder.h>
#include <wr/quickview.h>
#include <wr/scene.h>
#include <wr/wrMath.h>
#include <wr/wrBuoy.h>
#include <wr/wrMain.h>
#include <wr/wrSetCourse.h>

// Builds the course layout from the .env file: buoys, jumps, stunt rings, objects and the buoys that
// delimit the course. Also holds the per-course tables of areas that the race logic checks.

// TODO: find out why calls to functions defined earlier in this file stay a bl (FreeJumps, the calls in
// LoadStuntLayoutFromBlock). This pragma matches them, but it is a deduction: nothing else shows it existed.
#pragma auto_inline off

#define MAX_BUOYS 0x100
#define MAX_BREAKABLES 64
#define MAX_COURSE_OUT_BUOYS 0x100
#define MAX_WORLD_OBBS 128
#define COURSE_OUT_GRID_SIZE 4
#define COURSE_OUT_GRID_INDICES 0x200

// A buoy of the layout blocks that delimit the course, at (x, y, z). `type` picks when it is used.
typedef struct CourseOutBuoyDef {
    s16 x;
    s16 y;
    s16 z;
    s16 type;
} CourseOutBuoyDef;

typedef struct Type5BuoyDef {
    s16 x;
    s16 y;
    s16 z;
} Type5BuoyDef;

typedef struct OuterRedBuoyDef {
    s16 x;
    s16 z;
} OuterRedBuoyDef;

// Jump in a race jumps & objects block or in a stunt layout block.
typedef struct JumpRecord {
    s16 x;
    s16 y;
    s16 z;
    s16 type;
    s16 unk8; // Breakable.enum_0x52
    s16 angleDeg;
} JumpRecord;

// Stunt ring in a stunt layout block.
typedef struct StuntRingRecord {
    s16 x;
    s16 y;
    s16 z;
    s16 type;
    s16 ringIdx;
    s16 angleDeg;
} StuntRingRecord;

// Object in a race jumps & objects block or in a stunt layout block.
typedef struct LayoutObjectRecord {
    s16 x;
    s16 y;
    s16 z;
    s16 code; // decoded by DecodeObjectCode
    s16 angleDeg;
} LayoutObjectRecord;

// Buoy in a stunt layout block.
typedef struct StuntBuoyRecord {
    s16 x;
    s16 z;
    s16 subtype;
    s16 yawDeg;
    s16 unk8; // Buoy.field40_0xf8
} StuntBuoyRecord;

typedef struct LayoutArrayDesc {
    s16 count;
    s16 offset;
} LayoutArrayDesc;

// Header of a stunt layout block. The arrays follow it back to back, in order.
typedef struct StuntLayoutBlockHeader {
    LayoutArrayDesc buoys;
    LayoutArrayDesc jumps;
    LayoutArrayDesc rings;
    LayoutArrayDesc objects;
    LayoutArrayDesc unk4;
    LayoutArrayDesc unk5;
    LayoutArrayDesc unk6;
    LayoutArrayDesc unk7;
} StuntLayoutBlockHeader;

// Header of a race jumps & objects layout block. The game only reads the counts.
typedef struct JumpsObjectsBlockHeader {
    LayoutArrayDesc jumps;
    LayoutArrayDesc objects;
} JumpsObjectsBlockHeader;

extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 CourseDifficulty;
extern s16 GameKind_80690fe6;
extern s32 NextGameState;
extern s32 QvLoadMode;
extern s16 IsStuntMode;
extern s16 IsPractice;
extern f32 CourseOutBuoyRadius;
extern s16 NumWorldOBBs;
extern s16 NumCourseOutBuoys;
extern s16 NumBreakables;
extern s16 NumStuntRings;
extern s16 Type5BuoyIndex;
extern s16 StartFinishBuoyIndex;
extern s16 RacingLineLap3NumBuoys;
extern s16 RacingLineLap2NumBuoys;
extern s16 RacingLineLap1NumBuoys;
extern s16 UnusedReverseDirectionFlagMaybe;
extern s16 StartGridSideFlippedMaybe;
extern s16 NumEnvFileOBBs;
extern s16 CurrentWaterLevel;
extern s16 NumJumpTypes;
extern FileContents courseEnvFileContents[];
extern DVDFileInfo courseEnvFileInfo[];
extern WorldOBB WorldOBBs[];
extern Breakable BreakableArray[];
extern Buoy RacingLineLap1BuoyArray[];
extern Buoy RacingLineLap2BuoyArray[];
extern Buoy RacingLineLap3BuoyArray[];
extern CourseOutBuoy CourseOutBuoys[];
extern f32 SinTable[4096];
extern const s16 lbl_80171770[]; // nonzero if the course has jumps
extern JumpDefinition lbl_8033C1CC[];
// The OBBs of breakable kinds 7, 6 and 2, and the extra one of course 3 on hard: separate objects (separate addresses)
extern WorldOBB lbl_8033C3B8;
extern WorldOBB lbl_8033C3F8;
extern WorldOBB lbl_8033C438;
extern WorldOBB lbl_8033C478;
extern StartLineCollisionInfo StartLineCollisionInfoPerCourse[][2];

#include "wrSetCourseData.h"

static u8 CourseOutBuoyGridIndices[COURSE_OUT_GRID_INDICES];
static s32 CourseOutBuoyGridStart[COURSE_OUT_GRID_SIZE][COURSE_OUT_GRID_SIZE];
static s32 CourseOutBuoyGridCount[COURSE_OUT_GRID_SIZE][COURSE_OUT_GRID_SIZE];
QvStruct BuoyGeometryQvStruct;
QvStruct StuntGeometryQvStruct;
QvStruct BreakableGeometryQvStruct;
QvStruct ObjectGeometryQvStruct;
QvStruct JumpGeometryQvStruct;

static f32 AllCourseOutBuoysMinX;
static f32 AllCourseOutBuoysMinZ;
static f32 AllCourseOutBuoysMaxX;
static f32 AllCourseOutBuoysMaxZ;
static f32 AllCourseOutBuoysWidth;
static f32 AllCourseOutBuoysLength;

AABB2* CircuitInsideAreaAABBListPtr;
AABB2* SectionAABBListPtr;
AABB2* MaybeIndoorAreaAABBListPtr;
AABB2* SlowdownDeformableObjectAABBListPtr;
s16 CourseHasBreakables; // 1 if the course has breakables

s16 GetBuoyTypeFromSubtype(s16 subtype) {
    switch (subtype) {
    case 0: case 4: case 6: case 9: case 12: case 15: case 18: case 21: case 24: case 27: case 30: case 33:
    default:
        return 0;
    case 1: case 5: case 7: case 10: case 13: case 16: case 19: case 22: case 25: case 28: case 31: case 34:
        return 1;
    case 2: case 99:
        return 2;
    case 3:
        return 3;
    case 8: case 11: case 14: case 17: case 20: case 23: case 26: case 29: case 32: case 35:
        return 4;
    case 36:
        return 6;
    case 37:
        return 7;
    case 38:
        return 8;
    case 39:
        return 9;
    case 40:
        return 10;
    case 41:
        return 11;
    case 42:
        return 12;
    case 43:
        return 13;
    case 44:
        return 14;
    case 45: case 46: case 47: case 48: case 49: case 50: case 51: case 52: case 53:
        return 15;
    case 54: case 55: case 56: case 57: case 58: case 59: case 60: case 61: case 62:
        return 16;
    case 63: case 64: case 65: case 66: case 67: case 68: case 69: case 70: case 71:
        return 17;
    case 72: case 73: case 74: case 75: case 76: case 77: case 78: case 79: case 80:
        return 18;
    case 81: case 82: case 83: case 84: case 85: case 86: case 87: case 88: case 89:
        return 19;
    case 90: case 91: case 92: case 93: case 94: case 95: case 96: case 97: case 98:
        return 20;
    }
}

s16 GetBuoyChainGroupFromSubtype(s16 subtype) {
    switch (subtype) {
    case 6: case 7: case 8: case 36: case 37: case 41: case 42: case 43: case 44:
        return 1;
    case 9: case 10: case 11: case 45: case 54: case 63: case 72: case 81: case 90:
        return 2;
    case 12: case 13: case 14: case 46: case 55: case 64: case 73: case 82: case 91:
        return 3;
    case 15: case 16: case 17: case 47: case 56: case 65: case 74: case 83: case 92:
        return 4;
    case 18: case 19: case 20: case 48: case 57: case 66: case 75: case 84: case 93:
        return 5;
    case 21: case 22: case 23: case 49: case 58: case 67: case 76: case 85: case 94:
        return 6;
    case 24: case 25: case 26: case 50: case 59: case 68: case 77: case 86: case 95:
        return 7;
    case 27: case 28: case 29: case 51: case 60: case 69: case 78: case 87: case 96:
        return 8;
    case 30: case 31: case 32: case 52: case 61: case 70: case 79: case 88: case 97:
        return 9;
    case 33: case 34: case 35: case 53: case 62: case 71: case 80: case 89: case 98:
        return 10;
    case 38: case 39: case 40:
    default:
        return 0;
    }
}

void InitRaceLayoutFromEnvFile(void) {
    s32 slot = WeatherIndex * 2 + 13;
    u32* offsets = courseEnvFileContents[0].addr;
    u32 buoysOffset = offsets[slot];
    u32 objectsOffset = offsets[slot + 1];

    PAD_STACK(0x18);

    if (NextGameState == 10) {
        LoadRaceBuoysFromBuiltinTables();
    } else {
        LoadRaceBuoysFromBlock((s16*)((u8*)courseEnvFileContents[0].addr + buoysOffset));
    }
    LoadRaceBreakablesFromBlock((JumpsObjectsBlockHeader*)((u8*)courseEnvFileContents[0].addr + objectsOffset));
}

void LoadRaceBuoysFromBlock(s16* block) {
    s16* rec;
    s16 i;
    s16 x;
    s16 z;
    s16 subtype;
    s16 yaw;
    s16 halfWidth;
    s16 gateAngle;
    s16 first;
    s16 numLaps;
    s16 lap1;
    s16 lap2;
    s16 lap3;
    s32 stride = 4;
    Buoy* buoys;

    RacingLineLap1NumBuoys = RacingLineLap2NumBuoys = RacingLineLap3NumBuoys = 0;
    StartFinishBuoyIndex = Type5BuoyIndex = 0;
    memset(RacingLineLap1BuoyArray, 0, sizeof(Buoy) * MAX_BUOYS);
    memset(RacingLineLap2BuoyArray, 0, sizeof(Buoy) * MAX_BUOYS);
    memset(RacingLineLap3BuoyArray, 0, sizeof(Buoy) * MAX_BUOYS);
    first = *block;
    rec = block;
    if (first < 0) {
        stride = 6;
        rec++;
    }
    numLaps = rec[0];
    lap1 = rec[1];
    lap2 = rec[2];
    lap3 = rec[3];
    rec += 4;
    RacingLineLap1NumBuoys = lap1;
    RacingLineLap2NumBuoys = lap2;
    RacingLineLap3NumBuoys = lap3;

    if (lap1 > 0 && numLaps >= 1) {
        buoys = RacingLineLap1BuoyArray;
        for (i = 0; i < lap1; i++) {
            x = rec[0];
            z = rec[1];
            subtype = rec[2];
            yaw = rec[3];
            if (first < 0) {
                halfWidth = rec[4];
                gateAngle = rec[5];
            } else {
                halfWidth = 250;
                gateAngle = yaw - 90.0f;
            }
            buoys[i].halfWidthMaybe = halfWidth;
            buoys[i].angle_0x110 = gateAngle;
            buoys[i].gateDirX = SinTable[(s32)((4096 / 360.0f) * gateAngle) & 0xFFF];
            buoys[i].gateDirZ = SinTable[((s32)((4096 / 360.0f) * gateAngle) + 0x400) & 0xFFF];
            buoys[i].initPosition.x = x;
            buoys[i].initPosition.y = z;
            buoys[i].subtypeMaybe = subtype;
            buoys[i].yawDeg = yaw;
            buoys[i].rawNextIdx = i + 1;
            buoys[i].field27_0xd2 = -1;
            buoys[i].forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * yaw) & 0xFFF];
            buoys[i].forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * yaw) + 0x400) & 0xFFF];
            if (buoys[i].subtypeMaybe == 3) {
                StartFinishBuoyIndex = i;
            }
            rec += stride;
        }
        buoys[RacingLineLap1NumBuoys - 1].rawNextIdx = 0;
        InitBuoyArray(RacingLineLap1BuoyArray, RacingLineLap1NumBuoys);
    }

    if (lap2 > 0 && numLaps > 1) {
        buoys = RacingLineLap2BuoyArray;
        for (i = 0; i < lap2; i++) {
            x = rec[0];
            z = rec[1];
            subtype = rec[2];
            yaw = rec[3];
            if (first < 0) {
                halfWidth = rec[4];
                gateAngle = rec[5];
            } else {
                halfWidth = 250;
                gateAngle = yaw - 90.0f;
            }
            buoys[i].halfWidthMaybe = halfWidth;
            buoys[i].angle_0x110 = gateAngle;
            buoys[i].gateDirX = SinTable[(s32)((4096 / 360.0f) * gateAngle) & 0xFFF];
            buoys[i].gateDirZ = SinTable[((s32)((4096 / 360.0f) * gateAngle) + 0x400) & 0xFFF];
            buoys[i].initPosition.x = x;
            buoys[i].initPosition.y = z;
            buoys[i].subtypeMaybe = subtype;
            buoys[i].yawDeg = yaw;
            buoys[i].rawNextIdx = i + 1;
            buoys[i].field27_0xd2 = -1;
            buoys[i].forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * yaw) & 0xFFF];
            buoys[i].forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * yaw) + 0x400) & 0xFFF];
            rec += stride;
        }
        buoys[RacingLineLap2NumBuoys - 1].rawNextIdx = 0;
        InitBuoyArray(RacingLineLap2BuoyArray, RacingLineLap2NumBuoys);
    }

    if (lap3 > 0 && numLaps > 2) {
        buoys = RacingLineLap3BuoyArray;
        for (i = 0; i < lap3; i++) {
            x = rec[0];
            z = rec[1];
            subtype = rec[2];
            yaw = rec[3];
            if (first < 0) {
                halfWidth = rec[4];
                gateAngle = rec[5];
            } else {
                halfWidth = 250;
                gateAngle = yaw - 90.0f;
            }
            buoys[i].halfWidthMaybe = halfWidth;
            buoys[i].angle_0x110 = gateAngle;
            buoys[i].gateDirX = SinTable[(s32)((4096 / 360.0f) * gateAngle) & 0xFFF];
            buoys[i].gateDirZ = SinTable[((s32)((4096 / 360.0f) * gateAngle) + 0x400) & 0xFFF];
            buoys[i].initPosition.x = x;
            buoys[i].initPosition.y = z;
            buoys[i].subtypeMaybe = subtype;
            buoys[i].yawDeg = yaw;
            buoys[i].rawNextIdx = i + 1;
            buoys[i].field27_0xd2 = -1;
            buoys[i].forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * yaw) & 0xFFF];
            buoys[i].forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * yaw) + 0x400) & 0xFFF];
            rec += stride;
        }
        buoys[RacingLineLap3NumBuoys - 1].rawNextIdx = 0;
        InitBuoyArray(RacingLineLap3BuoyArray, RacingLineLap3NumBuoys);
    }
}

void LoadRaceBreakablesFromBlock(JumpsObjectsBlockHeader* block) {
    s16 numJumps;
    s16 numObjects;

    PAD_STACK(0x40);

    NumBreakables = 0;
    NumStuntRings = 0;
    memset(BreakableArray, 0, sizeof(Breakable) * MAX_BREAKABLES);
    numJumps = block->jumps.count;
    numObjects = block->objects.count;
    LoadObjectsFromBlock(numObjects, (LayoutObjectRecord*)LoadJumpsFromBlock(numJumps, (JumpRecord*)(block + 1)));
    InitBreakables();
}

void InitStuntLayoutFromEnvFile(void) {
    u32* offsets;
    s32 slot;

    PAD_STACK(0x10);

    RacingLineLap1NumBuoys = RacingLineLap2NumBuoys = RacingLineLap3NumBuoys = 0;
    StartFinishBuoyIndex = Type5BuoyIndex = 0;
    NumBreakables = 0;
    NumStuntRings = 0;
    NumCourseOutBuoys = 0;
    memset(RacingLineLap1BuoyArray, 0, sizeof(Buoy) * MAX_BUOYS);
    memset(RacingLineLap2BuoyArray, 0, sizeof(Buoy) * MAX_BUOYS);
    memset(RacingLineLap3BuoyArray, 0, sizeof(Buoy) * MAX_BUOYS);
    memset(BreakableArray, 0, sizeof(Breakable) * MAX_BREAKABLES);
    memset(CourseOutBuoys, 0, sizeof(CourseOutBuoy) * MAX_COURSE_OUT_BUOYS);
    offsets = courseEnvFileContents[0].addr;
    if (GameKind_80690fe6 == 3) {
        slot = 20;
    } else {
        slot = CourseDifficulty + 17;
    }
    LoadStuntLayoutFromBlock((StuntLayoutBlockHeader*)((u8*)offsets + offsets[slot]));
}

void LoadStuntLayoutFromBlock(StuntLayoutBlockHeader* block) {
    StuntBuoyRecord* rec = (StuntBuoyRecord*)(block + 1);
    s16 i;
    s16 numBuoys = block->buoys.count;
    s16 numJumps = block->jumps.count;
    s16 numRings = block->rings.count;
    s16 numObjects = block->objects.count;

    RacingLineLap1NumBuoys = numBuoys;
    for (i = 0; i < numBuoys; i++) {
        s16 x = rec->x;
        s16 z = rec->z;
        s16 subtype = rec->subtype;
        s16 yaw = rec->yawDeg;
        s16 unk8 = rec->unk8;
        PAD_STACK(0x20);
        RacingLineLap1BuoyArray[i].initPosition.x = x;
        RacingLineLap1BuoyArray[i].initPosition.y = z;
        RacingLineLap1BuoyArray[i].subtypeMaybe = subtype;
        RacingLineLap1BuoyArray[i].yawDeg = yaw;
        RacingLineLap1BuoyArray[i].field40_0xf8 = unk8;
        RacingLineLap1BuoyArray[i].type = GetBuoyTypeFromSubtype(RacingLineLap1BuoyArray[i].subtypeMaybe);
        if ((s16)RacingLineLap1BuoyArray[i].type == 3) {
            StartFinishBuoyIndex = i;
        }
        if ((s16)RacingLineLap1BuoyArray[i].type == 5) {
            Type5BuoyIndex = i;
        }
        RacingLineLap1BuoyArray[i].chainGroup = GetBuoyChainGroupFromSubtype(RacingLineLap1BuoyArray[i].subtypeMaybe);
        RacingLineLap1BuoyArray[i].forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * yaw) & 0xFFF];
        RacingLineLap1BuoyArray[i].forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * yaw) + 0x400) & 0xFFF];
        RacingLineLap1BuoyArray[i].noCollisionMaybe
            = (s16)((RacingLineLap1BuoyArray[i].subtypeMaybe == 4 || RacingLineLap1BuoyArray[i].subtypeMaybe == 5) ? 1 : 0);
        RacingLineLap1BuoyArray[i].rawNextIdx = i + 1;
        RacingLineLap1BuoyArray[i].field27_0xd2 = -1;
        rec++;
    }
    if (RacingLineLap1NumBuoys > 0) {
        RacingLineLap1BuoyArray[RacingLineLap1NumBuoys - 1].rawNextIdx = 0;
    }
    InitBuoyArray(RacingLineLap1BuoyArray, RacingLineLap1NumBuoys);
    LoadObjectsFromBlock(numObjects,
                         (LayoutObjectRecord*)LoadStuntRingsFromBlock(
                             numRings, (StuntRingRecord*)LoadJumpsFromBlock(numJumps, (JumpRecord*)rec)));
    InitBreakables();
    InitCourseOutBuoyArray();
}

JumpRecord* LoadJumpsFromBlock(s16 count, JumpRecord* rec) {
    s16 i;

    for (i = 0; i < count; i++) {
        s16 x = rec->x;
        s16 y = rec->y;
        s16 z = rec->z;
        s16 type = rec->type;
        s16 unk8 = rec->unk8;
        s16 angle = rec->angleDeg;
        Breakable* b = &BreakableArray[NumBreakables];
        b->targetPosition.x = x;
        b->targetPosition.y = y;
        b->targetPosition.z = z;
        b->type = type;
        b->enum_0x52 = unk8;
        b->angleDeg_0x48 = angle;
        b->kind = 1;
        b->code = 26;
        NumBreakables++;
        if (NumBreakables >= MAX_BREAKABLES) {
            break;
        }
        rec++;
    }
    return rec;
}

StuntRingRecord* LoadStuntRingsFromBlock(s16 count, StuntRingRecord* rec) {
    s16 i;
    s16 total;

    for (i = 0; i < count; i++) {
        s16 x = rec->x;
        s16 y = rec->y;
        s16 z = rec->z;
        s16 type = rec->type;
        s16 ringIdx = rec->ringIdx;
        s16 angle = rec->angleDeg;
        Breakable* b = &BreakableArray[NumBreakables];
        b->kind = 8;
        b->targetPosition.x = x;
        b->targetPosition.y = y;
        b->targetPosition.z = z;
        b->type = type;
        b->ringIdx = ringIdx;
        b->angleDeg_0x48 = angle;
        NumStuntRings++;
        total = ++NumBreakables;
        if (total >= MAX_BREAKABLES) {
            break;
        }
        rec++;
    }
    return rec;
}

LayoutObjectRecord* LoadObjectsFromBlock(s16 count, LayoutObjectRecord* rec) {
    s16 i;

    for (i = 0; i < count; i++) {
        s16 x = rec->x;
        s16 y = rec->y;
        s16 z = rec->z;
        s16 code = rec->code;
        s16 angle = rec->angleDeg;
        Breakable* b = &BreakableArray[NumBreakables];
        b->targetPosition.x = x;
        b->targetPosition.y = y;
        b->targetPosition.z = z;
        b->code = code;
        b->angleDeg_0x48 = angle;
        DecodeObjectCode(b);
        NumBreakables++;
        if (NumBreakables >= MAX_BREAKABLES) {
            break;
        }
        rec++;
    }
    return rec;
}

void InitCourseOutBuoyArray(void) {
    NumCourseOutBuoys = 0;
    memset(CourseOutBuoys, 0, sizeof(CourseOutBuoy) * MAX_COURSE_OUT_BUOYS);
    AddCourseOutBuoys_ByDifficulty();
    AddCourseOutBuoys_ByType5();
    AddCourseOutBuoys_OuterRed();
    BuildCourseOutBuoyGrid();
}

// TODO: 51 lines, 5 with registers masked: the original computes `def` before `buoy`, and the rest is registers.
// The original kept `difficulty` and `course` as named locals declared after `reversed` (numbered below it, so all
// three outlast the first simplify pass and are coloured first: reversed r0, difficulty r3, course r4). Ours
// propagates both globals' loads into the `def` initializer (its only read in the first block), the CSE then turns
// them into IR temps numbered above `reversed`, and those are coloured after the loop's temps. The fakematch
// `def = CourseOutBuoysByDifficulty[course = CourseId][difficulty = CourseDifficulty];` with the declarations in the
// order def, buoy, reversed, difficulty, course gives every register (9 lines, only the `def`/`buoy` schedule left;
// mwcc_whatif: the first scheduler's pick of the `buoy` mulli before the `def` add, by height).
// Wanted: a natural spelling that reads each global once, with a second read of the local in the first block or
// none (docs/matching/copies-and-coalescing.md). Tried and propagated anyway: separate assignments in every order,
// s16/int/s32 locals, `def` from the globals with the locals assigned after, an empty `if`, `while (0)`, a label,
// `(void)difficulty`, PAD_STACK between, an inline helper (worse), a dead array store (stays in the code), a comma.
// Tried before: every declaration order, rewrite_search, the globals read in the switch (54 to 59), a row pointer,
// 3 minutes of permuter, `type` at function scope, a for loop with `continue` (48, buoy first), an index loop (53).
// A dead local read from either or both in the first block (in PAD_STACK(8)'s place, same frame) leaves 51: it
// only delays the propagation to the second IR pass, and the original never propagates them.
// A DEBUG_PRINT of def->type after PAD_STACK gives the original's def/buoy schedule (51, 0 with registers masked),
// but with the nested-assignment fakematch it is still 9 lines, 5 masked: it doesn't combine, so not kept.
// print_probe's best, CourseOutBuoysByDifficulty[course], gives 50; prints of the globals give 51.
// 2026-12-07: the propagation is IroPropagate_PropagateExpressions: it skips only an assignment whose value is used,
// a right side with a call or volatile read, or a local read more than once in the block. Still 51: s32/long/int
// in every order, `register`, the whole body as an inline helper taking (course, difficulty) (59), for(;;) with a
// break (59), a guarded do-while (64), `reversed` read in case 3 (58). The permuter's 280 reads def[0] every time
// (wrong code). Two dead prints, DEBUG_PRINT of def->type after PAD_STACK plus `(s32)def->x / 2` (or
// `(s32)NumCourseOutBuoys / 2`) at the top of the loop, give 9 lines, 0 masked: left is reversed/difficulty/course
// rotated (r4/r0/r3 for r0/r3/r4); no declaration order fixes it, and mwcc_explain wants `reversed` numbered after
// the difficulty CSE. Not kept: neither value means anything.
// 2026-12-10: the def/buoy order comes from a self-copy: `&CourseOutBuoys[NumCourseOutBuoys]` leaves `mr buoy, buoy`
// in the first scheduling run, which makes buoy's chain one taller than def's, so its `mulli` goes first.
// `buoy = CourseOutBuoys; buoy += NumCourseOutBuoys;` has no copy and gives the original's order (50, 0 masked; with
// the nested assignments 5, only the CourseOutBuoys base and the count's registers swapped, as the original computes
// the count first), but ByType5 and OuterRed match only with the index form, so here the original more likely has a
// taller def chain. `#pragma opt_propagation off` (or opt_common_subs off) on this function gives the same 9 as the
// nested assignments; on the whole file it leaves 18 (13) of its 30 functions matching.
// Replaying the colouring, difficulty and course must be coloured right after `reversed`: named locals declared
// after it, or values numbered after every other one (`--replay "move r38 after r70; move r39 after r38"` gives all
// but the 4 of the schedule); no numbering in between works.
// The 8 frame bytes need not be a pad: a local that propagation empties keeps its slot. `s16 n = NumCourseOutBuoys;`
// or a row pointer in PAD_STACK's place give 51 too (ByType5 matches with `s16 course = CourseId;` in place of its
// PAD_STACK(8)), as do the params of an inline GetCourseOutBuoyDefs(course, difficulty), or course and difficulty
// used only by def with the switch testing the globals (whose loads value numbering takes from def's).
// Also 51 or worse: a flat `[course * 3 + difficulty]` index, prints of the table entry with int/s32 locals; an
// inline with s16 params called with int locals keeps the locals named (21 with the def->type print) but adds two extsh.
void AddCourseOutBuoys_ByDifficulty(void) {
    s16 difficulty = CourseDifficulty;
    s16 course = CourseId;
    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];
    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];
    s16 reversed = UnusedReverseDirectionFlagMaybe;

    PAD_STACK(8);

    while (def->z != -1) {
        s16 type;
        switch (def->type) {
        case 0:
        default:
            type = 0;
            break;
        case 1:
            type = 1;
            break;
        case 2:
            if (difficulty < 1) {
                goto next;
            }
            type = 2;
            break;
        case 3:
            if (difficulty < 2 || (course == 6 && reversed != 0)) {
                goto next;
            }
            type = 3;
            break;
        case 4:
            type = 4;
            buoy->position.y = def->y;
            break;
        }
        buoy->type = type;
        buoy->position.x = def->x;
        buoy->position.z = def->z;
        buoy++;
        if (++NumCourseOutBuoys >= MAX_COURSE_OUT_BUOYS) {
            break;
        }
    next:
        def++;
    }
}

void AddCourseOutBuoys_ByType5(void) {
    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];
    Type5BuoyDef* def = CourseOutBuoysType5[CourseId];

    PAD_STACK(8);

    while (def->x != -1 || def->z != -1) {
        if (NumCourseOutBuoys >= MAX_COURSE_OUT_BUOYS) {
            break;
        }
        buoy->type = 5;
        buoy->position.x = def->x;
        buoy->position.y = def->y;
        buoy->position.z = def->z;
        buoy++;
        NumCourseOutBuoys++;
        if (NumCourseOutBuoys >= MAX_COURSE_OUT_BUOYS) {
            break;
        }
        def++;
    }
}

void AddCourseOutBuoys_OuterRed(void) {
    CourseOutBuoy* buoy;
    OuterRedBuoyDef* def;

    if (GameKind_80690fe6 == 4) {
        def = OuterRedBuoys[CourseId][3];
    } else if (GameKind_80690fe6 == 5) {
        def = lbl_802E0318;
    } else {
        def = OuterRedBuoys[CourseId][CourseDifficulty];
    }
    buoy = &CourseOutBuoys[NumCourseOutBuoys];
    while (def->x != -1 || def->z != -1) {
        buoy->type = 1;
        buoy->position.x = def->x;
        buoy->position.z = def->z;
        buoy++;
        if (++NumCourseOutBuoys >= MAX_COURSE_OUT_BUOYS) {
            break;
        }
        def++;
    }
}

void InitCourseAABBListsAndStartGridSide(void) {
    if ((u16)(GameKind_80690fe6 - 4) <= 1) {
        CircuitInsideAreaAABBListPtr = CircuitInsideAreaAABBs[CourseId][3];
        SectionAABBListPtr = SectionAABBs[CourseId][3];
        SlowdownDeformableObjectAABBListPtr = SlowdownDeformableObjectAABBs[CourseId][3];
    } else {
        CircuitInsideAreaAABBListPtr = CircuitInsideAreaAABBs[CourseId][CourseDifficulty];
        SectionAABBListPtr = SectionAABBs[CourseId][CourseDifficulty];
        if (GameKind_80690fe6 == 3) {
            SlowdownDeformableObjectAABBListPtr = lbl_802E2EB4;
        } else {
            SlowdownDeformableObjectAABBListPtr = SlowdownDeformableObjectAABBs[CourseId][CourseDifficulty];
        }
    }
    MaybeIndoorAreaAABBListPtr = IndoorAreaAABBs[CourseId];
    StartGridSideFlippedMaybe = StartGridSideFlippedTable[CourseId][CourseDifficulty];
    if (UnusedReverseDirectionFlagMaybe != 0) {
        StartGridSideFlippedMaybe ^= 1;
    }
}

void InitBuoyArray(Buoy* buoys, s16 numBuoys) {
    int i;
    int j;
    int k;
    int idx;
    f32 width;
    f32 sideX;
    f32 sideZ;
    f32 offsetX;
    f32 offsetZ;
    f32 dx;
    f32 dz;
    f32 len;
    f32 lineX;
    f32 lineZ;
    f32 angle;
    Buoy* b;
    PAD_STACK(4);

    for (i = 0; i < numBuoys; i++) {
        buoys[i].position.x = buoys[i].initPosition.x;
        buoys[i].position.z = buoys[i].initPosition.y;
        if (buoys[i].subtypeMaybe == 3 && StartLineCollisionInfoPerCourse[CourseId][IsPractice].subtype3BuoysAtZeroY != 0) {
            buoys[i].position.y = 0.0f;
        } else {
            buoys[i].position.y = CurrentWaterLevel;
        }
        buoys[buoys[i].rawNextIdx].rawPrevIdx = i;
    }

    AssignBuoyTypesAndChainGroups(buoys, numBuoys);

    for (i = 0; i < numBuoys; i++) {
        buoys[i].nextCourseIdx = buoys[i].nextBuoyIndex = buoys[i].rawNextIdx;
        buoys[i].prevCourseIdx = buoys[i].prevBuoyIndex = buoys[i].rawPrevIdx;
        for (j = 0; j < 8; j++) {
            buoys[i].laneNextIdx[j] = buoys[i].rawNextIdx;
            buoys[i].lanePrevIdx[j] = buoys[i].rawPrevIdx;
        }
    }

    for (i = 0; i < numBuoys; i++) {
        if (buoys[i].chainGroup < 2) {
            idx = buoys[i].rawNextIdx;
            for (k = numBuoys; buoys[idx].chainGroup >= 2 && --k > 0;) {
                idx = buoys[idx].rawNextIdx;
            }
            buoys[i].nextCourseIdx = (s16)idx;
            buoys[idx].prevCourseIdx = (s16)i;
        }
    }

    for (i = 0; i < numBuoys; i++) {
        if (buoys[i].chainGroup != 1) {
            idx = buoys[i].rawNextIdx;
            for (k = numBuoys; buoys[idx].chainGroup == 1 && --k > 0;) {
                idx = buoys[idx].rawNextIdx;
            }
            buoys[i].nextBuoyIndex = (s16)idx;
            buoys[idx].prevBuoyIndex = (s16)i;
        }
    }

    for (j = 0; j < 8; j++) {
        for (i = 0; i < numBuoys; i++) {
            if (buoys[i].chainGroup == 0 || buoys[i].chainGroup == 2 || j + 3 == buoys[i].chainGroup) {
                idx = buoys[i].rawNextIdx;
                for (k = numBuoys; buoys[idx].chainGroup != 0 && buoys[idx].chainGroup != 2 && j + 3 != buoys[idx].chainGroup && --k > 0;) {
                    idx = buoys[idx].rawNextIdx;
                }
                buoys[i].laneNextIdx[j] = (s16)idx;
                buoys[idx].lanePrevIdx[j] = (s16)i;
            }
        }
    }

    for (i = 0; i < numBuoys; i++) {
        b = &buoys[i];
        switch ((s16)b->type) {
        default:
            b->isLine = 0;
            break;
        case 2:
        case 3:
        case 5:
            b->isLine = 1;
            break;
        }
        if (b->chainGroup >= 2 || b->noCollisionMaybe != 0) {
            b->isCollidable = 0;
        } else {
            switch (b->type) {
            case 0:
            case 1:
            case 2:
            case 3:
                b->isCollidable = 1;
                break;
            default:
                b->isCollidable = 0;
                break;
            }
        }
        if (b->chainGroup >= 2 || b->noCollisionMaybe != 0) {
            b->isTrackBuoy = 0;
        } else {
            switch (b->type) {
            case 0:
            case 1:
            case 2:
            case 3:
                b->isTrackBuoy = 1;
                break;
            default:
                b->isTrackBuoy = 0;
                break;
            }
        }
        b->velocity.x = b->velocity.y = b->velocity.z = 0.0f;
        b->linePoint1Vel.x = b->linePoint1Vel.y = b->linePoint1Vel.z = 0.0f;
        b->linePoint2Vel.x = b->linePoint2Vel.y = b->linePoint2Vel.z = 0.0f;
        b->forwardDirXZ.x = SinTable[(s32)((4096 / 360.0f) * b->yawDeg) & 0xFFF];
        b->forwardDirXZ.y = SinTable[((s32)((4096 / 360.0f) * b->yawDeg) + 0x400) & 0xFFF];

        sideX = b->forwardDirXZ.y;
        sideZ = -b->forwardDirXZ.x;
        switch ((s16)b->type) {
        case 0:
            offsetX = -sideX;
            offsetZ = -sideZ;
            break;
        case 1:
            offsetX = sideX;
            offsetZ = sideZ;
            break;
        default:
            offsetX = offsetZ = 0.0f;
            break;
        }
        b->sideDirXZ.x = sideX;
        b->sideDirXZ.y = sideZ;
        b->offsetDirXZ.x = offsetX;
        b->offsetDirXZ.y = offsetZ;

        switch ((s16)b->type) {
        case 2:
            width = (b->subtypeMaybe == 99) ? 500 : 1600;
            break;
        case 3:
            width = StartLineCollisionInfoPerCourse[CourseId][IsPractice].width;
            break;
        case 8:
        case 9:
            width = 800.0f;
            break;
        case 0:
        case 1:
            width = 80.0f;
            break;
        default:
            width = 0.0f;
            break;
        }
        width *= 0.5f;
        b->halfWidth = width;

        dx = buoys[b->nextCourseIdx].position.x - b->position.x;
        dz = buoys[b->nextCourseIdx].position.z - b->position.z;
        b->distToNextCourse = sqrtf(dx * dx + dz * dz);

        dx = buoys[b->nextBuoyIndex].position.x - b->position.x;
        dz = buoys[b->nextBuoyIndex].position.z - b->position.z;
        b->distToNext = sqrtf(dx * dx + dz * dz);
        if (b->distToNext > 0.0f) {
            dx /= b->distToNext;
            dz /= b->distToNext;
        }
        angle = 2.0f * acos(dx * sideX + dz * sideZ);
        if ((s16)b->type == 0) {
            angle = 360.0f - angle;
        }
        b->angleToNextDegMaybe = angle;

        dx = b->position.x - buoys[b->prevBuoyIndex].position.x;
        dz = b->position.z - buoys[b->prevBuoyIndex].position.z;
        len = sqrtf(dx * dx + dz * dz);
        if (len > 0.0f) {
            dx /= len;
            dz /= len;
        }
        b->dirFromPrevXZ.x = dx;
        b->dirFromPrevXZ.y = dz;
        switch ((s16)b->type) {
        case 0:
            b->offsetDirFromPathXZ.x = -b->dirFromPrevXZ.y;
            b->offsetDirFromPathXZ.y = b->dirFromPrevXZ.x;
            break;
        case 1:
            b->offsetDirFromPathXZ.x = b->dirFromPrevXZ.y;
            b->offsetDirFromPathXZ.y = -b->dirFromPrevXZ.x;
            break;
        default:
            b->offsetDirFromPathXZ.x = b->offsetDirFromPathXZ.y = 0.0f;
            break;
        }

        lineX = -142.0f * offsetX;
        lineZ = -142.0f * offsetZ;
        if ((s16)b->type == 4) {
            lineX = lineZ = 1.0f;
        }
        if (b->type == 0 || b->type == 1) {
            f32 x;
            f32 z;
            f32 t;
            b->linePoint1.x = b->linePoint1InitXZ.x = b->position.x + offsetX * width;
            b->linePoint1.y = b->position.y;
            b->linePoint1.z = b->linePoint1InitXZ.y = b->position.z + offsetZ * width;
            x = -0.5f * (offsetX * width) - 0.8660254f * (offsetZ * width);
            z = 0.8660254f * (offsetX * width) + -0.5f * (offsetZ * width);
            b->linePoint2.x = b->linePoint2InitXZ.x = b->position.x + x;
            b->linePoint2.y = b->position.y;
            b->linePoint2.z = b->linePoint2InitXZ.y = b->position.z + z;
            t = x;
            x = -0.5f * t - 0.8660254f * z;
            z = 0.8660254f * t + -0.5f * z;
            b->linePoint3.x = b->linePoint3InitXZ.x = b->position.x + x;
            b->linePoint3.y = b->position.y;
            b->linePoint3.z = b->linePoint3InitXZ.y = b->position.z + z;
            b->topPointMaybe.x = b->position.x;
            b->topPointMaybe.y = 75.0f + b->position.y;
            b->topPointMaybe.z = b->position.z;
        } else {
            b->linePoint1.x = b->linePoint1InitXZ.x = b->position.x + sideX * width;
            b->linePoint1.y = b->position.y;
            b->linePoint1.z = b->linePoint1InitXZ.y = b->position.z + sideZ * width;
            b->linePoint2.x = b->linePoint2InitXZ.x = b->position.x - sideX * width;
            b->linePoint2.y = b->position.y;
            b->linePoint2.z = b->linePoint2InitXZ.y = b->position.z - sideZ * width;
            b->topPointMaybe.x = b->position.x + lineX;
            b->topPointMaybe.y = 46.0f;
            b->topPointMaybe.z = b->position.z + lineZ;
            MTXLookAt2(b->matrix, -b->forwardDirXZ.x, 0.0f, -b->forwardDirXZ.y, 0.0f, 1.0f, 0.0f, b->position.x, b->position.y, b->position.z);
        }
    }
}

void AssignBuoyTypesAndChainGroups(Buoy* buoys, s16 numBuoys) {
    s32 i;

    if (numBuoys >= MAX_BUOYS) {
        return;
    }
    for (i = 0; i < numBuoys; i++) {
        s32 subtype = buoys->subtypeMaybe;
        s32 group;
        s32 type;
        switch (subtype) {
        case 0: case 4: case 6: case 9: case 12: case 15: case 18: case 21: case 24: case 27: case 30: case 33:
        default:
            type = 0;
            break;
        case 1: case 5: case 7: case 10: case 13: case 16: case 19: case 22: case 25: case 28: case 31: case 34:
            type = 1;
            break;
        case 2: case 99:
            type = 2;
            break;
        case 3:
            type = 3;
            break;
        case 8: case 11: case 14: case 17: case 20: case 23: case 26: case 29: case 32: case 35:
            type = 4;
            break;
        case 36:
            type = 6;
            break;
        case 37:
            type = 7;
            break;
        case 38:
            type = 8;
            break;
        case 39:
            type = 9;
            break;
        case 40:
            type = 10;
            break;
        case 41:
            type = 11;
            break;
        case 42:
            type = 12;
            break;
        case 43:
            type = 13;
            break;
        case 44:
            type = 14;
            break;
        case 45: case 46: case 47: case 48: case 49: case 50: case 51: case 52: case 53:
            type = 15;
            break;
        case 54: case 55: case 56: case 57: case 58: case 59: case 60: case 61: case 62:
            type = 16;
            break;
        case 63: case 64: case 65: case 66: case 67: case 68: case 69: case 70: case 71:
            type = 17;
            break;
        case 72: case 73: case 74: case 75: case 76: case 77: case 78: case 79: case 80:
            type = 18;
            break;
        case 81: case 82: case 83: case 84: case 85: case 86: case 87: case 88: case 89:
            type = 19;
            break;
        case 90: case 91: case 92: case 93: case 94: case 95: case 96: case 97: case 98:
            type = 20;
            break;
        }
        buoys->type = (s16)type;
        if ((u32)(subtype - 4) <= 1) {
            buoys->noCollisionMaybe = 1;
        } else {
            buoys->noCollisionMaybe = 0;
        }
        switch (subtype) {
        case 6: case 7: case 8: case 36: case 37: case 41: case 42: case 43: case 44:
            group = 1;
            break;
        case 9: case 10: case 11: case 45: case 54: case 63: case 72: case 81: case 90:
            group = 2;
            break;
        case 12: case 13: case 14: case 46: case 55: case 64: case 73: case 82: case 91:
            group = 3;
            break;
        case 15: case 16: case 17: case 47: case 56: case 65: case 74: case 83: case 92:
            group = 4;
            break;
        case 18: case 19: case 20: case 48: case 57: case 66: case 75: case 84: case 93:
            group = 5;
            break;
        case 21: case 22: case 23: case 49: case 58: case 67: case 76: case 85: case 94:
            group = 6;
            break;
        case 24: case 25: case 26: case 50: case 59: case 68: case 77: case 86: case 95:
            group = 7;
            break;
        case 27: case 28: case 29: case 51: case 60: case 69: case 78: case 87: case 96:
            group = 8;
            break;
        case 30: case 31: case 32: case 52: case 61: case 70: case 79: case 88: case 97:
            group = 9;
            break;
        case 33: case 34: case 35: case 53: case 62: case 71: case 80: case 89: case 98:
            group = 10;
            break;
        case 38: case 39: case 40:
        default:
            group = 0;
            break;
        }
        buoys->chainGroup = (s16)group;
        if (CourseId == 0 && subtype == 39) {
            buoys->chainGroup = 1;
        }
        if (CourseId != 0 && (u32)(subtype - 38) <= 1) {
            buoys->chainGroup = 2;
        }
        buoys++;
    }
}

void InitBreakables(void) {
    s32 i;
    s32 j;
    s32 numObbs;
    Breakable* b;
    BreakableDefinition* def;

    PAD_STACK(8);

    CourseHasBreakables = 0;
    if (IsStuntMode != 0) {
        s16 rings = 0;
        for (i = 0; i < NumBreakables; i++) {
            if (BreakableArray[i].kind == 8) {
                rings++;
            }
        }
        if (rings != NumStuntRings) {
            NumStuntRings = rings;
        }
    }

    NumWorldOBBs = NumEnvFileOBBs;
    numObbs = NumWorldOBBs;
    for (i = 0; i < NumBreakables; i++) {
        b = &BreakableArray[i];
        b->position.x = b->targetPosition.x;
        b->position.y = b->targetPosition.y;
        b->position.z = b->targetPosition.z;
        b->velocity.x = b->velocity.y = b->velocity.z = 0.0f;
        b->angle1 = 0.0f;
        b->angle2 = 180.0f + b->angleDeg_0x48;
        b->angle3 = 0.0f;
        b->quat.x = SinTable[(s32)((4096 / 360.0f) * b->angleDeg_0x48) & 0xFFF];
        b->quat.y = SinTable[((s32)((4096 / 360.0f) * b->angleDeg_0x48) + 0x400) & 0xFFF];
        b->quat.z = SinTable[(s32)((4096 / 360.0f) * (90.0f + b->angleDeg_0x48)) & 0xFFF];
        b->quat.w = SinTable[((s32)((4096 / 360.0f) * (90.0f + b->angleDeg_0x48)) + 0x400) & 0xFFF];
        b->sphereRadius = 0.0f;
        b->float_0x44 = 0.0f;
        b->turboRingCooldown = 0;
        b->field17_0x5a = 0;
        b->ringCollectedMask = 0;
        b->counter_0x56 = 0;
        b->sizeOf0x60 = 0;
        b->arr_0x60 = NULL;
        b->qv = NULL;
        b->objIdx = 0;
        switch (b->kind) {
        case 11:
            b->field12_0x50 = 2;
            break;
        case 8:
            b->field12_0x50 = 3;
            break;
        default:
            b->field12_0x50 = 1;
            break;
        }
        switch (b->kind) {
        case 1:
            b->enum_0x52 = 0;
            break;
        case 2:
            b->enum_0x52 = 3;
            break;
        case 8:
            b->enum_0x52 = 2;
            break;
        case 5:
        case 6:
        case 7:
        case 9:
            b->enum_0x52 = 1;
            break;
        default:
            b->enum_0x52 = 0;
            break;
        }
        switch (b->kind) {
        case 1:
        case 2:
        case 6:
        case 7:
            b->field14_0x54 = 1;
            break;
        case 5:
        case 9:
            b->field14_0x54 = 2;
            break;
        default:
            b->field14_0x54 = 0;
            break;
        }
        if (b->kind == 1) {
            b->field17_0x5a = 20;
            b->turboRingCooldown = 0;
            b->velocity.x = 1.0f;
            b->velocity.y = -4.0f;
            b->counter_0x56 = NumWorldOBBs;
            b->qv = &JumpGeometryQvStruct;
            if (b->type < NumJumpTypes) {
                b->sizeOf0x60 = lbl_8033C1CC[b->type].numOBBs;
                b->arr_0x60 = lbl_8033C1CC[b->type].obbs;
                b->objIdx = lbl_8033C1CC[b->type].objIdx;
            } else {
                b->sizeOf0x60 = 0;
                b->arr_0x60 = NULL;
                b->objIdx = 0;
            }
        } else if (b->kind == 2) {
            b->counter_0x56 = NumWorldOBBs;
            b->sizeOf0x60 = 1;
            b->arr_0x60 = &lbl_8033C438;
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 3;
        } else if (b->kind == 5) {
            b->sphereRadius = 50.0f;
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 0;
        } else if (b->kind == 6) {
            b->counter_0x56 = NumWorldOBBs;
            b->sizeOf0x60 = 1;
            b->arr_0x60 = &lbl_8033C3F8;
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 17;
        } else if (b->kind == 7) {
            b->counter_0x56 = NumWorldOBBs;
            b->sizeOf0x60 = 1;
            b->arr_0x60 = &lbl_8033C3B8;
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 1;
        } else if (b->kind == 9) {
            b->sphereRadius = 25.0f;
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 2;
        } else if (b->kind == 10) {
            b->sphereRadius = 50.0f;
            b->qv = &BreakableGeometryQvStruct;
            b->objIdx = 0;
        } else if (b->kind == 12) {
            CourseHasBreakables = 1;
            b->qv = &BreakableGeometryQvStruct;
            if (b->type < MaxBreakableType) {
                def = &BreakableDefinitions[b->type];
                b->sphereRadius = def->unk0;
                b->float_0x44 = def->unk4;
                b->objIdx = def->unk16;
                b->field14_0x54 = def->unk10;
                b->enum_0x52 = def->enum_0x14;
            } else {
                OSReport("UNKNOWN BREAKABLE TYPE (coP->tp :%d)\n", b->type);
                b->sphereRadius = 100.0f;
                b->float_0x44 = 100.0f;
                b->objIdx = 0;
                b->field14_0x54 = 0;
            }
        } else if (b->kind == 3) {
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 4;
        } else if (b->kind == 4) {
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 5;
        } else if (b->kind == 8) {
            if (IsStuntMode != 0) {
                b->qv = &StuntGeometryQvStruct;
                if (b->type >= 4) {
                    b->type = 3;
                }
                if (GameKind_80690fe6 == 3) {
                    if (b->type == 3) {
                        b->objIdx = 6;
                    } else {
                        b->objIdx = b->type + 7;
                    }
                } else {
                    b->objIdx = b->type + 3;
                }
            } else {
                b->type = 3;
                b->qv = &ObjectGeometryQvStruct;
                b->objIdx = 19;
                b->field17_0x5a = 255;
            }
        } else if (b->kind == 11) {
            b->qv = &ObjectGeometryQvStruct;
            b->objIdx = 1;
        } else {
            continue;
        }

        if (b->enum_0x52 == 1) {
            b->position.y = b->targetPosition.y = CurrentWaterLevel;
        }
        MakeTRMtx(b->matrix, b->angle1, b->angle2, b->angle3, b->position.x, b->position.y, b->position.z);
        for (j = 0; j < b->sizeOf0x60; j++) {
            WorldOBB* obb;
            WorldOBB* src;
            if (NumWorldOBBs + b->sizeOf0x60 > MAX_WORLD_OBBS) {
                numObbs += b->sizeOf0x60;
                break;
            }
            obb = &WorldOBBs[NumWorldOBBs];
            src = &b->arr_0x60[j];
            PSMTXMultVec(b->matrix, &src->corner, &obb->corner);
            MTXMultVecSR(b->matrix, &src->axes[0], &obb->axes[0]);
            MTXMultVecSR(b->matrix, &src->axes[1], &obb->axes[1]);
            MTXMultVecSR(b->matrix, &src->axes[2], &obb->axes[2]);
            obb->extents[0] = src->extents[0];
            obb->extents[1] = src->extents[1];
            obb->extents[2] = src->extents[2];
            obb->isRamp = src->isRamp;
            obb->surfaceType = src->surfaceType;
            numObbs++;
            NumWorldOBBs++;
        }
    }

    if (CourseId == 3 && CourseDifficulty == 1) {
        WorldOBBs[NumWorldOBBs] = lbl_8033C478;
        NumWorldOBBs++;
    }
}

void DecodeObjectCode(Breakable* b) {
    s16 code = b->code;

    b->type = 0;
    switch (code) {
    case 0:
        b->kind = 0;
        return;
    case 1:
        b->kind = 2;
        return;
    case 2:
        b->kind = 3;
        return;
    case 3:
        b->kind = 4;
        return;
    case 4:
        b->kind = 5;
        return;
    case 5:
        b->kind = 6;
        return;
    case 6:
        b->kind = 7;
        return;
    case 7:
        b->kind = 8;
        return;
    case 8:
        b->kind = 9;
        return;
    case 9:
        b->kind = 10;
        return;
    case 10: case 11: case 12: case 13: case 14: case 15: case 16: case 17:
    case 18: case 19: case 20: case 21: case 22: case 23: case 24: case 25:
        b->kind = 11;
        b->type = code - 10;
        return;
    case 26:
        b->kind = 1;
        return;
    case 27: case 28: case 29: case 30: case 31:
    default:
        b->kind = 12;
        b->type = code - 27;
        return;
    }
}

void LoadJumpsOldFile(void) {
    char filename[] = "Misc/JumpsOld.all";

    if (IsStuntMode != 0 || (GameKind_80690fe6 != 4 && lbl_80171770[CourseId] == 0)) {
        return;
    }
    LoadFileAsync(filename, &courseEnvFileContents[9], &courseEnvFileInfo[9], LoadFileCallback);
}

void InitJumpQv(void) {
    u32* offsets;
    u32 geoOffset;
    u32 texOffset;

    PAD_STACK(0x10);

    if (IsStuntMode != 0 || (GameKind_80690fe6 != 4 && lbl_80171770[CourseId] == 0)) {
        return;
    }
    offsets = (u32*)courseEnvFileContents[9].addr + 1;
    geoOffset = *offsets++;
    texOffset = *offsets;
    JumpGeometryQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[9].addr + geoOffset);
    JumpGeometryQvStruct.sceneSizeBytes = texOffset - geoOffset;
    JumpGeometryQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[9].addr + texOffset);
    UnpackTexPalette(JumpGeometryQvStruct.texPalette);
    QvLoadMode = 3;
    if (QvInitDynamicNODVDLOAD(&JumpGeometryQvStruct) < 0) {
        OSPanic(__FILE__, 4365, "InitJumpQv: error loading Jump Geometry\n");
    }
    QvLoadMode = 0;
}

// Stripped: nothing calls it, only its message is left
static void StrippedInitBreakableGeoQv(void) {
    OSReport("InitBreakableGeoQv : error, cannot load BREAKABLE geo data (%d)\n");
}

void FreeJumpQv(void) {
    if (courseEnvFileContents[9].addr != NULL) {
        OSFreeToHeap(__OSCurrHeap, courseEnvFileContents[9].addr);
    }
    courseEnvFileContents[9].addr = NULL;
    if (IsStuntMode != 0 || (GameKind_80690fe6 != 4 && lbl_80171770[CourseId] == 0)) {
        return;
    }
    if (JumpGeometryQvStruct.setupDLListP != NULL) {
        OSFreeToHeap(__OSCurrHeap, JumpGeometryQvStruct.setupDLListP);
        JumpGeometryQvStruct.setupDLListP = NULL;
    }
    memset(&JumpGeometryQvStruct, 0, sizeof(QvStruct));
}

void AdvanceQvTexAnim(QvStruct* qv, s16 step) {
    Scene* scene = qv->scenePtr;
    s16 i;

    for (i = 0; i < scene->numObjects; i++) {
        u16 timer = ((GeomStruct*)scene->objectPtrArray[i])->texAnimTimer;
        ((GeomStruct*)scene->objectPtrArray[i])->texAnimTimer = (timer + step) % 57600;
    }
}

void BuildCourseOutBuoyGrid(void) {
    s32 i;
    s32 j;
    s32 k;
    s32 total;
    s32 count;
    f32 cellW;
    f32 cellL;
    f32 minX;
    f32 maxX;
    f32 minZ;
    f32 maxZ;

    AllCourseOutBuoysMinZ = 524287.0f;
    AllCourseOutBuoysMinX = 524287.0f;
    AllCourseOutBuoysMaxZ = -524288.0f;
    AllCourseOutBuoysMaxX = -524288.0f;
    for (k = 0; k < NumCourseOutBuoys; k++) {
        if (CourseOutBuoys[k].type != 5 && CourseOutBuoys[k].type != 4) {
            CourseOutBuoys[k].position.y = 0.0f;
        }
        if (CourseOutBuoys[k].position.x < AllCourseOutBuoysMinX) {
            AllCourseOutBuoysMinX = CourseOutBuoys[k].position.x;
        }
        if (CourseOutBuoys[k].position.x > AllCourseOutBuoysMaxX) {
            AllCourseOutBuoysMaxX = CourseOutBuoys[k].position.x;
        }
        if (CourseOutBuoys[k].position.z < AllCourseOutBuoysMinZ) {
            AllCourseOutBuoysMinZ = CourseOutBuoys[k].position.z;
        }
        if (CourseOutBuoys[k].position.z > AllCourseOutBuoysMaxZ) {
            AllCourseOutBuoysMaxZ = CourseOutBuoys[k].position.z;
        }
        CourseOutBuoys[k].aabbSize = CourseOutBuoyRadius;
        MTXTrans(CourseOutBuoys[k].mtx, CourseOutBuoys[k].position.x, CourseOutBuoys[k].position.y,
                 CourseOutBuoys[k].position.z);
        CourseOutBuoys[k].qv = NULL;
        CourseOutBuoys[k].objIdx = 0;
        switch (CourseOutBuoys[k].type) {
        case 2:
        case 3:
            CourseOutBuoys[k].field3_0x14 = 1;
            CourseOutBuoys[k].qv = &ObjectGeometryQvStruct;
            CourseOutBuoys[k].objIdx = 18;
            break;
        case 4:
            CourseOutBuoys[k].field3_0x14 = 1;
            break;
        case 1:
            CourseOutBuoys[k].field3_0x14 = 0;
            CourseOutBuoys[k].qv = &ObjectGeometryQvStruct;
            CourseOutBuoys[k].objIdx = 7;
            // no break in the original: it falls through and clears field3_0x14 again
        default:
            CourseOutBuoys[k].field3_0x14 = 0;
            break;
        }
    }

    AllCourseOutBuoysMinX -= CourseOutBuoyRadius;
    AllCourseOutBuoysMaxX += CourseOutBuoyRadius;
    AllCourseOutBuoysMinZ -= CourseOutBuoyRadius;
    AllCourseOutBuoysMaxZ += CourseOutBuoyRadius;
    AllCourseOutBuoysWidth = AllCourseOutBuoysMaxX - AllCourseOutBuoysMinX;
    AllCourseOutBuoysLength = AllCourseOutBuoysMaxZ - AllCourseOutBuoysMinZ;
    cellW = AllCourseOutBuoysWidth / COURSE_OUT_GRID_SIZE;
    cellL = AllCourseOutBuoysLength / COURSE_OUT_GRID_SIZE;

    total = 0;
    for (i = 0; i < COURSE_OUT_GRID_SIZE; i++) {
        minX = AllCourseOutBuoysMinX + cellW * i;
        maxX = minX + cellW;
        minX -= CourseOutBuoyRadius;
        maxX += CourseOutBuoyRadius;
        for (j = 0; j < COURSE_OUT_GRID_SIZE; j++) {
            minZ = AllCourseOutBuoysMinZ + cellL * j;
            maxZ = minZ + cellL;
            minZ -= CourseOutBuoyRadius;
            maxZ += CourseOutBuoyRadius;
            CourseOutBuoyGridStart[i][j] = total;
            count = 0;
            for (k = 0; k < NumCourseOutBuoys; k++) {
                if (total < COURSE_OUT_GRID_INDICES - 1 && CourseOutBuoys[k].position.x >= minX
                    && CourseOutBuoys[k].position.x <= maxX && CourseOutBuoys[k].position.z >= minZ
                    && CourseOutBuoys[k].position.z <= maxZ) {
                    CourseOutBuoyGridIndices[total++] = k;
                    count++;
                }
            }
            CourseOutBuoyGridCount[i][j] = count;
        }
    }
}

s32 GetCourseOutBuoyGridCell(u8** indices, f32 x, f32 z) {
    f32 fx = 4.0f * ((x - AllCourseOutBuoysMinX) / AllCourseOutBuoysWidth);
    f32 fz = 4.0f * ((z - AllCourseOutBuoysMinZ) / AllCourseOutBuoysLength);
    int cellX = (s32)fx;
    int cellZ = (s32)fz;

    if ((s32)fx < 0 || cellX >= COURSE_OUT_GRID_SIZE || cellZ < 0 || cellZ >= COURSE_OUT_GRID_SIZE) {
        return 0;
    }
    *indices = &CourseOutBuoyGridIndices[CourseOutBuoyGridStart[cellX][cellZ]];
    return CourseOutBuoyGridCount[cellX][cellZ];
}

s16 CheckPosIsOutOfCourse(f32 x, f32 z) {
    AABB2* aabb;

    if ((GameKind_80690fe6 == 5 || (GameKind_80690fe6 == 4 && CourseId == 0))
        && x * x + z * z <= 9565.0f * 9565.0f) {
        return 0;
    }
    for (aabb = CircuitInsideAreaAABBListPtr; aabb->minX != aabb->maxX; aabb++) {
        if (aabb->minX <= x && x <= aabb->maxX && aabb->minZ <= z && z <= aabb->maxZ) {
            return 0;
        }
    }
    return 1;
}

void FindAABBsContainingXZ(s16* first, s16* second, f32 x, f32 z) {
    s32 i;
    s32 found = 0;

    *second = -1;
    *first = -1;
    for (i = 0; SectionAABBListPtr[i].minX != SectionAABBListPtr[i].maxX; i++) {
        if (SectionAABBListPtr[i].minX <= x && x <= SectionAABBListPtr[i].maxX && SectionAABBListPtr[i].minZ <= z
            && z <= SectionAABBListPtr[i].maxZ) {
            if (found == 0) {
                *first = (s16)i;
                found = 1;
            } else {
                *second = (s16)i;
            }
        }
    }
}

s16 SmthAABBCheck_800c232c(f32 x, f32 z) {
    AABB2* aabb;

    for (aabb = MaybeIndoorAreaAABBListPtr; aabb->minX != aabb->maxX; aabb++) {
        if (aabb->minX <= x && x <= aabb->maxX && aabb->minZ <= z && z <= aabb->maxZ) {
            return 1;
        }
    }
    return 0;
}

s16 CheckPosIsInsideSlowdownDeformableObject(f32 x, f32 z) {
    AABB2* aabb;

    for (aabb = SlowdownDeformableObjectAABBListPtr; aabb->minX != aabb->maxX; aabb++) {
        if (aabb->minX <= x && x <= aabb->maxX && aabb->minZ <= z && z <= aabb->maxZ) {
            return 1;
        }
    }
    return 0;
}

void FreeJumps(void) {
    FreeJumpQv();
}
