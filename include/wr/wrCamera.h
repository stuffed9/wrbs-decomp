#ifndef WR_WRCAMERA_H
#define WR_WRCAMERA_H

// Functions of wrCamera.c.

#include <dolphin.h>
#include <wr/camera.h>

typedef struct Camera Camera;
typedef struct Vec2 Vec2;

void ResetCameraProximities(void);
void InitCameras(void);
void UpdateCameras(void);
void UpdateCameraImpactWobble(s32 player);
void UpdateCameraInputAndTargets(void);
void UpdateCameraFollowJetSki(s32 player);
void GetFallenCamBehindDirMaybe(s32 player, Vec2* out);
s16 FindNearestBuoy(f32 x, f32 z);
void CopyCamPosToCamera(s32 player);
void CameraUpdateForwardAndUp(Camera* cam);
void BuildCameraViewAndProjMtx(s32 player);
s32 UpdateRacerCatchingUpWarning(s32 player);

extern Camera Cameras[4];

#endif // WR_WRCAMERA_H
