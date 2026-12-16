#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/vecmacros.h>
#include <wr/wrAnim.h>
#include <wr/debugprint.h>
#include <wr/wrjetski.h>
#include <wr/wrRider.h>
#include <wr/wrRiderStuntPose.h>

// The rider's stunt poses: the animation sampled into the pose slot, then bent by the jetski's side slip
// around an event frame of the animation.

// fabsf as the inline function of MSL's math.h, as in wrRiderPose.c (LeanRiderPoseBySlipMaybe 81 to 76 wrong
// lines against our header's macro).
#undef fabsf
inline float fabsf(float f) { return __fabsf(f); }

void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean);

#define DIMS RiderSkeletonDims.dims[skeleton]

// The standing stunt: the pelvis leans with the side slip and keeps less of its height along the jetski's up
// direction with the vertical sway, then the legs and arms are solved again.
// TODO: nonmatching, 84 wrong lines (28 with registers masked), registers only: with the original's registers,
// the scheduler gives the pelvis block the original's order (`mwcc_sched.py`). The original keeps oldX, the
// position and the up direction in f27-f31 and gives lean and k volatile registers (f10, f6), where ours gives
// them f31 and f26 and oldX f1; locals for the position, lean and k inline, k as a later web of t, offX/offY/offZ
// locals as in LeanRiderPoseBySlipMaybe, or a Vec for oldX/oldY/oldZ (also with the print), dx/dy/dz or
// moveX/moveY/moveZ didn't fix it, nor did a print of a cast of oldX, oldY, lean or k after the leg solves.
// `mwcc_explain.py`: no declaration order and no single renumbering gives the FPRs (112 of 142), so the float
// graph itself differs. GPRs: only the CSE temps of track, track * 36 and the second abdomen block's two slot
// addresses are off (r20/r21/r25).
// The print of track (the dead read keeps track a named local numbered after the later animFrame webs, 152 to 94)
// and i declared after track (94 to 83) gave the rest of the GPRs. A read of trackIds[i] there does nothing, one of
// animData->tracks[track] 86. `print_probe.py` finds no second print that helps (casts of dx/dy/lean in the
// pelvis block lower the count to 79 but raise the lines with registers masked to 40).
// The pelvis built in steps (position + k * up, then + lean * left, then + dx) gives 79 with the same 33 masked,
// lean is computed after k (83 to 84, 33 to 28 masked): the original loads the side slip after the adds of k's dot
// product. On it, the steps give 80 with 28 masked but need `pelvis.x = lean * left.x + pelvis.x`, kept out.
// Also tried on it: about 10000 sampled orders of the pelvis block (best 77 with 34 masked, the pelvis's y after
// its z), the dot product into k first then k scaled (79 and 41 masked), oldX, oldY or oldZ read again from the
// slot for dx and moveX instead of a local, with the moves before the stores (108 to 160).
// `mwcc_whatif.py`: in the scheduling before colouring, the original issues the loads of oldZ and leftDir before
// the products of k, where ours picks those on the longer path; lean and k still get f31 and f26.
// The GPRs left (r20/r21 in the track loop) and the weight/moveY swap (f29/f30) come right when the compiler
// computes track * 36 again for LerpBoneFrame instead of reusing the one of the call before it (`mwcc_whatif.py`:
// 78), but `slot->bones + track` in either call, weight computed later (also with the first Lerp's weight written
// out, as in LeanRiderPoseBySlipMaybe: 106), oldX left as the slot's reread (90) or declared last (92), or the moves
// after all three pelvis stores change nothing.
// Tried before the print: `s32 track[1]`, an inline helper for the loop body, reusing playerId or skeleton for
// track, trackIds[i] at each use, an AnimTrack* local, an s32 eventFrame, `s16 nextFrame` (two extra extsh).
// Second target: GWRJ01's copy is an earlier version of the function (variants/wrRiderStuntPose/
// BuildStandingPose.GWRJ01.c, scored with version_diff.py --against). Its pelvis block is the same code, and our spelling
// of it gives the same wrong float registers there (80 wrong, 34 masked, the rest of the function matches), so the
// cause is in the pelvis block itself, not in the event-frame code that only GWRE01 has. Its frame hints at no Vec
// pelvis and no numTracks local. On GWRJ01, k or lean inline or set from an inline helper move lean or k into a
// volatile register (k inline: 78 and 21 masked, but the products then read up.x * k), none of which helps here
// (98 to 124); statement orders (3000 sampled) and Vecs for the old position, dx/dy/dz or the moves don't fix it there.
// 2026-12-08: the pelvis block has no expression propagation to undo (lean and k are read three times, dx/dy/dz
// twice), and `mwcc_whatif.py` finds no propagation, CSE, value numbering or kept copy that brings it closer.
// 2026-12-10: the original's colouring order, read from the saved FPRs it claims for the pelvis loads (position.x,
// old x, upDir.y, position.y, upDir.z, in both builds) and from its first-coloured volatiles (old y f0, position.z
// f1, old z f2, dx f3, dy f4, dz f5), is the numbering that the old position re-read from the slot gives, with each
// move right after its pelvis component (ledger entry XYZ_xm: the IR makes the old coordinates common subexpressions
// between the jetski loads of each component). It scores 91 (28 masked) only because the old x lives through the
// whole block (42 neighbours), so it leaves the simplifier in the second scan and takes f0: the colouring replayed
// with six fewer neighbours for it gives the original's whole early group. lean and k (f10 and f6 in the original)
// must then be coloured before upDir.x (f13) and position.x, numbered above the common subexpressions, which none of
// a Vec or array for them, value helpers for k, the dot product or lean, or chained stores does. The old x can't
// live shorter in any statement order: the moves have a low height, so the scheduler before colouring issues them
// after the y and z chains (the original's final order as that order changes the model's colouring by one register).
// 2026-12-11: `&slot->bones[(s32)track]` in either of the loop's two calls (a no-op cast, kept out as a fakematch)
// stops the IR's CSE of track * 36 and gives the original's r20/r21 (84 to 78, 28 masked); no type of track or
// trackIds (int, long, u32, RiderBone, s16) does it. The pelvis as three floats or `f32 pelvis[3]` gives the Vec's
// registers (the frame only shrinks by 16), so GWRJ01's frame hint against the Vec stands.
// `position.x + k * up.x + lean * left.x + dx` scores 80 but swaps the operands of two adds (`tree_diff.py`).
// No gain (in the ledger): pointer locals for position, upDir or leftDir (83/27), the moves in dx, old or locals of
// their own (same code), `dx +=` for the pelvis, Vecs for the old position, the offset or the moves combined with
// the re-read old position, k and lean in two steps, the whole pelvis block as an inline helper (108 and worse).
// The re-read old position in all 2700 legal orders of the block: best 75/20, but with the pelvis computed z, y, x.
// Our graph rebuilt with the original's final order as the first scheduling run's still leaves 35 defs wrong, and
// no renumbering found gets k, lean and the old x right, so the original's first-run order isn't its final order.
// 2026-12-16: no block cut to move: the pelvis block and the first leg solve's arguments are one block of 120
// generated instructions (89 from the old position to the solve, `mwcc_explain.py --blocks` and `--count`), and the
// original too schedules the solve's DIMS address among the pelvis products. An f64 print of any pelvis local (the
// old position, d, k, lean, the pelvis, the moves) at any statement of the block lowers no count: no expression
// propagation to stop there, unlike BuildHandstandPose's offX.
// 2026-12-17: the ledger replayed in pairs on today's source finds nothing new: 74/28 with the (s32)track
// fakematch, and without it 80/28 at best (the pelvis sums and steps above, which swap two adds' operands).
// Also tried 2026-12-17 (in the ledger, none below 84/28): lean * leftDir as offX/offY/offZ locals set first as in
// LeanRiderPoseBySlipMaybe, or after the old position, d or k (123/71 and worse); the old position as a struct copy
// of the bone's pos, or the pelvis and abdomen stored as Vec copies (word copies, 126 and worse); the moves read
// back from the slot after the stores, or the abdomen copied from the stored pelvis (reloads, 89 and 93); the
// pelvis block's locals declared in an inner block, in 45 declaration orders (85/29 at best): named locals in an
// inner block stay in the named locals' band, below the common subexpressions where lean and k must be.
// 2026-12-17 sweep (in the ledger): a Vec pointer set just before its first use (the position before dx or before
// the pelvis, upDir before k, leftDir before the pelvis, the old position before its reads), skeleton declared first
// with trackIds and animData in a block opened after its read, an AnimTrack* local for the tracks: 83/27 at best.
// Also the event frame's if/else as a ternary (84/28, the same code and frame; other spellings 90 and 107), weight as a
// ternary on t (119).
// 2026-12-17 US/JP diff (`version_diff.py --show`): outside the US-only event-frame, weight and lerp code, the two
// copies differ only in register numbers, and in the pelvis block only in which callee-saved FPR each value gets;
// the volatile ones, lean f10 and k f6 included, are the same in both. The US frame's 16 unreferenced bytes before
// trackIds take no part: JP compiled with today's Vec pelvis and numTracks, or with an unused Vec, keeps the same
// registers (80/34, the frame only grows), and JP's frame is exact with three floats and no unused local (0xd0, ours
// 0xd8 only for the extra f26 save). So the US additions don't explain lean and k; the cause is in the shared code.
// 2026-12-17 on JP (`mwcc_explain.py` numbering): only struct members split into variables, IR lowering temps and
// inlined functions' parameters are numbered above the common subexpressions; named locals and their later webs are
// below, so k and lean must be neither. k as the dot product then `k = fac * k` (or `k *= fac`), with
// `lean = sideSlip; lean *= table`, gives the original's operand order in every product (JP 70/28, 68/23 in the
// best of 3000 orders); with lean inline 63/25 (but `left.x * lean`); k or lean as a parameter of a
// scale-and-add helper or of a helper for the rest of the block, 80/34 to 93/38. On US all of these raise the masked
// count (80/30 to 124/73, in the ledger), and lean and k keep callee-saved registers in each.
// 2026-12-17 against JP's own asm (`mwcc_explain.py --against-version GWRJ01`): `lean = sideSlip; lean *= table`
// keeps the side slip and lean in one register (an in-place fmuls), where JP has them in f12 and f10, so lean is one
// product there; the second step of k becomes a later web, numbered below the common subexpressions. With the pelvis
// block's 46 float values mapped to JP's registers by dataflow, no renumbering of our graph gives them (8 to 14 left
// wrong, also with graph edits, for JP's spelling, the two-step k and both), so JP's graph (its first schedule)
// differs from ours. 20000 sampled orders of the block on JP: best 59/32 with the pelvis computed y, z, x (US 84/21,
// the same registers; kept out, no reason for that order), 68/28 at best in x, y, z order; lean keeps f26 in each.
// 2026-12-17 `mwcc_sched.py --against-version GWRJ01` (its model now predicts this block's registers): no statement
// order gives JP's registers; its best, lean before k with the pelvis computed y, z, x, is JP 77/21 and US 85/19
// (kept out, no reason for that order; lean moved alone is US 83/33). Our pelvis block colouring replayed with any
// first-run order of its instructions and any numbering of its float values still leaves lean, k, old y, old x and
// the dot product's temporaries wrong, although JP's registers are a valid colouring of our graph: so JP's block
// holds other values or other live ranges than ours, not our values in another order.
// 2026-12-17 a fresh rewrite of the pelvis block from the asm (in the ledger): the height along up and the sway factor
// as locals, a target point on the up axis as a Vec or three floats, the sink or the lean offset as Vecs, the pelvis Vec
// moved in place from the old position, each move after its store. US 84/28 at best (the moves after each store, the
// same code), 119/66 and worse for the others; JP 70/28 at best (k never named, scale * height at each use).
// Two causes ruled out: the original's block from the first call to the leg solve keeps 113 instructions, over the 100
// that the merge after colouring allows, so it was one block before colouring too; and the solve's argument loads wait
// for the thigh stores, so the solve's spelling can't change the pelvis values' live ranges.
// 2026-12-17 (wt1, in the ledger): the explain report's best graph edits cut the old y off the dot product, as if the
// original had two old y values with one load. Only a copy can do that: no pass after colouring merges loads, but the
// peephole after it deletes an fmr whose two registers came out the same, and copies of a named local never coalesce
// (named locals are below the coalescing window). The pelvis Vec loaded with the old y and copied into oldY after dy
// (`pelvis.y = slot->...pos.y; dy = pelvis.y - ...; oldY = pelvis.y;`) does this: no fmr is left, and the old y and the
// position's z take the original's f0 and f1. But the old x stays among the first coloured (f2, original f28), which
// shifts the rest by one, and lean and k keep f31 and f26 (88/28; with the old x and z copied too, or z only, 87 to
// 92). The old y read for dy straight from the slot, with oldY read again after it (an IR common subexpression), gives
// the same f0 and f1 but leaves oldY's dead slot in the frame (108/48). Lead 2 (spill costs): k or lean scaled in place
// (83/40, 84/33), the moves holding the old position first (106 and worse); none moves the old x out of that group.
// 2026-12-17 (wt1, in the ledger as oldy_copy): on the old y copy, the old x is never picked first by the second simplify
// pass (spill cost 5 over degree 42, the old z's 5/44 is lower); in the replay only a degree 40 higher moves it, and with
// the dz edit that goes with it 32 of 39 wrong float registers stay wrong, so the copy alone can't be the answer.
// The old x copied through the Vec too, the copies at each point (the scheduler puts each fmr just before its move),
// the old x loaded last or with its move first, or an IR common subexpression for the old x or z (re-read for dx or
// dz) keep it in that group: 84/28 at best. The copy needs the pelvis as a Vec (struct members split into variables
// coalesce, named locals don't), and on GWRJ01, which has three floats and no Vec, it gives 95/34 (80/34 without);
// with a Vec there, 85/34 and worse.
// Since the two builds' pelvis blocks are the same code, the old y copy is probably not the original's spelling.
// 2026-12-17 (wt1, in the ledger): the operand orders of every commutative operation (the dot product's terms in all
// orders and groupings, each product's operands, the factor, lean, the pelvis sums) give the same instructions or
// swapped operands: US 83/28 at best (dy's term first, tree_diff clean), JP 76/34 (dx, dz, dy), and with the two-step
// k and lean on JP no better than 70/28. The moves after the stores, in z, y, x order or held in the old locals, and
// the old reads in other orders or each before its d: US 84/28 and worse, JP 79/34 at best.
s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 track;
    s32 i;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    Vec pelvis; // the pelvis's new position
    s32 numTracks;
    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, BONE_RIGHT_FOREARM };
    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];
    BoneFrame full;
    BoneFrame yawOnly;
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;
    AnimFrame* animFrame;
    s32 nextFrame;
    u16 eventFrame;
    f32 oldX;
    f32 oldZ;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 oldY;
    f32 k;
    f32 lean;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    f32 weight;
    f32 t;

    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    oldX = slot->bones[BONE_PELVIS].pos.x;
    oldY = slot->bones[BONE_PELVIS].pos.y;
    oldZ = slot->bones[BONE_PELVIS].pos.z;
    dx = oldX - jetSki->position.x;
    dy = oldY - jetSki->position.y;
    dz = oldZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];
    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));
    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));
    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));
    slot->bones[BONE_PELVIS].pos.x = pelvis.x;
    moveX = pelvis.x - oldX;
    moveY = pelvis.y - oldY;
    moveZ = pelvis.z - oldZ;
    slot->bones[BONE_PELVIS].pos.y = pelvis.y;
    slot->bones[BONE_PELVIS].pos.z = pelvis.z;
    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;
    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;
    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;
    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;
    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;
    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;
    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;
    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;
    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;

    // The legs, bent towards the up direction of the thighs
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, &slot->bones[BONE_LEFT_SHIN].pos.y, &slot->bones[BONE_LEFT_SHIN].pos.z, slot->bones[BONE_LEFT_THIGH].pos.x,
                        slot->bones[BONE_LEFT_THIGH].pos.y, slot->bones[BONE_LEFT_THIGH].pos.z, slot->bones[BONE_LEFT_FOOT].pos.x, slot->bones[BONE_LEFT_FOOT].pos.y,
                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_LEFT_THIGH].up.x,
                        slot->bones[BONE_LEFT_THIGH].up.y, slot->bones[BONE_LEFT_THIGH].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, &slot->bones[BONE_RIGHT_SHIN].pos.y, &slot->bones[BONE_RIGHT_SHIN].pos.z, slot->bones[BONE_RIGHT_THIGH].pos.x,
                        slot->bones[BONE_RIGHT_THIGH].pos.y, slot->bones[BONE_RIGHT_THIGH].pos.z, slot->bones[BONE_RIGHT_FOOT].pos.x, slot->bones[BONE_RIGHT_FOOT].pos.y,
                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_RIGHT_THIGH].up.x,
                        slot->bones[BONE_RIGHT_THIGH].up.y, slot->bones[BONE_RIGHT_THIGH].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_THIGH].dir, slot->bones[BONE_LEFT_SHIN].pos, slot->bones[BONE_LEFT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_THIGH].dir, slot->bones[BONE_RIGHT_SHIN].pos, slot->bones[BONE_RIGHT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_SHIN].dir, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_SHIN].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_SHIN].dir, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_SHIN].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_SHIN]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);

    // Around the event frames, the abdomen and the upper body keep part of the jetski's yaw only
    if (frame <= (eventFrame = RiderAnimEventFrames[jetSki->character][11])) {
        eventFrame = RiderAnimEventFrames[jetSki->character][10];
    }
    t = fabsf(eventFrame - frame) / 7.0f;
    weight = 0.75f * (1.0f - t);
    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);
    }
    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;
    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;
    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;
    slot->bones[BONE_ABDOMEN].pos.x += moveX;
    slot->bones[BONE_ABDOMEN].pos.y += moveY;
    slot->bones[BONE_ABDOMEN].pos.z += moveZ;
    numTracks = 5;
    for (i = 0; i < numTracks; i++) {
        track = trackIds[i];
        DEBUG_PRINT("track %d\n", (int)track);
        if (t <= 1.0f && animData->tracks[track] != NULL) {
            animFrame = &animData->tracks[track]->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &trackFull);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &trackYawOnly);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[track]);
            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, weight);
        }
        slot->bones[track].pos.x += moveX;
        slot->bones[track].pos.y += moveY;
        slot->bones[track].pos.z += moveZ;
    }
    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full2, &yawOnly2, 0.5f * weight);
    }

    // The arms, bent away from the up direction of the upper arms
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_FOREARM].pos.x, &slot->bones[BONE_LEFT_FOREARM].pos.y, &slot->bones[BONE_LEFT_FOREARM].pos.z, slot->bones[BONE_LEFT_UPPER_ARM].pos.x,
                        slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_UPPER_ARM].pos.z, slot->bones[BONE_LEFT_HAND].pos.x, slot->bones[BONE_LEFT_HAND].pos.y,
                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, -slot->bones[BONE_LEFT_UPPER_ARM].up.x,
                        -slot->bones[BONE_LEFT_UPPER_ARM].up.y, -slot->bones[BONE_LEFT_UPPER_ARM].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, &slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z, slot->bones[BONE_RIGHT_UPPER_ARM].pos.x,
                        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_UPPER_ARM].pos.z, slot->bones[BONE_RIGHT_HAND].pos.x, slot->bones[BONE_RIGHT_HAND].pos.y,
                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, -slot->bones[BONE_RIGHT_UPPER_ARM].up.x,
                        -slot->bones[BONE_RIGHT_UPPER_ARM].up.y, -slot->bones[BONE_RIGHT_UPPER_ARM].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_UPPER_ARM].dir, slot->bones[BONE_LEFT_FOREARM].pos, slot->bones[BONE_LEFT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_FOREARM].dir, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_FOREARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_UPPER_ARM].dir, slot->bones[BONE_RIGHT_FOREARM].pos, slot->bones[BONE_RIGHT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_FOREARM].dir, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_FOREARM].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOREARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOREARM]);
    if (frame == RiderAnimEventFrames[jetSki->character][11]) {
        nextFrame = -1;
    }
    return nextFrame;
}

s32 BuildBackwardsPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim >= 26) {
        return -1;
    }
    eventFrame = RiderAnimEventFrames[jetSki->character][4];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 10) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 10) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * BackwardsSlipLean[jetSki->character];
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][4], weight);
    jetSki->riderJoints[JOINT_PELVIS].mode = 1;
    return nextFrame;
}

// The handstand pose blended in and out around the handstand event frames
BoneFrame HandstandPoseBones[20];
PoseSlot HandstandPoseSlot = { 20, HandstandPoseBones };

// The handstand: between its first and last event frames, the jetski's tracks are sampled, the elbows lean with
// the side slip and the vertical sway, and the arms, the spine and the legs are solved again.
// Then it blends in and out of the plain handstand pose.
// skeleton is read before the track arrays are filled, and jetSki is declared after handstand and animData: the
// original numbers jetSki's register below theirs, so the arrays and dist are declared in a block after the read.
// The print of the lean offset keeps offX a variable: without it the IR's expression propagation moves
// `lean * jetSki->leftDir.x` into the left elbow's x and makes it a CSE temp that takes offX's register.
// The elbow is stored inside the expressions for ex, ey and ez, as BuildHoldOnPose stores its steering base, which
// cuts the scheduler's block where the original's is (accepted by the user, 2026-12-11).
s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    s32 skeleton;
    PoseSlot* handstand = &HandstandPoseSlot;
    AnimData* animData;
    JetSki* jetSki = &JetSkis[playerId];
    BoneFrame* shoulder;
    BoneFrame* elbow;
    BoneFrame* hand;
    AnimTrack* track;
    AnimFrame* animFrame;
    s32 nextFrame;
    s32 i;
    s32 id;
    f32 dx;
    f32 k;
    f32 dy;
    f32 dz;
    f32 rdx;
    f32 rk;
    f32 rdy;
    f32 rdz;
    f32 lean;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 hint0x;
    f32 hint0y;
    f32 hint0z;
    f32 hint1x;
    f32 hint1y;
    f32 hint1z;
    f32 ex;
    f32 ey;
    f32 ez;
    f32 scale;
    f32 moveX;
    f32 moveY;
    f32 moveZ;
    s32 start;
    f32 range;

    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    {
        s32 fullTracks[11] = { BONE_LEFT_HAND, BONE_LEFT_FOREARM, BONE_LEFT_UPPER_ARM, BONE_RIGHT_HAND,
                               BONE_RIGHT_FOREARM, BONE_RIGHT_UPPER_ARM, BONE_CHEST, BONE_NECK,
                               BONE_JETSKI, BONE_STEERING_COLUMN, BONE_HANDLEBAR };
        f32 dist;
        s32 yawOnlyTracks[9] = { BONE_LEFT_FOOT, BONE_LEFT_SHIN, BONE_LEFT_THIGH, BONE_RIGHT_FOOT, BONE_RIGHT_SHIN,
                                 BONE_RIGHT_THIGH, BONE_PELVIS, BONE_ABDOMEN, BONE_HEAD };

        if (anim >= 26) {
            return -1;
        }
        animData = RiderAnimSets[skeleton][anim];
        if (frame < RiderAnimEventFrames[jetSki->character][0] || frame > RiderAnimEventFrames[jetSki->character][2]) {
            return SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
        }
        for (i = 0; i < 11; i++) {
            id = fullTracks[i];
            track = animData->tracks[id];
            if (track != NULL) {
                animFrame = &track->frames[frame];
                JetSkiLocalToWorldForAnimation(jetSki, animFrame, &slot->bones[id]);
            }
        }
        for (i = 0; i < 9; i++) {
            id = yawOnlyTracks[i];
            track = animData->tracks[id];
            if (track != NULL) {
                animFrame = &track->frames[frame];
                AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[id]);
            }
        }
        nextFrame = frame + 1;
        if (nextFrame >= animData->tracks[0]->numFrames) {
            nextFrame = -1;
        }

        // The elbows lean with the side slip, and lose their height along the jetski's up direction as the
        // vertical sway drops; they stay within reach of the hands
        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;
        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;
        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;
        shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];
        elbow = &slot->bones[BONE_LEFT_FOREARM];
        hand = &slot->bones[BONE_LEFT_HAND];
        hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);
        hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);
        hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);
        shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];
        elbow = &slot->bones[BONE_RIGHT_FOREARM];
        hand = &slot->bones[BONE_RIGHT_HAND];
        hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);
        hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);
        hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);
        lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];
        offX = lean * jetSki->leftDir.x;
        offY = lean * jetSki->leftDir.y;
        offZ = lean * jetSki->leftDir.z;
        DEBUG_PRINT("off %f %f %f\n", (f64)offX, (f64)offY, (f64)offZ);
        k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
        ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;
        ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;
        ez = (slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z)) - slot->bones[BONE_LEFT_HAND].pos.z;
        if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
            dist = sqrtf(ex * ex + ey * ey + ez * ez);
            scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;
            slot->bones[BONE_LEFT_FOREARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + scale * ex;
            slot->bones[BONE_LEFT_FOREARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + scale * ey;
            slot->bones[BONE_LEFT_FOREARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + scale * ez;
        }
        rdx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->position.x;
        rdy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->position.y;
        rdz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;
        rk = (jetSki->riderVertSwayRatio - 1.0f) * (rdx * jetSki->upDir.x + rdy * jetSki->upDir.y + rdz * jetSki->upDir.z);
        ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + rdx + rk * jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;
        ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + rdy + rk * jetSki->upDir.y)) - slot->bones[BONE_RIGHT_HAND].pos.y;
        ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + rdz + rk * jetSki->upDir.z)) - slot->bones[BONE_RIGHT_HAND].pos.z;
        if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength)) {
            dist = sqrtf(ex * ex + ey * ey + ez * ez);
            scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;
            slot->bones[BONE_RIGHT_FOREARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + scale * ex;
            slot->bones[BONE_RIGHT_FOREARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + scale * ey;
            slot->bones[BONE_RIGHT_FOREARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + scale * ez;
        }
    }

    // The shoulders follow the elbows halfway
    moveX = 0.5f * (slot->bones[BONE_RIGHT_FOREARM].pos.x + (slot->bones[BONE_LEFT_FOREARM].pos.x - slot->bones[BONE_LEFT_UPPER_ARM].pos.x) - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x);
    moveY = 0.5f * (slot->bones[BONE_RIGHT_FOREARM].pos.y + (slot->bones[BONE_LEFT_FOREARM].pos.y - slot->bones[BONE_LEFT_UPPER_ARM].pos.y) - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);
    moveZ = 0.5f * (slot->bones[BONE_RIGHT_FOREARM].pos.z + (slot->bones[BONE_LEFT_FOREARM].pos.z - slot->bones[BONE_LEFT_UPPER_ARM].pos.z) - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);
    slot->bones[BONE_LEFT_UPPER_ARM].pos.x += moveX;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.y += moveY;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.z += moveZ;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x += moveX;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y += moveY;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z += moveZ;
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_FOREARM].pos.x, &slot->bones[BONE_LEFT_FOREARM].pos.y, &slot->bones[BONE_LEFT_FOREARM].pos.z, slot->bones[BONE_LEFT_UPPER_ARM].pos.x,
                        slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_UPPER_ARM].pos.z, slot->bones[BONE_LEFT_HAND].pos.x, slot->bones[BONE_LEFT_HAND].pos.y,
                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint0x, hint0y, hint0z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, &slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z, slot->bones[BONE_RIGHT_UPPER_ARM].pos.x,
                        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_UPPER_ARM].pos.z, slot->bones[BONE_RIGHT_HAND].pos.x, slot->bones[BONE_RIGHT_HAND].pos.y,
                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint1x, hint1y, hint1z);
    VEC3_SUB(slot->bones[BONE_LEFT_UPPER_ARM].dir, slot->bones[BONE_LEFT_FOREARM].pos, slot->bones[BONE_LEFT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_FOREARM].dir, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_FOREARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_UPPER_ARM].dir, slot->bones[BONE_RIGHT_FOREARM].pos, slot->bones[BONE_RIGHT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_FOREARM].dir, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_FOREARM].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOREARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOREARM]);

    // The spine is rebuilt from the chest, and the pelvis follows it
    slot->bones[BONE_CHEST].pos.x += moveX;
    slot->bones[BONE_CHEST].pos.y += moveY;
    slot->bones[BONE_CHEST].pos.z += moveZ;
    slot->bones[BONE_ABDOMEN].pos.x = slot->bones[BONE_CHEST].pos.x - slot->bones[BONE_ABDOMEN].dir.x * DIMS.abdomenLength;
    slot->bones[BONE_ABDOMEN].pos.y = slot->bones[BONE_CHEST].pos.y - slot->bones[BONE_ABDOMEN].dir.y * DIMS.abdomenLength;
    slot->bones[BONE_ABDOMEN].pos.z = slot->bones[BONE_CHEST].pos.z - slot->bones[BONE_ABDOMEN].dir.z * DIMS.abdomenLength;
    VEC3_ADD_SCALED(slot->bones[BONE_NECK].pos, slot->bones[BONE_CHEST].pos, slot->bones[BONE_CHEST].dir, DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck);
    VEC3_ADD_SCALED(slot->bones[BONE_HEAD].pos, slot->bones[BONE_NECK].pos, slot->bones[BONE_NECK].dir, DIMS.neckLength);
    moveX = slot->bones[BONE_ABDOMEN].pos.x - slot->bones[BONE_PELVIS].pos.x;
    moveY = slot->bones[BONE_ABDOMEN].pos.y - slot->bones[BONE_PELVIS].pos.y;
    moveZ = slot->bones[BONE_ABDOMEN].pos.z - slot->bones[BONE_PELVIS].pos.z;
    VEC3_SET(slot->bones[BONE_PELVIS].pos, slot->bones[BONE_ABDOMEN].pos);
    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;
    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;
    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;
    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;
    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;
    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;

    // The feet move with the pelvis, with less height along the jetski's up direction
    dx = slot->bones[BONE_LEFT_FOOT].pos.x + moveX - jetSki->position.x;
    dy = slot->bones[BONE_LEFT_FOOT].pos.y + moveY - jetSki->position.y;
    dz = slot->bones[BONE_LEFT_FOOT].pos.z + moveZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    slot->bones[BONE_LEFT_FOOT].pos.x = dx + jetSki->position.x + k * jetSki->upDir.x;
    slot->bones[BONE_LEFT_FOOT].pos.y = dy + jetSki->position.y + k * jetSki->upDir.y;
    slot->bones[BONE_LEFT_FOOT].pos.z = dz + jetSki->position.z + k * jetSki->upDir.z;
    dx = slot->bones[BONE_RIGHT_FOOT].pos.x + moveX - jetSki->position.x;
    dy = slot->bones[BONE_RIGHT_FOOT].pos.y + moveY - jetSki->position.y;
    dz = slot->bones[BONE_RIGHT_FOOT].pos.z + moveZ - jetSki->position.z;
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);
    slot->bones[BONE_RIGHT_FOOT].pos.x = dx + jetSki->position.x + k * jetSki->upDir.x;
    slot->bones[BONE_RIGHT_FOOT].pos.y = dy + jetSki->position.y + k * jetSki->upDir.y;
    slot->bones[BONE_RIGHT_FOOT].pos.z = dz + jetSki->position.z + k * jetSki->upDir.z;
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, &slot->bones[BONE_LEFT_SHIN].pos.y, &slot->bones[BONE_LEFT_SHIN].pos.z, slot->bones[BONE_LEFT_THIGH].pos.x,
                        slot->bones[BONE_LEFT_THIGH].pos.y, slot->bones[BONE_LEFT_THIGH].pos.z, slot->bones[BONE_LEFT_FOOT].pos.x, slot->bones[BONE_LEFT_FOOT].pos.y,
                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_LEFT_THIGH].up.x,
                        slot->bones[BONE_LEFT_THIGH].up.y, slot->bones[BONE_LEFT_THIGH].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, &slot->bones[BONE_RIGHT_SHIN].pos.y, &slot->bones[BONE_RIGHT_SHIN].pos.z, slot->bones[BONE_RIGHT_THIGH].pos.x,
                        slot->bones[BONE_RIGHT_THIGH].pos.y, slot->bones[BONE_RIGHT_THIGH].pos.z, slot->bones[BONE_RIGHT_FOOT].pos.x, slot->bones[BONE_RIGHT_FOOT].pos.y,
                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_RIGHT_THIGH].up.x,
                        slot->bones[BONE_RIGHT_THIGH].up.y, slot->bones[BONE_RIGHT_THIGH].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_THIGH].dir, slot->bones[BONE_LEFT_SHIN].pos, slot->bones[BONE_LEFT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_THIGH].dir, slot->bones[BONE_RIGHT_SHIN].pos, slot->bones[BONE_RIGHT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_SHIN].dir, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_SHIN].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_SHIN].dir, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_SHIN].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_SHIN]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);

    // Blend in from the handstand pose until the middle event frame, then back out to it
    if (frame >= RiderAnimEventFrames[jetSki->character][0] && frame <= RiderAnimEventFrames[jetSki->character][1]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        start = RiderAnimEventFrames[jetSki->character][0];
        range = RiderAnimEventFrames[jetSki->character][1] - start;
        if (range > 0.0f) {
            BlendPoseSlotsMaybe(slot, handstand, slot, (frame - start) / range);
        }
    } else if (frame > RiderAnimEventFrames[jetSki->character][1] && frame <= RiderAnimEventFrames[jetSki->character][2]) {
        nextFrame = SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame);
        start = RiderAnimEventFrames[jetSki->character][1];
        range = RiderAnimEventFrames[jetSki->character][2] - start;
        if (range > 0.0f) {
            BlendPoseSlotsMaybe(slot, slot, handstand, (frame - start) / range);
        }
    }
    return nextFrame;
}

s32 BuildHeelClickerPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    if (anim >= 26) {
        return -1;
    }
    return SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
}

s32 BuildCowboyPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim != ANIM_COWBOY) {
        return -1;
    }
    eventFrame = RiderAnimEventFrames[jetSki->character][14];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 5) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 5) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * CowboySlipLean[jetSki->character];
    if (weight > 4.0f) {
        weight = 4.0f;
    } else if (weight < -4.0f) {
        weight = -4.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][14], weight);
    return nextFrame;
}

s32 BuildBulletPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim != ANIM_BULLET) {
        return -1;
    }
    eventFrame = RiderAnimEventFrames[jetSki->character][15];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 5) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 5) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * BulletSlipLean[jetSki->character];
    if (weight > 5.0f) {
        weight = 5.0f;
    } else if (weight < -5.0f) {
        weight = -5.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][15], weight);
    jetSki->riderJoints[JOINT_SPINE].mode = 1;
    jetSki->riderJoints[JOINT_PELVIS].mode = 1;
    return nextFrame;
}

// Swings the knee (mid) of a leg sideways by bend, and moves the foot (end) with it as long as the leg doesn't
// get longer.
// TODO: may be a fakematch (accepted by the user, 2026-12-10): the foot print matches (5 wrong lines to 0, registers only), but it spells the offset
// `k * dx` where `e.x` was just set (`end->pos.x + e.x` gives 9), and it prints x alone (y or z too give 9 to 20).
// It must read dx inside a larger expression right after `e.x = k * dx;`: `-(k * dx)`, `(double)(k * dx)` or
// `(k * dx) * (k * dx)` match too, a bare `k * dx` gives 20, and before the e.x line 67.
// Without it, dx and e.x swap f28 and f31: the original makes e.x's CSE temp first and dx's after dz's.
void BendLegForLeanMaybe(JetSki* jetSki, BoneFrame* root, BoneFrame* mid, BoneFrame* end, f32 bend, f32 t) {
    Vec newEnd;
    Vec toEnd;
    Vec toMid;
    Vec e;
    Vec side;
    Vec up;
    Vec dir;
    Vec newDir;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    f32 swing;
    f32 k;
    f32 len;
    f32 dx;
    f32 dy;
    f32 dz;
    PAD_STACK(16);

    swing = 0.05f * (bend - 0.01f * t);
    VEC3_SUB(toEnd, end->pos, root->pos);
    VEC3_SUB(toMid, mid->pos, root->pos);
    k = PSVECDotProduct(&toMid, &toEnd);
    k = t * PSVECSquareMag(&toEnd) / k;
    VEC3_SET(dir, root->dir);
    VEC3_SET(up, root->up);
    PSVECCrossProduct(&up, &dir, &side);
    PSVECNormalize(&side, &side);
    newDir.x = dir.x + swing * side.x;
    newDir.y = dir.y + swing * side.y;
    newDir.z = dir.z + swing * side.z;
    PSVECNormalize(&newDir, &newDir);
    len = RiderSkeletonDims.dims[skeleton].thighLength;
    dx = (root->pos.x + newDir.x * len) - mid->pos.x;
    dy = (root->pos.y + newDir.y * len) - mid->pos.y;
    dz = (root->pos.z + newDir.z * len) - mid->pos.z;
    e.x = k * dx;
    DEBUG_PRINT("foot x %f\n", end->pos.x + k * dx);
    e.y = k * dy;
    e.z = k * dz;
    newEnd.x = toEnd.x + e.x;
    newEnd.y = toEnd.y + e.y;
    newEnd.z = toEnd.z + e.z;
    if (PSVECSquareMag(&newEnd) > PSVECSquareMag(&toEnd)) {
        return;
    }
    mid->pos.x += dx;
    mid->pos.y += dy;
    mid->pos.z += dz;
    end->pos.x += e.x;
    end->pos.y += e.y;
    end->pos.z += e.z;
}

// Moves the pelvis sideways by lean, keeping its distance to the jetski, moves the hips with it and lifts one
// foot, then solves the legs; near eventFrame, the abdomen and the upper body keep part of the jetski's yaw
// only, and the arms are solved again.
void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, f32 lean) {
    f32 dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
    f32 dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
    f32 dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
    s32 i;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    f32 dist = sqrtf(dx * dx + dy * dy + dz * dz);
    s32 track;
    BoneFrame* root;
    BoneFrame* mid;
    BoneFrame* end;
    BoneFrame* shoulder;
    BoneFrame* elbow;
    BoneFrame* hand;
    AnimFrame* animFrame;
    s32 numTracks;
    f32 newDist;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 oldX;
    f32 oldY;
    f32 oldZ;
    f32 scale;
    f32 moveZ;
    f32 moveY;
    f32 moveX;
    f32 t;
    f32 shinLenSq;
    f32 thighLenSq;
    f32 upperArmLenSq;
    f32 forearmLenSq;
    f32 hintX;
    f32 hintY;
    f32 hintZ;
    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, BONE_RIGHT_FOREARM };
    BoneFrame full;
    BoneFrame yawOnly;
    BoneFrame trackFull;
    BoneFrame trackYawOnly;
    BoneFrame full2;
    BoneFrame yawOnly2;

    offX = lean * jetSki->leftDir.x;
    offY = lean * jetSki->leftDir.y;
    offZ = lean * jetSki->leftDir.z;
    oldX = slot->bones[BONE_PELVIS].pos.x;
    oldY = slot->bones[BONE_PELVIS].pos.y;
    oldZ = slot->bones[BONE_PELVIS].pos.z;
    slot->bones[BONE_PELVIS].pos.x += offX;
    slot->bones[BONE_PELVIS].pos.y += offY;
    slot->bones[BONE_PELVIS].pos.z += offZ;
    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
    newDist = sqrtf(dx * dx + dy * dy + dz * dz);
    scale = dist / newDist;
    slot->bones[BONE_PELVIS].pos.x = jetSki->position.x + dx * scale;
    slot->bones[BONE_PELVIS].pos.y = jetSki->position.y + dy * scale;
    slot->bones[BONE_PELVIS].pos.z = jetSki->position.z + dz * scale;
    moveX = slot->bones[BONE_PELVIS].pos.x - oldX;
    moveY = slot->bones[BONE_PELVIS].pos.y - oldY;
    moveZ = slot->bones[BONE_PELVIS].pos.z - oldZ;
    if (jetSki->anim == ANIM_BACKWARDS && jetSki->animFrame >= RiderAnimEventFrames[jetSki->character][4] - 5 &&
        jetSki->animFrame <= RiderAnimEventFrames[jetSki->character][4] + 5) {
        dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
        dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
        dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
        // TODO: the negative lean pushes the pelvis out instead of pulling it in (maybe a bug)
        if (lean > 0.01f) {
            scale = 1.0 - 0.005 * (lean - 0.01f);
        } else if (lean < -0.01f) {
            scale = 1.0 - 0.005 * (0.01f + lean);
        } else {
            scale = 1.0f;
        }
        slot->bones[BONE_PELVIS].pos.x = jetSki->position.x + dx * scale;
        slot->bones[BONE_PELVIS].pos.y = jetSki->position.y + dy * scale;
        slot->bones[BONE_PELVIS].pos.z = jetSki->position.z + dz * scale;
        moveX = slot->bones[BONE_PELVIS].pos.x - oldX;
        moveY = slot->bones[BONE_PELVIS].pos.y - oldY;
        moveZ = slot->bones[BONE_PELVIS].pos.z - oldZ;
        if (lean > 0.01f) {
            BendLegForLeanMaybe(jetSki, &slot->bones[BONE_LEFT_THIGH], &slot->bones[BONE_LEFT_SHIN], &slot->bones[BONE_LEFT_FOOT], lean, 1.0f);
        }
        if (lean < -0.01f) {
            BendLegForLeanMaybe(jetSki, &slot->bones[BONE_RIGHT_THIGH], &slot->bones[BONE_RIGHT_SHIN], &slot->bones[BONE_RIGHT_FOOT], lean, -1.0f);
        }
    }
    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;
    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;
    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;
    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;
    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;
    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;
    if (lean < 0.0f) {
        slot->bones[BONE_RIGHT_FOOT].pos.x -= lean * jetSki->upDir.x;
        slot->bones[BONE_RIGHT_FOOT].pos.y -= lean * jetSki->upDir.y;
        slot->bones[BONE_RIGHT_FOOT].pos.z -= lean * jetSki->upDir.z;
    } else {
        slot->bones[BONE_LEFT_FOOT].pos.x += lean * jetSki->upDir.x;
        slot->bones[BONE_LEFT_FOOT].pos.y += lean * jetSki->upDir.y;
        slot->bones[BONE_LEFT_FOOT].pos.z += lean * jetSki->upDir.z;
    }

    // The legs
    root = &slot->bones[BONE_LEFT_THIGH];
    mid = &slot->bones[BONE_LEFT_SHIN];
    end = &slot->bones[BONE_LEFT_FOOT];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    shinLenSq = RiderSkeletonDims.dims[skeleton].shinLength * RiderSkeletonDims.dims[skeleton].shinLength;
    thighLenSq = RiderSkeletonDims.dims[skeleton].thighLength * RiderSkeletonDims.dims[skeleton].thighLength;
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, thighLenSq, shinLenSq, hintX, hintY, hintZ);
    VEC3_SUB(root->dir, mid->pos, root->pos);
    OrthonormalizeBoneFrame(root);
    VEC3_SUB(mid->dir, end->pos, mid->pos);
    OrthonormalizeBoneFrame(mid);
    root = &slot->bones[BONE_RIGHT_THIGH];
    mid = &slot->bones[BONE_RIGHT_SHIN];
    end = &slot->bones[BONE_RIGHT_FOOT];
    hintX = mid->pos.x - 0.5 * (root->pos.x + end->pos.x);
    hintY = mid->pos.y - 0.5 * (root->pos.y + end->pos.y);
    hintZ = mid->pos.z - 0.5 * (root->pos.z + end->pos.z);
    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, root->pos.z, end->pos.x,
                        end->pos.y, end->pos.z, thighLenSq, shinLenSq, hintX, hintY, hintZ);
    VEC3_SUB(root->dir, mid->pos, root->pos);
    OrthonormalizeBoneFrame(root);
    VEC3_SUB(mid->dir, end->pos, mid->pos);
    OrthonormalizeBoneFrame(mid);

    // Near the event frame, the abdomen and the upper body keep part of the jetski's yaw only
    t = fabsf(eventFrame - frame) / 10.0f;
    if (t <= 1.0f && anim->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &anim->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, 0.75f * (1.0f - t));
    }
    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;
    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;
    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;
    slot->bones[BONE_ABDOMEN].pos.x += moveX;
    slot->bones[BONE_ABDOMEN].pos.y += moveY;
    slot->bones[BONE_ABDOMEN].pos.z += moveZ;
    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;
    for (i = 0; i < numTracks; i++) {
        track = trackIds[i];
        if (t <= 1.0f && anim->tracks[track] != NULL) {
            animFrame = &anim->tracks[track]->frames[frame];
            JetSkiLocalToWorldForAnimation(jetSki, animFrame, &trackFull);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &trackYawOnly);
            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[track]);
            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, 0.75f * (1.0f - t));
        }
        slot->bones[track].pos.x += moveX;
        slot->bones[track].pos.y += moveY;
        slot->bones[track].pos.z += moveZ;
    }
    if (t <= 1.0f && anim->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &anim->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full2, &yawOnly2, 0.375f * (1.0f - t));
    }

    // The arms
    hintX = slot->bones[BONE_LEFT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x + slot->bones[BONE_LEFT_HAND].pos.x);
    hintY = slot->bones[BONE_LEFT_FOREARM].pos.y - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + slot->bones[BONE_LEFT_HAND].pos.y);
    hintZ = slot->bones[BONE_LEFT_FOREARM].pos.z - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + slot->bones[BONE_LEFT_HAND].pos.z);
    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];
    elbow = &slot->bones[BONE_LEFT_FOREARM];
    hand = &slot->bones[BONE_LEFT_HAND];
    upperArmLenSq = RiderSkeletonDims.dims[skeleton].upperArmLength * RiderSkeletonDims.dims[skeleton].upperArmLength;
    forearmLenSq = RiderSkeletonDims.dims[skeleton].forearmLength * RiderSkeletonDims.dims[skeleton].forearmLength;
    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, shoulder->pos.y, shoulder->pos.z, hand->pos.x,
                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, hintZ);
    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);
    OrthonormalizeBoneFrame(shoulder);
    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);
    OrthonormalizeBoneFrame(elbow);
    elbow = &slot->bones[BONE_RIGHT_FOREARM];
    hintX = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);
    hintY = elbow->pos.y - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);
    hintZ = elbow->pos.z - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);
    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];
    hand = &slot->bones[BONE_RIGHT_HAND];
    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, shoulder->pos.y, shoulder->pos.z, hand->pos.x,
                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, hintZ);
    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);
    OrthonormalizeBoneFrame(shoulder);
    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);
    OrthonormalizeBoneFrame(elbow);
}

s32 BuildFlipSubPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* animData;
    s32 eventFrame;
    f32 weight;
    s32 nextFrame;

    if (anim != ANIM_FLIP_SUB) {
        return -1;
    }
    eventFrame = RiderAnimEventFrames[jetSki->character][16];
    animData = RiderAnimSets[skeleton][anim];
    if (frame < eventFrame) {
        if (frame <= eventFrame - 5) {
            weight = 0.0f;
        } else {
            weight = 1.0f - (eventFrame - frame) / 10.0f;
        }
    } else if (frame >= eventFrame + 5) {
        weight = 0.0f;
    } else {
        weight = 1.0f - (frame - eventFrame) / 10.0f;
    }
    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    weight *= jetSki->sideSlipMaybe * FlipSubSlipLean[jetSki->character];
    if (weight > 4.0f) {
        weight = 4.0f;
    } else if (weight < -4.0f) {
        weight = -4.0f;
    }
    LeanRiderPoseBySlipMaybe(jetSki, animData, slot, frame, RiderAnimEventFrames[jetSki->character][16], weight);
    return nextFrame;
}
