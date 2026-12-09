# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

24 functions: 2 open, 2 improved, 20 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wrRider | SolveHandlebarPoleJointsMaybe | 66 | regs |  | differs | 0x534 | 11 | 2026-12-08 | open |  | ReseedHullIfMisoriented fix: per-component locals loaded before the test chain, read in several blocks (scheduling-spellings.md) | fresh rewrite converged (72/7); perp split =/-= is EQUIVALENT 65/0 but a fakematch: perp not propagated into the test |
| wrAnimData | BuildHoldOnPose | 99 | regs |  | equiv | 0x2048 | 11 | 2026-12-08 | open |  | BuildFallenPose replays (2026-12-09): anim and skeleton numbered after the lookup's mulli give every register; same lookup cause | registers only, 99 masked; --bands: anim needs a temp's live range, floats 16 of 51 wrong at best |
| wrRiderPose | BuildRegularPose | 63 | struct | 42 |  | 0x319C | 11 | 2026-12-09 | improved |  |  | 154 to 80 (63 symbol-masked): spring block's first scheduling pick (dx sum before dz product); see TODO |
| wrAudioVisualizer | FFTStereo | 62 | regs |  | equiv | 0x284 | 9 | 2026-12-09 | improved |  |  | 66 to 62: frame and instructions match (nested swap inline); float colouring order of w.re/w.im left |
| wrAnimData | BuildFallenPose | 150 | struct | 2 |  | 0x2500 | 9 | 2026-12-09 | stuck |  |  | registers only: skeleton must start after the lookup's mulli; replays in TODO; likely shares BuildHoldOnPose's cause |
| wrEffects | UpdateJetSkiNozzleJet | 104 | struct | 2 |  | 0x8A0 | 12 | 2026-12-09 | stuck |  |  | registers only: original colouring valid on our graph, colour order differs (spread, p0.x); colours-loop frame lead in TODO |
| wrSound | InitSound | 23 | struct | 3 |  | 0x1DC | 10 | 2026-12-09 | stuck |  |  | registers only: needs a value deleted after colouring (compiled-out print?); 3000 print variants swept |
| wrMemCard | DrawMemCardMessageBox | 24 | struct | 4 |  | 0x1FC | 9 | 2026-12-07 | stuck | dead-carry-instruction |  | registers plus one kept copy; matches with a print repeating the alpha line's RHS, rejected by the user (2026-12-07) |
| wave | WaveLinearizeTexData | 354 | struct | 4 |  | 0x4B4 | 9 | 2026-12-09 | stuck |  |  | registers plus a tie: load of src[i] generated after the address; Untile8 helper (309) rejected 2026-12-09 |
| wrMain | main | 8 | struct | 4 |  | 0x600 | 9 | 2026-12-07 | stuck |  |  | NextGameState reload in RACE/REPLAY; PAL matched by CSE off or a kill per case; only a pragma or a cast store matches (fakematches) |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 |  | 0x150 | 9 | 2026-12-07 | stuck |  |  | registers only: difficulty/course propagated; two dead prints give 0 masked (fakematch) |
| wrRaceLogic | UpdateRaceLogic | 232 | struct | 7 |  | 0x13C8 | 8 | 2026-12-07 | stuck |  |  | registers only: pool base r28 (orig r31); permuter lead, startTime print, records reread tried |
| wrCollision | InitTerrainCollisionGrid | 15 | struct | 13 |  | 0x50 | 11 | 2026-12-08 | stuck | dead-carry-instruction |  | 15; prints of the data's sizes and counts give 11 at best; prims is 92 in every course, so the rejected prims prints mean nothing (2026-12-08) |
| image | LoadMenuSprite | 65 | struct | 16 |  | 0x2BC | 9 | 2026-12-08 | stuck |  |  | fresh rewrite converged on the same body and helper (86/22 with a sizes local); colouring of the helper's values |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 |  | 0x1D10 | 10 | 2026-12-08 | stuck |  |  | 61/24: literal order and hoist order can't both come from a statement order; screen box has no renumbering fix |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 |  | 0x86C | 12 | 2026-12-08 | stuck |  |  | registers only (84, 28): no forwarding in the pelvis block; decision reversals find nothing |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 |  | 0x92C | 11 | 2026-12-08 | stuck |  |  | fresh rewrite converged (183/44): cur's weight CSE; helper match rejected by the user |
| wrRiderStuntPose | BuildHandstandPose | 296 | struct | 67 |  | 0xFCC | 12 | 2026-12-08 | stuck |  |  | 296 (67 masked): elbow block scheduling; offX forwarding is probably the original's too |
| wrRiderStuntPose | BendLegForLeanMaybe | 5 | regs |  | equiv | 0x2A0 | 8 | 2026-12-05 | stuck |  |  | registers only: the CSE temps of dx and e.x swap f28/f31; k * dx for x alone matches (fakematch) |
| wrStream | AdpDecodeStereo | 5 | regs |  | equiv | 0x178 | 10 | 2026-12-06 | stuck |  |  | registers only (5): a print of header >> 4 gives header's missing neighbour and every saved register, but the right load is then an IR CSE temp (r0/r3 swap); see TODO |
| waveBG | WaveBGDrawVariantA | 11 | regs |  | equiv | 0x1244 | 10 | 2026-12-08 | stuck |  |  | registers only, 11; --bands finds no renumbering: the original's interference graph differs |
| waveBG | WaveBGUpdateLoadingScreen | 44 | regs |  | equiv | 0x72C | 9 | 2026-12-07 | stuck |  |  | registers only (44, 0): clamp temps, dy, ring angle; HalfHeight degree edit alone leaves 11 of 23 |
| wave | WavePatchInit | 70 | regs |  | equiv | 0x948 | 10 | 2026-12-06 | stuck |  |  | registers only (70, 0 masked): backend-hoisted OSPanic address must be numbered after the j loop's memsets, plus j above i; no spelling |
| wave | UpdateJetSkiWake | 119 | regs |  | equiv | 0x1254 | 9 | 2026-12-07 | stuck |  |  | registers only; operand_flow lead was a scan artifact |
