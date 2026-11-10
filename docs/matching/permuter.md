# Permuter results

How to read permuter output and how long to run it. Try `tools/try_variants.py` first.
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

**Try a handful of variants first** (declaration orders, a pointer local vs indexing, a type) with `tools/try_variants.py` (see Tools): it's faster than the permuter and keeps the source natural.
`--decl-orders` made wrBreakable's DrawAnimatedBreakableGeometry match after a hand search missed it.

Worth a run when the diff is small and the function is short: on ResetJetSki and GetJetSkiStartMatrix it took the scores from 220 to 20 and from 970 to 40 in 3 minutes, and both ideas were natural once rewritten.
On large functions whose diff is many float registers (CollideRacersWithEachOther, RecomputeJetSkiBasisFromHullPoints, IntegrateHullPointsAndConstraints) it found only noise.
