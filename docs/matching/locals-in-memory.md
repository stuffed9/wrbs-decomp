# Locals in memory and volatile

Locals that live on the stack instead of in a register, `volatile` fields and locals, and stack stores that are never loaded back.
Split from [loads-stores-cse.md](loads-stores-cse.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **A local in memory is not a spill.**
  MWCC spills only when it runs out of the 18 callee-saved registers.
  A local lives in memory when its address is taken, when it is a struct or union, or sometimes when it is a `u8`/`u16`.
- **Real spills: `stfs` right after a value is computed, `lfs` of the same slot later, with f14 to f31 all saved.**
  The spilled locals, float or integer, get their slots in declaration order, from the highest address down, so reorder the declarations to put them at the original's offsets.
  Integer spills (`stw` after the value is computed, `lwz` back) follow the same rule: InitCourseNST's eight spilled `u32` offsets and sizes landed in the original's slots once declared in that order.
  Seen here: 11 spilled locals of WavePatch_ComputeRefractionTexCoordsAndTangents landed in the original's order once declared `halfW, offsetX, offsetY, camX, camY, camZ, halfH, centerX, centerY, distortX, distortZ` (475 masked wrong lines with the earlier order).
- **A spilled float reloaded with `lfs` is a named `f32` local or an IR common subexpression, one reloaded with `lfd` is a compiler temporary.**
  Named locals spill to their own 4-byte slots; the constants and loop-invariant expressions that the backend hoists spill to 8-byte slots.
  Seen here: `speed`, `alpha` and `spread` sit in 4-byte slots in both builds of UpdateJetSkiSprayParticles, and `speed / 10.0f` and `2.0f * speed / 40.0f`, written inline in the loop, in 8-byte slots like the original's.
  The IR's common subexpressions get 4-byte slots too, above the named locals': the original's slot above `speed`'s held `1.0f + 0.5f * speed`, written in place in the loop (it shares `0.5f * speed` with `spread`), where a `damp` local set before the loop sat below the named ones (same function, every 4-byte slot then at the original's offset).
- **An extra `stfd`/`lfd` pair of a loop constant, with every FPR saved, is one register too many in the loop, often from statement order.**
  Seen here: in a loop that computes a vertex's view-space `vx`, `vy`, `vz` from three matrix rows, computing `vz` first spilled the `5e-5f` constant to an 8-byte slot; `vx`, `vy`, `vz` in that order freed a register, removed the spill and took the function from 475 masked wrong lines to 243 (WavePatch_ComputeRefractionTexCoordsAndTangents; the permuter found it).
- **Local structs stay in registers only when touched field by field.**
  A whole-struct copy or a cast puts the whole local in memory, and every field is then reloaded after a call.
  Seen here: `lwz`/`stw` stores of three local `Vec`s into global `Vec` arrays are `SmoothedForward[i] = forward;` struct copies, which also keep the locals on the stack; field-by-field stores put `forward` in registers (UpdateCameraMode11, 250 masked wrong lines to 147).
  In the same pattern the original saved one `Vec` field by field from registers and restored it with a struct copy (`startPos[i].x = origin.x; ...`, then `origin = startPos[i];`, UpdateCameraMode17).
- **A pointer to a local struct keeps it in memory.**
  Seen here: `uv = &lerped;` with the writes through `lerped.` and the reads through `uv->` took two extra saved FPRs away, and it lets the code be the same as the static version's, which has a `UVTransform* uv` (SetAnimatedMaterialTextures).
- **Small local arrays** can live in registers and get reordered; a fill written as a short `for` loop keeps them on the stack in order.
  An array local is scalarized into registers unless its address escapes (it keeps its frame slot either way, see "Structs and arrays" in [stack-frame.md](stack-frame.md)).
- **The members of a scalarized struct are temps** (`create_temp_object` in `IRO_ScalarizeClassDataMembers`, refs/mwcc `IroVars.c`), made before the IR common subexpressions and after an inline's locals, so their copies coalesce like a later web's (register-allocation.md) and they are coloured before the function's named locals.
  Seen here, not solved: `AABB3 bounds;` with `bounds.minX = ...; bounds.maxX = bounds.minX + 2048.0f + 128.0f;` removed the two `fmr` of the propagated minimums in IsCullCellInFrustum and filled 0x18 of its 0x30 unexplained frame bytes, but the minimums were then coloured before the plane's `nz`, `nx`, `d` (11 wrong lines to 36).
  The match had no struct: the maximum computed again from the cell through a macro, so nothing propagated `minX` (see [copies-and-coalescing.md](copies-and-coalescing.md)).
  Seen here: UpdateJetSkiPhysicsParamsAndTricks stores two `s16` flags to the stack and reloads them; plain `s16 roll[2]` kept them in registers (2174 wrong lines), and reading them through `s16* rollPtr = roll` kept them on the stack (1190), the same as `volatile`.
- **A `volatile` field reloads on every access.** `lwzu r3, 0x1454(r4)` followed by `lwz r0, 0(r4)` for the same field, or two loads of one field in a row, means the field is `volatile` (wrStream's `AudioStream.flags`, written by DVD callbacks).
  A `volatile` loop counter reloads the same way, with the loop still unrolled: `lwz r0, 0x18(r1)` before each use, and `str[i] = str[i] + 0x32` reloads where `str[i] += 0x32` doesn't.
  Seen here: dataToStr went from 509 wrong lines to 15 and strToData from 545 to 12 (also encryptData and DecryptData).
  With `volatile` indices into an array of structs, every field access recomputes the address from the slot (`lwz r6, 0x8(r1); mulli r6, r6, 0x14; add r6, r31, r6` before each `sth`), and each test of a `char` reloads it.
  That needs `Array[k].field` and `Lines[j][i]` written at each use: a `tile = &Array[k]` pointer or a `char c` copy in a register keeps one address (an earlier try with `volatile` locals scored 880).
  A slot that holds the row in one `case` and a count in another is one variable reused, like `j` in `volatile s32 i, j, k;`.
  Seen here: EndOfChallengeScreenUpdate, 729 masked wrong lines to 0 (the loops that step a pointer in its other cases kept `tile = &Array[i];`).
  A busy-wait `while (s->flags & X) {}` also reloads inside the loop.
  A `volatile` pointer parameter does it too: `lbz r5, 0(r3)` again before the stored value, where the compare chain uses the `c` of `while ((c = *str) != 0)`, came from `volatile char* str`.
  Seen here: the seven StringToGlyphs_Enc functions, 1 to 3 wrong lines each to 0; `s8*` and `u8*` parameters keep the CSE, and a `*(s8*)str` cast on either load breaks it too, since MWCC doesn't merge loads of `char` and `signed char`.
  Not always: `lhau r0, 0xa(r4)` then `lha r0, 0(r4)` came from reading `RaceContexts[racer].cpuLaneNodeIdx` twice with plain indexing; a `RaceContext* context` local gave two `lha 0xa(r4)` (CpuUpdateRacer).
- **A field loaded again after a bare `while (p->x != -1)` test, in the loop body, is a `volatile` field.**
  Seen here: `lwz r3, 0(r4)` repeated after the loop label, for `if (p->time > limit) break;` right after `while (p->time != -1)`, came from `volatile u32 time` in the struct (the reference decomp's `MTRACK_DATA`), where the plain field is loaded once (HandleMasterTrack in seq.c, 1 wrong line to 0).
- **Two global increments done one after the other (`lwz; addi; stw; lwz; addi; stw`), where ours loads both first, are two `volatile` globals.**
  Seen here: `SoundGroupLoadsInFlight++; NumPendingSoundGroupLoads++;` with both `volatile` (LoadSoundStateStack, 143 to 133 in `try_variants.py`); with only the first one `volatile`, the second load moved up.
- **A dead volatile load** comes from a bare `Music.state;`; a named local gets a slot and other registers (FadeOutMusic).
- **Loads scheduled among the stores of a fill of a local array, where ours keeps the stores first, are a fill written as a `for` loop**: `li r0, 8; lha r5, global; stw r0, 0x74(r1)`.
  Seen here: `for (i = 0; i < 8; i++) lines[i] = -1;`, with `s32 i;` declared before the array, in place of eight stores, matched MemCardDraw (124 to 0), DrawSaveMenuScreen, DrawSaveSlotSelect and SaveConfirmPopupDraw, and replaced their `PAD_STACK(8)`.
  Before that, `int lines[]` and `u32 lines[]` didn't compile without casts at the call, and wrapping the array in a struct made it worse (527 to 572 wrong lines).
- **`addi rN, r1, off` kept in a callee-saved register for two of three out-parameters means one local struct.**
  Seen here: in `for (k...) for (l...) if (SegmentsIntersect(xs[k], zs[k], xs[(k + 1) % 4], ...))`, the original loads and converts the four values of the outer index before the inner loop; MWCC doesn't hoist them because of the call, and copying them to `s32` locals at the top of the outer loop gave the original's shape (WaveGenInit, 1121 wrong lines to 578).
  Seen here: `&screen.y` and `&screen.z` are hoisted out of the loop while `&screen.x` is built in place, which `Vec screen` gives and three separate `f32` locals don't (UpdateSunVisibility, passed to `GXProject`).
- **`extsb rA, rF; extsb. r0, rA; stb rA, off(r1)` (the flag tested from its register, then stored to the stack) with a later `lbz` of the same slot is a `volatile` local assigned inside the condition.**
  Seen here: `if ((hitObstacle = a && (b || c ...)) || (tippedOver = ...) || hitByJetSki || ...)` with six `volatile s8` flags matched (CheckJetSkiCrash, 511 wrong lines to 3); the read of `hitByJetSki` in the chain is the `lbz`.
  The flags as plain `s8` locals, an `s8` array or a struct of six `s8` all stayed in registers with no stores, and `volatile` flags assigned as statements before the `if` loaded each one back right after its store.
  The slots of separate locals go from the highest address down in declaration order, so the declarations are in the reverse order of the slots.
  Seen here with no `lbz` at all, the flag stored and never read: `if (!(isArm = i == 11 || i == 14 || i == 12 || i == 15))` with `volatile s8 isArm` gave the `stb` (BuildRegularPoseDolphinMode, 185 to 180 in `try_variants.py`); `isArm = ...; if (!isArm)` with a plain `s8` had no store.
- **A flag built in a register (`li rH, 1`, a second flag copied from it with `mr`, `li rH, 0` on one path), then stored once with `extsb; stb` to a stack slot that a later test reads with `lbz`, is a `volatile s8` set through the pointer parameter of an inline helper whose flags are its own locals.**
  The inliner substitutes `&hidden`, so a plain `s8` stays in a register; the helper's locals are temps, which is what lets value numbering turn the second flag's `li 1` into the copy.
  Seen here: `dist = GetJetSkiDepthAndHidden(cam, &JetSkis[i], &hidden);` with `volatile s8 hidden` and `BOOL isHidden = TRUE; BOOL outOfView = TRUE; ... *hidden = isHidden; return dist;` in the helper (UpdateJetSkiLodsAndViewMatrices, 240 wrong lines to 115); with a plain `s8 hidden` it scored 221, and the flags written out in the loop with a `volatile` one 240.
