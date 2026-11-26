# Permuter

How to set up the permuter, how to read its output and how long to run it. Try `tools/rewrite_search.py` and `tools/try_variants.py` first.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Most of what the permuter finds is noise that matches by accident.
We want what the developers wrote, so take the idea, not the text.
Ignore candidates that rely on comma expressions `(0, x)`, `x += 0`, wrapper `inline_fn`s, `(&Global)->field`, or pointless casts.
Look at several score-0 outputs and pick the most natural one, or rewrite the idea by hand.
To see what a candidate changed, compile its function into our TU and isolate each change.
In QvLoadTexture the match needed a 64-bit mask on `wrapT`: noise, but it pointed at how `wrapT` reached the call, and the real answer was ternaries in the call.

How long to run: **3 minutes** normally, **5 minutes** for a long run, **10 minutes** at most, as an exception.
The best scores came at 14 s and 160 s in two runs (4 and 8 minutes), nothing new came after about 5 minutes, and 35-minute runs on StartTurboRumble and DrawMiniMap gave only noise.
If nothing useful comes by then, rethink the source, or read the compiler.
Two runs at once with `-j12` each work fine.
Noise can still hint at the shape: when the best candidates move locals into a stack array, the original probably keeps those locals on the stack (a struct, an array, or an inline's locals).

**The weight profile.** `tools/permuter_setup.py` writes a WRBS weight profile into `settings.toml` (`WRBS_WEIGHTS` in the script): the passes that can only add dead code (`x ^ 0`, `(0, x)`, `x = x`, `if (x) {}`, padding variables) or that change the logic (deleting statements or variables, repeating an assignment) are off, and declaration order, statement order, chained and split assignments, temporaries, types and inline helpers get more weight.
`--all-passes` keeps the permuter's own weights.
Seen here: with the profile, RegisterAnimalPrisms (4 wrong lines, registers only) gave 34 candidates at score 0 in 60 s; all of them read `type` through one more copy (a second local, or an inline returning `animal->type`), which is a hint for the real source, not the source.

**Try `tools/rewrite_search.py` first** (see Tools): it tries every source rewrite from our notes and their combinations in about a minute, with no dead code in its output.

**Try a handful of variants first** (declaration orders, a pointer local vs indexing, a type) with `tools/try_variants.py` (see Tools): it's faster than the permuter and keeps the source natural.
`--decl-orders` made wrBreakable's DrawAnimatedBreakableGeometry match after a hand search missed it.

Worth a run when the diff is small and the function is short: on ResetJetSki and GetJetSkiStartMatrix it took the scores from 220 to 20 and from 970 to 40 in 3 minutes, and both ideas were natural once rewritten.
On large functions whose diff is many float registers (CollideRacersWithEachOther, RecomputeJetSkiBasisFromHullPoints, IntegrateHullPointsAndConstraints) it found only noise.

## Setup

1. Rebuild, then `../venv/Scripts/python.exe tools/permuter_setup.py <unit> <function>` makes `build/permuter/<function>/` from the current `src/<unit>.c`, with `static` functions kept so that inlines still inline.
2. `tools/permuter.sh <function> -j24 --best-only` runs it (`--debug` compiles once and shows the score).
   Better candidates land in `build/permuter/<function>/output-<score>-<n>/`.
   `-j24` is the sweet spot on this 12-core/24-thread machine.

It needs `build/binutils` (`ninja build/binutils`), MSYS2 `cpp` on PATH and the `toml` package in venv.
After a fresh clone of `../tools/decomp-permuter`, apply `tools/decomp-permuter-direct-compile.patch` with `git apply` there: it runs the compiler from `compile.json` instead of through bash, 2.6x faster on Windows.
`PERM_*` macros (`PERM_GENERAL`, `PERM_LINESWAP`...) in `base.c` limit what it tries.

When every candidate fails to compile, read the log:

- pycparser reads `n * sizeof(T) + 0x40` (from `OSRoundUp32B`) as a cast of `+0x40` to `T`: put parentheses around `n * sizeof(T)` in `base.c`.
- A C++ unit (MusyX) is preprocessed as C, so fix `base.c` by hand: delete `typedef unsigned short wchar_t;` and the declaration that uses it, replace `((void*)0)` with `0`, and delete the prototype of a `static` target function, which the permuter prints without `static`.
