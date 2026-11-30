#ifndef WR_PARTICLE_H
#define WR_PARTICLE_H

#include <dolphin.h>

// Written by hand from Ghidra's ParticleSystem, PSParticle and PSDescriptor: PSCreate copies the
// descriptor with one struct copy, so the first 0x18 bytes of ParticleSystem are a nested PSDescriptor.

typedef struct ParticleSystem ParticleSystem;

typedef struct PSDescriptor {
    void (*initCb)(ParticleSystem*); // 0x0: called by PSCreate after setup, may be NULL
    void (*updateCb1)(ParticleSystem*); // 0x4: called every frame by UpdateParticleSystems
    void (*updateCb2)(ParticleSystem*); // 0x8: called every frame right after updateCb1
    s32 unkC; // 0xC: 1 in every descriptor
    s32 maxParticles; // 0x10: the particle buffers are allocated for this many
    void (*drawCb)(ParticleSystem*); // 0x14: called by DrawParticleSystems when numToDraw != 0
} PSDescriptor;

// Every particle owns 2 consecutive Vecs of posBufs. The meaning of velocity, unk10, unk19 and unk1A
// depends on the particle type (see wrParticleTypes.c).
typedef struct PSParticle {
    u16 vtxIdx; // 0x0: index into ParticleSystem.posBufs
    u16 idx; // 0x2
    Vec velocity; // 0x4
    s32 unk10; // 0x10
    f32 size; // 0x14
    s8 alive; // 0x18
    s8 unk19; // 0x19
    s8 unk1A; // 0x1A
    u8 unk1B[0x1C - 0x1B];
    u8 unk1C; // 0x1C
    u8 unk20[0x28 - 0x20];
} PSParticle;

struct ParticleSystem {
    PSDescriptor desc; // 0x0
    Vec pos; // 0x18
    Vec params; // 0x24: 3rd PSCreate parameter, meaning depends on the descriptor
    u8 unk30[0x34 - 0x30];
    s32 active; // 0x34
    f32 drawFraction; // 0x38: numToDraw = drawFraction * maxParticles, rounded
    s32 numToDraw; // 0x3C
    s32 numDead; // 0x40
    Vec* posBufs[2]; // 0x44: maxParticles * 0x18 bytes each, the current one is posBufs[PSPosBufferIdx]
    GXColor* colorBufs[2]; // 0x4C: maxParticles * 4 bytes each, same indexing as posBufs
    PSParticle* particles; // 0x54
    u8 unk58[0x68 - 0x58];
};

// Fails to compile (negative array size) when the size is wrong
typedef char ParticleSystemSizeCheck[sizeof(ParticleSystem) == 0x68 ? 1 : -1];
typedef char PSParticleSizeCheck[sizeof(PSParticle) == 0x28 ? 1 : -1];

extern u8 PSPosBufferIdx;
extern PSDescriptor* PSDescriptorsByType[]; // indexed by particle type: 1 rain, 2 snow, 3 tumbling, 4 sparkle, 5 splash, 6 fireworks

void InitParticleTextures(void);
void PSLoadTexObj(GXTexMapID map, s32 idx);
void PSFreeIfFinished(ParticleSystem* ps);
ParticleSystem* PSCreate(PSDescriptor* desc, Vec* pos, Vec* params);
void UpdateParticleSystems(void);
void DrawParticleSystems(void);
void FreeAllParticleSystems(void);

#endif // WR_PARTICLE_H
