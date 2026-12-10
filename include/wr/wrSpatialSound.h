#ifndef WR_WRSPATIALSOUND_H
#define WR_WRSPATIALSOUND_H

// Functions of wrSpatialSound.c.

#include <dolphin.h>

typedef struct Camera Camera;
typedef struct SoundInstance SoundInstance;

void InitSpatialSoundData(void);
void InitCourseSoundInstances(s32 courseId);
void SoundStackPushAtPosition(f32 maxDist, f32 minDist, f32* emitterX, f32* emitterZ, f32* offsetX, f32* offsetZ, u16 sfxId, u32 flags);
void UpdateSoundSpatialization(SoundInstance* inst, Camera* listener, f32* delta, f32 distSq, f32 fade);
void UpdatePositionalSounds(Camera* players);
void StopLoopingPositionalSounds(void);
void StopAndClearSoundInstances(void);

extern u8 SoundVolumeCurve[128 + 4];

#endif // WR_WRSPATIALSOUND_H
