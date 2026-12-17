# Loads, stores and CSE

No reordering, cache-killing calls and stores, reloads against values kept in a register, chained and compound assignments.
Loads and arithmetic scheduled above an `if` or a call, which are usually locals assigned before it, are in [loads-before-branches.md](loads-before-branches.md).
How an address is built (index arithmetic, a base register, `sda21` against `lis; addi`) is in [addressing.md](addressing.md).
Locals on the stack and `volatile` are in [locals-in-memory.md](locals-in-memory.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

## Order

- **Calls and accesses through pointers keep their source order against every memory access; accesses to two different named objects don't.**
  The IR and code generation keep the source order, and only the scheduler reorders, inside a block: a call is a barrier, and a load or store through a pointer depends on every access to a global, a local struct or array, or an address-taken local around it (`add_memory_dependencies` in `Scheduler.c`), but two accesses to different named objects at constant offsets (two globals by name, two fields of a named struct and a global) get no edge, and the pick rule orders them ([scheduling.md](scheduling.md)).
  So write pointer accesses and calls in the target's order first; loads through a pointer that come before stores to globals were written first in the source.
  For accesses to named objects, the asm's order is a schedule, not the source's order.
  Even with locals, the IR expression propagation moves the load of a local that is read once, with no store before the read, into that read (see `compiler-facts.md`).
  Seen here: InitWallCollisionGrid reads all four offsets of its parameter into `u32` locals before storing four globals, and the first local was still loaded last, next to its store; a second read of it, a dead `if (header == 0) {}`, kept the loads in the original's order (9 wrong lines to 2, registers only).
  Both it and InitTerrainCollisionGrid matched later with no dead code, the offsets read through a pointer stepped with `*++offset` as their caller does (see the pointer-step note in [scheduling-spellings.md](scheduling-spellings.md)).
  Two `sda21` globals are two named objects: `MenuJetSkiAlpha = MenuFadeInOutVar; CharSelectMusicDelay = 15;` came out as `lha; li; stw CharSelectMusicDelay; stb MenuJetSkiAlpha`, the stores in the opposite order of the source (GoToCharacterSelectMenu).
- **Every write in the source is in the asm.** If the asm stores the same location twice, the source wrote it twice.
  MWCC can remove redundant reads, but not always.
- **A chained store of one value stores the rightmost target first.**
  Seen here: `li r0, 0x30; stb r0, 0x17(r1); stb r0, 0x16(r1)` is `str[6] = str[7] = '0';` (DrawHudTotalTime, DrawHudLapTime, DrawClassificationRaceTime).
  With parameters: `stfs f28, [3][0]; stfs f28, [0][0]; stfs f29, [1][1]; stfs f29, [0][1]...` is `maskUv[0][0] = maskUv[3][0] = u0; maskUv[0][1] = maskUv[1][1] = v0; ...`, one chain per value, where eight plain stores kept the source's order (AudioVisualizerDraw).
- **Two fields of one struct added together load in the order of the source's operands.**
  Seen here: `&ResultTexObjs[sprite->frame + sprite->texIdx]` loaded `0x8` before `0x4` like the original (DrawChampionshipResultsScreen; wrTutorial's sprite drawer writes the same order).
- **A step toward a target that loads the target before the current value (`lwz target; lwzu cur; subf r, cur, target`) and adds `step + cur` can start the result from the current value.**
  Seen here: `shown = Hud[player]; diff = meter - shown; ... shown += step;` fixed the load order and the `fadds` operands, where `diff = meter - Hud[player]; ... shown = Hud[player] + step;` loaded `Hud` first (DrawTurboMultiplayerHUD, DrawTurboHUD).
- **The stack slots that a call's float arguments are loaded from tell the argument order.**
  Seen here: the original loaded the `aheadX`/`aheadZ` slots into `f5`/`f6`, so the call was `CheckPointOrientation(edgeX, edgeZ, prevX, prevZ, aheadX, aheadZ)`, a rotation of the three points that keeps the orientation's sign (CheckCpuLookaheadOutsideCorridorMaybe).

## What makes MWCC load again

- **A call removes all cached loads**, and so do most stores through a pointer.
  A store to a plain local does not.
  Use this to find where the original read a field again.
  Seen here: a table indexed by a global, read after `MessageSpritePtr->descriptor = 8;` as call arguments, reloaded the global; read into `f32` locals before that store, it reused the register of the earlier load like the original (DrawChampionshipRaceHUD).
- **The IR CSE drops a global's value only at a call or a store through a pointer** (`mark_dependent_exprs` in `IroCSE.c`), so a reload of a global where ours reuses it, with neither in between, has another cause.
  A store to a global through a pointer cast (`*(void**)&global = ...`) counts as a store through a pointer and still compiles to a plain `sda21` store; `*&global`, `(&global)[0]` and a pointer local set to `&global` are folded before the CSE and don't count (measured on main).
  The pointer local is folded only when it is set in the same block as the store (`IroPropagate_PropagateExpressions` works block by block): set before an `if` and stored through in its branches, it stays a store through a pointer, kills the CSE, and compiles to `li rX, global@sda21; stw rV, 0x0(rX)`, so only a cast is both a kill and a plain `sda21` store (main, 2026-12-17).
  A cast lvalue (`(void*)global = ...`) is folded the same way, and a call in dead code (`if (0)`, `while (0)`, a `static const` flag) can't be the kill: each IR pass removes unreachable blocks before its CSE (`IRO_Optimizer` in `IrOptimizer.c`), and at `-O4` the second pass would redo a CSE that the first missed (measured on main).
  A branch that folds after the first pass's `IRO_RemoveUnreachable` keeps its code in the asm behind a `b` (`b L8; bl OSReport` in main, from `for (i = 0; i < 1; i++) { if (i != 0) OSReport(...); }`, which the unroller skips for its call), so dead code that the IR found late is visible in the original's asm.
  Not solved: UpdateCameraMode13 (wrReplay.c), without a reload, which `mwcc_whatif.py` matches only when some IR CSEs across an `if` are undone (its `TODO`).
  main in wrMain.c, once in this list, had no kill: the IR never shared its loads, which have two types, and the back end did (the switch note in [switches-and-ternaries.md](switches-and-ternaries.md)).
  UpdateCameraShotsAndProjection, once in this list, matched with a type split (below).
  A missing IR CSE and a kill give the same code: main's PAL copy, which reloads `NextGameState` in every case, is matched instruction for instruction by `#pragma opt_common_subs off`, by a cast store at the top of each case, and by its real cause, an enum variable read as two types.
  So when a reversed `cse` matches and no kill can be found, check whether the two reads can have different types before looking for a kill: `mwcc_whatif.py` names the decision, not the reason the original didn't make it.
  `#pragma opt_common_subs` acts on a whole function, with the setting in force at its closing brace: an `off`/`on` pair around one statement inside a body changes nothing, so it can test only the whole function's CSE (measured on UpdateCameraMode13: 183 wrong lines with the pair, 622 with `off` from inside the body to past its end).
  A kill only explains values that read memory, a global or an address-taken local: arithmetic on register locals is killed only by an assignment to one of them, so a call or a store through a pointer can't make the CSE reuse some of those expressions and not others.
  Seen here: UpdateCameraMode13 reuses `u*u` but not `u*(u*u)` from the other Bezier evaluation, both reading only `s`'s temps, and a cast-pointer store or a call before the second evaluation left that reuse as it was.
- **An element tested in an `if` and used again first thing in its body, where ours loads it again after a struct copy to a stack temp, was tested bare: `if (table[i])`, not `if (table[i] != 0)`.**
  With the bare test the back end merges the body's load with the test's across the copy, and the loads after the first store through a pointer still reload, like the original's.
  Seen here: `if (table[i]) { temp = data[i][0]; data[i][0] = data[table[i]][0]; ...` (FFTStereo, the last structural difference; see also the `switch` case in [switches-and-ternaries.md](switches-and-ternaries.md)).
  With only registers wrong it renumbers instead: `mwcc_explain.py`'s creation order search named the test's field load as created among the IR's common subexpressions, and `if (zone->gridPadding)` before `numPaddedCells += (w + zone->gridPadding * 2) * (h + zone->gridPadding * 2);` gave every register of WaveGenInit's first loop (25 masked wrong lines to 7).
- **A row pointer assigned in a condition (`(tint = &Table[a][b])->min == 0 || x < tint->min`), where `mwcc_whatif.py` says the original computes the row's address again in the body, was set at the top of the body, with the table indexed in the condition.**
  Seen here: `Table[CourseId][WeatherIndex].minOceanAmplitude == 0 || ... < Table[CourseId][WeatherIndex].minOceanAmplitude` and `tint = &Table[CourseId][WeatherIndex];` first in the `else` (WaveGenInit's crest tint, 70 masked wrong lines to 25, with the original's `extsh.` test); a dead print of the table's fields had stood in for the second address computation.
- **A global loaded once before a loop, where ours reloads it after each store, means the loop stores into a global array by index, not through a pointer.**
  MWCC knows that `Table[i].field = ...` can't change another global, but a store through a pointer local can.
  Seen here: `AnimalsAllEntryTable[i].length = ...; AnimalsAllEntryTable[i].addr = ...;` hoisted the `lwz` of the file size out of the loop, where `entry->length = ...; entry++;` reloaded it; the strength-reduced pointer is the same both ways (ParseAnimalsAllHeader, written like its sibling ParseJsrtplusHeader).
  The reloads depend on the type too: in a loop storing `s16` fields through `WaveBGRippleGrid[i]`, the pointer and a `u32` global were loaded once and the `s16` globals again in each iteration, in both builds.
  Where the element index is itself read through a pointer, put it in a local first: `TutorialControlSprites[hint->spriteIdx].x = ...` written out loads `hint->spriteIdx` again after each store (the stores may change `*hint`), and `idx = hint->spriteIdx; TutorialControlSprites[idx].x = ...` loads it once and hoists the globals that the loop's test reads (ShowTutorialControlHints).
- **The reverse, a global reloaded after a loop that fills a global array, where ours reuses the value stored into it, with the array base kept in a register and walked by a copy (`addi r5, r4, 0`), is a pointer local to the array.**
  Seen here: `buoys = RacingLineLap1BuoyArray;` before the loop, then `buoys[i].field = ...` and `buoys[RacingLineLap1NumBuoys - 1].rawNextIdx = 0;` (LoadRaceBuoysFromBlock); a pointer that walks the array or `&Array[i]` in the loop was worse.
- **A field of an array element loaded twice around a store to a global, where ours keeps the first load, is read through a pointer local to the element.**
  A store to a global can't change `Array[i].field`, but it may change `p->field`.
  Seen here: `qv = &AnimalQvStructArray[animalIdx]; scene = qv->scenePtr; CurTexPalette = qv->texPalette; CurScenePtr = qv->scenePtr;` loaded `scenePtr` again like the original (DrawAnimalModel).
  The same goes for a global array read at a variable index: `lwz r3, 0(r31)` with `&Global` in a saved register, again after each store to a scalar global, is `ButtonDownBitfield[i] & PAD_BUTTON_LEFT` in a loop (CourseSelectMultiplayerUpdate, where the loop has one iteration; a pointer local `s32* buttons = ButtonDownBitfield;` gave the same reloads).
- **Which earlier load the IR CSE reuses depends on the load's type, and a compare retypes it: `x != 0` on an `s32` (`long`) element loads it as an `int`.**
  `IroUtil_LinearConstantTreesSame` in `refs/mwcc` compares types exactly, so `frames = Table[i]` (a `long` load) and `Table[i] != 0` (an `int` load) are two expressions, and a later `Table[i] - 15` index reuses the `long` one.
  `mwcc_whatif.py` shows this as a CSE of the index that the original didn't make, and no single reversal helps when the original reused another load of the same value.
  Seen here: `slideFrames = &BuoyMissSlideFrames[window];` before the block, with the array, the pointer and `frames` all `int`: the store to `BuoyMissSlideState` then kills the loads through the pointer, the `*slideFrames != 0` after it loads again, and the index reuses that load like the original (DrawChampionshipRaceHUD, DrawTimeAttackRaceHUD, DrawPlayerMultiplayerHUD).
  With `s32` types the index reused `frames`; with `int` types and no pointer all three loads merged; an `s32*` pointer left the index on its own load (11 lines).
- **A global index reloaded after a float store into a struct array, where ours keeps it, is a store through a cast pointer.**
  A store through `(f32*)` may alias anything.
  Seen here: `((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = ...` reloads `PlayerWindowToRender` and rebuilds `Cameras[...]` like the original; the same store to an `f32` member of an anonymous union didn't (UpdateCameraMode12).
  So two types at one offset, written like this, is not evidence for a union.
- **One index load and one `mulli` for several fields of `Table[p->idx]`, after stores through `p`, is a pointer local to the element.**
  Seen here: `def = &BreakableDefinitions[b->type]; b->sphereRadius = def->unk0; ...` where `BreakableDefinitions[b->type].unk0` reloaded `b->type` after each store to `b` (InitBreakables); the jump table `JumpDefinitions[b->type]` is reloaded each time in the original too.
- **`slot->bones` loaded once for a run of stores into several of its elements, where ours loads it again after each store, is a pointer local per element (`bone8 = &slot->bones[8];`), with offsets from one base in the asm.**
  MWCC folds a pointer local that is only used for loads and stores into `0xNN(rBase)` addressing, so the asm shows no `addi` for it, and it keeps the base across the stores.
  Seen here: `bone9->pos.x = bone8->pos.x + t * bone8->dir.x; bone10->pos.x = bone9->pos.x + bone9->dir.x * DIMS.unk4;` (BuildRegularPoseDolphinMode, BuildRegularPose); only `bone10` survives as a register, since it is used later.
- **A global stored and loaded right back (`li r0, 1; stw r0, G; ...; lwz r0, G`), where ours uses the stored value, can be a global of another type than the value: an enum, or a `char` given an `s8`.**
  The IR copy propagation (`fn_004592e0` in `refs/mwcc/src/optimizer/IroPropagate.c`) only forwards an assignment whose type is exactly the left side's type and whose right side is a constant or a plain variable.
  Seen here: `static enum TutorialMenuScreenId TutorialMenuScreen;` instead of `s32` reloaded it after `TutorialMenuScreen = 1;`, and `static char TutorialPrevStickY;` instead of `s8` reloaded it after `TutorialPrevStickY = stickY;` (UpdateTutorialMenu, SetupTutorialMenuScreenSprites).
  Named enumerators in the assignments score the same as literals.
- **A global loaded again for one compare, while the uses around it reuse the register that holds it, is a compare with a global of the other 32-bit type (`int` against `s32`, which is `long`).**
  Seen here: `DrawJetSkiCharIdx != ReplayTargetPlayer` loads the `s32` `DrawJetSkiCharIdx` again for the `cmpw` once `ReplayTargetPlayer` is declared `int` (DrawJetSkisAllWindows, DrawJetSkis).
  A cast on `ReplayTargetPlayer` does it too, a cast on the other side doesn't; check the other units that declare the global.
- **A loop bound global loaded once for several loops in a row, where ours loads it again in the guard of each later loop, is a local copy of the global, of the global's type.**
  MWCC's CSE keeps a global's first load for the first loop's `mtctr`, but the guards of later counted loops load it again, even with no store in between.
  Seen here: `s16 n;` with `} else if ((n = NumHumanPlayers) == 1) {` and `i < n` in the four loops after it (PickFinishOrRetireAnimMaybe); an `s32 n` was worse.
- **An inline accessor breaks load merging**: a read inside an inlined function is a separate load from a direct read of the same field.
  An extra `lwz` of a field that MWCC could have kept in a register is a hint of an inline.
  A `const` pointer parameter on an inline also stops the merge.
- **Fields loaded twice for one call, where ours loads them once for two arguments, can be float locals assigned before the call.**
  Seen here: `dx = buoy->position.x - buoy->linePoint1.x; ...` then `MTXLookAt2(buoy->matrix, dx, dy, dz, up.x, up.y, up.z, buoy->position.x, ...)` loaded `position` again for the last arguments (UpdateBuoys).
  PrepareBreakables matched with `b = &BreakableArray[i]` taken at the top of the loop body, which brought back the reloads of `position` for MTXLookAt2.
- **An element address computed again after a call, where ours keeps `&table[index]` in a saved register across the call, can be an index set by a ternary that reads its source twice.**
  Seen here: `frame = GameOverLetterFrames[i] == -1 ? 0 : GameOverLetterFrames[i];` matched, where an `if` or `frame == -1 ? 0 : frame` let MWCC reuse `&GameOverLetterAnimFrames[frame]` after `ShakeWaveBGWater` (DrawGameOverScreen).

### Address-taken locals

- **Loads through pointers that come before stores to an address-taken local in the original were written before those stores.**
  MWCC doesn't move a load through a pointer above a store to a local whose address was passed to a call, since they may alias.
  Seen here: in BuildRegularPose the chest midpoint `mid0x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);` goes before `extraKey = 9; extraBlend = 1.0f; blend = 0.0f;` (locals passed to ComputeRiderLeanPoseBlendMaybe).
- **Values stored from the registers of an earlier load, where ours reloads them from a stack `Vec`, were read from the global again, not from the local copy.**
  MWCC reuses the loads of `JetSkis[w].position.x` for a second read of the same expression, but reloads `origin.x` after a struct copy, since `origin` is address-taken.
  Seen here: `startPos[w].x = JetSkis[w].position.x;` after `origin.x = JetSkis[w].position.x;`, not `= origin.x` (UpdateCameraMode17, UpdateCameraMode16).
- **A field loaded once for two stores to address-taken locals, where ours loads it again after the first store, is a local copy of the field.**
  Seen here: `halfWidth = node->halfWidthMaybe; edgeX = node->position.x - halfWidth * node->gateDirX; edgeZ = ...`, since `edgeX` is passed to `Normalize2D` and may alias the field (CheckCpuLookaheadOutsideCorridorMaybe).
- **A field loaded once and used again after a store through another pointer, where ours loads it again, is a local copy of the field too.**
  No load through a pointer survives such a store, in the IR CSE (`mark_dependent_exprs` in refs/mwcc `IroCSE.c`) or in the backend's value numbering, whether the field is read through a pointer local or through `Global[i].field`; `mwcc_whatif.py` lists ours as a near miss ("the store ... may write it").
  Seen here: `upZ = jetSki->upDir.z;` before the steering column's z line, read by it, by `dz` and by the dot product after the `pos.z` store, where the original loads `forwardDir.z`, `upDir.x` and `upDir.y` again (BuildHoldOnPose, 10 wrong lines with registers masked to 8).
- **Loads of stack structs scheduled above stores into a local array in the original, where ours keeps them below, mean the array's element addresses were not CSE'd: the later reads of the array were a loop.**
  An address like `&corners + 4` used by a store and again by a read after a call is CSE'd into a register, which makes every store through it a pointer store that later loads can't pass; a constant loop over the reads is unrolled after CSE, so its addresses don't match the stores' and the stores stay direct.
  Seen here: `for (i = 0; i < 4; i++) { LightningBoltVerts[i].x = 0.5f + corners[i].x; ... }` after twelve `corners[k].x = ...` stores and a `PSMTXMultVecArray`; the unrolled loop's slots also filled the frame of a `PAD_STACK(0xC)` (DrawLightningBolt; `mwcc_whatif.py` reversing the eleven address CSEs gave the same).
  The products in it then matched only with `LightningBoltSizes[LightningBoltType].x` written in each, not in `w`/`h` locals, though the locals are propagated into the same expressions.
- **Nine floats loaded into registers before nine `+=` stores through the same pointer can be the common loads of values computed before the first store, with no copies in the source.**
  Seen here: `d0.y = spread * (verts[2].y + (verts[1].y - verts[0].y) - verts[0].y); ...` for each component, then `verts[0].y += d0.y + ...;`: the IR keeps each vertex load in a temp, and the loads come in the order the first expression reads them, `verts[1].x` before `verts[0].x` (UpdateJetSkiNozzleJet; copies `p0.x = verts[0].x;` load in the copies' order, and `Vec p0 = verts[0]` copies each `Vec` to the stack with `lwz`/`stw`).

## What MWCC keeps (CSE)

- **The IR CSE shares two expressions only when every node of the two trees has the same type (`IroUtil_LinearConstantTreesSame` in refs/mwcc `IroUtil.c`), except that any two pointer types count as the same.**
  So a constant or an index of another integer type is another expression: `a[3]` and `a[3u]`, or an `s16` index (converted to `s32`, a `long`) and an `int` one (not converted).
  Two loads of one pointer global are always the same expression, whatever casts are written on them, so a cast can't explain a reload of a pointer global.
  Seen here: `ChampionshipCareerPoints[3u]` in RaceResultsScreenInit's copy line stopped the IR sharing `&ChampionshipCareerPoints + 12` with the `+=` line before it, as the `cse` reversal of `mwcc_whatif.py` does (26 wrong lines to 16, with 4 when registers are masked); it was a test, not source, and the function matched later another way (below).
  An explicit integer cast stays in the tree as a conversion node of its own, even a cast to the type that the value already has: `(int)`, `(u32)`, `(s16)` or `(short)` on an `s16` global index all stop the sharing, `(long)` doesn't (it is the index conversion that the compiler adds anyway).
  On an `s32` local index the cast to its own type stops it too: `&slot->bones[(s32)track]` in one of BuildStandingPose's two calls stopped the IR sharing `track * 36` between them (84 wrong lines to 78, a test; declaring `track` as `int`, `long` or `u32` changed nothing, as every use then converts alike).
  Seen here: any of those casts on `CourseDifficulty` in one of RaceResultsScreenInit's two lines took it on from 16 to 13 (4 masked), a test; `CurWindowViewports[(int)PlayerWindowToRender]` matches UpdateCameraShotsAndProjection, and is kept inside a fabricated `WINDOW_ASPECT(w)` macro (`include/wr/wrViewport.h`), where a cast on a macro's parameter reads naturally (its `TODO` says the cast still needs checking).
  A local copy of the global in an `int` gives the same separate index as the cast: the copy is propagated into its uses as `(int)PlayerWindowToRender`, which is not the index's own `(long)` conversion.
  Seen here: `window = PlayerWindowToRender;` with `int window`, read by the aspect and scaleX's width read, did what the cast did in WavePatch_ComputeRefractionTexCoordsAndTangents (77 wrong lines to 66, 24 to 11 masked); an `s32` copy gave 95, and the copy assigned before a call (`sinf`) between it and the reads gave 159 (not checked why; likely the copy then stays a variable of its own).
  It doesn't always work: in RaceResultsScreenInit (`difficulty = CourseDifficulty`, of any type) and UpdateCameraShotsAndProjection the copy is shared like the global; and an inline helper with an `int` parameter puts the argument in an inline variable (UpdateCameraShotsAndProjection's frame grew by 0x10) instead of substituting `(int)PlayerWindowToRender` into the body.
  GC/1.0, 1.1 and 1.2.5 compile these three functions the same, so the compiler version doesn't explain the missing CSEs either.
  The type split is the only IR difference that reproduces these two; in RaceResultsScreenInit it still left `&ChampionshipCareerPoints` in `r28`, and the value that the original's graph had there was a dead print of the race time ([dead-values.md](dead-values.md), matched 2026-12-06).
  The other functions once grouped with them for a missing IR CSE (main's `NextGameState` reload, UpdateCameraInputAndTargets' `CamYFollowCurves` address, UpdateCameraMode13's Bezier weights) showed no type split (main reloads a scalar global with no index, Mode13's weights are the next rule, and UpdateCameraInputAndTargets' address comes from a propagated local, in the rule on element addresses below), so this rule doesn't explain them.
- **Two inlines of one function with the same argument share every tree the second has in common with the first, so a partial share (the original reuses `u*u` and `3*s` from the first but computes `u*(u*u)` and `(3*s)*u` again) means the two had other trees.**
  The first IR CSE pass compares the trees as written after copy propagation, and a matched tree takes its subtrees with it; the second pass sees the first pass's temps inside the first inline's trees, so a tree that holds one never matches there.
  Not even as a leaf: UpdateCameraMode13's cur written with a local `u = 1.0f - t` read `u*(u*u)` on the temp of `1.0f - s` before the second pass's CSE, the same tree as pos's, and the second pass merged nothing (seen in `mwcc_explain.py --ir 2`); so a partial share between two copies is decided in the first pass alone.
  The trees are compared operand by operand, with no commutation (`IroUtil_LinearConstantTreesSame`), but operand order can't split two copies of one body: the parser already put the cheaper operand of each `*` and `+` first (`optimizecomm` in `CExpr.c`, by the `cost` that `makediadicnode` gives), so `(1.0f - t) * (1.0f - t) * (1.0f - t)` is `(1-t) * ((1-t) * (1-t))` in every copy (seen in `mwcc_explain.py`'s statement trees for UpdateCameraMode13).
  So the trees computed again had a variable where the first inline has an expression: a variable that holds the same value (a local like `u = 1.0f - s`, which the second pass sees as the CSE temp of `1.0f - s`) and is the only difference.
  A named local whose assignment is the expression's first occurrence never merges with the temp in the IR: `u = 1.0f - s;` becomes `u = (temp = 1.0f - s)`, a nested assignment that copy propagation doesn't take (`fn_004592e0` in `IroPropagate.c` wants a variable on the right), so a later tree written with `u` reads `u` in both passes and one written with `1.0f - s` reads the temp; the backend's copy propagation gives them one register (UpdateCameraMode13, `mwcc_explain.py --ir 2`: cur's `u * (u * u)` still reads `u` before the second pass's CSE).
  A local set from a later occurrence (`v = 1.0f - s;` after it, as an inline's own `u = 1.0f - t`) is a plain copy of the temp after the first pass, and its trees read the temp from then on, but it keeps a frame slot.
  Seen here, not solved: UpdateCameraMode13's two `GetCubicBezier(..., s)` calls; an inline helper taking the caller's `u`, with `b0 = (1.0f - t) * (1.0f - t) * u` and `b1 = 3.0f * t * u * (1.0f - t)`, for either call gives every instruction, but no one writes that body (its `TODO`).
- **An expression written out twice is computed once across a store to a named global**: a store to `glob` doesn't kill a load of another named global like `SinTable[k]`.
  Seen here: `glob1 = x + SinTable[a] * (400.0f + 200.0f * SinTable[k]); glob2 = z + SinTable[b] * (400.0f + 200.0f * SinTable[k]);` matched, where a `radius` local scheduled the loads in another order (UpdateOrcaAnimal).
- **A float expression used by two texture coordinates can be written out in both, not kept in a local: CSE gives it one register either way, but the local changes the scheduling and the float registers.**
  Seen here: `GXTexCoord2s16(16384.0f * (fx - dx * WaveBGRefraction), ...)` and `16384.0f * ((fx - dx * WaveBGRefraction) + 0.04f * ...)` with no `s` and `t` locals (WaveBGDrawVariantB, found by `rewrite_search.py`).
  Not general: the same spelling in WaveBGDrawVariantA, where a `wobbleT` local is shared by the two vertices, changed nothing.
- **An int converted to float twice (two `xoris`/`stw`/`lfd` for one value), where the original converts it once and reuses the FPR, is an `f32` local assigned the int expression.**
  `(f32)dxA` written at each use of an `s32 dxA` is not CSE'd across the conversion slots.
  Seen here: `f32 dxA = (row[gx - 1].height - row[gx + 1].height) >> 1;` in waveBG's screen-space water loops (DrawScreenSpaceWaterOverlay and its four siblings).
- **A float rounded to an int once (one `fctiwz`, one `stfd`, one `lwz`), where ours stores the same `fctiwz` result to two slots and loads it twice, can be a branchless clamp written with the macro's operands the other way.**
  `x = x & ~(x >> 31)` becomes the compound `x &= ~(x >> 31)`, which reads `x` once, so the IR moves the rounded expression into it and converts it again; `~(x >> 31) & x` reads `x` twice and keeps it.
  Seen here: `#define MAX_ZERO(x) (~((x) >> 31) & (x))` after `top = 96.0f * y / 480.0f - 1.0f;` (DrawTexQuadOnWater, 143 to 121, and its four int siblings 74 to 69, 115 to 68, 74 to 69, 101 to 58; see [regalloc-case-log-3.md](regalloc-case-log-3.md)).
- **A bit test kept in a register (`rlwinm. rX` then later `cmpwi rX, 0`) for a second `if` comes from reading the field directly in both conditions, not from a local copy.**
  With `u16 held = jetSki->input.held;` (or any other type) MWCC recomputed the `rlwinm.` in the second `if`.
  Seen here: `if ((jetSki->input.held & PAD_BUTTON_X) && ...) { ... return; } if ((jetSki->input.held & PAD_BUTTON_X) && ...)` (UpdateLookAtNearestRacerMaybe, ComputeRiderLeanPoseBlendMaybe).
  When the original keeps one bit in a register and tests the other bits of the same `held` again with fresh `rlwinm.`s, the kept bit was a local of its own: `held = jetSki->input.held; pressedB = held & PAD_BUTTON_B;` (RiderUpdateNormal).
  The reverse holds for a global: one load, a mask in an `if` and the same mask computed again for a `switch` from that load's register, where ours reuses the first mask, is a local copy of the global.
  Seen here: `flags = WaveBGStateFlags; if (!(flags & 0xFF00) && ...) ... switch (flags & 0xFF00)` (WaveBGUpdateProgressiveScanPrompt, 4 to 0; `mwcc_whatif.py` named the CSE).
- **A ternary that tests a local and writes its result into the local's register, with no `mr`, reads the field again in its arm.**
  Seen here: with `anim = jetSki->anim;`, `IS_TRACKED_RIDER_ANIM(anim) ? jetSki->anim : ANIM_JANKY` (the macro `JETSKI_ANIM_LAST_FRAME`) matched CheckJetSkiCrash and nine rider state functions in wrRiderPlayer, wrRiderCpu and wrRiderReward.
  The field in the arm is CSE'd to `anim`'s register, where `? anim :` copies `anim` first, and `jetSki->anim` in the test loads the field again.
  The other macro, `RIDER_ANIM_LAST_FRAME`, has `anim` in both places; it still matches after a call with `anim = jetSki->anim;` again before it (RiderUpdateRetireMaybe, RiderHeelClickerAnimFrame).
  In AwardStuntTurboMaybe the field is read into the unused `anim` parameter, which keeps it in `r3` for that ternary, where `jetSki->anim` in the macro loaded the field again in the arm.
- **An `addi rA, rBase, off` kept for a field that a condition read and later code reads again (`lfs f0, 0xb4(r27)` in the test, `lfs f1, 0x0(r19)` after two calls), where the original reads `off(rBase)` both times, is a pointer local to the element in the later code.**
  The IR shares the address `&a[i].field` between two identical expressions; through a pointer set just before the later code, `p->field` is another expression, and copy propagation still folds `p` to the base and the offset.
  Seen here: `left = &jetSki->hullPoints[leftIdx];` before the vertex code of UpdateJetSkiGroundTracks, with `left->pos.x`... there and `jetSki->hullPoints[leftIdx]` in the condition (192 wrong lines to 173); it also removed a copy of `rightIdx`, and the same pointers set before the condition and used in it were worse.
- **An element address that the original's IR doesn't share between an `if` and its arms (`lfs 0x8ac(r3)` in the test, `lfs 0x8b4(r3)` in an arm, `addi r3, r3, 0x8ac` in the other, offset 0 loaded again), where ours makes `&Table[p][c]` one temp whose first load becomes `lfsu`, has its index in a local read once in the test's block and again in the arms.**
  Expression propagation replaces the local by its expression in the test's block only (it is read once there), so the test's tree reads the field and the arms' trees read the local: no IR CSE, and the backend's value numbering shares the row (`base + p * 0xA0 + c * 0x10`) across the extended block, with each offset folded into its displacement.
  A pointer local to the element, as in the arms, is another expression again: the arms that write `Table[p][c].f` in full share their address, which gives the `addi`, and the field loaded in a test and again in the formula is then an IR temp, which moves the float registers to the original's.
  Seen here: `proximity = Cameras[i].camProximity;` (the `s16` loop local, read again after a call) then `Table[proximity][CourseId].minY` in the test, `.low` in its arm, and `else if (y > Table[proximity][CourseId].maxY)` with the formula written in full (UpdateCameraInputAndTargets, 33 wrong lines to 14, 12 with symbols masked, the rest in hoisted code).
  `(s16)Cameras[i].camProximity` written in each, or a `curve` pointer local in the arms, gave the shared temp; `mwcc_whatif.py` reversing the CSEs one at a time didn't show this, since the temp then still starts at the test.
- **A field read twice across an `if` (tested, then stored in the arm) that the original's IR doesn't share, though its backend still loads it once, is compared with and stored into a field of the other 32-bit type (`int` against `s32`).**
  The test's and the store's trees then read it as two expressions (see the `int` against `s32` notes above), and the backend's value numbering merges the two loads, so only the registers show it; another pointer to the same element (`RaceContexts[0].f` beside `ctx->f`) or a store through a pointer in between stops the backend too.
  Seen here: `if (ctx->bestLapTimeMs < records->timeMs) { records->timeMs = ctx->bestLapTimeMs; ...` with TimeRecord's fields `int` and RaceContext's `s32` (UpdateRaceLogic, 135 masked wrong lines to 91, found by `mwcc_whatif.py` naming the `cse`).
- **A field of an array element read in a loop's test and again in the code after a `continue`, that the original's IR doesn't share but its backend loads once, can be read as `array[i].field` with no pointer local.**
  Seen here: in UpdatePlayerRaceProgress's racing line loop the IR shared `buoy->position.z` between `d2 = PlayerZ - buoy->position.z;` and the segment's `dz` (`mwcc_whatif.py`: a `cse`); `buoys[idx].` for every read and no `buoy = &buoys[idx];`, with `dx` before `dz` for the order of the `lfsx` and `lfs`, gave the original's loop (180 masked lines to 141, registers only in the loop).
  `buoys[idx].` in only one of the two reads also worked; why the IR doesn't share the two reads when both are written that way is not understood.

## Chained and compound assignments

- **A chained assignment reuses the value without a reload**: `stw r4, 4(r8); stw r4, 0(r7)` comes from `a[i] = b[i][1] = f(...)`; two statements, with the second reading `b[i][1]` back, added a `lwz` (CreateCardSaveFile).
  The other way: `VelX = VelY = VelZ = 0.0f;` stores Z, Y, X and then reloads `VelX` for a later read, while `VelZ` is propagated as 0; three statements folded everything to a constant (InitAnimals).
- **Copies between two locals that start equal (`addi rL, rR, 0` after `addi rR, rT, 0`), where ours copies both from the loaded value, are a chained assignment `left = right = load;`.**
  The chain keeps the IR from propagating `right`'s expression into `left = right` (the assignment's value is used); two statements `right = load; left = right;` lose the copy.
  Seen here: `leftU = rightU = uvs[first][0];` for each of u, v and x, in that order (AudioVisualizerDrawTexturedQuad, 22 to 16; the order v, u, x was worse).
- **`pos += vel = expr` computes the sum before it stores `vel`**: `fmuls f1, ...; fadds f0, f2, f1; stfs f1, vel; stfs f0, pos`, with `pos` loaded before the product.
  Seen here: `animal->position.x += animal->velocity.x = AnimalMoveSpeed * SinTable[...]`; two statements stored `vel` first and reloaded it (UpdateOrcaAnimal, UpdateFishAnimal).
  On a local in a saved FPR, the two statements give an extra `fmr fN, f1` after the `fadds`; the nested form removes it, and no plain spelling was found (WavePatch_ApplyWaveZones, see "Two conversions where the original has one" in [compiler-facts.md](compiler-facts.md)).
- **A value stored by `+=` and then used from its register, where ours loads it back, is the value of the assignment.**
  Seen here: `dx = (positions[particles[i].vtxIdx].x += RainVelocity.x + WeatherWind.x + particles[i].velocity.x - moveX) - camX;` (MoveRainParticles, MoveSnowParticles); `+=` then `dx = positions[...].x - camX;` reloaded `x`.
- **`addi; cmpw; stw` with no load back is a compound assignment inside the condition.**
  Seen here: `if ((ctx->currentLapTimeMs += 33) >= MAX)` keeps the sum in a register, and the statement then the `if` stores it and loads it back (`stw; lwz; cmpw`); `-=` compared with 0 gives `subic.` (UpdatePlayerStuntModeProgress, UpdatePlayerRaceProgress).
  With a float: `if ((jetSki->animBlendFactor += jetSki->animBlendStep) >= 1.0f)` gave `fadds f1; stfs f1; lfs f0, 1.0f; fcmpo f1, f0` with no load back (UpdateRiderAnimation).
