# Register allocation: parameters

When a parameter's register or its entry copy differs.
Part of the register case log: the sections are listed at the top of [regalloc-case-log.md](regalloc-case-log.md); read [register-allocation.md](register-allocation.md) first.
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

All by hand.

- **Callee-saved registers in parameter order mean that a value lives in a parameter**: `samples *= 2;`, not `u32 bytes = samples * 2;` (StreamCopyChannelSamples).
- **A parameter that gets a lower saved register than its siblings, while its rewritten value takes the same register, can be a new local computed from the parameter**: `x = centerX - width * 0.5f;` with `s16 x` declared among the locals, not `x -= ...` on the parameter (DrawTextCenteredX, DrawTextRightAligned, DrawTextScaledRightAligned).
  Where `s16 x;` goes in the declarations still decides the registers: try each place.
  The same for a loop over a parameter range: `end = first + count;` then `for (i = first; i < end; i++)`, with `s32 end;` declared right after `i`, not `for (; first < count; first++)` or `count = first + count;` (DrawQvGeomSubMeshes and DrawQvGeomSubMeshRangeSorted, with the cast local of the next note).
- **A pointer parameter coloured like a named local (out of parameter order, between the locals) can be a local cast from a parameter of another type.**
  Seen here: `GeomStruct* obj = (GeomStruct*)binObj;` on a `BinObj* binObj` parameter, declared where the register says (first, or after `dl`), matched EditMeshMakeObjSetupDL, GetSetupDLSizeForObject and the two Draw functions of editMesh.c.
  A copy of the same type (`GeomStruct* obj = geom;`) gave the same registers but left the entry copy as `mr r28, r4` in another slot, where the cast gave the original's `addi r28, r4, 0` after the other parameter copies.
- **A float parameter coloured like a named local, where only a copy of the same type into a local gives its register**: not solved.
  In LeanRiderPoseBySlipMaybe, `f32 lean = leanArg;` declared between two locals gave lean and its neighbours their registers (68 to 47), but a float has no cast that adds no instruction, so the copy is a fakematch; its `TODO` lists what was tried.
- **A value loaded right after a bounds check and read by the next test, where `mwcc_whatif.py` says the original reads the variable instead of propagating its expression (`exprprop`), can be the parameter rewritten in place**: `idx = Music.trackToFileIdx[idx];` on an `int idx` parameter, where a `fileIdx` local swapped two volatile registers (PlayMusicStream).
  The IR optimizer propagates an assignment's expression into a variable's only read in the same block, but never when the variable is read by its own right-hand side (`IroPropagate_PropagateExpressions` in refs/mwcc), so the reassignment keeps the value in the variable.
  The assignment written inside the test (`if (Music.fileIdxToDvdEntry[fileIdx = ...] < 0)`) matched too, but nested in an index it is a fakematch.
  A pointer local works the same when it is stepped in place: `u32* ref = scene->textureRefArray;` before the `if`, then `ref += i;` inside it, where `u32* ref = &refs[i];` was propagated into the next test and the address's CSE temp took the register of the remap byte (SpriteInit; `ref = &ref[i];` matched too).
- **A copy of a parameter that the function changes: the original's spilled value can be the copy and the changed one the parameter.**
  Seen here: `void LoadSoundStateStack(u32 kind, s32 arg) { ... state = kind;` with `kind += ...` later and the later tests on `state`, reloaded from the stack as in the original, where `kind = state;` on a `state` parameter kept `state` in a register and spilled another local (then `u32 state;` declared after `needFreeBank`).
- **Parameters in saved registers in another order than ours, where each shares its register with a later local of the same role (`hintX` and `perpX` both in `f29`), are the parameters reused for those values**: `hintX = dy * sideZ - dz * sideY;` (and `hintY`, `hintZ`) for the perpendicular of a hint vector, not new `perpX`/`perpY`/`perpZ` locals (SolveTwoBoneIkMaybe).
  No declaration order could do it (`mwcc_explain.py` said so): the locals took `f29` to `f31` first and the parameters, which interfere with each other but not with them, then took the lowest of the three in reverse parameter order.
- **A parameter moved to a saved register at entry and later truncated in place is one variable**: `fxId &= 0xFFFF;`, not `u16 fx = fxId;` (QueueVoiceSfx).
- **A parameter copied to a scratch register before a block and copied back after it (`mr r4, r30` ... `addi r30, r4, 0x0`), with the block's own values in the parameter's register, was saved, rewritten in place and restored.**
  The restore starts a new web of the parameter, so the parameter is dead inside the block and its register is free there; the two copies stay because a copy between two named locals never coalesces (see [copies-and-coalescing.md](copies-and-coalescing.md)).
  Seen here: `worldX = x; worldZ = z;`, then `x` and `z` turned into texel coordinates in place, the texel read, then `x = worldX; z = worldZ;` (GetWaveHeightAt_OverlappingZones and GetWaveHeightAt_SingleZone, 163 to 100 and 162 to 99 wrong lines, the block exact).
  An inline helper that takes `x` and `z` and rewrites its own parameters, or new texel locals, computes into fresh registers with no copies, and a save and restore around such a helper's call is removed, since nothing writes `x` in between.
  WavePatch_AddOceanHeights has the same block with `x` and `z` dead after it, so there it rewrites them in place with no save.
- **`extsh r0, r4; mr r3, r0` before a `blr`: a `s16` local that a dead compare also reads**, where `return (s16)weather;` and `w = weather; return w;` give `extsh r3, r4`.
  Seen here: `w = weather; if (w < 0) {} return w;` (GetWeatherIndexForDifficulty), probably a stripped debug check; any compare of `w` matches, and so does `weather = (s16)weather; return weather;`.
- **Reassigning a parameter or naming a call's value stops copy propagation and changes the order**: `volume = (u8)volume;` gave the early `clrlwi` (StreamOpen); `size = sizeof(x); memset(p, 0, size);` swapped the argument loads.
- **A pointer parameter in the highest saved register, above locals that ours colours first, with every instruction the same: one more value lived beside it, so it went to the second simplify pass.**
  The backend's copy propagation keeps a copy only into a named local or an IR object (`CopyPropagation.c` skips registers up to `gInitialObjectGPRLast`), so a call's result copied into a named local stays as a value of its own, live beside the parameter, and coalesces away after colouring.
  Seen here: `nearest = FindNearestBuoy(...); next = nearest; next++;` with `s16 nearest`, not `next = FindNearestBuoy(...) + 1;`, put `out` in `r31` (GetFallenCamBehindDirMaybe; `mwcc_whatif.py` named the kept `mr` of the result as a `bcopy`).
  `next = nearest + 1;` added an `extsh` of `nearest`, and an `s32 nearest` extended the call's result.
  To find which parameter needs the extra neighbour, replay the colouring with `tools/mwcc_colouring.py` (`simulate`) after raising one node's degree or renumbering it: in BuildHandstandPose it showed that `playerId` needs the two neighbours that `slot` and `frame` have, the results of the last calls (not solved; its `TODO` lists what was tried).
- **Parameters one saved register lower than the original's, below a loop's local (`track = trackIds[i]`) that took a saved register in the second simplify pass, where the original colours that local after them**: not solved.
  Replaying the colouring shows that the local has to leave in the first pass, with fewer neighbours or numbered after the loop's CSE temps; as a later web of a reused variable it is numbered among the first temps and still has 30 neighbours, and only `playerId` reused for it (a parameter, numbered below `slot`) gave `slot` and `frame` their registers (BuildStandingPose).
  The rider pose builders with rotated parameters don't share one cause: BuildHandstandPose needs `playerId` live after its last calls, BuildStandingPose this loop local coloured late, and BuildFallenPose its `skeleton` coloured late (the `exprprop` note in [register-allocation.md](register-allocation.md)).
- **`addi rX, rY, 0` vs `mr rX, rY`**: a late peephole (`rewrite_as_addi` in `Peephole.c`) turns `mr` into `addi` only when the instruction right before or after it, in the first scheduling order, is an integer ALU instruction (`addi`, `li`, `mr`, `extsh`..., not loads, stores or branches).
  The final neighbours don't tell, and the permuter scores both as equal.
  Seen here: AppendRecPipesToWorldOBBs's entry copy `addi r26, r4, 0` only matched with a dead `if (block == NULL) {}` at the top, probably left by stripped debug code.
