#include <dolphin.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include <wr/filecontents.h>
#include <wr/jetski.h>
#include <wr/quickview.h>
#include <wr/rideranim.h>
#include <wr/wrMain.h>
#include <wr/wrjetskidraw.h>

// Draws the jetskis and their riders (and the rider on the dolphin), in every lod, and loads and
// frees their models: the jetski geometry, the rider skins, and the custom colors of jsrtplus.bin.

extern JetSki JetSkis[];
extern GXTexMapID TexMapIds[];
extern GXTexCoordID TexCoordIds[];
extern s32 jsrtplusFileEntryNum;
extern u32 lbl_80691DAC;
extern s32 LoadFileInProgress;
extern u16 RiderDrawnDrawSyncToken;
extern u8 lbl_8033C9C0[];
extern u8 lbl_8033DA00[];

extern s16 NumHumanPlayers;
extern s32 NextGameState;

void SkinRiderVertsToViewSpace(s32 playerIdx);
void InitJetSkiModelsMultiOrReward(void);
void initJetDolphin(void);

// The 3x3 matrix type of later SDKs, for GXLoadNrmMtxImm3x3
typedef f32 Mtx33[3][3];

// .bss, in the order of the original's pool

static Mtx* JetSkiPartModelViewMtxsPerWindow[4]; // 0x0
static Mtx33* JetSkiPartNrmMtxsPerWindow[4]; // 0x10
static u8 lbl_8065AAB0[0xEC]; // 0x20, TODO: not split into objects yet
static s32 MenuJetSkiAnimIdx[4]; // 0x10C, TODO: the types of these two are a guess
static s32 MenuJetSkiAnimFrame[4]; // 0x11C
static DVDFileInfo Player1JsrtplusFileInfo; // 0x12C
static FileContents Player1JsrtplusVariants[4]; // 0x168
static FileContents JsrtplusFragments[8]; // 0x188
static GXTexObj JetSkiSpecTexObj; // 0x1C8
static GXTexObj lbl_8065AC78; // 0x1E8
static u8 lbl_8065AC98[0xF0]; // 0x208, TODO: not split into objects yet

Mtx sJetSkiViewPosMtx[8][20]; // 0x2F8
s8 JetSkiLodPerWindow[4][8]; // 0x20F8
u8 lbl_8065CBA8[0x140]; // 0x2118, TODO: not split into objects yet
AramFile lbl_8065CCE8[32]; // 0x2258
AramFile JsrtplusAramFiles[8]; // 0x2358
AramFile lbl_8065CE28[8]; // 0x2398
FileContents JsrtplusEntryTable[32]; // 0x23D8
FileContents lbl_8065CF68[8]; // 0x24D8
DVDFileInfo lbl_8065CFA8[8]; // 0x2518

static TEXPalettePtr lbl_80691D98;
static TEXPalettePtr lbl_80691D9C;

// TODO: fabricated. It puts the globals in their order of first use, until the functions that use
// them first (DrawJetSkis and the others at the start of the file) are written.
static void PoolOrderPlaceholder(void) {
    sJetSkiViewPosMtx[0][0][0][0] = 0.0f;
    JetSkiLodPerWindow[0][0] = 0;
    lbl_8065CBA8[0] = 0;
    lbl_8065CCE8[0].aramAddr = 0;
    JsrtplusAramFiles[0].aramAddr = 0;
    lbl_8065CE28[0].aramAddr = 0;
    JsrtplusEntryTable[0].addr = NULL;
    lbl_8065CF68[0].addr = NULL;
    lbl_8065CFA8[0].length = 0;
}

void DisableChanLighting(void) {
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_CLAMP, GX_AF_NONE);
}

void SkinRiderVertsPlayer0AfterDrawSync(void) {
    u16 token;

    do {
        token = GXReadDrawSync();
    } while (token != RiderDrawnDrawSyncToken && token != 0xB000);
    SkinRiderVertsToViewSpace(0);
    DCStoreRangeNoSync(JetSkis[0].riderVertViewPos, JetSkis[0].numRiderVerts * sizeof(Vec));
    DCStoreRangeNoSync(JetSkis[0].riderVertViewNormal, JetSkis[0].numRiderVerts * sizeof(Vec));
}

void InitJetSkiSpecTextures(void) {
    lbl_80691D98 = (TEXPalettePtr)lbl_8033C9C0;
    UnpackTexPalette(lbl_80691D98);
    TEXGetGXTexObjFromPalette(lbl_80691D98, &JetSkiSpecTexObj, 0);
    GXInitTexObjWrapMode(&JetSkiSpecTexObj, GX_CLAMP, GX_CLAMP);
    lbl_80691D9C = (TEXPalettePtr)lbl_8033DA00;
    UnpackTexPalette(lbl_80691D9C);
    TEXGetGXTexObjFromPalette(lbl_80691D9C, &lbl_8065AC78, 0);
    GXInitTexObjWrapMode(&lbl_8065AC78, GX_CLAMP, GX_CLAMP);
}

// The header of jsrtplus.bin: a count, then the file offset of each of its 32 entries
// (8 characters, 4 colors each). The last one ends at the end of the file.
// TODO: 22 wrong lines. The original recomputes the load offsets from i in each iteration (we
// step a pointer), and compares i == 31 signed (cmpwi), as if i were copied to an int first.
void ParseJsrtplusHeader(FileContents* file) {
    u16 i;
    u32 start;
    u32 end;

    for (i = 0; i < 32; i++) {
        start = ((u32*)file->addr)[i + 1];
        if (i == 31) {
            end = lbl_80691DAC;
        } else {
            end = ((u32*)file->addr)[i + 1 + 1];
        }
        JsrtplusEntryTable[i].length = OSRoundUp32B(end - start);
        JsrtplusEntryTable[i].addr = (void*)start;
    }
}

void InitJetSkiModels(void) {
    if (NumHumanPlayers > 1 || NextGameState == 10) {
        InitJetSkiModelsMultiOrReward();
    } else {
        initJetDolphin();
    }
}

void AddJetSkiSpecularStageBodyOther(s32 stage, s32 texCoord, s32 texMap) {
    GXLoadTexObj(&JetSkiSpecTexObj, TexMapIds[texMap]);
    GXSetTexCoordGen2(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX6, GX_FALSE, GX_PTIDENTITY);
    GXSetTevOrder(stage, TexCoordIds[texCoord], TexMapIds[texMap], GX_COLOR_NULL);
    GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ONE, GX_CC_CPREV, GX_CC_TEXA);
    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
}

void AddJetSkiSpecularStageBody(s32 stage, s32 texCoord, s32 texMap) {
    GXLoadTexObj(&lbl_8065AC78, TexMapIds[texMap]);
    GXSetTexCoordGen2(TexCoordIds[texCoord], GX_TG_MTX2x4, GX_TG_NRM, GX_TEXMTX6, GX_FALSE, GX_PTIDENTITY);
    GXSetTevOrder(stage, TexCoordIds[texCoord], TexMapIds[texMap], GX_COLOR_NULL);
    GXSetTevColorIn(stage, GX_CC_ZERO, GX_CC_ONE, GX_CC_CPREV, GX_CC_TEXA);
    GXSetTevAlphaIn(stage, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_APREV);
    GXSetTevColorOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(stage, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevSwapMode(stage, GX_TEV_SWAP0, GX_TEV_SWAP0);
}

// TODO: 3 wrong lines: the original copies the NULL for RiderAnimSets from the 0 of i, after the
// address of RiderAnimSets.
void FreePlayer1RiderModel(void) {
    u16 token;
    u16 i;

    do {
        token = GXReadDrawSync();
    } while (token != 0xB004 && token != 0xB000);
    if (JetSkis[0].qvStructs[0].texPalette != NULL) {
        OSFree(JetSkis[0].qvStructs[0].texPalette);
        JetSkis[0].qvStructs[0].texPalette = NULL;
    }
    FreeQvStruct(&JetSkis[0].qvStructs[0]);
    if (JetSkis[0].riderSkinVerts != NULL) {
        OSFree((u8*)JetSkis[0].riderSkinVerts - 4);
        JetSkis[0].riderSkinVerts = NULL;
    }
    for (i = 0; i < 2; i++) {
        if (RiderAnimSets[0][i] != NULL) {
            OSFree((u8*)RiderAnimSets[0][i] - 8);
        }
        RiderAnimSets[0][i] = NULL;
    }
}

void InitMenuJetSki(void) {
    u16 i;

    JetSkiPartModelViewMtxsPerWindow[0] = OSAlloc(20 * sizeof(Mtx));
    JetSkiPartNrmMtxsPerWindow[0] = OSAlloc(20 * sizeof(Mtx33));
    if (JetSkiPartModelViewMtxsPerWindow[0] == NULL || JetSkiPartNrmMtxsPerWindow[0] == NULL) {
        OSPanic(__FILE__, 4330, "InitMenuJetSki(): Can't allocate sJetSkiViewPosMtx memory");
    }
    for (i = 0; i < 20; i++) {
        PSMTXIdentity(sJetSkiViewPosMtx[0][i]);
    }
}

void FreeMenuJetSki(void) {
    if (JetSkiPartModelViewMtxsPerWindow[0] != NULL) {
        OSFree(JetSkiPartModelViewMtxsPerWindow[0]);
        JetSkiPartModelViewMtxsPerWindow[0] = NULL;
    }
    if (JetSkiPartNrmMtxsPerWindow[0] != NULL) {
        OSFree(JetSkiPartNrmMtxsPerWindow[0]);
        JetSkiPartNrmMtxsPerWindow[0] = NULL;
    }
}

void FreeJsrtplusFileContents(void) {
    if (Player1JsrtplusVariants[0].addr != NULL) {
        OSFree(Player1JsrtplusVariants[0].addr);
        Player1JsrtplusVariants[0].addr = NULL;
    }
    memset(Player1JsrtplusVariants, 0, sizeof(Player1JsrtplusVariants));
}

// Loads the 4 colors of player 1's character in one read: they are next to each other in the file.
void LoadPlayer1JsrtplusVariants(void) {
    FileContents fragment;

    fragment.addr = JsrtplusEntryTable[JetSkis[0].character * 4].addr;
    fragment.length = JsrtplusEntryTable[JetSkis[0].character * 4].length * 4;
    DVDFastOpen(jsrtplusFileEntryNum, &Player1JsrtplusFileInfo);
    CopyFileFragmentFromDVDToSRAM(&fragment, &Player1JsrtplusVariants[0], &Player1JsrtplusFileInfo, LoadFileCallback);
}

void SplitPlayer1JsrtplusVariants(void) {
    s16 i;

    // TODO: the casts are needed for srawi and for the operand order of the add: the original's
    // type for these is probably not FileContents but a struct of a u32 address and an s32 length.
    Player1JsrtplusVariants[0].length = (s32)Player1JsrtplusVariants[0].length >> 2;
    for (i = 0; i < 3; i++) {
        Player1JsrtplusVariants[i + 1].length = Player1JsrtplusVariants[i].length;
        Player1JsrtplusVariants[i + 1].addr =
            (void*)(Player1JsrtplusVariants[0].length + (u32)Player1JsrtplusVariants[i].addr);
    }
}

void LoadJsrtplusVariant0AllCharacters(void) {
    s16 i;

    LoadFileInProgress = 0;
    DVDFastOpen(jsrtplusFileEntryNum, &lbl_8065CFA8[0]);
    for (i = 1; i < 8; i++) {
        memcpy(&lbl_8065CFA8[i], &lbl_8065CFA8[0], sizeof(DVDFileInfo));
    }
    for (i = 0; i < 8; i++) {
        JsrtplusFragments[i].addr = JsrtplusEntryTable[i * 4].addr;
        JsrtplusFragments[i].length = JsrtplusEntryTable[i * 4].length;
        CopyFileFragmentFromDVDToSRAM(&JsrtplusFragments[i], &lbl_8065CF68[i], &lbl_8065CFA8[i], LoadFileCallback);
    }
}

void FreeJsrtplusAllCharacters(BOOL copyToARAM) {
    s16 i;

    if (copyToARAM) {
        for (i = 0; i < 8; i++) {
            DCStoreRange(lbl_8065CF68[i].addr, lbl_8065CF68[i].length);
            ARStartDMAWrite((u32)lbl_8065CF68[i].addr, JsrtplusAramFiles[i].aramAddr, lbl_8065CF68[i].length);
            while (ARGetDMAStatus()) {
            }
        }
    }
    for (i = 0; i < 8; i++) {
        if (lbl_8065CF68[i].addr != NULL) {
            OSFree(lbl_8065CF68[i].addr);
        }
        lbl_8065CF68[i].addr = NULL;
        lbl_8065CF68[i].length = 0;
    }
}
