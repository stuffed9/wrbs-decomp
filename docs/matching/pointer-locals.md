# Register allocation: pointer locals vs indexing

When an address `addi`/`mr` differs, or a base or element pointer is in the wrong register.
Part of the register case log: the sections are listed at the top of [regalloc-case-log.md](regalloc-case-log.md); read [register-allocation.md](register-allocation.md) first.
Pointers stepped in loops are in [loop-pointers.md](loop-pointers.md), and pointer locals that change which loads are kept in [loads-stores-cse.md](loads-stores-cse.md).
Legend for "Seen here" and "(SMS)" is in [matching-notes.md](../matching-notes.md).

`rewrite_search.py` tries a pointer local replaced by its expression (write the result as `Array[i].x`, not `(&Array[i])->x`); the other direction is by hand.

- **`Array[i].field` lets MWCC strength-reduce the address into a pointer in a saved register with a single `addi`**; a `p = &Array[i]` or `p++` local gives an extra `mr` and other registers.
  Seen here: UpdateBreakableFragments, BuildFallingChunkMatrices and UpdateSunVisibility only matched with plain indexing; MenuItemsHighlightUpdate with `items[i].state` on a pointer parameter.
  With no `mr`, the local can show only as other values' registers, far from where it is used: `verts = Verts[frame & 1][i]; verts[0].x = ...` swapped two hull point bases and two loop pointers elsewhere in the function, and `Verts[frame & 1][i][0].x = ...` written at each store took UpdateJetSkiGroundTracks from 129 masked wrong lines to 32.
- **A global's address in a saved register from the prologue is usually the compiler caching it, not a local**: write `Global.field`.
  Spilled address registers (`&CourseSceneQvStruct` at `0xB4(r1)`) mean the same: writing the globals directly instead of through `qv` locals took off about 70 lines (InitCourseNST).
- **But a global's address in a saved register for only part of a function is a pointer local used there**, and the global everywhere else.
  Seen here: `JetSki* jetSki = &JetSkis[0];` for the lesson `switch` and `JetSkis[0].field` after it (TutorialCheckSuccessConditionsMaybe_800e5298); `Camera* camera = Cameras;` at the top (UpdateTutDolphinAnimal); `JetSki* player = &JetSkis[0];` kept across calls (CpuAdjustAimToAvoidPlayer).
  Without the local, CSE keeps the addresses of two fields in two saved registers.
- **A global array's `lis` and the load of a loop's start index in swapped registers, everything else the same: the original built the array's address before it loaded the index, so it was a pointer local set first.**
  `&Array[n - 1]` emits the index first and the address at the `add`.
  Seen here: `buoys = TrackBuoyArray; for (buoy = &buoys[NumBuoys - 1]; buoy >= buoys; buoy--)` (CollideProbeWithBuoys, 4 masked wrong lines to 0; wrBuoy.c has the same `buoys` local); `mwcc_explain.py`'s creation order search named it.
  GetPointPenetrationInWorldOBBs matches with `&WorldOBBs[NumWorldOBBs - 1]`, so check the registers before using the local.
- **A table's address built in the prologue (its `lis` scheduled before the `stwu`) for a table read only late in a long function is a pointer local initialized at its declaration**, as the first local.
  Seen here: `const f32 (*chestSpring)[8] = PelvisSpringParams;` (BuildRegularPose); without it the address was built at the first use.
- **The object pointer copied right after it is computed (`add rT, rBase, rOff; addi rS, rT, 0`), with the first fields read through `rT` and the rest through the copy, is `Array[i]` written once more next to the pointer local**: CSE keeps the address in a temp and the local is its copy.
  Seen here: `JetSki* jetSki = &JetSkis[playerId]; s32 skeleton = JetSkis[playerId].e00_...;` (BuildRegularPose, BuildCowboyPose and three more of wrRiderStuntPose, SampleAnimFrameToPoseSlot).
  The copy can also coalesce away and leave no trace in the final code: the same instructions, with only the base pointer in another register.
  The copy is an extra instruction in the scheduling run before colouring, which moves the precoloured argument copies (`mr r3, p`) past the base's last read, so the base no longer interferes with `r3`.
  A read of the field at +0 comes out as `lfs f, k(rB)` both through the pointer and through the base, so the asm can't tell which the source used (fields at +4 and +8 can tell, see [addressing.md](addressing.md)).
  Seen here: `elbow = &slot->bones[BONE_RIGHT_FOREARM]; hintX = slot->bones[BONE_RIGHT_FOREARM].pos.x - ...; hintY = elbow->pos.y - ...;` gave the base `r3` instead of `r4`, 11 wrong lines to 0 (LeanRiderPoseBySlipMaybe; found by trying every mix of base and pointer reads in the three hint lines with `try_variants.py`, after the scheduler model showed that the original's first run had another dependence graph).
- **A callee-saved register shared with a later temp means the value was a temp too**: `CpuBuoyArray[idx].field` at each use instead of `node = &CpuBuoyArray[idx]` (UpdateCpuRacingLineNodes).
- **A short-lived pointer local can be wrong even when every load matches**: indexing `RaceContexts[racer].field` and `PadStatus[...]` at each use let the compiler share the address (PlayerControlJetSki).
- **Two loads of globals for two addresses in each other's registers (`lha r0, Index` / `lbz r5, Other` against `r5`/`r0`) can need a statement order and the pointer local's removal together**: neither alone changes the registers.
  Seen here: `positions = ps->posBufs[PSPosBufferIdx];` first, then `x = JetSkis[PlayerWindowToRender].position.x;` and `.z` instead of a `jetSki = &JetSkis[...]` local (MoveTumblingParticles, 5 wrong lines to 0, and the unused `jetSki` declaration had to go for the frame).
  With positions first, `mwcc_explain.py`'s creation order search asked for the array's address before the index; `jetSki = JetSkis; jetSki += PlayerWindowToRender;` gave that too, but the plain indexing that the file's siblings use matched as well.
- **A loop pointer and counter in each other's registers, with the same setup (`addi rP, rB, off; li rI, 0`), can be `p = &Array[i];` at the top of the body instead of `p = Array;` and `p++`.**
  Seen here: `n = &StuntScoreNotifications[player][i];` (DrawStuntScoreNotifications); three loops of NameEntryUpdate.
  It can also show as the pointer coloured after the loop's hoisted CSE temps instead of before them (`mwcc_explain.py`'s creation order search says the original had no named local there): the address set in the body is strength-reduced into a temp, and the named local is copy-propagated away.
  Seen here: the same `n` in UpdateStuntScoreNotifications, in `r3` before four hoisted score pointers, where `n = StuntScoreNotifications[player];` and `n++` put it in `r8` after them (67 wrong lines to 0).
- **A row pointer indexed by the counter, `row[x] = f(x, y);`, vs a pointer that walks, `*out++ = ...`**: the same loop, but the indexed form puts the pointer in the register of the row's base (AudioVisualizerCopyTextureToWork, UpdateBlurWaveform).
- **The same `addi rB, rJ, offset` twice in one function can be two pointer locals to the same array** (ReseedHullIfMisoriented: `p = jetSki->hullPoints` for the tests, `q = jetSki->hullPoints` for the loop).
- **Two pointer locals in `r6`/`r7` where ours has `r4`/`r5`, and the float loads of other vectors coloured or scheduled differently, mean those vectors were read through pointer locals too.**
  The constant offsets fold back into the loads (`lfs f4, 0x8bc(r3)`), so the extra pointers show only in the registers left to the others.
  Seen here: `hipA = &jetSki->riderJoints[JOINT_LEFT_HIP].pos; ankleA = &jetSki->riderJoints[JOINT_LEFT_ANKLE].pos;` next to the existing `hipB`/`ankleB`, then `pelvis`/`spine` pointers assigned right before the torso vector (LowerTorsoWhenLegsOverstretchedMaybe).
- **A block of loads of consecutive header words (`lwz 0x4(rH)` .. `lwz 0x10(rH)`) with other volatile registers, and a store scheduled later than the original's, is a pointer walked with `*offsets++`.**
  Seen here: `offsets = (u32*)courseEnvFileContents[1].addr + 1; offs0 = *offsets++; offs1 = *offsets++; ...` as in wrCourse's InitCourseNST, with `u32* offsets` declared before the other locals (SetWeather); reading `addr[1]` .. `addr[4]` gave the same loads one temp short.
- **A field offset folded into a hoisted array base (`addi rB, rArr, 0x2ff`, then `lbzx` at each use) means two reads of `Array[i].f` and `Array[j].f`**; the original's `add; lbz 0x2ff(r3)` came from an element pointer, `ctx = &RaceContexts[id]; if (ctx->raceFinished == 0)` (CpuUpdatePostFinishThrottle).
  `(&A[i])->f` and `(A + i)->f` don't change anything, only a separate statement does.
- **`addi rA, rP, off` used only by a store, next to a load `off(rP)`**: the stored side was written through an expression MWCC keeps as an address, and the load is a separate statement (`u16 timer = scene->objs[i]->t; scene->objs[i]->t = (timer + step) % n;`, AdvanceQvTexAnim).
  A pointer local to the field gives the same shape (`timer = &obj->t;`, UpdateCourseSceneAndCulling), but the two functions disagree on which spelling matches, so one of them may match by accident.
  SpawnJetSkiSparkleParticles has the same shape (`alive`) and matched with its spawn loop indexing `particles[i]`.
- **One array read through a pointer local, where the original indexes the global, can leave a copy of the pointer**: `RaceContexts[player].lapTimes[lap]` next to `RaceContexts[i].lapTimes[lap]` (DrawLapTextMultiplayerHUD).
- **Writing the whole access chain at each use can beat a pointer local to its end**, since MWCC CSEs it into one load: `pal->descriptorArray[d].textureHeader->width` (DrawSpriteScaledCentered); `JetSkis[playerIdx].field` (SkinRiderVertsToViewSpace).
- **`Array[Global] = v` instead of `*p++ = v`** in a conditional store loop (`PlayerPadIdxMaybe[NumPads] = NumPads;`, PollPadsAndMapControllers).
- **A local alias of a parameter or global (`VoiceQueue* queue = &VoiceSfxQueue;`) is a separate variable and can get another register**; removing one can help as much (QueueVoiceSfx).
- **An inline's base pointer coloured after the element pointers it gives (`r5` where the original has `r3`, every load the same) can be a base local declared after them in the inline.**
  Seen here: `Vec* hip; Vec* knee; Vec* ankle; BoneFrame* bones = jetSki->poseSlots[jetSki->poseSlotCur].bones;`, then `hip = &bones[thigh].pos;` and so on, in SolveKneesMaybe's PoseKneeOffset (23 wrong lines to 13); the base declared first, or each pointer written from `jetSki->poseSlots[...]`, kept the CSE temp of the base before the pointers.
- **A constant stored through several element pointers, in `r0` where the original has another register and the stores scheduled after all the address computations instead of between them, can be the elements indexed at each store instead of pointer locals.**
  Seen here: `Cells[WAKE_CELL(x0 + 128, z0 + i)].height = 0;` and the seven like it, instead of `a = &Cells[...]` four times and `d->height = c->height = b->height = a->height = 0;` (the first border loop of UpdateJetSkiWake, 44 lines with registers masked to 2); the eight stores as one chain gave the same code, and the loop's twin later in the function keeps its pointer locals.
