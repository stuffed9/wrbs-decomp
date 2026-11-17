#ifndef WR_WAVEPATCH_H
#define WR_WAVEPATCH_H

// Written by hand from Ghidra's WavePatch.

#include <dolphin.h>

typedef struct WavePatch WavePatch;

// Adaptive mesh that draws the sea around a jetski
struct WavePatch {
    f32 gridCenterX; // 0x0
    f32 gridCenterZ; // 0x4
    f32 projCenterX; // 0x8
    f32 projCenterZ; // 0xC
    s32 charaX_64; // 0x10: jet ski position X rounded to nearest 64
    s32 charaZ_64; // 0x14: jet ski position Z rounded to nearest 64
    s32 gridDim; // 0x18: 48 for 1 or 2 players; 24 for 3 or 4 players
    s32 numVerts; // 0x1C
    s32 minX; // 0x20
    s32 maxX; // 0x24
    s32 minZ; // 0x28
    s32 maxZ; // 0x2C
    Vec* vertsCur; // 0x30
    Vec* nbtCur; // 0x34: array of normal, binormal, tangent
    f32* tex0Cur; // 0x38: (s, t) per vertex
    f32* tex1Cur; // 0x3C: (s, t) per vertex
    Vec* vertsBuf[2]; // 0x40
    Vec* nbtBuf[2]; // 0x48: array of normal, binormal, tangent
    f32* texBuf[2][2]; // 0x50: [buffer][tex0, tex1]
    u32* colorsCur; // 0x60: RGBA8
    u32* colorsBuf[2]; // 0x64
};

// Fails to compile (negative array size) when the size is wrong
typedef char WavePatchSizeCheck[sizeof(WavePatch) == 0x6C ? 1 : -1];

// One row of the circular footprint of a wave patch: columns [start, start + width) are inside the disc
typedef struct WavePatchRowSpan {
    s32 start; // 0x0
    s32 width; // 0x4
} WavePatchRowSpan;

#endif // WR_WAVEPATCH_H
