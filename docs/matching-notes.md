# Matching notes

Techniques and tools for getting WRBS functions to match, collected from other decomps (`refs/`) and from our own work.
This file is the core: read it all, then open the topic file that fits your diff.
The topic files are in `docs/matching/`.

Where a fact comes from:

- **Seen here**: we hit it in WRBS.
- **(SMS)**: measured by the Super Mario Sunshine decomp (`refs/sms/docs/AGENT_MATCHING_TIPS.md`).
  SMS uses GC/1.2.5 like us, but it is C++ with `-inline deferred`.
  Treat these as strong leads, not facts, until a WRBS function confirms one: then change the mark to "Seen here".
- Other facts name their source (melee wiki, tww docs).

When the notes disagree with what you see, trust the asm and fix the notes.

## Where to start

Fix the differences in this order (SMS):

1. control flow and the order of calls,
2. the order of loads and stores,
3. instruction selection,
4. registers,
5. the stack frame.

**The compiler version and flags are settled: don't try others for a stuck function.**
GC/1.0 and 1.1 give the same code as our 1.2.5 for every function tried, and every other flag breaks hundreds of matched functions without helping a stuck one (sweep of 2026-12-07, in [compiler-facts.md](matching/compiler-facts.md)).
A function that doesn't match differs in its source.

The frame, the prologue/epilogue shape and the registers look easy but are the hardest to fix directly.
They often fix themselves when steps 1 to 3 are right.
Registers can depend on the frame: the temps of a correct inline change the colouring order.

For problems that don't yield to guesswork (a register rotation when every instruction matches, a frame a few slots off, a load that MWCC keeps or drops for no visible reason), ask the compiler before you guess.
`tools/mwcc_explain.py <unit> <function>` runs an instrumented copy of our compiler and says which local each wrong register belongs to and why it got its register, which declaration orders would give the original's registers, which copies stayed as `mr`/`fmr` and why, and what fills our frame; `--diff` labels every instruction of the asm diff with its source line, for structural differences; its full report has the code after every pass and the IR optimizer's own messages (see "Asking the compiler" in [tools.md](matching/tools.md)).
For an instruction too many or too few, two instructions in another order, or a copy, `tools/mwcc_whatif.py <unit> <function>` reverses the compiler's decisions one at a time (a CSE, a propagation, a hoist, a scheduler pick...) and says which one the original made differently (see "Reversing the compiler's decisions" in [tools.md](matching/tools.md)).
With each decision it gives the compiler's reason, and it lists the near misses: values computed again or copies kept, with what stopped the reuse.
To understand a decision it reports, read the compiler.
`refs/mwcc` is a matching decompilation of `mwcceppc.exe` for GC/1.0 to 1.3:

| Topic | Files |
|---|---|
| Parser, expressions, inlining | `src/frontend/` (`CInline.c`, `CExpr.c`, `CDecl.c`, `CParser.c`) |
| IR optimizer: copy propagation, CSE, struct scalarization | `src/optimizer/Iro*.c` (`IroCSE.c`, `IroPropagate.c`, `IroSubable.c`, `IroVars.c`, `IroLinearForm.c`) |
| Code generation, register colouring, scheduling, stack frame, peephole | `src/backend/` (`CodeGen.c`, `Coloring.c`, `InterferenceGraph.c`, `Scheduler.c`, `StackFrameEABI.c`, `Peephole.c`, `StrengthReduction.c`) |

Use it to explain a codegen difference, then find a source spelling that a person would write.
`mwcc_explain.py` and `mwcc_whatif.py` run `refs/mwcc-stuffed9`, the user's fork of it that reports its decisions, so what they print is the compiler's own account.
`refs/mwcc-inspiredrobot/docs/` has an AI-written model of the allocator and scheduler from melee cases; [register-allocation.md](matching/register-allocation.md) says where it agrees with refs/mwcc and where it doesn't.

## Which topic file to read

Open the file for the symptom you see.
Each one starts with a line on what it covers.

| You see | Read |
|---|---|
| An extra or missing `mr`/`fmr`/`addi rX, rY, 0` copy, or a copy where the source sets a constant | [copies-and-coalescing.md](matching/copies-and-coalescing.md) |
| Only register numbers differ | `tools/mwcc_explain.py` first, then [register-allocation.md](matching/register-allocation.md) (method, declaration order), then [regalloc-case-log.md](matching/regalloc-case-log.md), [regalloc-named-locals.md](matching/regalloc-named-locals.md), [pointer-locals.md](matching/pointer-locals.md), [regalloc-case-log-2.md](matching/regalloc-case-log-2.md), [regalloc-case-log-3.md](matching/regalloc-case-log-3.md) and [regalloc-parameters.md](matching/regalloc-parameters.md) |
| Instructions differ and you don't know which statement makes them | `tools/mwcc_explain.py <unit> <function> --diff`: the diff with the source line of each instruction |
| Two independent instructions in another order | `tools/mwcc_sched.py` (why, and which statement orders fix it), `tools/mwcc_whatif.py`, then [scheduling.md](matching/scheduling.md) (how the scheduler picks) and [scheduling-spellings.md](matching/scheduling-spellings.md) (spellings that fixed an order) |
| Differences bunched on the statements around one place, in a long function or around a call or label | `tools/mwcc_explain.py <unit> <function> --blocks`: where the blocks are cut and why they didn't merge (see [scheduling.md](matching/scheduling.md)) |
| The frame size differs | [stack-frame.md](matching/stack-frame.md) (method, plain locals, parameters, structs), then [stack-frame-inlines.md](matching/stack-frame-inlines.md) (inline expansions) and [stack-frame-floats-loops.md](matching/stack-frame-floats-loops.md) (conversions, `sqrtf`, loops) |
| The `r1` offsets of locals differ, or a gap in the frame | [stack-layout.md](matching/stack-layout.md) |
| A register differs and no instruction explains it, or a saved register is saved but never used | [dead-values.md](matching/dead-values.md) (dead reads, `DEBUG_PRINT`, dead carries) |
| An extra or missing load, loads and stores in another order | `tools/mwcc_whatif.py` first, then [loads-stores-cse.md](matching/loads-stores-cse.md) |
| A load or computation above an `if`, among a condition's tests or before a call in the original, below it in ours | [loads-before-branches.md](matching/loads-before-branches.md) |
| An address built another way: `addi` against a folded offset, `lis; addi` against `sda21`, the index terms in another order | [addressing.md](matching/addressing.md) |
| A local on the stack where ours has a register (or the reverse), a `volatile` reload, a stack store never loaded back | [locals-in-memory.md](matching/locals-in-memory.md) |
| A `bl` where the original inlines, or the reverse | [inlining.md](matching/inlining.md) |
| Branches in another order or shape, an early return, a flag from a condition | [control-flow.md](matching/control-flow.md) |
| A switch or jump table, a range check, a ternary or clamp | [switches-and-ternaries.md](matching/switches-and-ternaries.md) |
| Loop unrolling, a kept guard, the counter type | [loops.md](matching/loops.md) |
| Strength reduction, a table indexed against walked with a pointer | [loop-pointers.md](matching/loop-pointers.md) |
| The start of a loop's pointer (`li`, a copy, a `mulli`) or the order of its steps | [loop-pointer-steps.md](matching/loop-pointer-steps.md) |
| `extsh`/`clrlwi`/`cmpwi` vs `cmplwi`, casts, a missing prototype, a call argument | [types-and-arguments.md](matching/types-and-arguments.md) |
| Float constants and conversions, an operand order of `fmuls`, the compiler version and flags | [compiler-facts.md](matching/compiler-facts.md) |
| `.data`/`.bss`/`.sdata` order or size, TU boundaries | [data-and-sections.md](matching/data-and-sections.md) |
| A pooled base (`...bss.0` + offset), struct vs separate objects, pool offsets | [pooling.md](matching/pooling.md) |
| Everything else is stuck | `tools/mwcc_whatif.py --greedy` to learn which decisions differ, then `tools/rewrite_search.py` (see [tools.md](matching/tools.md)), then `tools/try_variants.py` and [permuter.md](matching/permuter.md) |
| An SDK file or a shared header | [headers-and-sdk.md](matching/headers-and-sdk.md) |
| How to run a tool | [tools.md](matching/tools.md) |
| All functions match and the TU is next | [linking-a-tu.md](matching/linking-a-tu.md) |

The register case log is in five files, grouped by the source change to try (statement order, named locals, pointer locals, counters, types, parameters...).
The top of [regalloc-case-log.md](matching/regalloc-case-log.md) lists the sections with their symptoms: read that list, then only the section that fits.

## Rulings on spellings

The user's decisions on spellings that the fakematch rules of `CLAUDE.md` leave open.
They are collected here because agents in the worktrees don't share one memory.

- **Invented inline helpers** are fine when they are plausible in a C game codebase, even with one use; mark them `// fabricated` (2026-11-29).
  Shared code is evidence too: a helper for an expression that several functions repeat, which still matches in each, is welcome even when no match needs it; a copy that only matches written out rules it out for that copy.
- **Frame filler**, best first: a meaningful helper that explains the bytes; then, about tied, an unused local with a hint that it existed (copy-pasted, or related to used variables) or `PAD_STACK(n)`; never an unrelated unused variable.
  Near-duplicate helpers that differ only to fix one function's frame don't count as meaningful: one helper, and `PAD_STACK` in the odd function (2026-11-29).
- **A reused variable** (a later web) is fine only when both values fit its name and role, like an `anim` holding two anim values or an index holding two indices; across unrelated meanings it is a fakematch (2026-12-06).
  Don't cite our own earlier source as evidence that a variable is "already" reused: we wrote it.
- **Dead reads and prints**: see the rules at the top of [dead-values.md](matching/dead-values.md) (2026-12-06, 2026-12-07).
- **Code organization is soft evidence**: when the binary can't decide where a helper or a TU boundary goes, assume that the developers grouped code sensibly, and say that it is soft evidence (2026-11-30).

## Adding a note

When you learn something about the compiler or a tool, add it to the topic file it belongs to, not to this core.
Put the note where a person with that symptom would look, even if you found it while fixing something else.
Mark where it comes from: "Seen here" with the function name in parentheses, or a source in parentheses.
One example per note: add another case only when it shows a variant that the rule doesn't cover, and then reword the rule.
Keep what was tried out of the notes: it goes in the function's `TODO`.
If a note is wrong, fix it in place.
When a case listed as not solved gets solved, replace its note with the solution, or delete it if the solution is recorded elsewhere: the 2026-12-07 audit found four such notes still listed as open.
A compiler rule should name the function in `refs/mwcc` that makes the decision, so that it can be checked.
If a topic file passes about 25 KB, split it by symptom and update the table above.
Keep one sentence per line.
