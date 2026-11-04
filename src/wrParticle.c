#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/particle.h>

// The particle system slots. The particle types themselves are in wrParticleTypes.c.

#define MAX_PARTICLE_SYSTEMS 16

extern s16 TransitionStateMaybe;

void UnpackTexPalette(TEXPalettePtr pal);

// particle.tpl
static u8 EmbeddedParticleTexPalette[0x8520] ATTRIBUTE_ALIGN(32) = {
#include "assets/EmbeddedParticleTexPalette.inc"
};

static GXTexObj ParticleTexObjs[6];
static ParticleSystem ParticleSystems[MAX_PARTICLE_SYSTEMS];

u8 PSPosBufferIdx;
TEXPalettePtr ParticleTexPalette;

void InitParticleTextures(void) {
    s32 i;

    ParticleTexPalette = (TEXPalettePtr)EmbeddedParticleTexPalette;
    UnpackTexPalette(ParticleTexPalette);
    if (ParticleTexPalette->numDescriptors < 6) {
        OSPanic(__FILE__, 77, "particle.tpl doesn't contain enough textures!\n");
    }
    for (i = 0; i < 6; i++) {
        TEXGetGXTexObjFromPalette(ParticleTexPalette, &ParticleTexObjs[i], i);
    }
}

void PSLoadTexObj(GXTexMapID map, s32 idx) {
    GXLoadTexObj(&ParticleTexObjs[idx], map);
}

void PSFreeIfFinished(ParticleSystem* ps) {
    if (ps->numDead >= ps->desc.maxParticles) {
        OSFree(ps->particles);
        OSFree(ps->posBufs[0]);
        OSFree(ps->posBufs[1]);
        OSFree(ps->colorBufs[0]);
        OSFree(ps->colorBufs[1]);
        ps->active = 0;
    }
}

ParticleSystem* PSCreate(PSDescriptor* desc, Vec* pos, Vec* params) {
    s32 i;
    s32 j;
    s32 size;
    ParticleSystem* ps;

    for (i = 0; i < MAX_PARTICLE_SYSTEMS; i++) {
        if (ParticleSystems[i].active == 0) {
            break;
        }
    }
    if (i >= MAX_PARTICLE_SYSTEMS) {
        return NULL;
    }

    ParticleSystems[i].pos = *pos;
    ParticleSystems[i].params = *params;
    ParticleSystems[i].active = 1;
    ParticleSystems[i].desc = *desc;
    ParticleSystems[i].numDead = 0;
    ParticleSystems[i].drawFraction = 1.0f;
    ParticleSystems[i].numToDraw = ParticleSystems[i].desc.maxParticles;

    ParticleSystems[i].particles = OSAlloc(ParticleSystems[i].desc.maxParticles * sizeof(PSParticle));
    // TODO: the only place for this assignment that gives the original's registers
    ps = &ParticleSystems[i];
    if (ParticleSystems[i].particles == NULL) {
        OSPanic(__FILE__, 140, "PSCreate(): Can't allocate memory for particle (particle)");
    }
    memset(ParticleSystems[i].particles, 0, ParticleSystems[i].desc.maxParticles * sizeof(PSParticle));

    size = 2 * sizeof(Vec) * ParticleSystems[i].desc.maxParticles;
    ParticleSystems[i].posBufs[0] = OSAlloc(size);
    if (ParticleSystems[i].posBufs[0] == NULL) {
        OSPanic(__FILE__, 148, "PSCreate(): Can't allocate memory for particle (position 0)");
    }
    ParticleSystems[i].posBufs[1] = OSAlloc(size);
    if (ParticleSystems[i].posBufs[1] == NULL) {
        OSPanic(__FILE__, 152, "PSCreate(): Can't allocate memory for particle (position 1)");
    }

    size = ParticleSystems[i].desc.maxParticles * sizeof(GXColor);
    ParticleSystems[i].colorBufs[0] = OSAlloc(size);
    if (ParticleSystems[i].colorBufs[0] == NULL) {
        OSPanic(__FILE__, 159, "PSCreate(): Can't allocate memory for particle (color 0)");
    }
    ParticleSystems[i].colorBufs[1] = OSAlloc(size);
    if (ParticleSystems[i].colorBufs[1] == NULL) {
        OSPanic(__FILE__, 163, "PSCreate(): Can't allocate memory for particle (color 1)");
    }

    for (j = 0; j < ps->desc.maxParticles; j++) {
        ps->particles[j].vtxIdx = j * 2;
        ps->particles[j].idx = j;
    }
    if (ps->desc.initCb != NULL) {
        ps->desc.initCb(ps);
    }
    return ps;
}

void UpdateParticleSystems(void) {
    s32 i;

    if (TransitionStateMaybe == -1) {
        PSPosBufferIdx ^= 1;
    }
    for (i = 0; i < MAX_PARTICLE_SYSTEMS; i++) {
        if (ParticleSystems[i].active != 0) {
            ParticleSystems[i].desc.updateCb1(&ParticleSystems[i]);
            ParticleSystems[i].desc.updateCb2(&ParticleSystems[i]);
        }
    }
}

void DrawParticleSystems(void) {
    s32 i;

    for (i = 0; i < MAX_PARTICLE_SYSTEMS; i++) {
        if (ParticleSystems[i].active != 0) {
            ParticleSystems[i].numToDraw = 0.5f + ParticleSystems[i].drawFraction * ParticleSystems[i].desc.maxParticles;
            if (ParticleSystems[i].numToDraw != 0) {
                ParticleSystems[i].desc.drawCb(&ParticleSystems[i]);
            }
        }
    }
}

void FreeAllParticleSystems(void) {
    s32 i;

    for (i = 0; i < MAX_PARTICLE_SYSTEMS; i++) {
        if (ParticleSystems[i].active != 0) {
            OSFree(ParticleSystems[i].particles);
            OSFree(ParticleSystems[i].posBufs[0]);
            OSFree(ParticleSystems[i].posBufs[1]);
            OSFree(ParticleSystems[i].colorBufs[0]);
            OSFree(ParticleSystems[i].colorBufs[1]);
            ParticleSystems[i].active = 0;
        }
    }
}
