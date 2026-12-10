# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

18 functions: 1 open, 6 improved, 11 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wrStream | AdpDecodeStereo | 5 | regs |  | equiv | 0x178 | 12 | 2026-12-10 | open |  | find a natural source that keeps the right nibble's (s32) copy (mwcc_whatif: the one decision left on the named-data-local source, 2026-12-10) | registers only (5): named data local gives volatile regs; needs the right nibble's (s32) copy kept before AdpPredict |
| wrRaceLogic | UpdateRaceLogic | 135 | struct | 7 |  | 0x13C8 | 9 | 2026-12-10 | improved |  |  | 232 to 135 (7 masked): own counters for three loops; pool base r28 (orig r31) left; see TODO |
| image | LoadMenuSprite | 51 | struct | 10 |  | 0x2BC | 10 | 2026-12-10 | improved |  |  | 65 to 51 (16 to 10 masked), frame matches: size read then rounded in place; offset/file numbering left |
| wrRiderPose | BuildRegularPose | 53 | struct | 22 |  | 0x319C | 12 | 2026-12-10 | improved |  |  | 63 to 53 (22 masked): x and z blends written back into sx, sz; spring block's registers left; see TODO |
| wave | WavePatchInit | 10 | regs |  | equiv | 0x948 | 11 | 2026-12-10 | improved |  |  | registers only (10, 0 masked): span loop's half * half is an IR-hoisted temp where the original's backend hoists it; no spelling |
| wrAnimData | BuildHoldOnPose | 19 | regs |  | equiv | 0x2048 | 12 | 2026-12-10 | improved |  |  | 99 to 19, registers only: nested steering store (accepted), bone counter, right arm in v; shoulder CSE order left |
| wave | UpdateJetSkiWake | 86 | regs |  | equiv | 0x1254 | 10 | 2026-12-10 | improved |  |  | 119 to 86, registers only: turnF local, n counter, mixed diff/sum (count); wake switch and 1P coupling loop left |
| wrAnimData | BuildFallenPose | 150 | struct | 2 |  | 0x2500 | 10 | 2026-12-10 | stuck |  |  | registers only: skeleton must be numbered after the lookup's mulli or have 5 fewer neighbours; no C variable can (see TODO) |
| wrEffects | UpdateJetSkiNozzleJet | 104 | struct | 2 |  | 0x8A0 | 13 | 2026-12-10 | stuck |  |  | registers only: original's load order is a first-run codegen tie; --bands leaves 49, graph or kinds differ |
| wrSound | InitSound | 23 | struct | 3 |  | 0x1DC | 11 | 2026-12-10 | stuck |  |  | registers only: rounded arenaHi is a codegen temp in the original; only a 3-spelling + dead print fakematch matches |
| wave | WaveLinearizeTexData | 354 | struct | 4 |  | 0x4B4 | 10 | 2026-12-10 | stuck |  |  | registers plus a tie: patched compiler (address first) matches instructions but i still has 2 extra neighbours |
| wrMain | main | 8 | struct | 4 |  | 0x600 | 10 | 2026-12-10 | stuck |  |  | NextGameState reload in RACE/REPLAY: no CSE kill in the asm; only pragma global_optimizer off + odd local matches (fakematch) |
| wrSetCourse | AddCourseOutBuoys_ByDifficulty | 51 | struct | 5 |  | 0x150 | 10 | 2026-12-10 | stuck |  |  | 51/5: &array[i] self-copy makes buoy's chain taller (p += i fixes it, but siblings need &); difficulty/course propagated |
| wrEffects | UpdateJetSkiSprayParticles | 61 | struct | 24 |  | 0x1D10 | 11 | 2026-12-10 | stuck |  |  | 61/24: /15 hoist first needs 15.0f pooled before 10.0f; every route ruled out; screen box colouring |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 |  | 0x86C | 13 | 2026-12-10 | stuck |  |  | registers only (84, 28): old pelvis re-read gives the numbering but old x overlaps 42 values; graph differs |
| wrReplay | UpdateCameraMode13 | 183 | struct | 44 |  | 0x92C | 12 | 2026-12-10 | stuck |  |  | 183/44: frame says cur went through an inline; only the rejected u-factor helper gives the weight CSE |
| wrRiderStuntPose | BuildHandstandPose | 296 | struct | 67 |  | 0xFCC | 13 | 2026-12-10 | stuck |  |  | 296/67: original's first elbow block holds ey (<=100 generated instrs, ours 106); mwcc_sched --orig-input |
| waveBG | WaveBGDrawVariantA | 11 | regs |  | equiv | 0x1244 | 11 | 2026-12-10 | stuck |  |  | registers only, 11; dyA's value needs 4 fewer neighbours, which no first-pass input order of our graph gives: the original's block had another node before colouring |
