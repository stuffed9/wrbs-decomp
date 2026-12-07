# Wave Race 64 as a reference

Wave Race 64 (N64, Nintendo EAD, 1996) is in `../refs/Wave-Race-64`, a decomp that is about 74% matched.
Its game functions have no names (`func_XXXXXXXX`, m2c-style locals), and its compiler is IDO for MIPS, so it says nothing about MWCC registers or scheduling.
This file records what WRBS shares with it, as found on 2026-12-08.

## Setup

The clone has no asm for its unmatched functions, which are the hard ones (water, physics).
To generate it:

- Convert the byte-swapped ROM `Wave Race 64 (USA) (Rev A).n64` to `baserom.us.rev1.z64` by swapping each pair of bytes; its SHA-1 must match `waverace64.us.rev1.sha1`.
- Install splat's dependencies into WR64's own `venv`: `PyYAML pylibyaml tqdm intervaltree colorama spimdisasm rabbitizer pygfxd n64img crunch64`.
- Run `venv/Scripts/python.exe tools/splat/split.py waverace64.us.rev1.yaml` from `refs/Wave-Race-64`.

This writes 408 functions to `asm/us/rev1/nonmatchings/`, each `.s` file with its rodata floats.

## Method

Every WRBS game function was paired with every WR64 function, from matched C and from asm, by the float constants they share.
Each constant was weighted by how rare it is across both games, and round values (0.5, 100, 360…) were ignored.
In asm, constants come from `.float`/`.double` rodata and from `lui` immediates moved into float registers with `mtc1`.
The WRBS side was read from the original binary (dtk's asm): the constants that each function loads from `.sdata2`, `.rodata` and `.data`, including tables.
So the result doesn't depend on how our source spells a constant (`1.0f / 16` for `0.0625f`), and values were compared as `f32`.
A pairing found this way is a lead; read both functions to confirm it.

## Shared code

- `IsTutDolphinInBlockedArea` (wrAnimal) is WR64's `func_800A6684` (`src/game/code_52CD0.c`): the same ten no-go circles, with the same centres (112/5108, 3252/3922, 1425/3603, 2441/−5018…) and radii.
  WR64 calls a distance helper (`func_800A6628`, which calls `sqrtf`) once per circle and reads three radii from rodata.
  The WRBS binary has no calls and no square root: it compares squared distances with squared radii, inline.
  So the code was carried over and then changed, and the shape of a WR64 counterpart is weak evidence for the shape of WRBS source.
- The CPU AI (wrJetSkiCpu) descends from WR64's `src/game/code_3AC00.c`, which is fully matched C.
  Two pairs were read side by side, and the binary matches our source for both (`CpuUpdatePostFinishThrottle` 100%, `CpuAdjustAimToAvoidPlayer` with symbol names masked):
  - `CpuUpdatePostFinishThrottle` is `func_80081048`.
    Both start from a speed scale for the difficulty and the rider (WR64 inline, WRBS a table, with shared values 0.73, 0.76, 0.85, 0.86), then override it in the same order: 1.0 when stick X is beyond 56.0 (a `double` compare in both), 1.05 on a ramp, 1.2 when not in the water, 1.0 when stuck, then a clamp.
  - `CpuAdjustAimToAvoidPlayer` is `func_80087444`: the same test of the aim direction against the player's direction (`> 0.995`, a `double`), and the same move of the aim point to the side of the player.
    WR64 moves it by a fixed 60.0; WRBS moves it by twice the player's hull width, in two lines that WR64 doesn't have.
    The `dz` computed from x (the TODO in wrJetSkiCpu) is in those new lines, so WR64 can't say whether it was intended.
  - The helpers line up too: WR64's `Math_Normalize_VectorComponents` is our `Normalize2D`, `func_80088B00` is `ComputeSegment2DDirAndLength`, and `D_801C4000` is `CpuAimSegment`.
  - More pairs, from the call graph and the code: `CpuUpdateRacer` is `func_80080400` (setup, then drive or count down), `CpuStartCountdownThrottle` is `func_80080630` (the same start delays for each difficulty and profile), `CpuFullDrive` is `func_8008044C` (the same calls, with the target node update run twice), `CpuUpdateTargetNode` is `func_800861AC` (nearly line for line, with the same 80, 300 and 50 offsets), `CpuRefreshTargetNodeInfo` is `func_800859F4`, and `CpuComputeSteeringInput` is `func_80085510`.
  - WRBS split `func_80081048` in two: the speed scale during the race, by place, went to `GetCpuRubberBandSpeedFactor`, which keeps the 56.0, 1.05 and 1.2 overrides, and the table went to `CpuUpdatePostFinishThrottle`.
  - WR64's CPU struct field `unk5C` (-1 to 2) is our `cpuProfileIdx`, and `unk0` is our `racerIdx`.
  - WR64's scripted tricks (`func_800875B8`, `func_80087AE8`: demo laps on Dolphin Park and Sunny Beach) are not the ancestor of the WRBS CPU tricks; `CheckCpuLookaheadOutsideCorridorMaybe` has no counterpart.
- Stunt scoring may share code: `UpdatePlayerStuntModeProgress` (wrRaceLogic) and `func_800783AC` (`code_2FB10`) both use 7.15 and 14.3.
  This is an unconfirmed lead from constants only.

## Not shared

- The water simulation: WR64's water is a hex lattice of `s16` heights, with √3/2, 2/√3 and 1/√3 (0.866, 1.1547, 0.57735) in its code.
  None of these is in wave, waveDraw or waveBG, and no wave function pairs with a WR64 one.
- The rider poses and their IK (wrRiderPose, wrRiderStuntPose, wrAnimData, wrRider), the effects (wrEffects) and the camera: no rare constants in common.

## Use

WR64 can help to understand and name a WRBS function that it shares code with, like the CPU AI.
Its matched C shows what a function does and which statements NST added; it is weak evidence for how NST spelled the statements that they kept.
It doesn't help with matching: the functions in the queue (2026-12-08) have no WR64 counterpart, and even a counterpart would be IDO code that NST changed.
