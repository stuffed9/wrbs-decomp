# Switches and ternaries

Switches and jump tables, range checks, `if` chains vs `switch`, ternaries and clamps.
`rewrite_search.py` tries ternary against `if` (`ternary_to_if`, `if_to_ternary`).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Switches

- **A jump table uses `mtctr`/`bctr`**; two branches in a row after a compare with a constant are probably a `switch` compiled as branches, after a compare with a variable probably a ternary, `MIN` or `MAX`.
  MWCC never reorders the cases (SMS), and the case order in the source is the order of the blocks (BuildCourseOutBuoyGrid).
  A compare constant is not always a case value: MWCC compares against the start of a default range between cases (SMS).
- **A jump table needs at least 8 case ranges** (`Switch.c`: `case_range_count < 8` gives compares).
  A range is a run of consecutive values with the same label, and the default values below, between and above the cases count too; empty `case 4: case 5: break;` count as default.
  Seen here: `case 4: return; case 5: return;` gave two more ranges and the original's table (UpdateHeadIconGridAnim, 233 to 180).
- **The pivot of a compare tree shows the highest case**: MWCC compares with the middle case first, so `cmpwi 3` first for cases 0 to 4 means the source also has a case 5, even an empty one (AudioSettingsUpdate, `case 5: break;`, 60 to 14).
- **Where the out-of-range branches of a compare tree go tells whether `default:` shares a case's body**: to the end of the switch, there is no `default:` (or an empty one); into a case's block, that case has the `default:` label.
  Seen here: salBuildCommandList's sample-format switch without `default:`, 497 to 125.
- **A subtree whose two branches go to the same place (`cmpwi 0x15; bge end; b end`) is a case range with a body that the IR optimizer keeps and only the backend removes.**
  An empty `case 5: ... case 20: break;` gets its label chained to the end in `IRO_DoJumpChaining`, and the two ranges then share a label and give one `bge end`.
  A store of a value just loaded from the same address survives the IR and is deleted by the peephole (`eliminate_redundant_store`), and that gave the original's tree; a dead local, an empty inline, an empty `if` or `if (0)` did not.
  A dead read does it too, like stripped debug output: any expression statement that reads a global or a field (`CpuRaceStruct->targetNodeKind;`, now written as a `DEBUG_PRINT`, see [dead-values.md](dead-values.md)), or a cast local (`(void)before;`), keeps the block through the IR, and the backend drops its load.
  A bare local (`nearTarget;`), `(void)0` or an empty body did not.
  Seen here: CpuComputeAimPoint's `case 5: ... case 20: CpuRaceStruct->targetNodeKind; break;`, 22 to 0 masked (a self-assignment `CpuAimSegment.x1 = CpuAimSegment.x1;` matched too).
- **A `case` with no `b` to the end, right before the `default` code, is a missing `break`** (BuildCourseOutBuoyGrid's `case 1:` falls into `default:`).
  When m2c lists `default` first for a body shared by several cases, write those labels first in the `switch` (DrawMenuHeaderRect, 16 to 0).
- **`extsh. r0, rX; beq end` right before a compare tree on the same `rX` is `else if (x != 0) { switch (x) ... }`.**
- **A field tested and then switched on (`lwz r0, off(rBase); cmpwi r0, 0; beq end`, then the compare tree on the same `r0`) with the same code but other callee-saved registers for the later address temps: try `if (s.f)` against `if (s.f != 0)`.**
  With `!= 0` the IR optimizer shares the field's address between the test and the `switch`, which shifts the colouring of every later address temp; with the bare test it computes the address again, and only the back end merges the two loads (`0 != s.f` did the same, which no one writes).
  Seen here: `if (TimeAttackGhost.stuntState) { switch (TimeAttackGhost.stuntState) {` (UpdateGhostAnimal, 25 wrong lines to 0); `mwcc_whatif.py` named it as a `cse` of the address in the `switch` that the original didn't make.
- **m2c's `switch (x) /* irregular */` with three or four cases can be an `if`/`else if` chain**, which tests in source order (and reloads a field for each test), where a `switch` tests in sorted order.
  Seen here: ProcessJetSkiInput_800948e0 (223 to 39), DrawCourseIcons (67 to 16), and InitJetSkiWaterEffects, whose chain ends with an `else` that repeats the last case (106 to 0).
- **`cmpwi 0; blt out; cmpwi 3; ble next; b out` with an `if` chain after it whose last case has no compare is `if (x < 0 || x > 3) return;` then `if`/`else if`/`else`** (CopyJsrgeousToARAM).
- **A switched global that the straight cases reuse from the switch's register and a case loads again after an `if`/`else` join (`lwz r0, NextGameState` before `stw r0, CurrentGameState`) is an enum variable declared `const` where the function reads it.**
  Two rules together, each checked in refs/mwcc.
  The IR CSE shares two loads only when their types are the same (`is_typesame`): `switch (x)` on an enum variable reads it as an `int`, and `y = x;` into a variable of the same enum reads it as the enum, so the IR shares nothing (with `y` an `s32`, `int` or `u32`, or `x` not an enum, both reads have one type and the IR shares them in every case).
  The back end's value numbering then shares the two `lwz` inside an extended block (a block and its successors with one predecessor: `traverse_single_predecessor_successors` in `ValueNumbering.c`), so not after a join; at a call or a `bctr` it forgets the loads of every global but a `const` one (`invalidate_object_indices`).
  Seen here: `extern const GameState NextGameState;` declared in main, with `GameState CurrentGameState` (main, 8 wrong lines to 0, and the unit's last function); without the `const` every case loads it again, which is the PAL build's main instruction for instruction.
  A `const` can only be seen that way: declared in a function, before any file-scope declaration of the variable (after one, or at file scope with a later definition that is not `const`, the compiler stops with "identifier redeclared"), and a definition that is itself `const` goes to `.sbss2`.
  The same code comes from `#pragma opt_common_subs off` with a local for the straight cases, and from a store through a cast address in each `if`: when a search ends on one of those, look for a type that splits the IR's trees and for a qualifier first.
- **After a jump table the back end's value numbering forgets every global load at the `bctr`, unless the global is `const`.**
  `value_number_block` treats `bctr` like a call (`invalidate_register_values`), so with the IR CSE off (or the switch's load of another type than the cases' reads) every case loads a global again, as PAL's main does in all 14 cases.
  An `if`/`else if` chain on the same global keeps no jump table, and there the back end does reuse the first test's load in each arm (its compares retype the `s32` load to `int`, so the IR doesn't), but not after a join inside an arm: main written as a chain reloads in RACE and REPLAY as the original does, with compares for a table (284 lines).

## Range checks

- **`subi r0, r3, 0x3a; cmplwi r0, 2` is `x == 0x3A || x == 0x3B || x == 0x3C`**: MWCC folds consecutive equalities into one range check, where `x >= 0x3A && x <= 0x3C` gives two compares (VerifyAndRepairCardSaveFile); on an `s16`, `subi; clrlwi 16; cmplwi` (wrhudmap).
  With an enum-like value, try the separate `==` compares too: `b->type == 0 || b->type == 1` gave `clrlwi; cmplwi 1; bgt`, where `b->type < 2` gave `cmpwi 2; bge` (InitBuoyArray).
- **The same test written with `&&` and `!=` keeps separate compares**: `!(... && bone != 17 && bone != 18 && bone != 19)` gave the original's three `cmpwi`s where the `||` form got a range check (DrawJetSkiLod0 and DrawJetSkiLod0Night, 8 to 1; UpdateCameraShotsAndProjection).
- **`cmpwi 4; bge else; cmpwi 0; bge then; b else` is a `switch` with `case 0: case 1: case 2: case 3:` and a `default`**, where `x < 4 && x >= 0` gave `extsh.; blt else` (InitBuoyArray).

## Ternaries and clamps

- **A branch target whose only instruction is `mr`/`fmr` into the result register is a ternary; one that loads a constant is an early `return`** (SMS: MWCC can load the "else" value into the result register before the compare).
- **`ble L; b M; L: fmr fX, fY; M:` (or `mr`) is a clamp written as a ternary that assigns a variable to itself**: `len = len < 0.01f ? 0.01f : len;` (UpdateAnimals, 130 to 59), `timeMs = timeMs > 599999 ? 599999 : timeMs;` (DrawClassificationRaceTime), where `if (len < 0.01f) len = 0.01f;` gives `ble L; mr` or drops the branch.
  With an address-taken local the `if` stores the constant straight from its register (`val` in InitWaterRadialGradientTex).
  The value computed straight into the variable's register (`fneg f31, f3`) while the compare is on a copy means the ternary's operand is the new value: `scale = 0.5 + ...; scale = scale < -extra ? -extra : scale;` (PlayerControlJetSki, 11 to 0).
  The clamped value in a new register (`blt L; li rX, 39; b M; L: mr rX, rT`) is a ternary from another variable: `frame = (s32)t - 20; frame = frame >= 40 ? 39 : frame;` (MenuItemsTransitionOutUpdateMaybe, 31 to 0).
  On an `s16`, the clamp in a temporary sign-extended back into the variable (`add rS, rS, r0; extsh r5, rS; cmpwi r5, 150; ble L; li r5, 150; L: ... extsh rS, r5`) is the ternary on the variable itself: `start += len; start = start > MAX_POINTS ? MAX_POINTS : start;` (DrawJetSkiGroundTracks, 62 to 36 with an `s16` index local), where the `if` clamps `rS` in place.
- **A wrap-around decrement with `x - 1` computed before the branch (`cmpwi rX, 0; subi r0, rX, 1; beq L; mr rP, r0; b M; L: ...`) is the decrement assigned first, then a ternary that keeps it**: `prev2 = prev - 1; prev2 = prev != 0 ? prev2 : NumBuoys - 1;` (UpdateWrongWayArrow), where `prev != 0 ? prev - 1 : NumBuoys - 1` and the `if`/`else` compute it in the branch.
  The `subic.` form on the variable itself (`subic. rN, rN, 1; blt L; mr r0, rN; b M; L: subi r0, ...; M: mr rN, r0`) is the decrement inside the condition: `nearest = --nearest >= 0 ? nearest : NumBuoys - 1;` (same function).
- **`bge L; b M; L:` for a clamp into `[min, max]` is a nested ternary**: `frac = t < 0.0f ? 0.0f : (t > 0.9999f ? 0.9999f : t);` (UpdatePlayerCoursePosition); on an `s16` with a float limit, `d->x = d->x > max ? max : d->x < min ? min : d->x;` (UpdateRainDroplets).
  An `s16` clamped in a temp and copied back with an `extsh` is the same: `prio = prio < 0 ? 0 : prio > 0xFF ? 0xFF : prio;` (sndStreamAllocStereo, 126 to 0).
- **`fcmpo; cror eq, gt, eq; bne L; b M; L: fneg; M:` is an absolute value written as a ternary**: `along = ABS(along);` (CheckPlayerTurboRings), where an `if` gives `beq M; fneg` or `bge M; fneg`.
  `ABS` is in `include/wr/macros.h`; on floats its integer `0` compiles the same as `0.0f`, but not on an `s32` that the original compares with `0.0f` (regalloc-case-log-3.md).
  When the result goes into a variable through a copy after the merge, the ternary is on the expression: `climb = ABS(pos.y - prev.y);` (UpdateJetSkiSprayParticles).
  An abs that is only tested is the macro on the expression in the test, `if (ABS(y - breakable->position.y) > def->unk4)`, which compiles the same as the value stored in a variable first (CheckCollisionWithBreakables).
  But `var = ABS(expr)` on a long expression can differ from `var = expr; var = ABS(var);`: it was 4 and 14 lines worse in UpdateJetSkiGroundTracks and LineCrossFracMs.
- **A sign clamp whose two constants merge in the abs temp and are then copied into the variable** (`ble L9; fcmpo nx, 0; bge L10; lfs f5, -0.03; b L11; L10: fmr f5, f1; L11: fmr f12, f5; L9:`) **is the clamp on a plain `f32` local**: the copy from the ternary's temp into a named local never coalesces (see [register-allocation.md](register-allocation.md)).
  The members of a `Vec` local are split into variables that are temps, and so are an inline helper's parameter and result: on those the ternary merges into the variable and the `fmr` goes.
  Seen here: `f32 nx; ... if (ABS(nx) > 0.03f) { nx = nx < 0.0f ? -0.03f : 0.03f; }` gave the original's clamp, where the same on `nrm.x` of a `Vec nrm`, or through a `ClampAbs(x, max)` inline, didn't (WavePatch_ComputeWaterReflectionTexCoords, 172 wrong lines to 121).
- **An integer abs whose operand is computed for the test (`subf.`) and again in each arm (`subf` before the `b`, `subf; neg` in the other) is the macro on the expression, not on a named temp**: `center = (l + r) - VIS_ABS(absL - absR);`, where `s32 diff = absL - absR;` computed it once (AudioSettingsComputeSpeakerLevels, 66 wrong lines to 55 with the next fix).
  An `extsh` right after the merge of an abs or a clamp is a store into an `s16` local: `level = VIS_ABS(center); sums[2] += level >> 1;` and `level = d < 0 ? 0 : d; sums[0] += level;`, where the ternary added straight to the sum has no `extsh`.
  The same macro on an expression that ends in a register op (`srawi; addze.`) negates it in place (`neg r3, r3`): `sums[2] += VIS_ABS((s->l + s->r) / 2);`, where an `s32 mono` local added an `mr`.
- **No `extsh` after a select of two constants (`li r9, 60; b M; L: li r9, 20; M: subf`) where ours has one: the select is a ternary in the expression, not an `s16` local set by an `if`.**
  Seen here: `n->xOffset -= GameKind.numCharacters == 2 ? 60 : 20;` matched, where `s16 dx` set in an `if`/`else` added `extsh` (UpdateStuntScoreNotifications; `s32 dx` changed the registers instead).
- **`li r0, 1` and `li r0, 0` merging into `extsh r0, r0; extsh. r0, r0` is an `s16` flag set by a ternary of the two constants and then tested**, where the `if`/`else` that sets it has only the `extsh.`.
  The ternary into a local costs the local a slot (stack-frame.md), so the frame can grow until another single-use local goes.
  Seen here: `front = dist > 0.0f ? 1 : 0; if (front) ...` matched with `absSide = ABS(dist); if (absSide > half)` folded into `if (ABS(dist) > half)`, which gave back the slot (CheckCollisionWithBreakables, 20 masked wrong lines to 19 and none with registers masked).
- **One `extsh` and one store after a chain of compares with a constant in each arm is a nested ternary**: `GameKind.kind = v == 0x40 ? 0 : v == 0x80 ? 1 : v == 0xC0 ? 2 : 4;` (ExitPasswordMenu, 62 to 26), where the `if` chain stores in every arm.
  The same for a pointer local, set in `r3` in each arm where the `if` chain gives `addi r0; mr r3, r0` (`forecasts = n < 64 ? Low : ...`).
  When the arms repeat a value (`li r5, 5` set before the compares and reused, empty `b` jumps for the first arms), the `if` chain sets it in each arm; the ternary into an `s16` local then stored matched every instruction with the frame 8 too big, and the ternary stored straight into the field matched: `w.dampShift = shared ? 5 : (n == 1 ? 5 : 4);` (InitJetSkiWake, 17 to 0).
  The same file can use both forms for the same logic (DrawMultiplayerCharSelectPickPanel against DrawCharacterSelect): try both in each function.
- **A store after a conditional `ori` reached from both paths (`andi.; beq L; ori rX; L: sth rX`) is a ternary that assigns a value to itself**: `p->button = (p->button & m) ? p->button | m : p->button;` (RunGameState, 46 to 7; HandleDiscError on a global).
- **`li r0, A; cmpwi; beq L; ...; bne M; L: li r0, B; M:` is a local set to `A`, then to `B` by an `if` with an `||` chain**: `s32 sfx = 0x8C; if (type == 15 || ...) { sfx = 0x8D; }` (UpdateObjectAnimal); as a ternary in the argument, each `||` operand built a flag.
- **`fcmpo; cror eq, gt, eq; beq <end of the switch>` around a case body is an early `break`**: `if (a >= b) { break; }` (UpdateBirdAnimal).
