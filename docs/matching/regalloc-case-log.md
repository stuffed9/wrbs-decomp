# Register allocation: case log

Cases from single functions, grouped by the source change that fixed them, each with one example.
Read [register-allocation.md](register-allocation.md) first: it has the method, how MWCC colours registers, and declaration order; copies that stay or go are in [copies-and-coalescing.md](copies-and-coalescing.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

Sections, in the order to try them:

- [Statement order and splitting](#statement-order-and-splitting) (this file): when the instructions match but the registers or the load order differ.
- [Named locals: add or remove](regalloc-named-locals.md): when a value's register is too high or too low.
- [Pointer locals vs indexing](pointer-locals.md): when an address `addi`/`mr` differs, or a base or element pointer is in the wrong register.
- [Loop counters](regalloc-case-log-2.md#loop-counters): when later loops have the wrong registers, or counters spill to the stack.
- [Types](regalloc-case-log-2.md#types): when a `clrlwi`/`extsh`/`addc` appears or vanishes, or registers move with no other difference.
- [Expression spelling](regalloc-case-log-2.md#expression-spelling): when the same operation comes out with other steps or another operand order.
- [Clamps and ternaries](regalloc-case-log-3.md#clamps-and-ternaries): when the `mr`/`fmr` around a compare and a branch is in another place.
- [Assignment in a condition](regalloc-case-log-3.md#assignment-in-a-condition): when a value is compared right after it is computed, with a copy in ours; each entry says whether the spelling is idiomatic, a file habit or diagnosis only.
- [Parameters](regalloc-parameters.md): when a parameter's register or its entry copy differs.

## Statement order and splitting

`rewrite_search.py` swaps adjacent independent statements; the rest is by hand.

- **The asm's load order is not the source's.**
  The scheduler moves loads, but the colouring keeps the source order, so swapping two statements can fix the registers and leave the instructions in place.
  Seen here: `positions = ...; colors = ...;` matches although the asm loads `colors` first (UpdateSplashParticles).
- **Loads for the next value scheduled above a store in the original: compute that value before the store.**
  Seen here: BuildHoldOnPose's steering column direction, computed before the base's store (now inside it, below), loads `upDir.x` once for both.
- **A value that is stored and also used in the same expression, which the original numbers like a temp made after the expression's other operands: store it inside the expression.**
  As a named local (`c = base; d = target - c; p->pos = c;`) it is numbered with the named locals, and written twice it is an IR common subexpression (an `@` object); `d = target - (p->pos = base);` leaves it in the codegen temp where the expression computes it, and the store reuses that register.
  `mwcc_explain.py`'s annealing search names it: the value numbered just after the last temp of the other operand.
  Seen here: BuildHoldOnPose's steering column base (95 wrong lines to 35 with the base written twice, to 19 stored inside; the function stores its handlebar and hand directions the same way).
  Dropping the named local can reorder the later webs of every variable (made in the order of the variables' first use): there a scratch variable's later web had to become an expression written out, an IR common subexpression, numbered as before.
- **Values computed before the statements that store them**: a `mulli` for `% 60` and `% 1000` ahead of the first `stb` means `min = ...; sec = ...; frac = ...;` come first, then the stores (DrawHudTotalTime, DrawOpeningRecordTime).
- **An FPR temp of a float-to-int expression created before unrelated stores in the original, its `fctiwz` after them: keep the float in a local of its own and convert it after the stores.**
  `mwcc_explain.py`'s creation order search asks for the product to be numbered before the reload that the stores need; the conversion stays after the stores, as ours had it.
  Seen here: `turnF = 999.0f - 1000.0f * (prev.x * fwd.x + ...); prev = fwd (three stores); turn = turnF;` where `dot = ...; prev = fwd; turn = 999.0f - 1000.0f * dot;` had two FPRs swapped and `turn = ...` above the stores changed the code (UpdateJetSkiWake, 91 masked wrong lines to 86).
- **A value read once whose temps the original numbers before the temps of the expression that reads it (`mwcc_explain.py`'s replay gives the registers with the expression's constants renumbered after the value): compute it in a variable that the block reads again later.**
  Expression propagation counts the reads of the variable, not of its value, over the whole block (`IroPropagate_PropagateExpressions`), so a variable assigned again and read again in the same block keeps its first value in a statement of its own, generated before the reading expression.
  Seen here: BuildRegularPose's pelvis offsets, `dx = slot->bones[BONE_PELVIS].pos.x - ...;` then `sx = 0.1f * sx + 0.9f * dx;`, with `dx` assigned the pelvis's step two statements later and read in the same block; kept in `rel`, read again only after `restLen`'s branch, the offsets went into the blends, and the `0.1f` constant and `0.1f * sx` left the first simplify scan with low registers (59 masked lines to 1).
- **A local set by an if/else that the original colours late, among the block's temps, with dead words in the frame: write it as a ternary.**
  The ternary's result is a temp made after the named locals and the struct member splits, copy propagation empties the named local, and the local keeps a dead slot (see "Ternaries" in [stack-frame.md](stack-frame.md)), so a frame that is a few words too big without `PAD_STACK` is the sign.
  Measured in UpdateJetSkiNozzleJet: `spread = JetSkiFramesInAir[i] == 0 ? 0.5f * NozzleJetWidenRates[j] : NozzleJetWidenRates[j];` got the original's `f8`, and with `alpha`, its clamp, `push` and `framesInAir` as ternaries too the hoisted constants got theirs (104 wrong lines to 86).
  It was not the source: the dead words belonged to other locals, and the function matched with `spread` set by an if/else in an inline helper, whose locals are numbered above the IR's temps as well, and only `alpha` as ternaries (see "Locals that keep a slot" in [stack-frame.md](stack-frame.md)).
  So check what else can fill the dead words before trusting several ternaries.
  Alone, spread's ternary made the frame 8 bytes too big, which hid the gain until `PAD_STACK` shrank.
- **Struct member splits (`@` objects of a `Vec` local whose fields live in registers) are made in the order of each field's first use in the function, and the later ones get the lower numbers.**
  So the order of field copies sets both the load order and the colouring order: `IRO_ScalarizeClassDataMembers` in `IroVars.c` appends each field to its list where it first meets it.
  An order that no one would write is a sign that the splits are not copies: UpdateJetSkiNozzleJet needed p0.x's split made last and p1.z's after p2.y's (29 wrong lines), and it matched with no copies, the nine loads being common subexpressions of offsets computed first (`d1.x = spread * (verts[2].x + (verts[0].x - verts[1].x) - verts[1].x);`...), which the IR numbers in the order of their reuse.
- **A pointer local whose address is computed before the first store in the original is an initializer.**
  Seen here: `CourseSelectDifficultyState* state = &CourseSelectStates[RecordsDifficulty];` (RecordsDrawCourseTitle).
- **The pool base in a lower register than the original's `r31` in a loop body: compute the pointer from it first.**
  Seen here: `cell = &OceanSim.grid[...];` moved above `amp = ...; rng = ...;` (whose operands come from base + 0x10000) gave the base `r31`, though the asm computes the address after them (InitOceanWaves).
- **An address formed from the pool base in its last use takes the base's `r31`, where the original gives `r31` to a later value (a loop's `lis 0x4330`).**
  `mwcc_explain.py`'s graph edits can show that every register follows if the base stays live past that address, so the original's code used the base once more there before register allocation.
  Seen here: DrawTurboHUD's `&TurboPipsShown[player]`; recomputing it for the clamp's store gave every register but one extra `add`, and a print of the pips after the clamp matched ([dead-values.md](dead-values.md)).
- **A constant stored twice gets the lower register when its first store is later in the source**, and the order of such stores picks the registers of all the constants.
  Seen here: the "back to the menu" transition matched only as `B = 12; C = 0x60000000; A = 4; D = 4;` although the asm stores `A` first (SaveGhostScreenUpdate and two others); try_variants over all orders is the quickest way.
- **A chain whose middle value sits in its own register in ours (`add r9, r10, r26; subfic r10, r9, 15`) and in the chain's register in the original (`add r10, r10, r26; subfic r10, r10, 15`): give the middle step its own statement on the variable.**
  The step is then a web of the variable (`split_variable_range` in `IROUseDef.c`, see [register-allocation.md](register-allocation.md)), where a temp inside one expression is coloured on its own.
  Seen here: `m = mask >> shift; m &= 0xF; m += offset; m = 15 - m;` in place of `m = 15 - (((mask >> shift) & 0xF) + offset);`, in both rows (WaveBGDrawVariantA, matched).
  The shift's own statement writes the `sraw` into `m`, one temp fewer beside the row's other slope, whose value `mwcc_explain.py` had found with 4 neighbours too many.
  It did nothing alone (11 wrong lines, with a stand-in local for the slope), and the plain slope did nothing alone (155): together they matched, so replay a chain split like this with the function's other open spellings (`variant_ledger.py replay --with`).
  With three webs the first and the last keep the variable's name, so they are one node: the value before the chain lands in the chain's register too, as when the original's `k` (set in each branch of an `if`), `k * k` and the scaled result share `f10`.
  Seen here: `k *= k; k *= SlipScale(jetSki, 0.4f);` in place of `k = k * k * SlipScale(jetSki, 0.4f);` (BuildRegularPose, 96 masked wrong lines to 87); `k = k * k; k = k * SlipScale(...)` gave 92.
- **A statement's temps coloured as if it came after a later statement (the creation order or annealing search numbers them after the other's loads), where moving the statement does nothing because a single-use local in between goes back to its use: finish that local with a compound assignment.**
  The expression propagation forwards only plain `=` assignments, and it didn't forward `dx = a;` into a following `dx -= b;` either (no candidate in `mwcc_whatif.py --list`; `IroPropagate_PropagateExpressions` counts no use of an operand flagged as assigned), so `a - b` is generated there, ahead of the statements before the use.
  Seen here: `dx = cam->camPos.x + t * fwd.x; dx -= centerX;` (and `dz`) before `blend = ...; blend = blend * blend; centerX += blend * dx;`, where the point written in the lerp, or as `dx = ... - centerX;` before `blend`, was generated after `blend`'s temps (BuildWavePatchGrid, 11 wrong lines, all FPRs, to 0).
- **Two values computed from one variable in swapped volatile registers (`addi r0, rJ, 1; slwi r4, rJ, 4` against ours `addi r4; slwi r0`): the one in the lower register comes later in the source.**
  The later value gets the higher virtual register, so it is coloured first and takes the lowest free one.
  Seen here: `rec = &records[j];` moved above `NewTimeRecordPlace = j + 1;` (UpdateRaceLogic's time records, 246 wrong lines to 234, same instructions).
- **Loop-hoisted constants in swapped volatile registers (the `/ 255` magic `lis 0x8081` and the int-to-float `lis 0x4330`): the constant used first in the source gets the higher register.**
  A swap shows as a scheduling difference too: the original's magic is loaded first in the function, ours waits for the register it shares with an earlier constant.
  Seen here: `count = count * (...) / 255;` before `spread = 0.25f * (f32)(outerRadius - innerRadius);` (WaveBG_SpawnSplashParticlesMaybe).
- **`x = ++x % n`**: a store of `x + 1` and a modulo of it without a reload (wrBreakable's `NextFragment`); `x++; x %= n;` reloads, `x = (x + 1) % n` stores once.
  On a local, `x++; x %= n;` keeps `x` in one register, where `x = (x + 1) % n;` puts `x + 1` in another (AssignRandomCpuProfiles).
  The same for any dividend: a remainder written back into the sum's register (`divw; mullw; subf r5, r3, r5`) is `phase = base + Sample(...); phase %= mask;` (WavePatch_ApplyWaveZones, GetWaveHeightAt_SingleZone).
- **A shift and an add into one register (`srawi r6, r0, 6; add. r6, r6, r5`), where ours shifts into `r0`, is the sum as two statements on the variable.**
  Seen here: `cellX = fracX >> 6; cellX += zone->gridPadding;` with `cellX` declared before `iz`, where `cellX = (fracX >> 6) + zone->gridPadding;` left both the shift temps in `r0` and three locals in other registers (WaveZone_SampleSimHeight, 17 masked wrong lines to 0; the declaration move alone gave 4).
- **`a[i] = c++;` vs `a[i] = c; ... c++;`**: an `mr r0, rC` before the store means the increment is a separate statement (PollPadsAndMapControllers).
- **A pointer built into a temp and copied to its saved register after a store, where the original adds straight into the saved register**: set the local to the base first and step it with `+=` (MTHPSetBuffer, `cursor = buf; ...; cursor += OSRoundUp32B(n * 4);`).
- **A loop invariant that `mwcc_explain.py` numbers as a codegen temp of the loop body, where ours is an IR temp (an `@` object) hoisted to the preheader, is computed from a local that the loop assigns**: the IR optimizer's loop-invariant motion (`reduce_strength_and_move_loop_invariants` in `IroLoop.c`) takes only expressions whose variables the loop doesn't write, so it leaves the expression in the body, and the backend's code motion hoists the instruction there, with the body's register number.
  Seen here: `s32 half = dim / 2;` declared in the span loop of WavePatchInit, with `for (i = dim / 2 - 1; ...)`, where `half` set once before the loop had the IR hoist `half * half` (10 masked wrong lines to 0, every instruction the same).
- **A value computed early shows in the `subfic` order**: `k = 2 - j;` at the top of the loop, with `k * 2` at the uses, where `(2 - j) * 2` did not match (RewardStateInit).
- **An `fmr` copy of a float sum before the compare that uses it, where the original sums straight into the variable: try other orders of the independent statements that feed it.**
  Seen here: in a nearest-of-three search, computing `dx`/`dz` and `best = dx * dx + dz * dz` before `dxNext`/`dzNext` removed the `fmr` of `best`, and declaring `best` and `distSq` before `dxNext` removed the one of `distSq` (UpdatePlayerCoursePosition).
- **Two variables in one register, with a copy on one path of an `if` and none on the other where ours copies, can mean the copy is earlier in the source.**
  Seen here: `depth = d0;` right after `d0`'s range test, before `d1` is computed, instead of in the near face's `else`, removed the `fmr` (CollideHullWithWorldOBBs and CollideHullWithAnimalOBBs, found by the permuter).
  No declaration place of `d0` or `dz` changed the asm at all.
- **Locals for values that are computed before their stores**: `dx = a.x - b.x; dz = a.z - b.z; a.x = b.x; a.z = b.z;` where interleaving each store gave `lfsu` (CpuUpdateTargetNode).
  One load used for a store and a later sum is the same: `x = a[i].x; p->x = x; ... p->v = x + v;` (ApplyImpactVelocityToFragmentsMaybe).
  So is a field read early and reused many statements later in a store back to it, where ours loads it again: `prev.x = bone->pos.x; ... bone->pos.x = prev.x + c.x;`, since `bone->pos.x += c.x` reloads even right after the first read (BuildRegularPose).
- **A call's float arguments computed together before the call (three chains interleaved), where ours computes and stores each argument in turn, are locals assigned before the call.**
  Seen here: `hint.x = 1.5f * left.x + (-fwd.x - up.x); hint.y = ...; hint.z = ...;` then `SolveTwoBoneIkMaybe(..., hint.x, hint.y, hint.z)` (BuildRegularPose); wrAnimData's IK calls use the same locals.
- **An expression computed before an `if` or an inline `sqrtf` in the original, and after it in ours, is a statement placed before that block**: the scheduler never moves code across a branch.
  Seen here: `dx -= spring * rel.x;` right after the `if`/`else` that sets `spring`, with `c.x = dx * k;` after the `sqrtf` blocks that compute `k`, where `c.x = (dx - spring * rel.x) * k;` computed the product late (BuildRegularPose).
  More cases of work placed before a branch are in [loads-before-branches.md](loads-before-branches.md).
- **The order in which the original claims its saved registers is its colouring order, and so names each value's band and creation order.**
  Saved registers are claimed from the top down once no volatile one is free, so values that live beside each other and take `f31`, `f30`, `f29`... were coloured in that order; in one simplify scan that is the highest number first, and among IR common subexpressions the oldest first.
  Seen here, not solved: in both builds BuildStandingPose's original claims them for `position.x`, the old pelvis x, `upDir.y`, `position.y`, `upDir.z`, which is the creation order of the IR common subexpressions when the old position is read again from the slot and each move follows its pelvis component; that spelling numbers every value as the original does, but its old x lives through the whole block, so it keeps 42 neighbours, leaves the simplifier in the second scan and is coloured first (its `TODO` has the rest).
- **A value that lives through a whole long block can't get a saved register by a renumbering alone**: it neighbours nearly every value of the block, so unless enough of its neighbours are numbered below it and leave in the same scan, it stays for a later scan, is coloured among the first, and takes a low volatile register (`Coloring_SimplifyGraph`, `Coloring_SelectColors`); when the original has it in a saved register, look for a graph with fewer values beside it.
  Seen here: BuildStandingPose's old pelvis x above; `mwcc_explain.py --replay "degree fN -6"` on it gave the original's registers to the six values coloured first.
