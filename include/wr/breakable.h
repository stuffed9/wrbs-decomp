#ifndef WR_BREAKABLE_H
#define WR_BREAKABLE_H

#include <dolphin.h>

typedef struct QvStruct QvStruct;
typedef struct WorldOBB WorldOBB;

// Wooden fences, boxes... and stunt mode rings
typedef struct Breakable {
    Vec position; // 0x0: current position, collision checks use this
    f32 angle1; // 0xC: degrees
    f32 angle2; // 0x10: degrees
    f32 angle3; // 0x14: degrees
    Vec velocity; // 0x18: or maybe acceleration
    Vec targetPosition; // 0x24: the object slowly approaches this position
    Quaternion quat; // 0x30
    f32 sphereRadius; // 0x40
    f32 float_0x44; // 0x44
    f32 angleDeg_0x48; // 0x48: degrees
    s16 kind; // 0x4C: 1 jump, 2-7, 9-11 misc objects, 8 ring, 12 breakable
    s16 type; // 0x4E: index into BreakableDefinitions, ::StuntRingType for rings
    s16 field12_0x50; // 0x50
    s16 enum_0x52; // 0x52: if 1, the object floats and slowly approaches targetPosition
    s16 field14_0x54; // 0x54
    s16 counter_0x56; // 0x56
    s16 sizeOf0x60; // 0x58
    s16 field17_0x5a; // 0x5A
    s16 turboRingCooldown; // 0x5C: non-stunt rings: frames until the ring can give turbo again
    u8 unk5E[2]; // 0x5E
    WorldOBB* arr_0x60; // 0x60
    Mtx matrix; // 0x64: used for drawing
    QvStruct* qv; // 0x94
    s16 objIdx; // 0x98
    u16 ringCollectedMask; // 0x9A: rings: bit N is set when human player N went through it
    s16 ringIdx; // 0x9C: rings: order in the course
    s16 code; // 0x9E: the LayoutObjectRecord code, decoded by DecodeObjectCode
} Breakable;

typedef struct BreakableDefinition {
    f32 unk0;
    f32 unk4;
    f32 unk8;
    f32 unkC;
    s16 unk10;
    s16 unk12;
    s16 enum_0x14;
    s16 unk16;
    s16 numFragments; // 0x18
    s16 splashSize;   // 0x1A
    Vec* fragmentPos; // 0x1C
    char* name;       // 0x20
    u32 breakSfx;     // 0x24: low 16 bits: sfx id, bits 30 and 31: flags, 0xFFFFFFFF = none
    u32 hitSfx;       // 0x28: same, when the object is hit but does not break
} BreakableDefinition;

extern s16 MaxBreakableType;
extern BreakableDefinition BreakableDefinitions[];

#endif // WR_BREAKABLE_H
