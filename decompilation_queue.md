# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

12 functions: 3 open, 0 improved, 9 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wrEffects | UpdateJetSkiNozzleJet | 86 | struct | 2 |  | 0x8A0 | 19 | 2026-12-17 | open |  | x copies read only once in their block (so expression propagation moves their loads into vertex 0's x statement), or p2 + p1 - p0 - p0 on vertex 0's x (85/4) with the p1 p0 p2 copy order (wt2 2026-12-17) | registers only (86/2): original's load order p1.x, p0.x, p2.x is the order of p2.x + (p1.x - p0.x), so vertex 0's x statement seems to read verts directly; no legal shape found |
| wrRiderStuntPose | BuildStandingPose | 84 | struct | 28 |  | 0x86C | 25 | 2026-12-17 | open |  | an inline per-axis helper (old, position, up, left) or one returning dx, whose parameters are coalescible copies; score on GWRJ01 first (wt1 2026-12-17) | registers only (84/28): old x can't get spill cost 3 (two real uses); operand orders, move and read orders give nothing on US (JP 76/34) |
| wave | WaveLinearizeTexData | 296 | regs |  | equiv | 0x4B4 | 14 | 2026-12-17 | open |  | original's registers fit our graph, so likely numbering: test whether iteration 0's y (@2407) is a plain local or later web of y in the original; start from --replay degree r42 -11 (74 wrong, i r23) (wt3 2026-12-17) | registers only (296/0): x = pixel % 8; x += tile column * 8 (hard calls: x/y reuse, asymmetric x/y); i coloured fifth (r3) where the original colours it late (r23) |
| wrReplay | UpdateCameraMode13 | 23 | struct | 1 |  | 0x92C | 17 | 2026-12-17 | stuck |  |  | registers only (23/1): cur's b0/b1 must be an inline's variables (numbered above the IR temps), not Mode13's locals; hand-written cur awaits ruling |
| wrMain | main | 8 | struct | 4 |  | 0x600 | 17 | 2026-12-17 | stuck |  |  | 8/4: empty-block lead closed (a late-folded branch keeps its code); plain spellings exhausted; only the cast-store fakematch helps |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeIn | 28 | struct | 21 |  | 0xA14 | 12 | 2026-12-17 | stuck | day-table-fades |  | registers only (28/21): preheader colouring; the probe works by delaying the table lha's (load/store unit), which the original's block can't have had; no real source |
| wrMainMenu | DrawChampionshipDayWeatherTableFadeOut | 28 | struct | 21 |  | 0xA3C | 13 | 2026-12-17 | stuck | day-table-fades |  | same as FadeIn |
| binView | SetMaterialTevStages | 2 | regs |  | equiv | 0xE2C | 13 | 2026-12-17 | stuck |  |  | registers only, 2: the IR moves every env helper result or parameter straight into the subfe, so no copy survives into the first schedule; one reversed scheduler pick matches |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | equiv | 0x478 | 11 | 2026-12-17 | stuck |  |  | registers only, 4: labelY's load numbered first but issued second; an (x, y) inline gets the numbering but issues y first (7) |
| wrAnimData | BuildHoldOnPose | 13 | regs |  | equiv | 0x2048 | 17 | 2026-12-17 | stuck |  |  | registers only (13): only one tree per axis (target load, 5.0f, dir) matches, i.e. the rejected nested offset; needs a user ruling, not more search |
| image | LoadMenuSprite | 17 | regs |  | equiv | 0x2BC | 15 | 2026-12-17 | stuck |  |  | registers only, 17: offset, file, first copy's rounded must be made after the walker in that order; frame allows one unused inline local (pad or file), not both |
| wave | UpdateJetSkiWake | 23 | regs |  | equiv | 0x1254 | 12 | 2026-12-17 | stuck |  |  | registers only (23): cellZ, amount and grid must leave the simplifier early, so the graph differs, not the numbering (TODO) |
