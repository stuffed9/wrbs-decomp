#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/mathUnk_80099F88.h>
#include <wr/rideranim.h>
#include <wr/wrAnim.h>
#include <wr/wrRider.h>

// The rider's poses built from the animations, and the copies of the animations between ARAM and main memory.

extern JetSki JetSkis[];
extern s32 NextGameState;
extern s32 NumCharactersInRace;
extern u32 AramAllocCursor;

AramFile JsranimAramTable[8][26]; // [character][anim]
AramFile MenuanimAramTable[8][2]; // [character][anim]
static u8* lbl_80691440; // TODO: name. The animation being copied to main memory

// Not decompiled yet: these signatures come from the calls in this file.
s32 BuildPoseFromAnimWithArmIK(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame, s32 blendA, s32 blendB, s32 levelArms);

void CopyAnimFromARAMToSRAM(s32 skeleton, s32 anim, AramFile* file);

// TODO: the animations 26 to 29 have no data, and this looks like a leftover: it transforms uninitialized frames,
// passes the slot itself as the bones in the loop, and reads numFrames[15] after the loop (see ../docs/maybe bugs.md).
s32 BuildUnusedAnimPoseStub(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    AnimFrame frame17;
    AnimFrame frames[15];
    s32 numFrames[4] = { 576, 406, 341, 54 };
    BoneFrame* bone;
    JetSki* jetSki = &JetSkis[playerId];
    s32 i;

    i = anim - ANIM_UNUSED_26;
    if (frame >= numFrames[i]) {
        frame = numFrames[i] - 1;
    }
    JetSkiLocalToWorldForAnimation(jetSki, &frames[1], &slot->bones[19]);
    JetSkiLocalToWorldForAnimation(jetSki, &frames[0], &slot->bones[18]);
    JetSkiLocalToWorldForAnimation(jetSki, &frame17, &slot->bones[17]);
    bone = (BoneFrame*)slot;
    for (i = 0; i <= 14; i++) {
        JetSkiLocalToWorldForAnimation(jetSki, &frames[i], bone);
        bone++;
    }
    if (++frame >= numFrames[i]) {
        frame = -1;
    }
    return frame;
}

s32 SampleYawOnlyAnimToPoseSlot(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    return SampleAnimFrameToPoseSlotYawOnly(playerId, slot, anim, frame);
}

s32 BuildIdlePose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame, s32 blendA, s32 blendB) {
    return BuildPoseFromAnimWithArmIK(playerId, slot, anim, frame, blendA, blendB, 1);
}

// The animation file starts with the number of animations and their offsets; part 0 to 7 is the character.
void CopyJsranimToARAM(FileContents* file, s32 part) {
    u32 i;
    u32 count;
    u32 start;
    u32 size;
    PAD_STACK(8);

    if (part < 0 || part >= 8) {
        return;
    }
    if (part == 0) {
        memset(JsranimAramTable, 0, sizeof(JsranimAramTable));
        DCStoreRange(file->addr, file->length);
    }
    count = *(u32*)file->addr;
    for (i = part * count / 8; i < (part + 1) * count / 8; i++) {
        start = *(u32*)((u8*)file->addr + i * 4 + 4);
        size = OSRoundUp32B((i == count - 1 ? file->length : *(u32*)((u8*)file->addr + (i + 1) * 4 + 4)) - start);
        ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
        while (ARGetDMAStatus()) {
        }
        JsranimAramTable[i / 26][i - i / 26 * 26].aramAddr = AramAllocCursor;
        JsranimAramTable[i / 26][i - i / 26 * 26].length = size;
        AramAllocCursor += size;
    }
}

void CopyMenuanimToARAM(FileContents* file) {
    u32 i;
    u32 count;
    u32 start;
    u32 size;

    memset(MenuanimAramTable, 0, sizeof(MenuanimAramTable));
    DCStoreRange(file->addr, file->length);
    count = *(u32*)file->addr;
    for (i = 0; i < count; i++) {
        start = *(u32*)((u8*)file->addr + i * 4 + 4);
        size = OSRoundUp32B((i == count - 1 ? file->length : *(u32*)((u8*)file->addr + (i + 1) * 4 + 4)) - start);
        ARStartDMAWrite((u32)file->addr + start, AramAllocCursor, size);
        while (ARGetDMAStatus()) {
        }
        MenuanimAramTable[i / 2][i - i / 2 * 2].aramAddr = AramAllocCursor;
        MenuanimAramTable[i / 2][i - i / 2 * 2].length = size;
        AramAllocCursor += size;
    }
}

void LoadRiderAnimsFromARAM(void) {
    JetSki* jetSki;
    u16 numAnims;
    u16 j;
    u16 i;
    u16 numRiders;

    numRiders = NextGameState == 4 ? GameKind.numPlayers : NumCharactersInRace;
    for (i = 0; i < numRiders; i++) {
        jetSki = &JetSkis[i];
        jetSki->e00_riderOrSkeletonIndexMaybe = i;
        if (NextGameState == 4) {
            numAnims = 2;
        } else {
            numAnims = jetSki->isCpuControlled == 0 ? 26 : 8;
        }
        for (j = 0; j < numAnims; j++) {
            CopyAnimFromARAMToSRAM(i, j, NextGameState == 4 ? &MenuanimAramTable[jetSki->character][j] : &JsranimAramTable[jetSki->character][j]);
        }
    }
}

// TODO: 138 lines left with symbols masked, all in the loop, which MWCC unrolls 8 times: the original keeps the
// slot offsets of the track pointers (i * 4 + 8 ...) in registers of their own and saves r20-r31 (ours r24-r31).
// The copy in main memory starts with an 8-byte header (the number of tracks at 0x4, of frames per track at 0x6),
// then the AnimData, the track pointers, the tracks and the frames.
void CopyAnimFromARAMToSRAM(s32 skeleton, s32 anim, AramFile* file) {
    u16 numTracks;
    u16 numFrames;
    s32 i;
    u32 framesOffset;
    AnimTrack* track;

    if ((lbl_80691440 = OSAlloc(file->length)) == NULL) {
        OSPanic(__FILE__, 785, "CopyAnimFromARAMToSRAM: Can't allocate memory for animation");
    }
    DCInvalidateRange(lbl_80691440, file->length);
    ARStartDMARead((u32)lbl_80691440, file->aramAddr, file->length);
    while (ARGetDMAStatus()) {
    }
    numTracks = ((u16*)lbl_80691440)[2];
    numFrames = ((u16*)lbl_80691440)[3];
    lbl_80691440 += 8;
    framesOffset = sizeof(AnimData) + numTracks * sizeof(AnimTrack*) + numTracks * sizeof(AnimTrack);
    for (i = 0; i < numTracks; i++) {
        track = (AnimTrack*)(lbl_80691440 + sizeof(AnimData) + numTracks * sizeof(AnimTrack*) + i * sizeof(AnimTrack));
        ((AnimTrack**)(lbl_80691440 + sizeof(AnimData)))[i] = track;
        track->numFrames = numFrames;
        track->frames = (AnimFrame*)(lbl_80691440 + framesOffset);
        framesOffset += numFrames * sizeof(AnimFrame);
    }
    RiderAnimSets[skeleton][anim] = (AnimData*)lbl_80691440;
    RiderAnimSets[skeleton][anim]->numTracks = numTracks;
    RiderAnimSets[skeleton][anim]->tracks = (AnimTrack**)(lbl_80691440 + sizeof(AnimData));
}
