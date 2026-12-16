# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

13 functions: 0 open, 4 improved, 9 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wrReplay | UpdateCameraMode13 | 23 | struct | 1 |  | 0x92C | 16 | 2026-12-17 | improved |  |  | registers only (23/1): hand-written cur with mixed weights, block-local weights (hard call: same weights as the rejected helper); u*u/3*s temps swapped (f26/f27) and next's known fmr left |
| wrEffects | UpdateJetSkiNozzleJet | 86 | struct | 2 |  | 0x8A0 | 16 | 2026-12-17 | improved |  |  | registers only (86/2, from 104 tonight by ternaries, hard call): even the want copy order leaves 20 values of the first four widenings wrong; copy-order search exhausted |
| wave | WaveLinearizeTexData | 354 | struct | 4 |  | 0x4B4 | 11 | 2026-12-17 | improved |  |  | 354/4: mullw operand order fixed by a CopyTexel inline (tree_diff clean, hard call); tmp+i load-order tie and i's register (r23 vs r3) left; address-first compiler breaks 325 matches, so a source shape |
| wrAnimData | BuildHoldOnPose | 13 | regs |  | equiv | 0x2048 | 16 | 2026-12-17 | improved |  |  | registers only (13): shoulder swap copies inside the if fix the target loads (hard call: copies in vx/vy/vz); upper arm offsets left, match only with the rejected nested assignment |
| wrMain | main | 8 | struct | 4 |  | 0x600 | 15 | 2026-12-17 | stuck |  |  | 8/4: after a jump table only the IR CSE reuses the switched value (value numbering forgets globals at bctr); PAL had no IR CSE at all; no plain spelling for either build |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 |  | 0xA14 | 12 | 2026-12-17 | stuck | day-table-fades |  | registers only (28/21): preheader colouring; the probe works by delaying the table lha's (load/store unit), which the original's block can't have had; no real source |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 |  | 0xA3C | 13 | 2026-12-17 | stuck | day-table-fades |  | same as FadeIn |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 |  | 0x86C | 21 | 2026-12-17 | stuck |  |  | registers only (84/28): no statement order or numbering of today's float values gives JP's registers; the original's block has other values or live ranges |
| wrMainMenu | DrawCharacterSelect | 2 | regs |  | equiv | 0x4B4 | 10 | 2026-12-17 | stuck |  |  | registers only, 1: arrow's 13 must be live at the colour's addi; the sth's memory chain beats it, no single pick helps |
| binView | SetMaterialTevStages | 2 | regs |  | equiv | 0xE2C | 13 | 2026-12-17 | stuck |  |  | registers only, 2: the IR moves every env helper result or parameter straight into the subfe, so no copy survives into the first schedule; one reversed scheduler pick matches |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | equiv | 0x478 | 11 | 2026-12-17 | stuck |  |  | registers only, 4: labelY's load numbered first but issued second; an (x, y) inline gets the numbering but issues y first (7) |
| image | LoadMenuSprite | 17 | regs |  | equiv | 0x2BC | 15 | 2026-12-17 | stuck |  |  | registers only, 17: offset, file, first copy's rounded must be made after the walker in that order; frame allows one unused inline local (pad or file), not both |
| wave | UpdateJetSkiWake | 23 | regs |  | equiv | 0x1254 | 12 | 2026-12-17 | stuck |  |  | registers only (23): cellZ, amount and grid must leave the simplifier early, so the graph differs, not the numbering (TODO) |
