# Addresses

How an address is built: index arithmetic, field offsets folded into a displacement or kept in a base register, pointer locals against indexing, `sda21` against `lis; addi`, one array against separate objects.
Split from [loads-stores-cse.md](loads-stores-cse.md), which has the extra and missing loads.
Pooled bases are in [pooling.md](pooling.md), pointers stepped in loops in [loop-pointers.md](loop-pointers.md), and the registers of pointer locals in [pointer-locals.md](pointer-locals.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **`mulli rT, rI, size; addi rT, rT, k * size; add rT, rBase, rT` is `p + k + i`, not `&p[k + i]`.**
  The index form adds first (`addi rT, rI, k; mulli rT, rT, size; add`).
  Seen here: `DrawTexturedQuad(ResultSpriteTable + 9 + JetSkis[i].character)` (and `+ 8 + rank`, `+ 47 + winner`) in DrawMultiplayerResultsScreen and DrawChampionshipResultsScreen; `&(ResultSpriteTable + 9)[i]` and `&ResultSpriteTable[i] + 9` compile the same, `&ResultSpriteTable[i + 9]` doesn't.
  A store like `ResultSpriteTable[8 + i].color = c` folds the constant into the offset either way.
- **`addi rT, rI, k; add rT, rBase, rT; lbz 0x0(rT)` for a byte array is `p[i + k]` written in the access, not a pointer local.**
  Seen here: `u8* p = frame + (i + 4); data = *p;` gave `add rT, frame, i` and then `lbzu rD, 0x4(rT)`, and `frame[i + 4]` gave the original's `addi; add; lbz` (AdpDecodeStereo, 12 masked wrong lines to 7).
- **`subi rT, rIdx, 1; slwi rT, rT, 2` for a neighbour cell, where ours has `slwi rT, rIdx, 2; subi rT, rT, 4`, is the `- 1` written on the column, not on the whole index.**
  MWCC folds `(i + k) * size` into `i * size + k * size` in an address (`IroTransform_CombineEAddTerms`), so `grid[idx - 1]` and `grid[(y << 7) + x - 1]` fold; `grid[(y << 7) + (x - 1)]` is not of that shape, and CSE then reuses `(y << 7) + x` and subtracts 1 before the shift.
  Seen here: `WaveBGRippleGrid[(gy << 7) + (gx - 1)]` and `(gx + 1)` (WaveBGUpdateRippleEmitters, 152 to 116 in try_variants).
- **An index sum `add rD, rRow, rCol` (the row term first) where ours has `add rD, rCol, rRow` can be the row written as a shift**: `table[((cellZ + 1) << 6) + cellX + 1]` kept the row first, where `(cellZ + 1) * 64 + cellX + 1` and `cellX + 1 + (cellZ + 1) * 64` put `cellX` first (GetWakeHeightAt, 4 wrong lines to 0 on the try_variants scale; the same function shifts its fixed-point values by 6 elsewhere).
- **`lbzx rD, rBase, rOff` with the whole offset summed first, where ours adds the base into the middle of the sum and indexes with the last term, is an offset finished in a statement of its own.**
  An offset written as one expression doesn't stay whole, even through an `int offset` local: MWCC probably flattens the `+` terms of the address and adds them to the base one by one (`IroTransform_CombineEAddTerms` in `refs/mwcc/src/optimizer/IroTransform.c`).
  Seen here: `int offset = (tileX + tileY * tilesX) << 5; offset += (subY << 3) + subX; return texture[offset];` gave the original's `add subX, tile; add subY8, sum; lbzx r, texture, sum`, where `((...) << 5) + subX + (subY << 3)` in one expression gave `add tile, subY8; add texture; lbzx r, subX, sum` (AudioVisualizerGetTexel and SetTexel, inlined: AudioVisualizerInit 12 wrong lines to 0, AudioVisualizerUpdate 36 to 0).
  `offset += subX; offset += subY << 3;` gave the base too but the `add` operands swapped, and `offset += subX + (subY << 3)` the two terms in the other order.
- **An address summed onto the base in another order than the source's terms (ours `base + ox`, `+ tile`, `+ oy`, the original `base + tile`, `+ oy`, `+ ox`) is the array form `p[tile + oy + ox]` where the original wrote pointer arithmetic `*(p + tile + oy + ox)`.**
  The front end puts the cheaper operand of an integer `+` on the left (`optimizecomm` in `refs/mwcc/src/frontend/CExpr.c`, by Sethi-Ullman cost), so `(tile + oy) + ox` becomes `ox + (tile + oy)`, and the terms are then added to the base in that order; it never swaps a `+` of pointer type.
  Seen here: `rgb[0] = *(SmthWaveTexObjDataPtr + tile + oy + ox + 1);` (SampleOverlayTexRGBAt, 18 wrong lines to 0 on the try_variants scale; its sibling SampleOverlayTexAlphaAt is written the same way).
- **`stbx rV, rPtr, rI` where ours has `stbx rV, rI, rPtr`, with `rPtr` computed just before, is a pointer local indexed, not a pointer expression indexed.**
  Seen here: `above = row - AudioVisualizerState->width; above[x] = v;`, with `u8* above;` declared at the top, matched, where `(row - AudioVisualizerState->width)[x] = v;` put the index first; the local also filled 8 missing bytes of the frame (AudioVisualizerUpdateFire, 6 wrong lines to 0).
- **For `&GlobalArray[i]`, the index's load and `mulli` are always created before the array's `lis; addi`**: `emit_add` (`refs/mwcc/src/backend/InstrSelection.c`) keeps the symbol as a deferred operand and builds its address only when it adds it to the index.
  So when the original's base got the lower-numbered virtual register (the base and the index in swapped volatile registers), the base was in a register first, as in a pointer local `p = GlobalArray; p += i;`.
  Not solved: GetJetSkiStartMatrix, where that local changes the loads around it (its `TODO` lists what was tried).
- **`addi rT, rI4, 8; stwx rV, rBase, rT` is a byte offset `*(T**)(base + 8 + i * 4)`, not `((T**)(base + 8))[i]`** (which keeps `base + 8` in a register).
  Seen here: `*(AnimTrack**)(data + sizeof(AnimData) + i * sizeof(AnimTrack*)) = track;` in a function that computes every other address in bytes too (LoadAnimalAnimation, 115 wrong lines to 39 by try_variants).
  In a loop unrolled by 8 it also gives the original's odd offsets, the third copy's slot offset derived from the first's (`addi r20, r28, 0x8` ... `addi r21, r20, 0x8`), where `((AnimTrack**)lbl_80691440)[i + 2]` gave each copy its own offset from the counter (CopyAnimFromARAMToSRAM, 106 masked wrong lines to 5, then a declaration order and `PAD_STACK(4)`).
- **`mulli rR, rRow, size; add rR, rBase, rR`, then `mulli rC, rCol, size; add rV, rR, rC` (the base added to the row first) is `v = &a[row * n]; v += col;`.**
  `a + row * n + col` adds the two scaled terms first and the base last, and `&a[row * n + col]` has one `mulli`.
  Seen here: WavePatch_ApplyFoamAndSprayColorsMaybe_80023734's row setup (the same count with registers masked, the original's order of the `add`s).
- **A pointer to the element, not its field**: `add rE, rBase, rJ8; lwz r0, 0x4(rE)` is `entry = &list->entries[j]; entry->data = ...`, while `list->entries[j].data` folds the field offset into the index first (`addi r6, rJ8, 0x4; add r6, rBase, r6; lwz r0, 0x0(r6)`).
  Seen here: 71 wrong lines to 38 in `LoadSongBank`.
- **`mulli rT, rI, size; addi r0, rT, off; lhax r0, rBase, r0` for each field, with no shared `add rBase, rT`, is an index read into a local first.**
  With the index read from memory at each use (`buoys[idx[i]].isLine`, `buoys[BuoyArrowBuoyIdx[p][i]].type`), ours CSEs `&buoys[...]` into one `add` and reads the fields at displacements off it.
  Seen here: `buoyIdx = idx[i]; if (buoys[buoyIdx].isLine == 0 && ...) { buoy = &buoys[buoyIdx]; ...` matched PrepareRedYellowBuoyArrows (its last 7 lines), and the same local matched DrawBuoyArrows, 17 to 0, where the first arrow (no loop) then also got the original's registers.
- **A register set to `rowPointer + offset` once per outer iteration, with small displacements off it, is a pointer local to a sub-array.**
  Seen here: `addi r24, rM, 0x390` from the strength-reduced `sJetSkiViewPosMtx[i]`, then `0x0(r24)` to `0x28(r24)`, is `mtx = sJetSkiViewPosMtx[i][19];`, where `sJetSkiViewPosMtx[i][19][r][c]` at each use folded `0x390` into every displacement (UpdateJetSkiSprayParticles, 875 masked wrong lines to 660).
- **`add rT, pool, rC; addi rT, rT, 0x1E80; add rE, rT, rJ16`, then fields at `0x0(rE)`, `0x4(rE)`, `0x8(rE)`, where ours stores at `0x1E80(rX)`, `0x1E84(rX)`, `0x1E88(rX)`, is a pointer local to the row, stepped in place.**
  `table[c][j].f` at each use, `rec = &table[c][j];` and `rec = table[c]; rec[j].f = ...` all fold the pool offset into the displacements: after the CSE shares `rec + j * 16`, `rec` is read once, so the IR optimizer forwards its expression into the read (`mwcc_whatif.py` names that `exprprop`).
  Seen here: `rec = StuntRecordsNormal[CourseId]; rec += j;` then `rec->timeMs = ...` (UpdateRaceLogic, 260 wrong lines to 251, the structure all right but the frame).
- **`lwz a; lwz b; slwi a, 2; add b, a; slwi 1; add base` (the index summed before the base is added) is a flat `table[a * 4 + b]`.**
  A 2D `table[a][b]` adds `a * 8` to the base first, then `b * 2`.
  Seen here: `CustomColorDescriptors[character * 4 + customColorIdx]` gave the original's order, and `[character][customColorIdx]` did not (DrawMultiplayerCharSelectPickPanel, 118 wrong lines to 116; the rest was registers).
  Seen here the other way: `add base, a*6; add b*3; add c; add d` is a 3D `u8 table[2][2][3]` indexed `[dy > 0][dx < 0][(s > 0.4142f) + (s > 4.511f)]`; the flat `table[(dy > 0) * 6 + (dx < 0) * 3 + ...]` added the last two terms first (UpdateRainDroplets, 399 wrong lines to 244).
- **A global base vs a local base**: `lwz rX, 0xNN(rBase)` everywhere in the target, but `addi rT, rBase, 0xNN; lwz rX, 0(rT)` in ours, means the target's base was a local or a parameter and ours is the global.
  The reverse means we added a local that the original didn't have.
- **`addi rT, rBase, 0xNN` for a field of a table entry, kept across statements, means the source indexes the table every time.**
  Seen here: `RiderSkeletonDims.dims[skeleton].handLength` in each statement gave the original's `addi` bases for 0x28, 0x34 and 0x3C, where a `dims` pointer local loads `0x28(r3)` directly (InitRiderJointsFromPoseMaybe, 132 wrong lines to 0; FillRiderJointsFromPoseMaybe with `JetSkis[playerId]` in place of a `jetSki` local, 140 to 8).
  `T* p = &Global;` propagates back into the global, so it doesn't help.
- **`li rN, Sym@sda21` at the top of a function, copied with `addi r4, rN, 0` for each call that takes it, is a pointer local to the global**, where `&Sym` written at each call gives a `li r4, Sym@sda21` there.
  Seen here: `blendSlot = &lbl_80690878;` passed to two calls (BuildRegularPoseDolphinMode, 16 wrong lines to 12, the rest frame).
  This is a pointer passed whole: when its fields are read, the note above applies.
- **An array's address built once (`lis; addi rB`) into a saved register and used by every `add rX, rB, rIdx` of a section, across calls and a loop, where ours rebuilds `lis; addi` for each access, is a base pointer local.**
  Seen here: `buoys = RacingLineLap1BuoyArray;` then `&buoys[StartFinishBuoyIndex]`, `&buoys[idx]` and `buoys[buoy->nextCourseIdx]` in the start line and progress code of UpdatePlayerRaceProgress (454 wrong lines to 438); the same local set just before an `if` gave the original's address built before the branch for a call argument inside it (438 to 431).
- **`stwx rV, rBase, rOff` with `rOff = i * 4 + 8` from a counter of its own, where ours adds `i * 4` to the base and stores at `0x8(rT)`, is an index that includes the offset.**
  Seen here: `((AnimTrack**)lbl_80691440)[i + 2] = track;` gave the `stwx`, where `((AnimTrack**)(lbl_80691440 + 8))[i]` and `*(AnimTrack**)(lbl_80691440 + (i * 4 + 8))` didn't (CopyAnimFromARAMToSRAM, 225 to 221 in try_variants); the byte offset of the note above, `lbl + 8 + i * 4` without the parentheses, gave it too, and matched.
  The track address there, `lbl + tracksOffset + i * 8` with `tracksOffset` a local also used for the frames' offset, gave the original's single `numTracks * 4 + 8` register (221 to 196).
- **`addi rT, rS, 0x10; lwz 0x4(rT); lwz 0x0(rT)` for two fields of a struct embedded in another is a pointer local to the embedded struct.**
  Seen here: `dl = &DrawJetSkiCurGeom->setup; GXCallDisplayList(dl->setupDL, dl->setupDLSize & 0xFFFF);` matched, where `DrawJetSkiCurGeom->setup.setupDL` folds the offsets into `0x10(r3)` and `0x14(r3)` (DrawJetSkiLod0Menu, 8 wrong lines to 2; the same `dl` for the sub-mesh lists in the loop took the last one).
  A `static inline` taking a `DisplayList*` also gives the `addi`, but rotated the registers (33 lines).
- **A field at +4 and +8 loaded again through the base while the one at +0 is reused is a read through a pointer local.**
  `p = &slot->bones[13];` then `p->pos.x` has the same address expression as `slot->bones[13].pos.x` and is CSE'd with it, but `p->pos.y` isn't, so it is loaded a second time.
  Seen here: the knee hint written through `hip`, `knee`, `foot` gave the original's second loads of the hip's y and z, and one FPR less (BuildHandstandPose); `mid = &slot->bones[15];` before the hint loads mid's x at `0x21c(r4)` and its y and z through `mid` (LeanRiderPoseBySlipMaybe).
- **The original computes `(i + 1) * 4 + 4` and `(i - 32) * 8` from `i` in each iteration, where ours folds them into a strength-reduced pointer.**
  With a `u16` counter, a `clrlwi` copy of it that feeds both the offsets and a signed `cmpwi` is an `int` copy of the counter, which is not an induction variable.
  Seen here: `n = i;` then `*(u32*)((u8*)file->addr + n * 4 + 4)` and `if (n == 31)` matched every instruction of ParseJsrtplusHeader (18 wrong lines to 6, registers only), where indexing with `i` stepped a pointer and compared with `cmplwi`.
  With an `s32` counter, a byte offset with an explicit multiply is enough: `*(u32*)((u8*)addr + (i + 1) * 4)` gave `addi; slwi; lwzx` from the base while `*(u32*)((u8*)addr + i * 4)` stayed a stepped pointer, as in the original, where `((u32*)addr)[i + 1]` was folded into the same pointer at `0x4` (WaveRaceHWInit, 124 to 34 in try_variants).
  Not solved in CopyJsrgeousToARAM, where `*(u32*)((u8*)file->addr + (i + 1) * 4 + 4)` gave the original's loads of the header where `offsets[i + 1]` of a struct (or `((u32*)addr)[i + 2]`) folded them (156 to 138), and `JsrtplusAramFiles[(s32)(i - 32)]` gave the rest (138 to 6), but `i` is unsigned (`cmplwi`), and an `s32` or `int` `i` is worse (140).
- **`addi rZ, rA, 8` kept for a later `lfs 0x0(rZ)`, while an earlier load uses `0x8(rA)`, is a repeated array expression with no pointer local.**
  The address stays CSE'd across a store that kills the CSE of the loaded value, so `x` is reused from its register and `z` is loaded again.
  Seen here: `Table[CourseId][i][2]` written out each time matched, and a pointer local dropped the `addi` (DrawAspenLakeMistMaybe, 3 wrong lines to 0).
- **A `lis; addi` per element where ours adds offsets to one base are separate objects, not one array.**
  Seen here: `&lbl_8033C3B8[2]`, `[1]`, `[0]` and `[3]` came out as `addi rN, rBase, 0x80`... from one base, and four `extern WorldOBB` objects (dtk had already split them, 0x40 bytes each) gave the original's four addresses (InitBreakables, 107 wrong lines to 32).
  Check `symbols.txt` for a symbol at each element's address before writing an array of another TU's data.
- **A product of two rows of a 2D table that loads the second row first, whatever the order of the factors, is two 1D arrays.**
  Seen here: `lbl_801722C8[0][a->committedCharacter] * lbl_801722C8[1][a->character]` loaded `character` and row 1 first, also with the factors swapped; two `static const f32 [8]` tables (as the rest of the file declares them) gave the original's order (CollideRacersWithEachOther, with the float locals reused, 101 masked wrong lines to 0).
- **The address of the second element kept in a register across a call, where the original recomputes it from the pool base, is two objects, not a 2-element array.**
  Seen here: with `Vec JetSkiLightPos[2]`, `&JetSkiLightPos[1]` passed to `PSMTXMultVec` stayed in a callee-saved register and `[1].x` was read through it; two globals `Vec JetSkiLight0Pos, JetSkiLight1Pos` (like the weather's `jetSkiLight0Pos`/`jetSkiLight1Pos` fields) matched, 14 wrong lines to 0, in the same pool (SetupJetSkiLighting).
- **An `sda21` `lwz` of a table's base where ours builds it with `lis; addi` is a pointer global, not an array.**
  Seen here: `AnimalDefinitions` is a 4-byte `.sbss` pointer, which wrGhost declared right and wrCollision as `AnimalDefinition[]` (CollideProbeWithAnimalSpheres); `symbols.txt` gives the size.
- **`li rX, Sym@sda21` (or an `sda21` load) where ours builds `lis; addi` can be a small array declared without a size.**
  `extern s8 CameraCutFlag[];` is addressed with `lis; addi`, since MWCC can't know it fits in `.sdata`; `extern s8 CameraCutFlag[4];` gives the original's `li r3, CameraCutFlag@sda21; stbx` (SetEndOfRaceCameraShot, 5 wrong lines to 0).
- **`lis rH; lwz rX, Sym@l(rH)` for the first field of a global, where ours builds `lis; addi` and loads `0x0(rT)`, can be a local copy of that field that the original uses less than ours.**
  Seen here: with `offsets = courseEnvFileContents[0].addr` read for two offsets, passing `(u8*)courseEnvFileContents[0].addr + buoysOffset` to the call matched, where `(u8*)offsets + buoysOffset` built the address with `addi` (InitRaceLayoutFromEnvFile, 6 wrong lines to 0; the next call already re-read the global).
- **`add rT, rBase, rIdx; lwz rX, 0(rT)` where ours has `lwzx rX, rBase, rIdx` can come from the spelling of the constant (`!= 0xFFFFFFFF` against a `u32` field, not `!= (u32)-1`), or from a pointer local to the element.**
  Seen here: the "next stream" test in SndStreamFree (6 wrong lines to 0) and SndStreamDeactivate (21 to 0, with `u32 i`; `s32 i` was a worse lead from rewrite_search).
  SndStreamActivate in the same file matches with `(u32)-1`, so the original mixed both spellings.
  It can also be a pointer local to the element, read through more than once: `u32* ref = &refs[i]; if ((s32)*ref < 0) ... else Call(..., *ref);` gave the `add; lwz`, where `s32 ref = refs[i];` gave `lwzx` (SpriteInit; binView reads `textureRefArray` the same way, `texRef = &CurScenePtr->textureRefArray[...]`).
- **`lbzx rD, rTable, rIdx` (and `addi r0, rIdx, 1; lbzx` for the next column) from a table whose base is in a register, where ours has `add rT, rTable, rIdx; lbz rD, 0x0(rT)` / `lbz rD, 0x1(rT)`, is a table defined in the TU, not an `extern` one.**
  Seen here: `const u8 lbl_8016DA20[17][2] = {...};` in wrGroundTracks.c (it is in the TU's `.rodata`) turned every lookup of UpdateJetSkiGroundTracks into the original's `lbzx`, 290 masked wrong lines from 308; the `extern` declaration with or without a size, `const`, or a flat `[type * 2]` index changed nothing.
- **Stores at small offsets from a second register (`addi r9, r10, 0x750` then `stw r0, 0x1E0(r9)`) in later blocks are a pointer local to an array member.**
  In the block that sets the local, accesses through it still come out at full offsets from the struct (`stw r0, 0x930(r10)`), since copy propagation folds the local there, so those offsets don't show whether the source used the local.
  The place of the `addi` does: it comes right after the struct address when the stores of that block go through the local, and later in the block when they go through the struct.
  Seen here: `RiderJoint* joints = jetSki->riderJoints;` with every store through `joints[N]`, the first four too (SetRiderJointModesForAnimFrame, 2 wrong lines to 0); with `jetSki->riderJoints[N]` everywhere, MWCC used one base register for all and 49 lines were wrong.
  Within one block the same local, set again before each of several copies of a statement group, folds in all but the end of the last copy: `addi r4, r3, 0xf7c` and the last probe's z through `0x8(r4)` came from `probe = &jetSki->collisionProbesMaybe[i];` at the top of each of four macro copies (RecomputeJetSkiBasisFromHullPoints, 8 masked wrong lines to 0).
- **`lwzu rP, k(rP)` after a run of loads at constant offsets from one base, with `rP = base + 4` set up before them, is a pointer walked with `*p++`.**
  MWCC turns the increments into displacements from the base and keeps only the last one, as an update, when the pointer is read again later.
  Seen here: `offsets = &header->courseSceneOffset; courseSceneOffset = *offsets++; ... objectTexPaletteOffset = *offsets;`, then `jumpSceneOffset = *++offsets;` in an `if`, gave the original's `lwzu r28, 0x2c(r4)` and `0x4(r4)` loads; `header->field` reads and `offsets += 11` folded the step into every displacement (InitCourseNST, 178 masked wrong lines to 99 with the spill order of [locals-in-memory.md](locals-in-memory.md)).
