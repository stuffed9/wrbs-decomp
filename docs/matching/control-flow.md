# Control flow

Branch order, ternaries, switches, range checks, `goto`-like returns, argument evaluation order.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

- **Branch order follows source order.** MWCC never swaps the true and false blocks of an `if` (SMS).
  If our blocks come out in a different order, swap the `if`/`else` bodies or invert the condition (SoundQueueInsertBefore, UpdateSoundQueue).
  To find where an `if` ends, find the unconditional `b` at the end of the true block: its target is the first statement after the `if`.
- **Ternary vs early return** (SMS): MWCC can load the "else" value into the result register before the compare.
  A branch target whose only instruction is `mr`/`fmr` into the result register is a ternary.
  A branch target that loads a constant is an early `return`.
- **Switches**: a jump table uses `mtctr`/`bctr`.
  Two branches in a row after a compare with a constant are probably a `switch` compiled as branches; after a compare with a variable, probably a ternary / MIN / MAX.
  MWCC never reorders the cases (SMS).
  A compare constant is not always a case value: MWCC compares against the start of a default range between cases (SMS).
- **A jump table needs at least 8 case ranges** (`Switch.c`: `case_range_count < 8` gives compares).
  A range is a run of consecutive values with the same label, and the default values below, between and above the cases count too; empty `case 4: case 5: break;` count as default.
  Seen here: cases 0-1 (shared), 2, 3, 6, 7 make 7 ranges and compiled to a binary search, while the original's 8-entry table sends 4 and 5 to the end; `case 4: return; case 5: return;` gave two more ranges and the table (UpdateHeadIconGridAnim, 233 wrong lines to 180, most of the rest being the table's labels in a unit without `.data`).
- **`subi r0, r3, 0x3a; cmplwi r0, 2` on an `s32` is `x == 0x3A || x == 0x3B || x == 0x3C`**: MWCC folds consecutive equalities into one range check.
  Seen here: `x >= 0x3A && x <= 0x3C` gave two compares, and a `switch` gave a jump table for the whole chain, 423 wrong lines against 303 (VerifyAndRepairCardSaveFile).
- **A `||` chain of `==` against consecutive constants gets a range check; the same test as `!(... && x != a && x != b)` keeps separate compares.**
  Seen here: `EndOfRacePhase != 3 || ... || bone == 17 || bone == 18 || bone == 19` gave `subi; clrlwi 24; cmplwi 1` for 18 and 19, and `!(EndOfRacePhase == 3 && ... && bone != 17 && bone != 18 && bone != 19)` gave the original's three `cmpwi`s with `extsb` (DrawJetSkiLod0 and DrawJetSkiLod0Night, 8 wrong lines to 1).
  Seen here too: `if (EndOfRacePhase != 3 && EndOfRacePhase != 4 && ... && NextGameState != 10 && NextGameState != 9 && ...) continue;` kept the original's separate `cmpwi`s for both pairs, where the `||` form of the test gave two range checks (UpdateCameraShotsAndProjection, 279 to 271 by try_variants).
- **`cmpwi 0; blt out; cmpwi 3; ble next; b out` with an `if` chain after it whose last case has no compare is `if (x < 0 || x > 3) return;` then `if`/`else if`/`else`.**
  Seen here: CopyJsrgeousToARAM (a `switch` gave a binary search of the cases, 218 wrong lines; this form matched the dispatch, 119).
- **Range checks**: `subi; clrlwi 16; cmplwi 2` on an `s16` is `(u16)(x - 3) <= 2`; `x >= 3 && x <= 5` and a `switch` give two compares (wrhudmap's multiplayer check).
  SMS saw MWCC turn `a == 8 || a == 9 || a == 10` into the `a - 8 <= 2` shape itself, so with an enum-like value, try the separate `==` compares too.
- **The pivot of a switch's compare tree shows its highest case**: MWCC compares with the middle case first, so `cmpwi 3` first for cases 0 to 4 means the source also has a case 5, even an empty one.
  Seen here: AudioSettingsUpdate's row switches (rows 0 to 4 change a setting, row 5 is "default settings") matched the tree with `case 5: break;` added, 60 wrong lines to 14.
- **`bne body; b end` with nothing else in the skip path can be a dead statement before a `continue`.**
  Seen here: `if (x == -1) { skipped++; continue; }` with `skipped` never read again gave it, and without `skipped++` the compiler wrote `beq end` (wrPause's confirmation lists, copied from the pause lists, which do use `skipped`).
- **Code repeated in each branch is in the source.**
  MWCC doesn't duplicate tails, so if every branch ends with the same store, write it in every branch (SoundQueueUnlink).
  Seen here too with a computation: an int-to-float conversion and a product in each arm of `if (sv->track != 0xFF)` were `voiceVol = ...` written in both arms (ZeroOffsetHandler, 89 wrong lines to 18, not solved yet); with one variable for `vol` and `f` (`vol *= ...` in one arm only, the `else` arm only the shared line), the arms came out merged again.
- **The same decrement in both arms (`cmpwi rX, 0; ble else; subi; sth; b end; else: subi; sth; ...`) is written in both arms**: `if (t > 0) { t--; } else { t--; anim = ANIM_NONE; }`.
  Seen here: `if (t-- <= 0) anim = ANIM_NONE;` gave one `subi; extsh.; sth; bgt` (BuildRegularPoseDolphinMode, 539 to 453 in `try_variants.py`).
- **Store then re-read** (`stw; lwz; cmpwi`) means two statements: `x--; if (x == 0)`, not `if (--x == 0)`, which gives `subic.`.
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
- **`&&`/`||` assigned to a variable** (SMS): `x = a && b && c;` makes flag temps: several `li rN, 0`, `li rN, 1` at the success points, then `clrlwi.`/`beq` merges.
  Seen here: `li r0, 0; ...; li r3, 1; ...; li r0, 1; extsh r0, r0` is `s16 x = a != 0 && !(b || c);` (UpdateCameraInputAndTargets).
  Nested `if`s branch to the body directly instead.
  A ternary chain writes one register in each arm.
  Seen here: the same flag shape directly in an `if` (`li r3, 1; ...; li r0, 0; ...; cmpwi r3, 0; beq`) was a `static inline` returning the `||` chain, `if (IsRaceEndAnim(jetSki))`, which matched with the original's frame (OnAnimFinishedMaybe, 51 wrong lines to 0).
  The chain assigned to an `s32` local first gave the same code but a frame 8 bytes too big, the chain written in the `if` gave branches, and `if ((chain) != 0)` also matched.
  The chain read `jetSki->anim` at each operand: with a local `anim`, MWCC merged `anim == 7 || anim == 8` into `subi; cmplwi 1`.
- **An empty loop that unrolls had a dead read in its body.**
  Seen here: `srwi. r0, r3, 3; mtctr; beq; bdnz; andi. r3, r3, 7; ...; bdnz` with nothing inside comes from a bare `JetSkis[i].character;` in the body; `{}`, `;`, `(void)0`, `if (i) {}` and a dead local keep a plain `bdnz` (InitRaceSessionAndPlayers).
  Seen here too: an empty `s16` loop that unrolled into compare-and-branch loops with `{}` too, but only the dead read `lbl_80632A70[course][race];` gave the dead `b <exit>; b <loop test>` that the original has after the outer loop (PickWeatherVariantPerCourse, 60 wrong lines to 57).
- **Dead computations survive.**
  A comparison whose result is never used can stay in the asm (OnMusicStreamStatusFetched).
  Ghidra hides it; read the asm.
  Stripped debug code can explain it (SMS): `if (cond) {}` keeps the compare as dead nodes that still take registers, while `(void)0` (what a release `ASSERT` expands to) drops it early.
  An unused `unsigned >= 0` leaves a `li 0; li -1; subfc; subfze` sequence.
- **Function arguments are evaluated right to left.**
  If the code for the last argument comes first, the expressions were probably written inside the call.
  QvLoadTexture computes the T wrap mode before S: `GXInitTexObjWrapMode(&obj, (f & 4) ? GX_MIRROR : ..., (f & 8) ? GX_MIRROR : ...)`.
  With `wrapS`/`wrapT` locals the code was the same but the register allocation wasn't.
- Repeated blocks are usually a `for` loop.
- Struct copies (`a = b;`) use `lwz`/`stw` even for float fields; field by field copies use `lfs`/`stfs`.
- `if (v != 0.0f)` and `if (v)` compare in opposite operand order (`fcmpu f2,f1` vs `f1,f2`).
  Seen here: a chain of `if (a) { x = a; } else if (b) { x = b; }` with `x` starting at `0.0f` compares `fcmpu fField, fX`; `field != x` gave the operands reversed (UpdateCameraImpactWobble).
  Seen here too: `fcmpu fWidth, f0.0` is `if (width)`, where `width != 0.0f` and `0.0f != width` both give `fcmpu f0.0, fWidth` (DrawSpriteResized, DrawSpriteResizedCentered).
  Seen here in a ternary: `y += dist ? dy * (speed / dist) : 0.05f * dy;` gave the original's `fcmpu fDist, f0.0`, where `dist != 0.0f` and `0.0f != dist` gave it reversed (UpdateAnimalBuoyancy, 2 wrong lines to 0).
  Seen here in an `||` chain too: `... || jetSki->impactMagWithWallsMaybe)` is `lfs f1, field; lfs f0, 0.0; fcmpu f1, f0`, and the `else` reuses `f0` for its `0.0f` store (UpdateJetSkiPhysicsParamsAndTricks).
- **`a = b = v;` stores `b` first**, so the stores tell you the order of the chain (InitCameras, StopSongSeqs, LoadSongBank).
  Seen here too: four word stores at 0xC, 0x8, 0x4, 0x0 of one array were `a[0] = a[1] = a[2] = a[3] = 0;`, where a loop stored them upwards (ResetGameModeMenuSettings, ResetCharacterAndControllerMenuSettings).
  The compare keeps the source's operand order: `a > b` gives `fcmpo cr0, a, b` (SMS).

- **`bne next; blr` in a frameless function is the same `||` shape** as `beq body; b end`: `if ((s != 5 && s != 14) || phase == 0) return;` (StartTurboRumble, which 35 minutes of permuter did not fix).
- **`splash = a < 5 || (i & 3) == 0;`** with the flag then tested fixed a loop's registers and got `frag` into `r31`, where an `if` that clears the flag did not (ApplyImpactVelocityToFragmentsMaybe).
- **`beq`-free early exit: `cmpwi r3, 2; bne next; b end; next:`** after a test of the same value against 0 came from `if (a == 0 || a == 2) { return; }`.
  Seen here: the nested `if (a != 0) { if (a == 2) return; ... }` gave `beq end` and 22 wrong lines (SaveConfirmPopupUpdate, 0 after the change).
- **Not solved: an `if` body laid out like a loop, `b test; body; test: lha r3, flag; cmpwi r3, 0; bne body`.**
  Seen here: in MemCardUpdate, only `while (flag) { ...; break; }` gives this shape (the whole function then matches), and we did not keep that spelling because it is not plausible source.
- **One extra `blr` at the very end of ours, after an out-of-line block that ends in `b`, is a 4-byte `fn_` that dtk split off the original function.**
  Seen here: `GetTutorialLessonIndex` ends with `lis; slwi; addi; add; b loop` and its last `blr` was `fn_800E5294` (size 0x4); giving the function that size in `symbols.txt` and deleting `fn_800E5294` made it match.
  Seen here too: `StreamInit` (an 8x unrolled loop with an out-of-line remainder, last block `b L`) and its `blr` `fn_8012FBA4`; `InitStreamBuffers` (hw_aramdma.c) and its `Aram_80142010` are the same case.
  Seen here too: `InitCourseSelectAvailability` (a `while (TRUE)` loop that only leaves by `return`, last block `addi r6, r3, 0x9; b L10`) and its `blr` `fn_8009C78C`; 5 wrong lines to 0 with names masked.
  The original has the same unreachable `blr`: nothing branches to it, so dtk's function scan ends the function at the `b` and makes the `blr` its own function.
  Check the next line of `symbols.txt` for a 4-byte `fn_` before you change the source.
  See also the `asm` functions in [headers-and-sdk.md](headers-and-sdk.md).
- **A dead `b` right after the return, `mr r3, r6; b end; b loop; end:`, where `loop` is the head of the last unrolled loop, comes from a loop bound written as an expression (`i < size * 8`) instead of a local that holds it (`numBits = size * 8; i < numBits`).**
  Seen here: ComputeSaveChecksum, encryptData, DecryptData (through their inlined checksum), dataToStr and strToData all matched with `size * 8` or `length * 5` written at each use; found by `tools/rewrite_search.py` (its "replace a local by its expression" kind).
  Compiler versions 1.0, 1.1 and 1.2.5, the optimizer pragmas and wrapping the loop in `while (1)` or `goto` don't produce it.

- **m2c's `switch (x) /* irregular */` with three or four cases can be an `if`/`else if` chain.**
  Seen here: in ProcessJetSkiInput_800948e0, `if (anim == ANIM_HOLD_ON) ... else if (anim == ANIM_BACKWARDS || anim == ANIM_STANDING) ... else if (anim == ANIM_HANDSTAND)` reloads the field for each test, as the original does, and a `switch` tests it in sorted order instead.
  Together with putting the "input disabled" branch first, this took the function from 223 wrong lines to 39.
  Seen here too: `if (GameKind.difficulty == 0) ... else if (... == 1) ... else if (... == 2)` gave the original's `extsh.` and `cmpwi` chain, where a `switch` gave a compare tree (DrawCourseIcons, 67 wrong lines to 16).

- **`extsh. r0, rX; beq end` right before a compare tree on the same `rX` is `else if (x != 0) { switch (x) ... }`.**
- **A `case` with no `b` to the end, right before the `default` code, is a missing `break`.**
  Seen here: `case 1: field = 0; qv = ...; objIdx = 7;` falls through into `default: field = 0; break;` in the original (BuildCourseOutBuoyGrid); the case order in the source (`2, 3`, then `4`, then `1`) is also the order of the blocks.
  Seen here too: m2c listed `default` first for a body shared by `case 4: case 5: case 6:` (and an uninitialized default), and writing those labels first in the `switch`, before `case 0`, put the block where the original has it (DrawMenuHeaderRect, 16 wrong lines to 0).
  Seen here: the roll windup in UpdateJetSkiPhysicsParamsAndTricks; `case 0: break;` inside the `switch` gives another tree.

- **`li r0, A; cmpwi; beq L; cmpwi; beq L; ...; bne M; L: li r0, B; M:` is a local set to `A`, then set to `B` by an `if` with an `||` chain.**
  Seen here: `s32 sfx = 0x8C; if (type == 15 || type == 67 || type == 18 || type == 70) { sfx = 0x8D; }` before the call matched; the same test as a ternary in the argument (`... ? 0x8D : 0x8C`) built a flag for each `||` operand (`li r0, 1; mr r3, r0; ...`), about 25 extra lines (UpdateObjectAnimal).
- **`ble L; b M; L: fmr rX, rY; M:` is a clamp written as a ternary that assigns a variable to itself.**
  `scale = -extra; scale = pushed < scale ? scale : pushed;` (PlayerControlJetSki, 149 wrong lines to 75) and `one = 1.0f; one = s > one ? one : s;` (ApplyForcesAndStepJetSkiPhysics).
  An `if` with an empty `then` does not give this shape: MWCC drops the empty branch.
  Seen here too: `len = len < 0.01f ? 0.01f : len;` and `speed = speed > 70.0f ? 70.0f : speed;` where the `if` forms gave other branches, 130 wrong lines to 59 (UpdateAnimals); `len > 0.01f ? len : 0.01f` did not match.
  Seen here too, with an address-taken local: `val = val > 255.0f ? 255.0f : val;` gave the original's `lfs; fcmpo; ble; fmr; stfs`, where `if (val > 255.0f) val = 255.0f;` stored the constant straight from its register (InitWaterRadialGradientTex).
- **`fcmpo; cror eq, gt, eq; bne L; b M; L: fneg; M:` is an absolute value written as a ternary.**
  Seen here: `along = along >= 0.0f ? along : -along;` (CheckPlayerTurboRings, 117 wrong lines to 103), where `if (along >= 0.0f) {} else { along = -along; }` gave `beq M; fneg`.
- **The zero check of the inline `sqrtf` twice in a row (`fcmpo; ble; ble`) is a `sqrtf` inside an `if (x > 0.0f)`.**
  The inline already returns `x` when `x <= 0`, so the original wrote `dist = sqrtf(dx * dx + dz * dz);` with no test.
  Seen here: 7 places in wrBuoy; PrepareRacerAheadIndicator went from 518 wrong lines to 279.
- **`li rT, 0; ...; li rT, 1; L: mr rW, rT` is a flag assigned from a condition.**
  Seen here: `within = side >= 0.0f && side <= 2.0f * buoy->halfWidth;` where `within = 0; if (...) { within = 1; }` assigned `rW` in each arm (UpdatePlayerStuntModeProgress, about 330 wrong lines fewer by try_variants).
  The same with `extsh` after the join is an `s16` flag: `allDone = a != 0 || b != 0;` (UpdateRaceLogic).
- **`cror eq, lt, eq; beq <loop step>` at the top of a loop body is `if (a <= b) continue;`.**
  Seen here: `for (i = 0; i < n; i++, idx = buoy->prevCourseIdx) { ...; if (d <= segLen) continue; ...; break; }` gave it, while `if (d > segLen) { ...; break; } idx = buoy->prevCourseIdx;` gave `ble`, and an `if (d <= segLen) { idx = ...; } else { ...; break; }` put the `idx` arm first (UpdatePlayerRaceProgress).
- **`ble L; b M; L: mr rX, rY; M:` after `if (t < 0) t = 0;` is an integer clamp written as a ternary.**
  Seen here: `timeMs = timeMs > 599999 ? 599999 : timeMs;` (DrawClassificationRaceTime, DrawLapSplitDiff), where `if (timeMs > 599999) timeMs = 599999;` gave `ble L; mr` (that `if` is what DrawHudTotalTime and DrawHudLapTime have).
  Seen here too: `blt L; li rX, 39; b M; L: mr rX, rT; M:` (the clamped value in a new register) is `frame = (s32)t - 20; frame = frame >= 40 ? 39 : frame;`, where the `if` form clamped in place (MenuItemsTransitionOutUpdateMaybe, 31 wrong lines to 0).
  The same file wraps indices with two ternaries in a row: `sel = sel < 0 ? n - 1 : sel; sel = sel >= n ? 0 : sel;`, each followed by `extsh` and a store (MainMenuMoveSubmenuSelection, CourseSelectCycleWeather).
- **`bge L; b M; L:` for a clamp of `t` into `[0, max]` is a nested ternary.**
  Seen here: `frac = t < 0.0f ? 0.0f : (t > 0.9999f ? 0.9999f : t);` where `frac = 0.0f; if (!(t < frac)) { frac = 0.9999f; if (!(t > frac)) frac = t; }` gave other branches (UpdatePlayerCoursePosition, 233 to 197 by try_variants).
- **One `extsh` and one store after a chain of compares with a constant in each arm (`li rX, 1; b L; ... li rX, 4; L: extsh; sth`) is a nested ternary.**
  Seen here: `GameKind.kind = v == 0x40 ? 0 : v == 0x80 ? 1 : v == 0xC0 ? 2 : 4;` and `GameKind.difficulty = d == 0x10 ? 0 : d == 0x20 ? 1 : 2;`, where the `if`/`else if` chains stored in every arm (ExitPasswordMenu, 62 wrong lines to 26; the rest is unsplit `.data`).
  The same for a pointer local: `forecasts = n < 64 ? Low : n < 128 ? Mid : High;` sets `r3` in each arm, where the `if` chain gave `addi r0; mr r3, r0` (ExitPasswordMenu, 26 to 23).
  Seen here too: `step = shown < target ? 1 : shown > target ? -1 : 0;` for a stat bar (DrawMultiplayerCharSelectPickPanel, 116 wrong lines to 50 with its declarations moved first), while DrawCharacterSelect in the same file matches the same logic as an `if`/`else if` chain: try both in each function.
  rewrite_search tries this as `if_to_ternary`.
- **Identical bodies after compares with different constants are separate `else if` branches.**
  Seen here: `else if (anim == ANIM_HEEL_CLICKER && frame == last) {...} else if (anim == ANIM_SUPERMAN && ...)` with the same body; one `if (a == X || a == Y || ...)` merged them (AwardStuntTurboMaybe, 145 wrong lines to 15).
  A compare that fails jumps to the next value's test, so the frame check is in the `else if` condition, not inside the branch.
- **A store after a conditional `ori`, reached from both paths (`andi.; beq L; ori rX; L: sth rX`), is a ternary that assigns a value to itself.**
  Seen here: `p->button = (p->button & m) ? p->button | m : p->button;` where `if (p->button & m) p->button |= m;` put the `sth` inside the branch (RunGameState, 46 wrong lines to 7).
  The same shape on a global: `ResetComboStartRetrace = ResetComboStartRetrace == 0 ? VIGetRetraceCount() : ResetComboStartRetrace;` (HandleDiscError).
- **Exit code in the middle of a loop, ending with `b <epilogue>`, is a `return` inside the loop, not a `break`.**
  Seen here: the cleanup after the disc error loop sits where `DVDCheckDisk() == TRUE` is tested, as the `else` of `if (DVDCheckDisk() != TRUE) {...}`; with `break` and the cleanup after the loop, MWCC put it at the end (HandleDiscError, 82 wrong lines to 7).
- **An `else` that clears fields and branches straight to the epilogue, placed before a loop, is an `else` with a `return`, and the loop comes after the `if`/`else`.**
  Seen here: `if (def->collisionType == 1) { set the list } else { clear it; return; } for (...)` where the loop inside the `if` gave a different block order (RegisterAnimalOBBs, 128 wrong lines to 0, and RegisterAnimalPrisms).
- **A `return` block placed after the first statements of the `if`, ending with `b <epilogue>`, is `if (c) { ... } else { return x; }` with the rest of the function after it.**
  Seen here: `if (lenSq != 0.0f) { invLen = 1.0f / sqrtf(lenSq); } else { return 0.0f; }` put `fmr f1, f4; b end` right after the divide (Vec2ToAngleDeg, 63 wrong lines to 30), where `if (lenSq == 0.0f) return 0.0f;` put it first and wrapping the rest in `if (lenSq != 0.0f)` put it last.
- **`mr. rF, r0` after a flag assigned from a condition is `flag == FALSE` in the next test; `!flag` gives `cmpwi r0, 0; mr rF, r0`.**
  Seen here: `error = status == ... || ...; if (error == FALSE && fade == 0)` (HandleDiscError, 7 wrong lines to 0, jump-table labels aside); `if (!(error = ...) && fade == 0)` also matched.
- **`fcmpo; cror eq, gt, eq; beq <end of the switch>` around a case body is an early `break`**: `if (a >= b) { break; }`, then the body.
  Seen here: `if (playerDistSq < triggerRadiusSq) { ... }` gave `bge` with no `cror`; `if (playerDistSq >= triggerRadiusSq) break;` matched the original (UpdateBirdAnimal, floatMode 0 and 1).
