# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

5 functions: 3 open, 0 improved, 2 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| binView | SetMaterialTevStages | 2 | regs |  | equiv | 0xE2C | 13 | 2026-12-17 | open |  | colour_check.py (wave agent 2026-12-17) finds one contradiction: the two rlwinm of the same value (masks of bits 11 and 24) share r0 in the original but interfere in ours, so the first's last use comes before the second is set: a graph difference, not numbering | registers only, 2: the IR moves every env helper result or parameter straight into the subfe, so no copy survives into the first schedule; one reversed scheduler pick matches |
| wrMainMenu | DrawMultiplayerCharSelectPickPanel | 4 | regs |  | equiv | 0x478 | 11 | 2026-12-17 | open |  | chained assignment for the label's y (y = <other> = ...), whose inner assignment is never removed, so the later y is a later web (LoadMenuSprite 2026-12-17); colour_check.py finds 0 contradictions, so try the role-model replay (register-allocation.md) | registers only, 4: labelY's load numbered first but issued second; an (x, y) inline gets the numbering but issues y first (7) |
| wrRiderStuntPose | BuildStandingPose | 12 | regs |  | equiv | 0x86C | 26 | 2026-12-17 | open |  | track numbered after the animFrame webs: give track an earlier definition as the inner target of a chained assignment (LoadMenuSprite 2026-12-17), or the role-model replay of WaveLinearizeTexData (register-allocation.md); colour_check.py finds 0 contradictions | registers only (12/0): GPRs r20/r21/r25 (track, track * 36, the left arm solve's length addresses) coloured in another order; (s32)track fakematch leaves 6; GWRJ01 copy matches |
| wrReplay | UpdateCameraMode13 | 23 | struct | 1 |  | 0x92C | 17 | 2026-12-17 | stuck |  |  | registers only (23/1): cur's b0/b1 must be an inline's variables (numbered above the IR temps), not Mode13's locals; hand-written cur awaits ruling |
| wrMain | main | 8 | struct | 4 |  | 0x600 | 17 | 2026-12-17 | stuck |  |  | 8/4: empty-block lead closed (a late-folded branch keeps its code); plain spellings exhausted; only the cast-store fakematch helps |
