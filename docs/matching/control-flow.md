# Control flow

Branch order, `if` conditions and flags, early returns, `goto`-like returns, dead code, argument evaluation order (switches and ternaries are in [switches-and-ternaries.md](switches-and-ternaries.md)).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **Branch order follows source order.** MWCC never swaps the true and false blocks of an `if` (SMS, and seen here).
  If our blocks come out in a different order, swap the `if`/`else` bodies or invert the condition (SoundQueueInsertBefore, UpdateSoundQueue).
  To find where an `if` ends, find the unconditional `b` at the end of the true block: its target is the first statement after the `if`.
- **`bne body; b end` with nothing else in the skip path can be a dead statement before a `continue`.**
  Seen here: `if (x == -1) { skipped++; continue; }` with `skipped` never read again gave it, and without `skipped++` the compiler wrote `beq end` (wrPause's confirmation lists, copied from the pause lists, which do use `skipped`).
  The dead statement has to survive the IR optimizer: a dead store of a constant before each `continue` still gave `blt next`, where `skipped++;` with `skipped` never read gave the original's `bge L; b next` for each of four tests (InitAnimalsFromMemInfo, 34 masked wrong lines to 16).
- **Code repeated in each branch is in the source.**
  MWCC doesn't duplicate tails, so if every branch ends with the same store, write it in every branch (SoundQueueUnlink).
  The same with a computation in each arm (ZeroOffsetHandler, 89 to 18; the rest came from compiling synth.c as C++ with `-bool off`, as MusyX's DWARF says, see [headers-and-sdk.md](headers-and-sdk.md)).
- **`addi rIdx, rIdx, 2; b <loop test>` after every rejected check of a loop body is a `while` loop with `idx++; continue;` in each check**, not a `for` step.
  A `for (; (n = *idx) != 0; idx++)` with plain `continue`s gives one shared increment block, and the loop-invariant constants are loaded before the `b` into the loop instead of at the test.
  Seen here: `while ((n = *idx) != 0) { ...; if (e1 < 0.0f) { idx++; continue; } ... }` with the increment at the end of the body too where it doesn't return (GetPointPenetrationInTerrain 64 wrong lines to 0, ProbeTerrainTriangle 58 to 0, CollideHullWithStaticTerrain 96 to 0, with the `int` fix in regalloc-case-log-2.md); the wall versions of the same grid walk use the `for` form.
  `if (dist < 0.0f || dist > 16.0f)` gives one increment for both compares, so each compare is its own `if`.
- **The same decrement in both arms (`cmpwi rX, 0; ble else; subi; sth; b end; else: subi; sth; ...`) is written in both arms**: `if (t > 0) { t--; } else { t--; anim = ANIM_NONE; }`.
  Seen here: `if (t-- <= 0) anim = ANIM_NONE;` gave one `subi; extsh.; sth; bgt` (BuildRegularPoseDolphinMode, 539 to 453 in `try_variants.py`).
- **Store then re-read** (`stw; lwz; cmpwi`) means two statements: `x--; if (x == 0)`, not `if (--x == 0)`, which gives `subic.`.
  For an `s16` global, `if (--G[i] < 0)` gives `subi; extsh.; sth` with no re-read, the same instructions as `s16 head = G[i] - 1; G[i] = head; if (head < 0)`, but the local changed the registers of the code before it (StartTrackRun inlined in UpdateJetSkiGroundTracks, 32 masked wrong lines to 25 without the local).
- **`li rN, 1` ... `li rN, 0`, then `cmpwi rN, 0; beq`** is a condition compared with 0: `if ((x < -1.0f || x > 1.0f) != 0)` (acos), `if ((negX && !negY) != 0)` (atan2).
  A plain `if (a || b)` branches directly; `== 1` and `!!` don't give the flag, and neither does a named `int` local in atan2 (right code, wrong frame).
  A flag from a compare that is `li 1; b; li 0` is `neg = x < 0.0f ? 1 : 0;`; `neg = x < 0.0f;` gives `mfcr; srwi` instead (atan2).
  A chain of nested flags (`li r3, 1; addi r4, r3, 0; addi r5, r3, 0`, then a `li 0` for each group that fails, then `cmpwi r3, 0; beq; li r3, 1; b; li r3, 0`) is a parenthesized `||` group inside another `||`, with `? 1 : 0` on the whole: `x = (lod == 3 || (a == 2 || (a == 6 && b == 16) || (a == 3 && b == 19))) ? 1 : 0;` (initJetDolphin, 0 wrong lines; 45 without `? 1 : 0`, 85 with the `||` chain flattened).
- **Assigning in a condition also keeps fields in registers.**
  `subi r7, r5, 12; extsh r5, r7; sth r7, y; cmpw r5, r8` is `if ((p->y -= 12) < p->targetY)`: the `extsh` models the truncated value of the assignment, and no field is reloaded (CreditsStateUpdate).
  An extra `addi rL, rT, 0` after every `lha` of a search loop went away with `if ((l = &a[i])->state == 0) break;` (same function).
- **Two conversions of one value that are read back separately are a `s32` local read twice.**
  Seen here: `s32 cellZ = expr; if (grid[(cellZ << 5) + cellX] == -1) grid[(cellZ << 5) + cellX] = i;` gives one `fctiwz` with two `stfd`s (`InitCourseNST`, `UpdateCourseCulling_80090044`).
- **Assigning in the condition**: `cmpwi r3; stw r3, global` (compare before store, no reload) comes from `if ((global = f()) > N)`.
  Writing `global = f(); if (global > N)` reloads the global (PtclObjInit).
- **`bgt body; b end` instead of `ble end`**: the condition is an early `return`, not part of the `if` around the body.
  `if (!A || B) { if (!C || D <= 30) return; } body;` (CheckResetRequest).
  Seen here: `beq end; ...; beq body; b end` came from `if (a == 0 || b != -1) return;`; two separate `if (...) return;` gave `bne end` (RenderP1JetSkiShadowTexture).
- **`beq body; b end` or `bne body; b end` after a compare** is the last operand of an `||` chain of early returns: `if ((state != A && state != B) || mode != 2 || !loaded || hidden == -1) return;` (DrawTimeAttackGhost, UpdateTimeAttackGhost, UpdateGhostAnimal).
  Seen here: a float operand also gives it: `if (dist > 1000.0f || dist < 0.1f) return;` compiled to `bgt end; ...; bge body; b end`, and two `if (...) return;` gave `blt end` (TriggerOvertakeWaveMaybe).
  Nested `if`s and `&&` gave a direct `beq end`.
  A `switch` with a single `case` gives the same `beq case; b end` and also matched UpdateTimeAttackGhost; the `||` chain invents less.
  Seen here: `beq then; b else` around an `if`/`else` was `switch (profile) { case -1: ...; break; default: ... }`, with no `||` to explain it (CpuStartCountdownThrottle).
- **`a[i++]` in the body loads again what the loop condition loaded.**
  Seen here: `while (glyphs[i] != -1) width += adv[glyphs[i++]];` gives the original's second `lbzx` of `glyphs[i]`, where `for (...; i++) width += adv[glyphs[i]];` reuses the condition's load (GetGlyphStringWidth).
  Inlined, the condition was strength-reduced to a pointer and the body kept the index, which is how the original's three callers of it look.
- **Test, then assign**: `lwz r30, head; cmplwi r30` comes from `if (q.head) { e = q.head; ...}`.
  `e = q.head; if (e)` gives `lwz r0; cmplwi r0; mr r30, r0` (FlushSoundQueue, UpdateSoundQueue).
- **Control flow that looks like a `goto`** is almost always a `return` inside an inlined function, and the jump target is the end of the expansion (SMS).
  Write a `static` helper with early returns.
- **`r3` reused for a pointer after a loop** (`li r3, 0` on the not-found path) suggests an inlined static helper returning a pointer (`SoundQueueNewEntry` in QueueVoiceSfx).
- **`&&`/`||` assigned to a variable**: `x = a && b && c;` makes flag temps: several `li rN, 0`, `li rN, 1` at the success points, then `clrlwi.`/`beq` merges.
  Seen here: `li r0, 0; ...; li r3, 1; ...; li r0, 1; extsh r0, r0` is `s16 x = a != 0 && !(b || c);` (UpdateCameraInputAndTargets).
  Nested `if`s branch to the body directly instead.
  The drafts write these temps out as flags (`f = 0; t = 0; if (a && b) t = 1; if (t && c) f = 1; x = f;`): that compiles the same as `x = a && b && c;`, so write the chain.
  Seen here: four such blocks in CpuUpdateRecoveryAndRacerProximity became one-line assignments with no change in the asm.
  A ternary chain writes one register in each arm.
  Seen here: the same flag shape directly in an `if` (`li r3, 1; ...; li r0, 0; ...; cmpwi r3, 0; beq`) was a `static inline` returning the `||` chain, `if (IsRaceEndAnim(jetSki))`, which matched with the original's frame (OnAnimFinishedMaybe, 51 wrong lines to 0).
  The chain assigned to an `s32` local first gave the same code but a frame 8 bytes too big, the chain written in the `if` gave branches, and `if ((chain) != 0)` also matched.
  The chain read `jetSki->anim` at each operand: with a local `anim`, MWCC merged `anim == 7 || anim == 8` into `subi; cmplwi 1`.
- **An unsigned compare computed as a value inside a flag chain (`subfc r0, r0, r3; subfe rT, rT, rT; neg. r0, rT; bne skip; li rF, 1`) is a negated compare, `!(a < b)`**, where `a >= b` gives `cmplw; blt skip`.
  It shows only when the chain is assigned to a variable: in a plain `if` chain, `!(a < b)` and `a >= b` compiled the same.
  The `rT` of each compare takes a callee-saved register, so a missing `!` also shows as two fewer saved GPRs in the `stmw`.
  Seen here: `flag = CAN_START_AIR_TRICK(jetSki) && !PUSHED_RECENTLY(jetSki->lastFrameLeft) && ...`, with the macro `(FRAMES_SINCE(frame) < TrickStickWindowFrames)` (RiderUpdateNormal, 146 masked wrong lines to 135, and the `stmw r18`).
- **An empty loop that unrolls had a dead read in its body.**
  Seen here: `srwi. r0, r3, 3; mtctr; beq; bdnz; andi. r3, r3, 7; ...; bdnz` with nothing inside comes from a bare `JetSkis[i].character;` in the body; `{}`, `;`, `(void)0`, `if (i) {}` and a dead local keep a plain `bdnz` (InitRaceSessionAndPlayers).
  An `s16` counter unrolled by 8 without `ctr`, with a dead `b L_exit; b L_loop` pair after it, was `defs[i];` (a whole struct element of a pointer local) in the body; an empty body or a read of a `u8` array dropped the pair, and a read of one field gave other code (CountCourseAnimalBuoys).
- **A loop with an empty body that doesn't unroll can still have held a print, which shows only in the registers.**
  A dead read of an array element indexed by the counter makes a strength-reduced pointer for the loop, which the backend deletes, but its number and its copy (merged into the address it starts from) stay in the colouring.
  Seen here: `DEBUG_PRINT("racer %d rank %d\n", i, RaceContexts[i].rank);` in the empty loop after UpdateRaceLogic's stunt ranks gave the loop before it the original's registers (91 masked wrong lines to 86); the same print with `RankOrder[i]` or `scores[i]` didn't.
- **Dead computations survive.**
  A comparison whose result is never used can stay in the asm (OnMusicStreamStatusFetched).
  Ghidra hides it; read the asm.
  Stripped debug code can explain it (SMS, and seen here in AppendRecPipesToWorldOBBs, see [regalloc-parameters.md](regalloc-parameters.md)): `if (cond) {}` keeps the compare as dead nodes that still take registers, while `(void)0` (what a release `ASSERT` expands to) drops it early.
  An unused `unsigned >= 0` leaves a `li 0; li -1; subfc; subfze` sequence.
- **A compare with no branch (`divw; mullw; subf.` and nothing reads `cr0`), where `if (cond) {}` drops it all, is an `if` whose body only the backend removed.**
  The IR optimizer removes an `if` that jumps to the next statement once its body is empty or dead (`IRO_RemoveRedundantJumps` with dead-store removal, in a loop in `IrOptimizer.c`), so an empty body, a dead store, an integer or pointer self-assignment and `i % n;` all drop the compare.
  A body that becomes a no-op only in the backend keeps it, and the peephole then removes the branch to the next instruction.
  A float self-assignment is one: `deg = (f32)(M_PI / 180.0);` before the loop and `if (i % n == 0) { deg = deg; }` in it, with `deg` in the `MTXRotRad` arguments, matched (DrawTumblingParticles, 26 masked wrong lines to 0 with `n` assigned after `particles` and `positions`; a stand-in, the real body is unknown).
  `deg = +deg` and `deg = (f32)deg` match too, while `deg *= 1.0f`, `n = n`, `particles = particles` and an inline taking `deg` drop the compare, and `deg = (f32)(M_PI / 180.0)` in the body reloads the constant.
  A copy of a strength-reduced loop pointer into itself is another (`p = &particles[i]; if (i % n == 0) { p = &particles[i]; }`, 49 to 26 in the same function), but it puts the first read of `particles[i]` before the call, which changes the loop pointer's start (see [loop-pointer-steps.md](loop-pointer-steps.md)).
  An empty `if` nested in one keeps the outer compare, and the computation of its operands, when the inner condition reads memory: `if (x / 1000 == 3) { if (G == 2) {} }` leaves the `mulhw`/`srawi` division and a dead `cmpwi` (measured on GC/1.2.5, 2026-12-07; `G != 0`, `*p == 2`, `P[1] == 2` too, also in a loop).
  An inner `if (0)` (the `#define DPRINTF if (0) OSReport` idiom), a test of a local or parameter, a bare `if (G)` or an empty `for` drop it all, like a single empty `if`.
  It is the shape that stripped debug code guarded by a debug flag would leave (`if (error) { if (DebugFlag) { ... } }`); WRBS has such flags (`DebugDrawWaterHeightmap`, `DebugHeadTurnEnabled`).
  It can still be dropped: in AdpDecodeStereo's loop it was, for no reason found.
  `subfc; eqv; srwi 31; addze` with 0 in a register is a signed `a < b` or `a > b` made into a value (ELESS/EGREATER in `refs/mwcc` InstrSelection.c), and `if (x < 0) {}` keeps it.
  Seen here: `if (result < 0) {}` before `Music.audioStatus = *(MusicStreamStatus*)&result;` (OnMusicStreamStatusFetched, 14 to 0 with the `&result` of [stack-layout.md](stack-layout.md)); after the copy, its operand was loaded from the stack a second time.
- **Function arguments are evaluated right to left.**
  If the code for the last argument comes first, the expressions were probably written inside the call.
  QvLoadTexture computes the T wrap mode before S: `GXInitTexObjWrapMode(&obj, (f & 4) ? GX_MIRROR : ..., (f & 8) ? GX_MIRROR : ...)`.
  With `wrapS`/`wrapT` locals the code was the same but the register allocation wasn't.
  Seen here: three `rand()` calls whose results are used in the order last argument, middle, first were `SpawnRainDroplet(left + 33.0f + rand() % ..., top + 33.0f + rand() % ..., rand() % 10 + 5)`; `lifetime` and `y` locals assigned before the call gave the `rand()` order of the source and an `extsh` on the lifetime (UpdateRainDroplets).
- Repeated blocks are usually a `for` loop.
- Struct copies (`a = b;`) use `lwz`/`stw` even for float fields; field by field copies use `lfs`/`stfs`.
- `if (v != 0.0f)` and `if (v)` compare in opposite operand order (`fcmpu f2,f1` vs `f1,f2`).
  Seen here: a chain of `if (a) { x = a; } else if (b) { x = b; }` with `x` starting at `0.0f` compares `fcmpu fField, fX`; `field != x` gave the operands reversed (UpdateCameraImpactWobble).
  Seen here in a ternary: `y += dist ? dy * (speed / dist) : 0.05f * dy;` gave the original's `fcmpu fDist, f0.0`, where `dist != 0.0f` and `0.0f != dist` gave it reversed (UpdateAnimalBuoyancy, 2 wrong lines to 0).
  Seen here in an `||` chain too: `... || jetSki->impactMagWithWallsMaybe)` is `lfs f1, field; lfs f0, 0.0; fcmpu f1, f0`, and the `else` reuses `f0` for its `0.0f` store (UpdateJetSkiPhysicsParamsAndTricks).
- **`a = b = v;` stores `b` first**, so the stores tell you the order of the chain (InitCameras, StopSongSeqs, LoadSongBank).
  So stores downwards through an array are a chain: `a[0] = a[1] = a[2] = a[3] = 0;` (ResetGameModeMenuSettings).
  The compare keeps the source's operand order: `a > b` gives `fcmpo cr0, a, b` (SMS).
- **`bne next; blr` in a frameless function is the same `||` shape** as `beq body; b end`: `if ((s != 5 && s != 14) || phase == 0) return;` (StartTurboRumble, which 35 minutes of permuter did not fix).
- **`splash = a < 5 || (i & 3) == 0;`** with the flag then tested fixed a loop's registers and got `frag` into `r31`, where an `if` that clears the flag did not (ApplyImpactVelocityToFragmentsMaybe).
- **`beq`-free early exit: `cmpwi r3, 2; bne next; b end; next:`** after a test of the same value against 0 came from `if (a == 0 || a == 2) { return; }`.
  Seen here: the nested `if (a != 0) { if (a == 2) return; ... }` gave `beq end` and 22 wrong lines (SaveConfirmPopupUpdate, 0 after the change).
- **A block laid out like a loop, `b test; body; test: lha r3, flag; cmpwi r3, 0; bne body`, where every path of the body branches past the test, is a `while` whose every path ends in `break`.**
  MWCC never lays out an `if` this way, so the source had a loop keyword; a path that went around again and was compiled out (`#ifdef`, `if (0) { continue; }`) leaves the same bytes.
  The loop test holds only the condition at the bottom: a second test at the top of the body is an `if (...) break;` in the body, not an `&&` in the `while` (that was 18 lines off).
  Seen here: `while (SmthDvdCheckDiskFailed != 0) { if (MemCardBusy != 0) break; ...; break; }` matched (MemCardUpdate); `do { } while (0)` doesn't give the shape.
- **One extra `blr` at the very end of ours, after an out-of-line block that ends in `b`, is a 4-byte `fn_` that dtk split off the original function.**
  Seen here: `GetTutorialLessonIndex` ends with `lis; slwi; addi; add; b loop` and its last `blr` was `fn_800E5294` (size 0x4); giving the function that size in `symbols.txt` and deleting `fn_800E5294` made it match.
  The original has the same unreachable `blr`: nothing branches to it, so dtk's function scan ends the function at the `b` and makes the `blr` its own function.
  Check the next line of `symbols.txt` for a 4-byte `fn_` before you change the source.
  See also the `asm` functions in [headers-and-sdk.md](headers-and-sdk.md).
- **A dead `b` right after the return, `mr r3, r6; b end; b loop; end:`, where `loop` is the head of the last unrolled loop, comes from a loop bound written as an expression (`i < size * 8`) instead of a local that holds it (`numBits = size * 8; i < numBits`).**
  Seen here: ComputeSaveChecksum, encryptData, DecryptData (through their inlined checksum), dataToStr and strToData all matched with `size * 8` or `length * 5` written at each use; found by `tools/rewrite_search.py` (its "replace a local by its expression" kind).
  Compiler versions 1.0, 1.1 and 1.2.5, the optimizer pragmas and wrapping the loop in `while (1)` or `goto` don't produce it.
- **A dead `b` to the return right after a `b` to the code that follows an `if` (`ble ret; fmuls; b next; b ret`) is `if (x > 0.0f) { ... } else { return; }`.**
  Seen here: `if (def->unkC > 0.0f) { impact *= def->unkC; } else { return; }` in each of the three blocks of CheckCollisionWithBreakables, where `if (def->unkC <= 0.0f) return; impact *= def->unkC;` gave `cror; beq` and no dead branch (with the absolute values below, 434 wrong lines to 378).
- **`bge body; b join` in the middle of a float `if`/`else if` chain, where ours has `cror; bne join`, is a ternary whose middle arm is the variable itself.**
  Seen here: `k = s > hi ? 0.0f : s < lo ? k : k * (hi - s) / (hi - lo);` (ApplyHullBuoyancy, 223 wrong lines to 143); `if (s > hi) k = 0.0f; else if (s >= lo) k = ...;` gave the `cror`, an empty `else if (s < lo) {}` was dropped, and a new `push` variable for the result added an `fmr` in that arm.
- **Two float tests with plain `bge body; ...; blt return` and no `cror` are an early return on the `&&` of `<` tests, not a block on the `||` of `>=` tests.**
  Seen here: `if (distA < limit && distB < limit) { return; }` in LowerTorsoWhenLegsOverstretchedMaybe, where `if (distA >= limit || distB >= limit) { ... }` gave `cror eq, gt, eq` before each branch.
- **The same hit code repeated after each test, each copy ending in a `bl` and a branch to the epilogue, is a helper written once and expanded at each place.**
  Seen here: CollideProbeWithBuoys has five copies of the push and `TranslateHullPoints` call, one per buoy or pole hit; the shared tail after the `if` chain gave one copy (855 wrong lines to 322 with a macro for the four pole copies and the loop over a `Buoy*`).
- **The zero check of the inline `sqrtf` twice in a row (`fcmpo; ble; ble`) is a `sqrtf` inside an `if (x > 0.0f)`.**
  The inline already returns `x` when `x <= 0`, so the original wrote `dist = sqrtf(dx * dx + dz * dz);` with no test.
  Seen here: 7 places in wrBuoy; PrepareRacerAheadIndicator went from 518 wrong lines to 279.
- **`li rT, 0; ...; li rT, 1; L: mr rW, rT` is a flag assigned from a condition.**
  Seen here: `within = side >= 0.0f && side <= 2.0f * buoy->halfWidth;` where `within = 0; if (...) { within = 1; }` assigned `rW` in each arm (UpdatePlayerStuntModeProgress, about 330 wrong lines fewer by try_variants).
  The same with `extsh` after the join is an `s16` flag: `allDone = a != 0 || b != 0;` (UpdateRaceLogic).
- **`cror eq, lt, eq; beq <loop step>` at the top of a loop body is `if (a <= b) continue;`.**
  Seen here: `for (i = 0; i < n; i++, idx = buoy->prevCourseIdx) { ...; if (d <= segLen) continue; ...; break; }` gave it, while `if (d > segLen) { ...; break; } idx = buoy->prevCourseIdx;` gave `ble`, and an `if (d <= segLen) { idx = ...; } else { ...; break; }` put the `idx` arm first (UpdatePlayerRaceProgress).
- **Identical bodies after compares with different constants are separate `else if` branches.**
  Seen here: `else if (anim == ANIM_HEEL_CLICKER && frame == last) {...} else if (anim == ANIM_SUPERMAN && ...)` with the same body; one `if (a == X || a == Y || ...)` merged them (AwardStuntTurboMaybe, 145 wrong lines to 15).
  A compare that fails jumps to the next value's test, so the frame check is in the `else if` condition, not inside the branch.
- **The function's last store and `blr` copied before a second loop, after a `bne` over them, is an early return: `if (!flag) { x = 0; return; }`.**
  Seen here: `if (AnyAnimalOBBIsRamp == 0) { CpuRaceStruct->nearRampOBB = 0; return; }` before the loop matched, where the loop inside `if (AnyAnimalOBBIsRamp != 0) { ... }` falls through to one shared store (CpuCheckNearRampOBB, 64 to 43 by `try_variants.py`).
- **Exit code in the middle of a loop, ending with `b <epilogue>`, is a `return` inside the loop, not a `break`.**
  Seen here: the cleanup after the disc error loop sits where `DVDCheckDisk() == TRUE` is tested, as the `else` of `if (DVDCheckDisk() != TRUE) {...}`; with `break` and the cleanup after the loop, MWCC put it at the end (HandleDiscError, 82 wrong lines to 7).
- **An `else` that clears fields and branches straight to the epilogue, placed before a loop, is an `else` with a `return`, and the loop comes after the `if`/`else`.**
  Seen here: `if (def->collisionType == 1) { set the list } else { clear it; return; } for (...)` where the loop inside the `if` gave a different block order (RegisterAnimalOBBs, 128 wrong lines to 0, and RegisterAnimalPrisms).
- **A `return` block placed after the first statements of the `if`, ending with `b <epilogue>`, is `if (c) { ... } else { return x; }` with the rest of the function after it.**
  Seen here: `if (lenSq != 0.0f) { invLen = 1.0f / sqrtf(lenSq); } else { return 0.0f; }` put `fmr f1, f4; b end` right after the divide (Vec2ToAngleDeg, 63 wrong lines to 30), where `if (lenSq == 0.0f) return 0.0f;` put it first and wrapping the rest in `if (lenSq != 0.0f)` put it last.
- **`mr. rF, r0` after a flag assigned from a condition is `flag == FALSE` in the next test; `!flag` gives `cmpwi r0, 0; mr rF, r0`.**
  Seen here: `error = status == ... || ...; if (error == FALSE && fade == 0)` (HandleDiscError, 7 wrong lines to 0, jump-table labels aside); `if (!(error = ...) && fade == 0)` also matched.
- **A dead `blr` right after a case's `blr` (`...; blr; blr`) in a function with no frame is a `return;` at the end of the case; `break;` to the end of the function leaves none.**
  The false branch of the case's last `if` becomes a conditional return (`bgelr`), and the `blr` of the `return;` stays as an unreachable block.
  The same after an inner `switch`: `return;` after it (or `default: return;`) leaves the dead `blr` that the jump table's default entries point to.
  Which cases end in `return;` has to be read from the asm: in a ladder whose last item is `if (...) { ...; return; }`, the original has the dead `blr`, and where the ladder ends with an unconditional tail or an `if (frame >= N) { return; }`, `break;` matches and `return;` costs 2 lines.
  Seen here: SetRiderJointModesForAnimFrame, where the `return;` choices took it from 21 wrong lines to 2.
- **A compare that does nothing, `cmpwi r5, N; bltlr; blr`, at the end of a case is `if (frame >= N) { return; }` followed by `break;` to the end of the function.**
  `if (frame < N) { return; }` there gives `bgelr` (22 wrong lines instead of 2), and an empty `else if (frame < N) {}` at the end of an `else if` chain is dropped.
  An empty range earlier in a chain keeps its compare (`if (frame < 1) {} else if (frame < 10) {...}` gave `bltlr`), as does `if (frame < 1) { return; }` before a ladder of `if (...) { ...; return; }`.
  Seen here: SetRiderJointModesForAnimFrame, where m2c nests the empty ranges as `if (frame >= 1) { ... }` and `if ((frame >= 58) && (frame >= 59)) { ... }`; flattening them into `if (frame < N) { return; }` compiles the same.
