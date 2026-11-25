# Switches and ternaries

Switches and jump tables, range checks, `if` chains vs `switch`, ternaries and clamps.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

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
  Seen here: `clrlwi r0, r0, 16; cmplwi r0, 1; bgt` on an `s16` field was `if (b->type == 0 || b->type == 1)`; `b->type < 2` gave `cmpwi 2; bge` and a `switch` with `case 0: case 1:` gave two compares (InitBuoys_800c0688).
  Seen here too, the other way: `cmpwi 4; bge else; cmpwi 0; bge then; b else` is a `switch` with `case 0: case 1: case 2: case 3:` and a `default`, where `x < 4 && x >= 0` gave `extsh.; blt else` (InitBuoys_800c0688, 89 wrong lines with the `if` form, from 316 before the other fixes).
- **The pivot of a switch's compare tree shows its highest case**: MWCC compares with the middle case first, so `cmpwi 3` first for cases 0 to 4 means the source also has a case 5, even an empty one.
  Seen here: AudioSettingsUpdate's row switches (rows 0 to 4 change a setting, row 5 is "default settings") matched the tree with `case 5: break;` added, 60 wrong lines to 14.
- **m2c's `switch (x) /* irregular */` with three or four cases can be an `if`/`else if` chain.**
  Seen here: in ProcessJetSkiInput_800948e0, `if (anim == ANIM_HOLD_ON) ... else if (anim == ANIM_BACKWARDS || anim == ANIM_STANDING) ... else if (anim == ANIM_HANDSTAND)` reloads the field for each test, as the original does, and a `switch` tests it in sorted order instead.
  Together with putting the "input disabled" branch first, this took the function from 223 wrong lines to 39.
  Seen here too: `if (GameKind.difficulty == 0) ... else if (... == 1) ... else if (... == 2)` gave the original's `extsh.` and `cmpwi` chain, where a `switch` gave a compare tree (DrawCourseIcons, 67 wrong lines to 16).
  Seen here too, with a `default` that repeats the last case: `if (NumHumanPlayers == 1) x = 60; else if (... == 2) x = 40; else if (... == 3) x = 28; else x = 28;` matched, where the `switch` gave a compare tree (InitJetSkiWaterEffects, 106 wrong lines to 0).
- **`extsh. r0, rX; beq end` right before a compare tree on the same `rX` is `else if (x != 0) { switch (x) ... }`.**
- **A `case` with no `b` to the end, right before the `default` code, is a missing `break`.**
  Seen here: `case 1: field = 0; qv = ...; objIdx = 7;` falls through into `default: field = 0; break;` in the original (BuildCourseOutBuoyGrid); the case order in the source (`2, 3`, then `4`, then `1`) is also the order of the blocks.
  Seen here too: m2c listed `default` first for a body shared by `case 4: case 5: case 6:` (and an uninitialized default), and writing those labels first in the `switch`, before `case 0`, put the block where the original has it (DrawMenuHeaderRect, 16 wrong lines to 0).
- **Where the out-of-range branches of a compare tree go tells whether `default:` shares a case's body.**
  If they branch to the end of the switch, there is no `default:` (or an empty one); if they branch into a case's block, that case has the `default:` label.
  Seen here: SalBuildCommandList's sample-format switch had `case 0: case 4: case 5: default:` on one body, but the original's branches for values below 0 and from 6 go past the switch; without `default:` it went from 497 wrong lines to 125.
  Seen here: the roll windup in UpdateJetSkiPhysicsParamsAndTricks; `case 0: break;` inside the `switch` gives another tree.
- **`li r0, A; cmpwi; beq L; cmpwi; beq L; ...; bne M; L: li r0, B; M:` is a local set to `A`, then set to `B` by an `if` with an `||` chain.**
  Seen here: `s32 sfx = 0x8C; if (type == 15 || type == 67 || type == 18 || type == 70) { sfx = 0x8D; }` before the call matched; the same test as a ternary in the argument (`... ? 0x8D : 0x8C`) built a flag for each `||` operand (`li r0, 1; mr r3, r0; ...`), about 25 extra lines (UpdateObjectAnimal).
- **`ble L; b M; L: fmr rX, rY; M:` is a clamp written as a ternary that assigns a variable to itself.**
  `scale = -extra; scale = pushed < scale ? scale : pushed;` (PlayerControlJetSki, 149 wrong lines to 75) and `one = 1.0f; one = s > one ? one : s;` (ApplyForcesAndStepJetSkiPhysics).
  For PlayerControlJetSki that was close but not right: `fneg` straight into the variable's register (`fneg f31, f3`), with the value compared in `f0` and copied in by the other arm, is `scale = 0.5 + ...; scale = scale < -extra ? -extra : scale;`, with no `pushed` (11 wrong lines to 0; `pushed < -extra ? -extra : pushed` scored 88).
  An `if` with an empty `then` does not give this shape: MWCC drops the empty branch.
  Seen here too: `len = len < 0.01f ? 0.01f : len;` and `speed = speed > 70.0f ? 70.0f : speed;` where the `if` forms gave other branches, 130 wrong lines to 59 (UpdateAnimals); `len > 0.01f ? len : 0.01f` did not match.
  Seen here too, with an address-taken local: `val = val > 255.0f ? 255.0f : val;` gave the original's `lfs; fcmpo; ble; fmr; stfs`, where `if (val > 255.0f) val = 255.0f;` stored the constant straight from its register (InitWaterRadialGradientTex).
- **`fcmpo; cror eq, gt, eq; bne L; b M; L: fneg; M:` is an absolute value written as a ternary.**
  Seen here: `along = along >= 0.0f ? along : -along;` (CheckPlayerTurboRings, 117 wrong lines to 103), where `if (along >= 0.0f) {} else { along = -along; }` gave `beq M; fneg`.
  Seen here too: `dy = (dy >= 0.0f) ? dy : -dy;` for the four absolute values of CheckCollisionWithBreakables, where `if (dy < 0.0f) dy = -dy;` gave `bge M; fneg` (713 to 655 by try_variants).
  When the result goes into a variable through a copy after the merge (`fneg f1, f1; M: ...; fmr f27, f1`), the ternary is on the expression, not on the variable: `climb = ABS(pos.y - prev.y);` matched, where `climb = pos.y - prev.y; climb = climb >= 0.0f ? climb : -climb;` wrote `f27` in both arms (UpdateJetSkiSprayParticles).
- **`ble L; b M; L: mr rX, rY; M:` after `if (t < 0) t = 0;` is an integer clamp written as a ternary.**
  Seen here: `timeMs = timeMs > 599999 ? 599999 : timeMs;` (DrawClassificationRaceTime, DrawLapSplitDiff), where `if (timeMs > 599999) timeMs = 599999;` gave `ble L; mr` (that `if` is what DrawHudTotalTime and DrawHudLapTime have).
  Seen here too: `blt L; li rX, 39; b M; L: mr rX, rT; M:` (the clamped value in a new register) is `frame = (s32)t - 20; frame = frame >= 40 ? 39 : frame;`, where the `if` form clamped in place (MenuItemsTransitionOutUpdateMaybe, 31 wrong lines to 0).
  The same file wraps indices with two ternaries in a row: `sel = sel < 0 ? n - 1 : sel; sel = sel >= n ? 0 : sel;`, each followed by `extsh` and a store (MainMenuMoveSubmenuSelection, CourseSelectCycleWeather).
  Seen here too, for an `s16` clamped into `[0, max]` before a call: `prio = prio < 0 ? 0 : prio > 0xFF ? 0xFF : prio;` clamps in a temp and copies back with an `extsh` (McmdAddPriority inlined in MacHandleActive, 6 lines; SndStreamAllocStereo's `lPan` and `rPan`, 126 to 0 in its musyx.a copy), where `if`/`else if` clamped in place and the ternary in the call argument had no `extsh`.
- **`bge L; b M; L:` for a clamp of `t` into `[0, max]` is a nested ternary.**
  Seen here: `frac = t < 0.0f ? 0.0f : (t > 0.9999f ? 0.9999f : t);` where `frac = 0.0f; if (!(t < frac)) { frac = 0.9999f; if (!(t > frac)) frac = t; }` gave other branches (UpdatePlayerCoursePosition, 233 to 197 by try_variants).
  Seen here too, with a float limit: `ble L; b M; L: ... bge N; b M; N: ...; M: fctiwz` is `d->x = d->x > max ? max : d->x < min ? min : d->x;` on an `s16` field, where `if`/`else if`/`else` into a float local gave other branches (UpdateRainDroplets).
- **One `extsh` and one store after a chain of compares with a constant in each arm (`li rX, 1; b L; ... li rX, 4; L: extsh; sth`) is a nested ternary.**
  Seen here: `GameKind.kind = v == 0x40 ? 0 : v == 0x80 ? 1 : v == 0xC0 ? 2 : 4;` and `GameKind.difficulty = d == 0x10 ? 0 : d == 0x20 ? 1 : 2;`, where the `if`/`else if` chains stored in every arm (ExitPasswordMenu, 62 wrong lines to 26; the rest is unsplit `.data`).
  The same for a pointer local: `forecasts = n < 64 ? Low : n < 128 ? Mid : High;` sets `r3` in each arm, where the `if` chain gave `addi r0; mr r3, r0` (ExitPasswordMenu, 26 to 23).
  Seen here too: `step = shown < target ? 1 : shown > target ? -1 : 0;` for a stat bar (DrawMultiplayerCharSelectPickPanel, 116 wrong lines to 50 with its declarations moved first), while DrawCharacterSelect in the same file matches the same logic as an `if`/`else if` chain: try both in each function.
  rewrite_search tries this as `if_to_ternary`.
- **A store after a conditional `ori`, reached from both paths (`andi.; beq L; ori rX; L: sth rX`), is a ternary that assigns a value to itself.**
  Seen here: `p->button = (p->button & m) ? p->button | m : p->button;` where `if (p->button & m) p->button |= m;` put the `sth` inside the branch (RunGameState, 46 wrong lines to 7).
  The same shape on a global: `ResetComboStartRetrace = ResetComboStartRetrace == 0 ? VIGetRetraceCount() : ResetComboStartRetrace;` (HandleDiscError).
- **`fcmpo; cror eq, gt, eq; beq <end of the switch>` around a case body is an early `break`**: `if (a >= b) { break; }`, then the body.
  Seen here: `if (playerDistSq < triggerRadiusSq) { ... }` gave `bge` with no `cror`; `if (playerDistSq >= triggerRadiusSq) break;` matched the original (UpdateBirdAnimal, floatMode 0 and 1).
