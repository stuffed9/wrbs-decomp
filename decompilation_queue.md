# Decompilation queue

The nonmatching functions of every version of the game, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`version`: the build that the function is compared with; in `GWRE01` the queue takes the units marked NonMatching or Equivalent, in the other versions every unit that the version doesn't link from source yet (see `docs/versions.md`).
A function queued in several versions is one source: a pick takes all of its rows.
`function` `(unit)`: every function of the unit matches in that version but the unit isn't linked (kind `data`: check its data and section sizes, then link it), or its source doesn't compile there (kind `nocompile`).
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked); `missing` is a function of the original that our object doesn't have.
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.

3 rows: 0 open, 0 improved, 3 stuck, 0 data-blocked (GWRE01 0, GWRJ01 1, WR0925KUS 0, GWRP01 2).

| version | unit | function | wrong | kind | left | proof | size | attempts | last | status | group | lead | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GWRP01 | MTHPMain | MTHPAdvanceFrameAndDecode | 11 | struct | 8 |  | 0x244 | 1 | 2026-12-18 | stuck |  |  | scheduling only; PAL-only spellings in TODO |
| GWRJ01 | wrCollision | CheckCollisionWithBreakables | 105 | regs |  | equiv | 0x980 | 1 | 2026-12-18 | stuck |  |  | registers only; JP decl order breaks US, no FPR order |
| GWRP01 | waveBG | WaveBGInit | 115 | regs |  | equiv | 0xF40 | 1 | 2026-12-18 | stuck |  |  | registers only; zero's colouring, no spelling |
