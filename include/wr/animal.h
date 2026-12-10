#ifndef WR_ANIMAL_H
#define WR_ANIMAL_H

// Field names come from Ghidra; a Maybe in a name means that it is not certain.

#include <dolphin.h>

typedef struct AnimData AnimData;
typedef struct WorldOBB WorldOBB;
typedef struct AnimalPrism AnimalPrism;

// Ghidra has a pointer to this union, but the definition holds the pointer itself
typedef union AnimalCollisionShape {
    WorldOBB* obbs; // collisionType 1
    AnimalPrism* prisms; // collisionType 5
} AnimalCollisionShape;

typedef struct AnimalDefinition {
    char name[10]; // 0x0
    s16 numMtxs_0xa; // 0xA
    s16 field2_0xc; // 0xC
    s16 field3_0xe; // 0xE
    s16 numAnims; // 0x10
    u8 unk12[2]; // 0x12
    char** animNames; // 0x14, numAnims names
    AnimData** anims; // 0x18
    s16 collisionType; // 0x1C, 1 = OBBs, 5 = prisms
    s16 field10_0x1e; // 0x1E
    s16 numPrisms; // 0x20, the number of OBBs or prisms
    u8 unk22[2]; // 0x22
    AnimalCollisionShape collisionShapes; // 0x24
    f32 turnRate; // 0x28
    f32 arrivalRadius; // 0x2C
    s16 field17_0x30; // 0x30
    u8 minLap; // 0x32
    u8 unk33; // 0x33
    u32 impactSfx; // 0x34
} AnimalDefinition;

// From Ghidra (INVALID renamed to ANIMAL_INVALID)
typedef enum AnimalType {
    ANIMAL_INVALID = -1,
    TUT_DOLPHIN = 0,
    DOLPHIN = 1,
    ORCA = 2,
    YELLOW_HELICOPTER = 3, // Also serves as ghost
    PENGUIN = 4,
    DUCK = 5,
    SEAGULL = 6,
    ORANGE_FISH = 7,
    YELLOW_FISH = 8,
    BLUE_YELLOW_FISH = 9,
    TROUT = 10, // Aspen Lake
    BLACK_BEAR = 12,
    MANTA_RAY = 13,
    LAKE_FALLING_TREE = 14, // Tree that falls in Aspen Lake, stormy
    ICEBERG_HARD = 18, // In Artic Bay, first one that falls on hard difficulty
    ICEBERG_HARD_2 = 19, // In Artic Bay, second one that falls on hard difficulty
    ISLAND_RAMP = 21, // They float
    HARBOR_RAMP = 22, // They float
    EAGLE = 24,
    LAKE_BOAT = 25, // doesn't scale
    LED_SIGN_RIGHT = 26,
    WOOD_SIGN_RIGHT = 28,
    WOOD_SIGN_LEFT = 29,
    HARBOR_BARGE = 33,
    POLAR_BEAR = 34,
    BAMBOO_SIGN_LEFT = 36,
    BAMBOO_SIGN_RIGHT = 37,
    HARBOR_BOAT = 38,
    HARBOR_SHIP = 39,
    TURTLE = 40,
    HARBOR_FALLING_CRATE = 41,
    BLUE_HELICOPTER = 42,
    CAR = 43,
    LAGOON_SAILBOAT = 44, // doesn't scale
    LAGOON_BOAT = 45, // Lost Temple Lagoon; doesn't scale
    SMALL_CANOE = 46, // Lost Temple Lagoon; doesn't scale
    LONG_CANOE = 47, // Lost Temple Lagoon; doesn't scale
    FOLLOWER_TROUT = 48, // Aspen Lake; they follow you around
    RED_TRUCK = 49,
    LED_LONG_SIGN_LEFT = 51,
    ELEPHANT_ANIMATED = 52, // Lost Temple Lagoon, stunt mode
    SLIDING_PENGUIN = 53,
    PIGEON = 54,
    HARBOR_MOVING_BOAT = 55, // Boat that moves onto the racing line in Ocean City Harbor
    BLUE_TRUCK = 56,
    METAL_SIGN_RIGHT = 58,
    SHARK = 59,
    SWORDFISH = 60,
    RED_HELICOPTER = 61,
    ELEPHANT = 62,
    ICEBERG_NORMAL = 67, // Artic Bay, race, normal
    ICEBERG_HARD_STORMY_2 = 70, // Artic Bay, race, hard, stormy, lap 2
    ICEBERG_HARD_STORMY_1 = 71, // Artic Bay, race, hard, stormy, lap 1
    CYLINDER_SIGN_RIGHT = 73, // Southern Island, expert
    SHEEP = 78 // Strongwater Keep
} AnimalType;

// An entry of a course's animal list: where an animal of a type spawns, or a point of its path
typedef struct AnimalBuoy {
    s16 type; // 0x0, ::AnimalType
    s16 animIdx; // 0x2, -2 = teleport here
    s16 count; // 0x4
    s16 nextBuoyIdx; // 0x6
    Vec initPosition; // 0x8
    f32 initYAngle; // 0x14
    f32 speed; // 0x18
    f32 triggerRadius; // 0x1C
} AnimalBuoy;

typedef struct AnimalPrism {
    Vec point; // 0x0
    Vec normal; // 0xC
    Vec edge1; // 0x18
    Vec edge2; // 0x24
    Vec edge3; // 0x30
    f32 edge3Dist; // 0x3C
    u32 surface; // 0x40
} AnimalPrism;

typedef struct AnimalStruct {
    s16 type; // 0x0, ::AnimalType
    s16 floatMode; // 0x2
    Vec position; // 0x4
    f32 pitch; // 0x10
    f32 yaw; // 0x14
    f32 roll; // 0x18
    Vec velocity; // 0x1C
    Vec forwardMaybe; // 0x28
    Vec upMaybe; // 0x34
    f32 scale; // 0x40
    f32 targetSpeed; // 0x44
    Vec samplePoint1; // 0x48
    Vec samplePoint2; // 0x54
    Vec samplePoint3; // 0x60
    f32 samplePoint1VelY; // 0x6C
    f32 samplePoint2VelY; // 0x70
    f32 samplePoint3VelY; // 0x74
    s16 state; // 0x78
    s16 stateTimer; // 0x7A
    f32 velY; // 0x7C
    f32 field20_0x80; // 0x80
    f32 field21_0x84; // 0x84
    f32 field22_0x88; // 0x88
    f32 triggerRadius; // 0x8C
    Vec targetOffsetMaybe; // 0x90
    s16 animIdx; // 0x9C
    s16 animFrame; // 0x9E
    s16 field27_0xa0; // 0xA0
    s16 curBuoyIdx; // 0xA2
    s16 nextBuoyIdx; // 0xA4
    s16 field30_0xa6; // 0xA6
    s16 field31_0xa8; // 0xA8
    s16 field32_0xaa; // 0xAA
    s16 animChangeStateMaybe; // 0xAC
    s16 numParts; // 0xAE
    s16 visibilityPerPlayer[4]; // 0xB0
    void (*updateFunc)(s32); // 0xB8
    void (*cullAndMatricesFunc)(s32); // 0xBC
    Mtx* mtxs[4]; // 0xC0
    Mtx* reflectionMtxs[4]; // 0xD0
    u8 reflectLODmode; // 0xE0
    u8 minLap; // 0xE1
    s16 collisionType; // 0xE2
    WorldOBB* obbList; // 0xE4
    s16 obbOutIdx; // 0xE8
    s16 numOBBs; // 0xEA
    AnimalPrism* prismList; // 0xEC
    s16 prismOutIdx; // 0xF0
    s16 numPrisms; // 0xF2
    s16 sphereRadius; // 0xF4
    s16 splashFrame; // 0xF6
    Mtx mtx; // 0xF8
} AnimalStruct;

// Fails to compile (negative array size) when the size is wrong
typedef char AnimalDefinitionSizeCheck[sizeof(AnimalDefinition) == 0x38 ? 1 : -1];

#endif // WR_ANIMAL_H
