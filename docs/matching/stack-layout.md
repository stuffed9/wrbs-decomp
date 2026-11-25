# Stack layout

Where locals sit in the frame: declaration order, conversion slots, where padding goes, and the gaps not explained yet.
Split from [stack-frame.md](stack-frame.md), which has the frame arithmetic, what reserves a slot and what to do with a frame difference.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Where locals go:

- The first local declared gets the highest stack address.
  In DrawPtclObj, a 4-byte local declared first matched; declared last, it changed the register allocation.
  Seen here too: DrawMenuJetSki's eight `Vec`, `GXColor` and array locals, declared in the reverse order of their original offsets (highest first), took it from 45 wrong lines to 0.
- One 4-byte local takes a frame with r31 saved from 0x10 to 0x18 (wrReset).
- **Locals that live in registers still move a stack array when declared before it.**
  Seen here: `char str[9]` sat at 0x1C instead of the original's 0x18 with `s32 minutes, seconds, ms;` declared after it, and at 0x18 with them declared before it, though all three stay in registers (FormatAndDrawRaceTime, 26 wrong lines to 0).
  Seen here too, the other way: `char str[8]` sat at 0xC in a 0x18 frame with no other locals, and at the original's 0x10 with `s32 sec; s32 frac;` (register-allocated) declared after it; `PAD_STACK(4)` also moved it but is not evidence (DrawHudTotalTime, still nonmatching by scheduling).
  Seen here too: `u8 texAnimDone[MAX_ANIMAL_TYPES]` sat at 0x1C instead of 0x18 when declared first, and matched declared after the eleven scalar and pointer locals (UpdateAnimals, 4 wrong lines to 0).
  Seen here too, for `Vec`/`Mtx` locals: with the `f32` locals declared before `up`, `rot`, `points`, `side`, `forward` and `origin`, every stack object came down 4 bytes to the original's place (UpdateCameraMode17, 96 wrong lines to 0; UpdateCameraMode16 214 to 98), where UpdateCameraMode0 to 12 match with the `Vec` and `Mtx` first.
  It didn't help UpdateFreeRoamMapIconRotation, whose `PAD_STACK(4)` stays.
- **Block-scope locals moved to the top of the function, declared before a `GXTexObj`, moved it 4 bytes down and fixed the registers of the loop.**
  Seen here: `s16 dx; s16 dy; u8* tex; u8* buf;` declared in the inner loop's block put `texObj` 4 bytes too high; declared at the top before `texObj` (and assigned in the loop), both functions matched (SaveOrRestoreStrongwaterKeepOverlayTexPatch 2 wrong lines to 0, ApplyStrongwaterKeepOverlayTexPatch 70 to 0).
  Declared at the top but after `texObj`, ApplyStrongwaterKeepOverlayTexPatch scored 6.
- **A store just past the top of the frame is a buffer overrun in the original, not a bigger frame.**
  Seen here: DrawHudTotalTime has a 0x18 frame, its string at 0x10(r1), and writes the NUL at 0x18(r1), so the buffer is `char str[8]` with `str[8] = '\0';`.
- The locals of an inline expansion are below the function's own, in reverse declaration order (SMS).
- **`Mtx` and `Vec` are not 8-aligned**: `StackFrameEABI_GetTypeAlignment` gives them 4, so a local sitting 4 bytes off from the original is a missing or extra object, not alignment.
  `refs/mwcc` allocates the `locals` list from the bottom up, then the temporaries, and rounds the total to 8.
- **The int-to-float slots tell the order of statements that the scheduler mixed.**
  Seen here: `fbWidth` and `efbHeight` are each converted twice in WavePatch_ComputeRefractionTexCoordsAndTangents, and which slot each conversion got showed that `offsetY` is computed before `offsetX`; the swap took 534 masked wrong lines to 482.
  Moving `scaleY` and `offsetY` before `nearW` (vertical terms first, then horizontal) then lined up the other conversion slots too.
  A struct or array local reserves its slot even when it lives in registers.
  A constant local that MWCC folds at every use keeps its slot.
  So does a local assigned once and read once in the same block, which MWCC folds into its use.
  Seen here: the view-space `x` and `y` of UpdateJetSkiSprayParticles each left an unused 4-byte slot; moving one declaration at a time after the last `Vec` showed which locals own the holes.
  The original's holes under `corners`, `v` and `right` then gave the declaration order `corners, <slot>, v, x, right, y`, and every object above them moved to the original's offsets.
  Spilled scalars (`s16` counters reloaded with `lha`) are laid out above all those locals whatever their declaration position: moving the seven `s16` declarations after the `Vec`s changed nothing (same function).
  Seen here: 8 unexplained bytes between a `GXColor` and its argument copy were `f32 u = 1.0f; f32 v = 1.0f;` declared after the color and used as `offsetX + u`; they also fixed two `fadds` operand orders, 4 wrong lines to 0 (DrawSpriteUntintedCenteredX, and five siblings).
  The siblings that assign `u = 1.0f` in both branches of an `if` keep them in callee-saved FPRs instead (DrawSpriteResized).
- **A manually aligned stack buffer** is `u8 raw[0x20 + 0x1F]; u8* buf = (u8*)OSRoundUp32B(raw);`: `addi r0, r1, 0x2f; clrrwi r, r0, 5`.
  `ATTRIBUTE_ALIGN(32)` on a local is ignored and `__declspec(align)` is rejected (OnTHPMovieHeaderLoaded).
- **A local the DWARF lists, but the helper doesn't need, can move an inlined helper's stack objects.**
  Seen here: McmdAddAgeCounter's `s16 step;` (`step = cstep->para[0] >> 16;` then `age = (svoice->age >> 15) + step;`) moved `McmdSetADSRFromCtrl`'s inlined `ADSR_INFO` in MacHandleActive from 0x54 to the original's 0x58 (7 wrong lines to 4).
  The other differences between our helpers' locals and the DWARF (McmdSetAgeCounterSpeed's `time`, McmdIfModulation's `mod`, DoPanningSetup's `u32 mstime`) changed nothing in the game, but musyxD.a's debug copy needed each of them.
- **An unused local can still take frame space and push the other stack objects up.**
  Count the DWARF's locals of each name against ours: a local that the DWARF doesn't list is suspect, even when nothing reads it (`build/count_locals.py <unit>`, a scratch script, lists them per function).
  Seen here: with the `step` local above, MacHandleActive's two spill slots were at 0x78/0x7C and the original's at 0x74/0x78 (same frame size, 4 lines); removing an unused `u32 voiceid;` that the DWARF doesn't list took it to 0.
  Seen here: SalBuildCommandList's frame was 0xd0 to the original's 0xc8, with `adsr_delta` and `adsr_start` 2 bytes higher and every `r1` offset below them off; the DWARF lists 4 `u8 i` (one per sample-format case) and we had a fifth, unused, in the enclosing `if (dsp_vptr->state != 0)` block.
  Removing it took the function from 81 wrong lines to 0, while moving `offset`, `endAddr`, `loopAddr` and `zeroAddr` into the blocks where the DWARF has them had changed nothing.
  rewrite_search found the frame size only through fakes (`s16 newVoice` against the DWARF's `unsigned long`, an `i` moved to the top).

Padding and unexplained gaps:

- **4 unexplained bytes at the low end of the frame.**
  Seen here: a `GXTexObj` 4 bytes lower than the original's, with every declaration order tried, and `PAD_STACK(4)` after the declarations matched (DrawJetSkiSprayParticles, 4 wrong lines to 0; `PAD_STACK(8)` gave 14).
- **8 unexplained bytes right below the float-to-int slots.**
  Seen here in UpdateCameraImpactWobble and UpdateCameraFollowJetSki: `u8 _[8];` as the first local fixed them, and `PAD_STACK` at the low end did not.
  The cause is not found yet.
  Seen here in UpdateFreeRoamMapIconRotation, DrawFreeRoamCompass, DrawJetSkiGroundTracks and (between two locals) DrawFreeRoamMapMaybe: the original's locals sit 4 bytes higher than ours, and `PAD_STACK(4)` fixes the offsets.
  All of them have `Vec`/`Mtx` locals and call GX, MTX or PSVEC functions; the cause is not found yet.
  Seen here too in the rider state machines (wrRiderPlayer.c, wrRiderCpu.c), which have no `Vec` locals: 9 functions of wrRiderCpu.c are 8 bytes short, and `PAD_STACK(4)` after the declarations matches all of them (`PAD_STACK(8)` matches the same functions, except the one below, because of the round8).
  In RiderUpdateFallenCpu the frame size was already right but its `volatile s8` sat 4 bytes low: `PAD_STACK(4)` matched, `PAD_STACK(8)` and `u8 _[4];` as the first local did not.
  An inline helper with an `f32` parameter also filled the gap in RiderUpdateNormalCpu, so the 4 bytes may be an inline's temp; not solved.
- **Padding inside a loop or inner block goes below the conversion slots**, where function-level `PAD_STACK` does not (RewardStateInit).
  Seen here too: 0x20 bytes below the int-to-float slots of a loop were `PAD_STACK(0x20)` after the loop body's block-scope locals (LoadStuntLayoutFromBlock, 25 wrong lines to 0); the loop body moved into a `static inline` helper did not change the frame.
- **Unexplained frame space above `volatile` flags fits flags declared in an inner block, with the padding at function level.**
  Seen here: two `volatile s8` flags at 0x10/0x11 with 16 free bytes above them; at function level with `PAD_STACK(16)` they sat at 0x20/0x21, and declared in the `else` block of the function's one `if`/`else`, with `PAD_STACK(16)` at the top, they matched (RiderUpdateRewardCeremony, 6 wrong lines to 0).
  The 16 bytes themselves are still unexplained.
- **Not solved: 16 or 24 unexplained bytes between a `char` array and the float-to-int slots above it.**
  Seen here: DrawClassificationRaceTime (16) and DrawLapSplitDiff (24) build a time string, then a pulsing color from three `(s32)` conversions; DrawHudLapTime, with the same code inside one more `if`, has no gap.
  An unused `char* labels[4];` declared first matches DrawClassificationRaceTime, and `PAD_STACK` can't go there (it is a statement); an inline helper for the color changed nothing.
- **Not solved: float-to-int slots 0x10 higher than ours, with every instruction and register matching** (FindRacingLineBuoyIndexAheadOfPlayer, an inlined 4-step `sqrt` and two `(s16)` conversions of the jet ski position).
  UpdatePassiveTurboRecharge, in the same file, has its one conversion slot 8 bytes higher than ours.
