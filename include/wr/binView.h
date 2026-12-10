#ifndef WR_BINVIEW_H
#define WR_BINVIEW_H

// Functions of binView.c.

#include <dolphin.h>

typedef struct AnimatedMaterial AnimatedMaterial;
typedef struct FrustumPlanes FrustumPlanes;
typedef struct Material Material;
typedef struct QvStruct QvStruct;
typedef struct Scene Scene;

void SetFogTypeOnly(GXFogType type);
s32 loadBinScene(char* filename, Scene* scene, s32 bufSize);
void PrepareSceneObjectsMaybe(Scene* scene);
s32 BinViewInitDynamic(void* unused, char* filename, QvStruct* qv);
void SetStaticMaterialTextures(Material* mat);
void SetAnimatedMaterialTextures(AnimatedMaterial* mat, u16 time);
void GetFrustumPlanes(f32 fov, f32 aspect, f32 nearZ, f32 farZ, FrustumPlanes* out, Vec* camPos, Vec* camForward, Vec* camUp);
s32 BinViewMakeObjSetupDL(QvStruct* qv, s32 size);
s32 GetSizeOfSetupDLListP(QvStruct* qv);

extern s32 JetSkiNoProjectedOverlay;
extern s16 lbl_80691334; // set by wrCourse
extern s32 lbl_80691338; // only written
extern Scene* CurScenePtr;

#endif // WR_BINVIEW_H
