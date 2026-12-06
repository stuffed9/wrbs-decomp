#include <dolphin.h>
#include <math.h>
#include <string.h>
#include <placeholder.h>
#include <wr/course.h>
#include <wr/coursefiles.h>
#include <wr/filecontents.h>
#include <wr/quickview.h>
#include <wr/binView.h>
#include <wr/editMesh.h>
#include <wr/wrCourse.h>

// The course: loads its scenes from the .env file, sorts their objects into a grid of cells and their submeshes
// into draw passes, draws the visible ones, and draws the scenes' sprites.

extern s16 KeepCourseDataLoadedMaybe;
extern s16 CourseId;
extern s16 IsStuntMode;
extern s16 PlayerWindowToRender;
extern s16 IsDrawingReflection;
extern s32 CurFogType;
extern s16 lbl_80691334;
extern FileContents courseEnvFileContents[];
extern QvStruct DeformableGeometryQvStruct;
extern QvStruct BuoyGeometryQvStruct;
extern QvStruct BreakableGeometryQvStruct;
extern QvStruct ObjectGeometryQvStruct;
extern QvStruct JumpGeometryQvStruct;
extern QvStruct StuntGeometryQvStruct;
extern Scene* CurScenePtr;
extern TEXPalettePtr CurTexPalette;
extern Camera Cameras[];
extern Mtx CurViewMtx;
extern Mtx lbl_8039E200;
extern Mtx WorldYToHeightRampTexMtx_Bias5;
extern Mtx WorldXZToWavePatchUVTexMtx;
extern GXColor WhiteColor;

#include "wrCourseData.h"

QvStruct CourseSceneQvStruct[2];

// Globals are laid out in reverse declaration order.
f32 CourseCenterZ;
f32 CourseCenterXZ;
s32 lbl_806916BC; // fabricated: nothing uses these 4 bytes
ObjPassRanges* CourseObjPassRanges[2];
s16* CourseSpatialGrid[2];
s16* CourseObjIndexMap[2];
SpriteList* SpriteLists[2];
GXTexObj* SpriteTexObjs[2];
s32 MaxDrawnSubMeshes;

// The draw pass of a material, as the bits of its flags. A kind other than 0 or 1 keeps the old value of `pass`.
#define GET_MATERIAL_PASS(pass, idx)                                                      if ((idx) < 0) {                                                                          pass = 0;                                                                         } else {                                                                                  Material* mat = scene->materialArray[idx];                                            s32 kind = MATERIAL_KIND(mat->header);                                                                                                                                      if (kind == 0) {                                                                          pass = mat->flags & 0x3000000;                                                    } else if (kind == 1) {                                                                   pass = ((AnimatedMaterial*)mat)->flags & 0x3000000;                               }                                                                                 }

// TODO: 4 lines left (10 unmasked). At the end of the k loop the original reloads the spilled k into r3 and
// compares before the pointer update; ours reloads into r0 and the scheduler moves it. Moving `s32 k` among the
// counters, `++k`, `k <= 1`, `k != 2`, `u32 k`, an if/else for QvLoadMode didn't help, nor did `int k`, a
// do/while, `scene = ...` before `QvLoadMode = 0` or rewrite_search. mwcc_whatif finds no decision to reverse: the
// compare's reload is a spill-code register with no neighbours in the second colouring round, so it gets r0; for
// r3 the original had a value live beside it that took r0, which nothing in this code is.
// The stack objects line up with the 0x48 bytes of padding, which nothing explains. The gap is where named locals
// declared between k and the last `tmp` would go; GET_MATERIAL_PASS as an inline returning the pass keeps the code
// but puts its three result temps below the `tmp`s, where the original has none.
// Spill code gives each instruction its own reload temp (SpillCode_InsertGPRSpillCode): the k++ reload is in r3
// only because an addi's source can't be r0. So the compare's reload was used by an instruction that excludes r0,
// or something in r0 lived beside it, used only by an instruction the peephole deletes after colouring.
// mwcc_sched: registers only. print_probe: none of 3091 dead reads helps.
// Also no help: cellX/cellZ declared at the top, `if (k != 0)`, `2 > k`, `cellZ * 32` (ledger).
// It is a dead carry-writing instruction after all (register-allocation.md): a print at the end of the k loop's
// body (after the i loop) of a scene count shifted right, like `DEBUG_PRINT("%d", scene->numObjects / 2);`,
// matches (0 masked). The first scheduling run puts the dead srawi last in the block, after the compare, so the
// lhz of numObjects lives in r0 across the k reload, and the peephole then deletes both. Also 0: numMaterials or
// numTextureRefs, `/ 1024`, `>> 1`, `* 16 / 1024`, `(0x800 + scene->numObjects * 34) / 1024`, `k / 2`; not:
// `k >> 1`, the s16 pass totals, `sizeof` (unsigned) in the expression, `(n + 1) / 2`, a non-power-of-two divisor
// (25, its constant loads stay), or the print at another place in the loop. Not kept: nothing found calls for such
// a value (variants/wrCourse/InitCourseNST.py).
// Also no change (2026-12-07): nested empty checks at the end of the k loop, like
// `if (scene->numObjects / 2 == 0) { if (CourseId == 0) {} }`.
void InitCourseNST(u8 course) {
    CourseEnvHeader* header;
    u32* offsets;
    Scene* scene;
    u32 courseSceneOffset;
    u32 reflectionSceneOffset;
    u32 texPaletteOffset;
    u32 deformableSceneOffset;
    u32 deformableTexPaletteOffset;
    u32 buoySceneOffset;
    u32 buoyTexPaletteOffset;
    u32 breakableSceneOffset;
    u32 breakableTexPaletteOffset;
    u32 objectSceneOffset;
    u32 objectTexPaletteOffset;
    u32 buoySceneSize;
    u32 breakableSceneSize;
    u32 objectSceneSize;
    u32 stuntSceneOffset;
    u32 stuntTexPaletteOffset;
    u32 stuntSceneSize;
    u32 jumpSceneOffset;
    u32 jumpTexPaletteOffset;
    u32 jumpSceneSize;
    s32 k;
    s32 m;
    s32 i;
    s32 j;
    s32 l;
    GeomStruct* obj;

    s32 passA;
    s32 passB;
    s32 pass;
    PAD_STACK(0x48);

    if (KeepCourseDataLoadedMaybe == 1 || course > 9) {
        return;
    }
    CourseCenterXZ = CourseCenters[CourseId].x;
    CourseCenterZ = CourseCenters[CourseId].y;
    CourseSpatialGrid[0] = CourseSpatialGrid[1] = NULL;
    CourseObjPassRanges[0] = CourseObjPassRanges[1] = NULL;
    CourseObjIndexMap[0] = CourseObjIndexMap[1] = NULL;

    header = courseEnvFileContents[0].addr;
    offsets = &header->courseSceneOffset;
    courseSceneOffset = *offsets++;
    reflectionSceneOffset = *offsets++;
    texPaletteOffset = *offsets++;
    offsets++;
    deformableSceneOffset = *offsets++;
    deformableTexPaletteOffset = *offsets++;
    buoySceneOffset = *offsets++;
    buoyTexPaletteOffset = *offsets++;
    breakableSceneOffset = *offsets++;
    breakableTexPaletteOffset = *offsets++;
    objectSceneOffset = *offsets++;
    objectTexPaletteOffset = *offsets;
    if (IsStuntMode != 0) {
        jumpSceneOffset = *++offsets;
        jumpTexPaletteOffset = *++offsets;
        stuntSceneOffset = *++offsets;
        stuntTexPaletteOffset = *++offsets;
        jumpSceneSize = jumpTexPaletteOffset - jumpSceneOffset;
        stuntSceneSize = stuntTexPaletteOffset - stuntSceneOffset;
    }

    CourseSceneQvStruct[0].scenePtr = (Scene*)((u8*)header + courseSceneOffset);
    CourseSceneQvStruct[0].sceneSizeBytes = reflectionSceneOffset - courseSceneOffset;
    CourseSceneQvStruct[1].scenePtr = (Scene*)((u8*)header + reflectionSceneOffset);
    CourseSceneQvStruct[1].sceneSizeBytes = texPaletteOffset - reflectionSceneOffset;
    CourseSceneQvStruct[1].texPalette = (TEXPalettePtr)((u8*)header + texPaletteOffset);
    CourseSceneQvStruct[0].texPalette = (TEXPalettePtr)((u8*)header + texPaletteOffset);
    buoySceneSize = buoyTexPaletteOffset - buoySceneOffset;
    breakableSceneSize = breakableTexPaletteOffset - breakableSceneOffset;
    objectSceneSize = objectTexPaletteOffset - objectSceneOffset;
    UnpackTexPalette(CourseSceneQvStruct[0].texPalette);

    DeformableGeometryQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[0].addr + deformableSceneOffset);
    DeformableGeometryQvStruct.sceneSizeBytes = deformableTexPaletteOffset - deformableSceneOffset;
    DeformableGeometryQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[0].addr + deformableTexPaletteOffset);
    UnpackTexPalette(DeformableGeometryQvStruct.texPalette);
    if (QvInitDynamicNODVDLOAD(&DeformableGeometryQvStruct) < 0) {
        OSPanic(__FILE__, 245, "InitCourseNST: error loading Deformable Geometry\n");
    }

    BuoyGeometryQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[0].addr + buoySceneOffset);
    BuoyGeometryQvStruct.sceneSizeBytes = buoySceneSize;
    BuoyGeometryQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[0].addr + buoyTexPaletteOffset);
    UnpackTexPalette(BuoyGeometryQvStruct.texPalette);

    BreakableGeometryQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[0].addr + breakableSceneOffset);
    BreakableGeometryQvStruct.sceneSizeBytes = breakableSceneSize;
    BreakableGeometryQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[0].addr + breakableTexPaletteOffset);
    UnpackTexPalette(BreakableGeometryQvStruct.texPalette);

    ObjectGeometryQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[0].addr + objectSceneOffset);
    ObjectGeometryQvStruct.sceneSizeBytes = objectSceneSize;
    ObjectGeometryQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[0].addr + objectTexPaletteOffset);
    UnpackTexPalette(ObjectGeometryQvStruct.texPalette);

    QvLoadMode = QV_MODE_TWO_SETUP_DLS;
    if (QvInitDynamicNODVDLOAD(&BuoyGeometryQvStruct) < 0) {
        OSPanic(__FILE__, 274, "InitCourseNST: error loading Buoy Geometry\n");
    }
    if (QvInitDynamicNODVDLOAD(&BreakableGeometryQvStruct) < 0) {
        OSPanic(__FILE__, 278, "InitCourseNST: error loading Breakable Geometry\n");
    }
    if (QvInitDynamicNODVDLOAD(&ObjectGeometryQvStruct) < 0) {
        OSPanic(__FILE__, 282, "InitCourseNST: error loading Object Geometry\n");
    }

    if (IsStuntMode != 0) {
        JumpGeometryQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[0].addr + jumpSceneOffset);
        JumpGeometryQvStruct.sceneSizeBytes = jumpSceneSize;
        JumpGeometryQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[0].addr + jumpTexPaletteOffset);
        UnpackTexPalette(JumpGeometryQvStruct.texPalette);
        if (QvInitDynamicNODVDLOAD(&JumpGeometryQvStruct) < 0) {
            OSPanic(__FILE__, 295, "InitCourseNST: error loading Jump Geometry\n");
        }

        StuntGeometryQvStruct.scenePtr = (Scene*)((u8*)courseEnvFileContents[0].addr + stuntSceneOffset);
        StuntGeometryQvStruct.sceneSizeBytes = stuntSceneSize;
        StuntGeometryQvStruct.texPalette = (TEXPalettePtr)((u8*)courseEnvFileContents[0].addr + stuntTexPaletteOffset);
        UnpackTexPalette(StuntGeometryQvStruct.texPalette);
        if (QvInitDynamicNODVDLOAD(&StuntGeometryQvStruct) < 0) {
            OSPanic(__FILE__, 306, "InitCourseNST: error loading Stunt Geometry\n");
        }
    }

    QvLoadMode = 0;
    for (k = 0; k < 2; k++) {
        QvLoadMode = k == 0 ? QV_MODE_FIXED_TEXGENS : QV_MODE_WATER_CLIP;
        if (QvInitDynamicNODVDLOAD(&CourseSceneQvStruct[k]) < 0) {
            OSPanic(__FILE__, 375, "InitCourseNST: error loading course data\n");
        }
        if (k == 1) {
            s32 i;
            s32 j;
            char* names0;
            char* names1;
            char* name1;

            // The reflection scene's texture refs become indices into the course scene's, by name.
            for (i = CourseSceneQvStruct[0].sceneSizeBytes - 0x20; i > 0; i--) {
                names0 = (char*)CourseSceneQvStruct[0].scenePtr + i;
                if (strncmp(names0, "TEX_NAME_LIST", 13) == 0) {
                    break;
                }
            }
            for (j = CourseSceneQvStruct[1].sceneSizeBytes - 0x20; j > 0; j--) {
                names1 = (char*)CourseSceneQvStruct[1].scenePtr + j;
                if (strncmp(names1, "TEX_NAME_LIST", 13) == 0) {
                    break;
                }
            }
            if (i == 0 || j == 0) {
                Scene* refl = CourseSceneQvStruct[1].scenePtr;

                for (i = 0; i < refl->numTextureRefs; i++) {
                    refl->textureRefArray[i] = -1;
                }
            } else {
                Scene* scene0 = CourseSceneQvStruct[0].scenePtr;
                Scene* scene1 = CourseSceneQvStruct[1].scenePtr;

                names0 += 0x20;
                names1 += 0x20;
                for (i = 0; i < scene1->numTextureRefs; i++) {
                    name1 = names1 + scene1->textureRefArray[i] * 0x20;
                    for (j = 0; j < scene0->numTextureRefs; j++) {
                        if (strcmp(names0 + j * 0x20, name1) == 0) {
                            scene1->textureRefArray[i] = j;
                            break;
                        }
                    }
                    if (j == scene0->numTextureRefs) {
                        scene1->textureRefArray[i] = -1;
                    }
                }
            }
            if ((CourseSceneQvStruct[1].sizeOfSetupDLListP = GetSizeOfSetupDLListP(&CourseSceneQvStruct[1])) > 0) {
                CourseSceneQvStruct[1].sizeOfSetupDLListP += 0x100;
                if ((CourseSceneQvStruct[1].setupDLListP = OSAlloc(CourseSceneQvStruct[1].sizeOfSetupDLListP)) == NULL) {
                    OSPanic(__FILE__, 447, "BinViewInitDynamic: error, cannot allocate memory for setupDLListP\n");
                }
                BinViewMakeObjSetupDL(&CourseSceneQvStruct[1], CourseSceneQvStruct[1].sizeOfSetupDLListP);
            }
        }

        QvLoadMode = 0;
        scene = CourseSceneQvStruct[k].scenePtr;
        CourseSpatialGrid[k] = OSAlloc(0x800);
        CourseObjPassRanges[k] = OSAlloc(OSRoundUp32B((scene->numObjects + 1) * sizeof(ObjPassRanges)));
        CourseObjIndexMap[k] = OSAlloc(OSRoundUp32B(scene->numObjects * sizeof(s16)));
        // The extra entry is the sum of all objects.
        CourseObjPassRanges[k][scene->numObjects].pass[0].first =
            CourseObjPassRanges[k][scene->numObjects].pass[0].count =
            CourseObjPassRanges[k][scene->numObjects].pass[1].first =
            CourseObjPassRanges[k][scene->numObjects].pass[1].count =
            CourseObjPassRanges[k][scene->numObjects].pass[2].first =
            CourseObjPassRanges[k][scene->numObjects].pass[2].count =
            CourseObjPassRanges[k][scene->numObjects].pass[3].first =
            CourseObjPassRanges[k][scene->numObjects].pass[3].count = 0;
        for (i = 0; i < scene->numObjects; i++) {
            CourseObjIndexMap[k][i] = i;
        }
        for (i = 0; i < 0x400; i++) {
            CourseSpatialGrid[k][i] = -1;
        }

        // Remove the objects that are missing or are not meshes or particle objects.
        for (i = 0; i < scene->numObjects && scene->numObjects != 0; i++) {
            if (scene->objectPtrArray[i] == NULL) {
                scene->objectPtrArray[i] = scene->objectPtrArray[scene->numObjects - 1];
                scene->objectPtrArray[scene->numObjects - 1] = NULL;
                CourseObjIndexMap[k][i] ^= CourseObjIndexMap[k][scene->numObjects - 1];
                CourseObjIndexMap[k][scene->numObjects - 1] ^= CourseObjIndexMap[k][i];
                CourseObjIndexMap[k][i] ^= CourseObjIndexMap[k][scene->numObjects - 1];
                scene->numObjects--;
                i--;
            } else if ((scene->objectPtrArray[i]->type & 0xFF) != 0 && (scene->objectPtrArray[i]->type & 0xFF) != 4) {
                scene->objectPtrArray[i] = scene->objectPtrArray[scene->numObjects - 1];
                scene->objectPtrArray[scene->numObjects - 1] = NULL;
                CourseObjIndexMap[k][i] ^= CourseObjIndexMap[k][scene->numObjects - 1];
                CourseObjIndexMap[k][scene->numObjects - 1] ^= CourseObjIndexMap[k][i];
                CourseObjIndexMap[k][i] ^= CourseObjIndexMap[k][scene->numObjects - 1];
                scene->numObjects--;
                i--;
            }
        }

        // Meshes first.
        for (m = 0; m < scene->numObjects - 1; m++) {
            for (j = m + 1; j < scene->numObjects; j++) {
                BinObj* a;

                if (scene->objectPtrArray[m] == NULL || scene->objectPtrArray[j] == NULL) {
                    OSPanic(__FILE__, 549, "InitCourseNST: error, in sorting\n");
                }
                a = scene->objectPtrArray[m];
                if ((a->type & 0xFF) > (scene->objectPtrArray[j]->type & 0xFF)) {
                    scene->objectPtrArray[m] = scene->objectPtrArray[j];
                    scene->objectPtrArray[j] = a;
                    CourseObjIndexMap[k][m] ^= CourseObjIndexMap[k][j];
                    CourseObjIndexMap[k][j] ^= CourseObjIndexMap[k][m];
                    CourseObjIndexMap[k][m] ^= CourseObjIndexMap[k][j];
                }
            }
        }

        // Each mesh's submeshes get sorted by draw pass and put in the grid.
        for (i = 0; i < scene->numObjects; i++) {
            obj = (GeomStruct*)scene->objectPtrArray[i];
            CourseObjPassRanges[k][i].pass[0].first =
                CourseObjPassRanges[k][i].pass[0].count =
                CourseObjPassRanges[k][i].pass[1].first =
                CourseObjPassRanges[k][i].pass[1].count =
                CourseObjPassRanges[k][i].pass[2].first =
                CourseObjPassRanges[k][i].pass[2].count =
                CourseObjPassRanges[k][i].pass[3].first =
                CourseObjPassRanges[k][i].pass[3].count = 0;
            if ((obj->type & 0xFF) != 0) {
                break;
            }
            for (j = 0; j < obj->numSubMeshes; j++) {
                if (obj->subMeshes[j].dlSize32 != 0 && obj->subMeshes[j].materialIdx >= scene->numMaterials) {
                    obj->subMeshes[j].dlSize32 = 0;
                }
            }
            for (j = 0; j < obj->numSubMeshes; j++) {
                if (obj->subMeshes[j].dlSize32 == 0) {
                    obj->subMeshes[j] = obj->subMeshes[obj->numSubMeshes - 1];
                    j--;
                    obj->numSubMeshes--;
                }
            }
            for (j = 0; j < obj->numSubMeshes - 1; j++) {
                for (l = j + 1; l < obj->numSubMeshes; l++) {
                    s32 idxA = obj->subMeshes[j].materialIdx;
                    s32 idxB = obj->subMeshes[l].materialIdx;

                    GET_MATERIAL_PASS(passA, idxA);
                    GET_MATERIAL_PASS(passB, idxB);
                    if (passA > passB) {
                        SubMesh tmp = obj->subMeshes[j];

                        obj->subMeshes[j] = obj->subMeshes[l];
                        obj->subMeshes[l] = tmp;
                    } else if (passA == passB && obj->subMeshes[j].dlSize32 < obj->subMeshes[l].dlSize32) {
                        SubMesh tmp = obj->subMeshes[j];

                        obj->subMeshes[j] = obj->subMeshes[l];
                        obj->subMeshes[l] = tmp;
                    }
                }
            }
            for (j = 0; j < obj->numSubMeshes; j++) {
                s32 idx = obj->subMeshes[j].materialIdx;

                GET_MATERIAL_PASS(pass, idx);
                CourseObjPassRanges[k][i].pass[pass / 0x1000000].count++;
            }
            CourseObjPassRanges[k][i].pass[1].first = CourseObjPassRanges[k][i].pass[0].first + CourseObjPassRanges[k][i].pass[0].count;
            CourseObjPassRanges[k][i].pass[2].first = CourseObjPassRanges[k][i].pass[1].first + CourseObjPassRanges[k][i].pass[1].count;
            CourseObjPassRanges[k][i].pass[3].first = CourseObjPassRanges[k][i].pass[2].first + CourseObjPassRanges[k][i].pass[2].count;
            CourseObjPassRanges[k][scene->numObjects].pass[0].count += CourseObjPassRanges[k][i].pass[0].count;
            CourseObjPassRanges[k][scene->numObjects].pass[1].count += CourseObjPassRanges[k][i].pass[1].count;
            CourseObjPassRanges[k][scene->numObjects].pass[2].count += CourseObjPassRanges[k][i].pass[2].count;
            CourseObjPassRanges[k][scene->numObjects].pass[3].count += CourseObjPassRanges[k][i].pass[3].count;
            {
                s32 cellX = (32768.0f + (obj->position.x - CourseCenterXZ)) / 2048.0f;
                s32 cellZ = (32768.0f + (obj->position.z - CourseCenterZ)) / 2048.0f;

                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {
                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;
                }
            }
        }
    }
    lbl_80691334 = 0;
    SpriteInit();
}

void UpdateCourseSceneAndCulling(void) {
    Scene* scene;
    u16* timer; // TODO: suspicious, AdvanceQvTexAnim's near-identical loop only matches with a u16 value, not a pointer
    s32 i;
    s32 k;

    for (k = 0; k < 2 && (scene = CourseSceneQvStruct[k].scenePtr) != NULL; k++) {
        for (i = 0; i < scene->numObjects; i++) {
            if ((scene->objectPtrArray[i]->type & 0xF) == 0) {
                timer = &((GeomStruct*)scene->objectPtrArray[i])->texAnimTimer;
                *timer = (*timer + 16) % 0xE100;
            }
        }
    }
    VisibleCellGrid = VisibleCellGrid_Main;
    UpdateCourseCulling_80090044();
}

// Branchless clamps, as in wave.c but with the operands of `&` the other way round.
#define MAX_ZERO(x) (~((x) >> 31) & (x))
#define CLAMP_MAX(x, max) ((max) - MAX_ZERO((max) - (x)))

// TODO: the 4 bytes of `_` sit above the arrays; which local they belong to is not found (not `visible`, not `cam`).
void DrawCourseGeometry(void) {
    s32 count;
    Scene* scene;
    Camera* cam = &Cameras[PlayerWindowToRender];
    s32 camCellX = 16.0f + (cam->camPos.x - CourseCenterXZ) / 2048.0f;
    s32 camCellZ = 16.0f + (cam->camPos.z - CourseCenterZ) / 2048.0f;
    s32 i;
    s32 pass;
    s32 sceneIdx;
    s32 total;
    s16 hasPortal;
    s16 portalIdx = 0;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s32 objs[75];
    s32 portalObjs[20];
    u32 drawnCells[32];
    s8(*offsets)[2];

    if (IsDrawingReflection != 0 && CourseSceneQvStruct[1].scenePtr != NULL) {
        sceneIdx = 1;
    } else {
        sceneIdx = 0;
    }
    scene = CourseSceneQvStruct[sceneIdx].scenePtr;
    CurScenePtr = scene;
    CurTexPalette = CourseSceneQvStruct[sceneIdx].texPalette;
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXLoadTexMtxImm(lbl_8039E200, GX_TEXMTX5, GX_MTX2x4);
    GXLoadTexMtxImm(WorldYToHeightRampTexMtx_Bias5, GX_TEXMTX6, GX_MTX2x4);
    GXLoadTexMtxImm(WorldXZToWavePatchUVTexMtx, GX_TEXMTX7, GX_MTX2x4);
    GXSetChanAmbColor(GX_COLOR0A0, WhiteColor);
    memset(drawnCells, 0, sizeof(drawnCells));
    memset(portalObjs, -1, sizeof(portalObjs));

    offsets = CullCellOffsets[CullCellOffsetsDir[PlayerWindowToRender]];
    for (i = 0; i < 75; i++) {
        s32 x = camCellX + offsets[i][0];
        s32 z = camCellZ + offsets[i][1];
        u32 bit;

        x = CLAMP_MAX(x, 31);
        z = CLAMP_MAX(z, 31);
        x = MAX_ZERO(x);
        z = MAX_ZERO(z);
        bit = 1 << x;
        if ((VisibleCellGrid[PlayerWindowToRender][z] & bit) == 0 || CourseSpatialGrid[sceneIdx][x + (z << 5)] == -1) {
            objs[i] = -1;
        } else {
            objs[i] = CourseSpatialGrid[sceneIdx][x + (z << 5)];
            drawnCells[z] |= bit;
        }
    }

    hasPortal = 0;
    for (i = 0; i < NumCullPortals; i++) {
        if (camCellX == CullPortals[i].x && camCellZ == CullPortals[i].z) {
            s32 j;

            for (j = 0; (s16)j < CullPortals[i].count; j++) {
                s32 x = CullPortals[i].cells[j][0];
                s32 z = CullPortals[i].cells[j][1];

                if ((drawnCells[z] & (1 << x)) == 0) {
                    if ((VisibleCellGrid[PlayerWindowToRender][z] & (1 << x)) == 0 || CourseSpatialGrid[sceneIdx][x + (z << 5)] == -1) {
                        portalObjs[j] = -1;
                    } else {
                        portalObjs[j] = CourseSpatialGrid[sceneIdx][x + (z << 5)];
                        hasPortal = 1;
                    }
                }
            }
            portalIdx = i;
            break;
        }
    }

    total = 0;
    for (pass = 0; pass < 4; pass++) {
        if (CourseObjPassRanges[sceneIdx][scene->numObjects].pass[pass].count != 0) {
            for (i = 0; i < 75; i++) {
                s32 idx = objs[i];

                if (idx != -1) {
                    count = CourseObjPassRanges[sceneIdx][idx].pass[pass].count;
                    if (count != 0) {
                        DrawQvGeomSubMeshRangeSorted(scene->objectPtrArray[idx], CourseObjPassRanges[sceneIdx][idx].pass[pass].first, count);
                        total += count;
                    }
                }
            }
            if (hasPortal != 0) {
                s32 n = CullPortals[portalIdx].count;

                for (i = 0; (s16)i < n; i++) {
                    s32 idx = portalObjs[i];

                    if (idx != -1) {
                        count = CourseObjPassRanges[sceneIdx][idx].pass[pass].count;
                        if (count != 0) {
                            DrawQvGeomSubMeshRangeSorted(scene->objectPtrArray[idx], CourseObjPassRanges[sceneIdx][idx].pass[pass].first, count);
                            total += count;
                        }
                    }
                }
            }
        }
    }
    if (total > MaxDrawnSubMeshes) {
        MaxDrawnSubMeshes = total;
    }
}

void FreeCourseNST(void) {
    s32 i;

    FreeSpriteTexObjs();
    if (courseEnvFileContents[0].addr != NULL) {
        OSFree(courseEnvFileContents[0].addr);
    }
    courseEnvFileContents[0].addr = NULL;
    if (CourseSceneQvStruct[0].setupDLListP != NULL) {
        OSFree(CourseSceneQvStruct[0].setupDLListP);
        CourseSceneQvStruct[0].setupDLListP = NULL;
    }
    if (CourseSceneQvStruct[1].setupDLListP != NULL) {
        OSFree(CourseSceneQvStruct[1].setupDLListP);
        CourseSceneQvStruct[1].setupDLListP = NULL;
    }
    memset(&CourseSceneQvStruct[0], 0, sizeof(QvStruct));
    memset(&CourseSceneQvStruct[1], 0, sizeof(QvStruct));
    if (DeformableGeometryQvStruct.setupDLListP != NULL) {
        OSFree(DeformableGeometryQvStruct.setupDLListP);
        DeformableGeometryQvStruct.setupDLListP = NULL;
    }
    memset(&DeformableGeometryQvStruct, 0, sizeof(QvStruct));
    if (IsStuntMode != 0) {
        if (JumpGeometryQvStruct.setupDLListP != NULL) {
            OSFree(JumpGeometryQvStruct.setupDLListP);
            JumpGeometryQvStruct.setupDLListP = NULL;
        }
        memset(&JumpGeometryQvStruct, 0, sizeof(QvStruct));
    }
    if (StuntGeometryQvStruct.setupDLListP != NULL) {
        OSFree(StuntGeometryQvStruct.setupDLListP);
        StuntGeometryQvStruct.setupDLListP = NULL;
    }
    memset(&StuntGeometryQvStruct, 0, sizeof(QvStruct));
    if (BuoyGeometryQvStruct.setupDLListP != NULL) {
        OSFree(BuoyGeometryQvStruct.setupDLListP);
        BuoyGeometryQvStruct.setupDLListP = NULL;
    }
    if (BreakableGeometryQvStruct.setupDLListP != NULL) {
        OSFree(BreakableGeometryQvStruct.setupDLListP);
        BreakableGeometryQvStruct.setupDLListP = NULL;
    }
    if (ObjectGeometryQvStruct.setupDLListP != NULL) {
        OSFree(ObjectGeometryQvStruct.setupDLListP);
        ObjectGeometryQvStruct.setupDLListP = NULL;
    }
    memset(&BuoyGeometryQvStruct, 0, sizeof(QvStruct));
    memset(&ObjectGeometryQvStruct, 0, sizeof(QvStruct));
    memset(&BreakableGeometryQvStruct, 0, sizeof(QvStruct));
    for (i = 0; i < 2; i++) {
        if (CourseObjPassRanges[i] != NULL) {
            OSFree(CourseObjPassRanges[i]);
            CourseObjPassRanges[i] = NULL;
        }
        if (CourseSpatialGrid[i] != NULL) {
            OSFree(CourseSpatialGrid[i]);
            CourseSpatialGrid[i] = NULL;
        }
        if (CourseObjIndexMap[i] != NULL) {
            OSFree(CourseObjIndexMap[i]);
            CourseObjIndexMap[i] = NULL;
        }
    }
}

// An 8x8 I4 texture, for the sprites without a texture.
static u8 SpriteFallbackTexture[32] ATTRIBUTE_ALIGN(32) = {
    0x00, 0x00, 0x00, 0x00, 0x00, 0x24, 0x00, 0x00, 0x02, 0x68, 0x00, 0x00, 0x04, 0x8F, 0x00, 0x00,
    0x00, 0x00, 0xF8, 0x40, 0x00, 0x00, 0x86, 0x20, 0x00, 0x00, 0x42, 0x00, 0x00, 0x00, 0x00, 0x00,
};

void SpriteInit(void) {
    s32 numTexObjs;
    Scene* scene;
    SpriteList* list;
    char* name;
    s32 k;
    s32 i;
    s32 j;
    s8 remap[0x1000];

    if (KeepCourseDataLoadedMaybe == 1) {
        return;
    }
    for (k = 0; k < 2; k++) {
        scene = CourseSceneQvStruct[k].scenePtr;
        SpriteLists[k] = NULL;
        if (CourseSceneQvStruct[k].scenePtr == NULL) {
            continue;
        }
        for (i = CourseSceneQvStruct[k].sceneSizeBytes - 0x20; i >= 0; i--) {
            name = (char*)CourseSceneQvStruct[k].scenePtr + i;
            if (strncmp(name, "SPRITE_LIST", 11) == 0) {
                break;
            }
        }
        if (i < 0) {
            continue;
        }
        list = SpriteLists[k] = (SpriteList*)(name + 0x20);
        memset(remap, -1, sizeof(remap));
        for (i = 0; i < list->count; i++) {
            s16 texRef = list->entries[i].texRef;

            if (texRef >= 0) {
                u32* refs = scene->textureRefArray;

                if (texRef >= scene->numTextureRefs || (s32)refs[texRef] < 0) {
                    list->entries[i].texRef = -1;
                } else {
                    remap[texRef] = 0;
                }
            }
        }
        for (i = numTexObjs = 0; i < 0x1000; i++) {
            if (remap[i] >= 0) {
                remap[i] = numTexObjs;
                numTexObjs++;
            }
        }
        if ((SpriteTexObjs[k] = OSAlloc((numTexObjs + 1) * sizeof(GXTexObj))) == NULL) {
            OSPanic(__FILE__, 1511, "SpriteInit: error, cannot allocate memory for the sprite texture object list\n");
        }
        for (i = 0; i < scene->numTextureRefs; i++) {
            u32* ref = scene->textureRefArray;

            if (remap[i] >= 0) {
                ref += i;
                if ((s32)*ref < 0) {
                    GXInitTexObj(&SpriteTexObjs[k][remap[i]], SpriteFallbackTexture, 8, 8, GX_TF_I4, GX_CLAMP, GX_CLAMP, GX_FALSE);
                } else {
                    TEXGetGXTexObjFromPalette(CourseSceneQvStruct[k].texPalette, &SpriteTexObjs[k][remap[i]], *ref);
                    GXInitTexObj(&SpriteTexObjs[k][remap[i]], GXGetTexObjData(&SpriteTexObjs[k][remap[i]]),
                                 GXGetTexObjWidth(&SpriteTexObjs[k][remap[i]]), GXGetTexObjHeight(&SpriteTexObjs[k][remap[i]]),
                                 GXGetTexObjFmt(&SpriteTexObjs[k][remap[i]]), GX_CLAMP, GX_CLAMP,
                                 GXGetTexObjMipMap(&SpriteTexObjs[k][remap[i]]));
                }
            }
        }
        for (i = 0; i < list->count; i++) {
            s16 texRef = list->entries[i].texRef;

            if (texRef < 0 || texRef >= scene->numTextureRefs) {
                list->entries[i].texRef = numTexObjs;
            } else {
                list->entries[i].texRef = remap[texRef];
            }
        }
        GXInitTexObj(&SpriteTexObjs[k][numTexObjs + 1] - 1, SpriteFallbackTexture, 8, 8, GX_TF_I4, GX_CLAMP, GX_CLAMP, GX_FALSE);
        // Sprites with fog first.
        for (i = 0; i < list->count - 1; i++) {
            for (j = i + 1; j < list->count; j++) {
                SpriteListEntry* a = &list->entries[i];
                SpriteListEntry* b = &list->entries[j];

                if ((a->flags & 0x100) > (b->flags & 0x100)) {
                    SpriteListEntry tmp = *a;

                    *a = *b;
                    *b = tmp;
                }
            }
        }
    }
}

// The vertices of the sprites' display lists: a quad, then a fan with a ring around it.
static s16 SpriteQuadVerts[22][3] = {
    { -512, 512, 0 }, { -512, -512, 0 }, { 512, -512, 0 }, { 512, 512, 0 }, { 0, 0, 0 },
    { 0, 409, 0 }, { -286, 286, 0 }, { -409, 0, 0 }, { -286, -286, 0 }, { 0, -409, 0 },
    { 286, -286, 0 }, { 409, 0, 0 }, { 286, 286, 0 }, { 0, 1024, 0 }, { -716, 716, 0 },
    { -1024, 0, 0 }, { -716, -716, 0 }, { 0, -1024, 0 }, { 716, -716, 0 }, { 1024, 0, 0 },
    { 716, 716, 0 }, { 0, 0, 0 },
};

static u8 SpriteQuadDL0[0x40] ATTRIBUTE_ALIGN(32) = {
    0x80, 0x00, 0x04, 0x00, 0x00, 0x01, 0x01, 0x02, 0x02, 0x03, 0x03,
};

static u8 SpriteQuadDL1[0x60] ATTRIBUTE_ALIGN(32) = {
    0xA0, 0x00, 0x0A, 0x04, 0x00, 0x05, 0x01, 0x06, 0x01, 0x07, 0x01, 0x08, 0x01, 0x09, 0x01, 0x0A,
    0x01, 0x0B, 0x01, 0x0C, 0x01, 0x05, 0x01, 0x98, 0x00, 0x12, 0x05, 0x01, 0x0D, 0x02, 0x06, 0x01,
    0x0E, 0x02, 0x07, 0x01, 0x0F, 0x02, 0x08, 0x01, 0x10, 0x02, 0x09, 0x01, 0x11, 0x02, 0x0A, 0x01,
    0x12, 0x02, 0x0B, 0x01, 0x13, 0x02, 0x0C, 0x01, 0x14, 0x02, 0x05, 0x01, 0x0D, 0x02,
};

static QuadDisplayList SpriteQuadDLs[2] = {
    { SpriteQuadDL0, 0x20 },
    { SpriteQuadDL1, 0x40 },
};

// How much a sprite grows at its level. fabricated: only an inline expanded after the sqrtf can make the slots under
// the sqrtf slot (the level's and two IR lowering temps); `return 1.0f + level * scale;` makes only the level's.
static inline f32 SpriteGrowScale(f32 scale, s32 level) {
    scale = 1.0f + level * scale;
    return scale;
}

// TODO: the frame has 0x18 bytes above the arrays and 0xC between the sqrtf slot and the Vecs that nothing explains.
void DrawSprites(void) {
    s32 j;
    s32 m;
    Mtx mtx;
    Mtx invView;
    Mtx faceMtx;
    Mtx yAxisBase;
    Mtx yAxisMtx;
    u8 _[0x18]; // TODO: unexplained frame space, like PAD_STACK
    u16 order[0x200];
    u16 depths[0x200];
    Vec right;
    Vec up;
    Vec forward;
    SpriteList* list;
    GXTexObj* texObjs;
    s32 curTex;
    s32 curNoFog;
    s32 count;
    SpriteListEntry* e;
    s32 i;
    f32 camX;
    f32 camZ;
    f32 dirX;
    f32 dirZ;
    f32 len;
    f32 scale;
    f32 w;
    f32 h;
    PAD_STACK(0xC);

    list = SpriteLists[IsDrawingReflection == 0 ? 0 : 1];
    if (list == NULL) {
        return;
    }
    texObjs = SpriteTexObjs[IsDrawingReflection == 0 ? 0 : 1];
    MTXTranspose(CurViewMtx, invView);
    MTXCopy(invView, faceMtx);
    forward.x = CurViewMtx[2][0];
    forward.y = 0.0f;
    forward.z = CurViewMtx[2][2];
    if (forward.x * forward.x + forward.z * forward.z <= 0.01f) {
        MTXIdentity(yAxisBase);
        MTXCopy(yAxisBase, yAxisMtx);
    } else {
        VECNormalize(&forward, &forward);
        up.x = 0.0f;
        up.y = 1.0f;
        up.z = 0.0f;
        VECCrossProduct(&up, &forward, &right);
        VECNormalize(&right, &right);
        yAxisBase[0][0] = right.x;
        yAxisBase[1][0] = right.y;
        yAxisBase[2][0] = right.z;
        yAxisBase[0][1] = up.x;
        yAxisBase[1][1] = up.y;
        yAxisBase[2][1] = up.z;
        yAxisBase[0][2] = forward.x;
        yAxisBase[1][2] = forward.y;
        yAxisBase[2][2] = forward.z;
        yAxisBase[0][3] = yAxisBase[1][3] = yAxisBase[2][3] = 0.0f;
        MTXCopy(yAxisBase, yAxisMtx);
    }
    dirX = -CurViewMtx[2][0];
    dirZ = -CurViewMtx[2][2];
    len = sqrtf(dirX * dirX + dirZ * dirZ);
    if (len < 0.01f) {
        dirX = 0.0f;
        dirZ = 0.0f;
    } else {
        dirX /= len;
        dirZ /= len;
    }
    camX = -(invView[0][0] * CurViewMtx[0][3] + invView[0][1] * CurViewMtx[1][3] + invView[0][2] * CurViewMtx[2][3]);
    camZ = -(invView[2][0] * CurViewMtx[0][3] + invView[2][1] * CurViewMtx[1][3] + invView[2][2] * CurViewMtx[2][3]);

    // Sort the sprites in visible cells, farthest first.
    for (i = 0, count = 0; i < list->count && count < 0x200; i++) {
        e = &list->entries[i];
        if (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + ((f32)e->z - CourseCenterZ)) >> 11]
            & (1 << ((s32)(32768.0f + ((f32)e->x - CourseCenterXZ)) >> 11))) {
            f32 depth = dirX * ((f32)e->x - camX) + dirZ * ((f32)e->z - camZ);
            s16 d = depth;

            if ((s16)depth >= 0) {

                for (j = 0; depths[j] > d && j < count; j++) {
                }
                for (m = count; m > j; m--) {
                    order[m] = order[m - 1];
                    depths[m] = depths[m - 1];
                }
                order[j] = i;
                count++;
                depths[j] = d;
            }
        }
    }

    GXSetCurrentMtx(GX_PNMTX0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_GREATER, 0);
    GXSetZCompLoc(GX_FALSE);
    GXSetCullMode(GX_CULL_FRONT);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetNumTevStages(1);
    GXSetNumTexGens(1);
    GXSetNumChans(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    MTXScale(mtx, 1.0f, -1.0f, 1.0f);
    mtx[0][3] = 0.5f;
    mtx[1][3] = 0.5f;
    GXLoadTexMtxImm(mtx, GX_TEXMTX0, GX_MTX2x4);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 10);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX8);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX8);
    GXSetArray(GX_VA_POS, SpriteQuadVerts, 6);

    for (i = 0, curTex = -1, curNoFog = -1; i < count; i++) {
        SpriteListEntry* e = &list->entries[order[i]];
        s32 noFog;

        if (e->texRef != curTex) {
            curTex = e->texRef;
            GXLoadTexObj(&texObjs[curTex], GX_TEXMAP0);
        }
        noFog = e->flags & 0x100;
        if (noFog != curNoFog) {
            curNoFog = noFog;
            SetFogTypeOnly(curNoFog != 0 ? GX_FOG_NONE : CurFogType);
        }
        w = e->width;
        h = e->height;
        if (e->flags & 0x60) {
            f32 dx = (f32)e->x - camX;
            f32 dz = (f32)e->z - camZ;
            f32 dist2 = dx * dx + dz * dz;

            if (dist2 > 1.0f) {
                scale = depths[i];
                scale *= scale;
                scale /= dist2;
                scale *= scale;
                scale *= scale;
                scale *= scale;
                scale *= scale;
                scale = SpriteGrowScale(scale, (e->flags & 0x60) >> 5);

                w *= scale;
                h *= scale;
            }
        }
        if (e->flags & 0x10) {
            yAxisMtx[0][0] = w * yAxisBase[0][0];
            yAxisMtx[1][0] = w * yAxisBase[1][0];
            yAxisMtx[2][0] = w * yAxisBase[2][0];
            yAxisMtx[1][1] = h;
            yAxisMtx[0][3] = e->x;
            yAxisMtx[1][3] = e->y;
            yAxisMtx[2][3] = e->z;
            MTXConcat(CurViewMtx, yAxisMtx, mtx);
            GXLoadPosMtxImm(mtx, GX_PNMTX0);
        } else {
            faceMtx[0][0] = w * invView[0][0];
            faceMtx[1][0] = w * invView[1][0];
            faceMtx[2][0] = w * invView[2][0];
            faceMtx[0][1] = h * invView[0][1];
            faceMtx[1][1] = h * invView[1][1];
            faceMtx[2][1] = h * invView[2][1];
            faceMtx[0][3] = e->x;
            faceMtx[1][3] = e->y;
            faceMtx[2][3] = e->z;
            MTXConcat(CurViewMtx, faceMtx, mtx);
            GXLoadPosMtxImm(mtx, GX_PNMTX0);
        }
        GXSetArray(GX_VA_CLR0, e->colors, 4);
        GXSetZMode(GX_TRUE, GX_LESS, (e->flags & 0xF) != 0 ? GX_FALSE : GX_TRUE);
        GXCallDisplayList(SpriteQuadDLs[e->flags & 0xF].data, SpriteQuadDLs[e->flags & 0xF].size);
    }
    SetFogTypeOnly(GX_FOG_NONE);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

void FreeSpriteTexObjs(void) {
    if (SpriteTexObjs[0] != NULL) {
        OSFree(SpriteTexObjs[0]);
    }
    if (SpriteTexObjs[1] != NULL) {
        OSFree(SpriteTexObjs[1]);
    }
    SpriteTexObjs[1] = SpriteTexObjs[0] = NULL;
}
