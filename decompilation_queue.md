# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

2 functions: 0 open, 1 improved, 1 stuck, 0 data-blocked.

| unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wrReplay | UpdateCameraMode13 | 20 | regs |  | differs | 0x92C | 18 | 2026-12-17 | improved |  |  | registers only (20/0): next fixed by a cast print of next; cur needs the rejected GetCubicBezierU(ctrl, out, t, u) helper, the only spelling that writes 1 - t two ways in an inline after prev's (Fable 2026-12-17) |
| binView | SetMaterialTevStages | 2 | regs |  | equiv | 0xE2C | 14 | 2026-12-17 | stuck |  |  | registers only, 2: the original's first block had a dead node waiting on env's subfe and numLayers (8 - numLayers or numLayers - env); a two-value DEBUG_PRINT matches, not kept as a fakematch (Fable 2026-12-17) |
