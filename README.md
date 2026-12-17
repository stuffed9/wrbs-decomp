Wave Race: Blue Storm  
![Code matched] ![Code linked]
=============

<!-- progress -->
[Code matched]: https://img.shields.io/badge/Code_matched-100.0%25-blue
[Code linked]: https://img.shields.io/badge/Code_linked-100.0%25-green
<!-- /progress -->

A work-in-progress decompilation of Wave Race: Blue Storm.

This repository does **not** contain any game assets or assembly whatsoever. An existing copy of the game is required.

Supported versions:

- `GWRE01`: Rev 0 (USA)

About the decomp process
========================

**Was AI used?** Yes, Claude Code, and it was used A LOT.

The game has no debug symbols, and it's C code, so I inferred what little I could from panic messages. Most function names are my own, from RE work done half without AI and half with. Most variable names are Claude's. The policy was to name everything I had reasonable confidence about, to make my life easier understanding further functions. Some names may be wrong/not accurate because of this, especially older names. I loosely followed the naming scheme of the original devs where there were references (PascalCase for functions). For SDK/libraries, I tried following other references, but I wasn't very consistent.

I used many other decompilation projects and tools as references:

- [doldecomp/dolsdk2001](https://github.com/doldecomp/dolsdk2001): the Dolphin SDK, for the names and source of the SDK functions.
- [doldecomp/melee](https://github.com/doldecomp/melee): Super Smash Bros. Melee (2001), a launch-era title with the same compiler.
- [projectPiki/pikmin](https://github.com/projectPiki/pikmin): Pikmin (2001), for MSL and MetroTRK.
- [SomeJakeGuy/lm-decomp](https://github.com/SomeJakeGuy/lm-decomp): Luigi's Mansion (2001), for MetroTRK.
- [Prakxo/ac-decomp](https://github.com/Prakxo/ac-decomp): Animal Crossing (2001/2002).
- [zcanann/SFA-Decomp](https://github.com/zcanann/SFA-Decomp): Star Fox Adventures (2002), for MusyX.
- [zeldaret/tww](https://github.com/zeldaret/tww): The Legend of Zelda: The Wind Waker (2002), for its compiler flags.
- [doldecomp/sms](https://github.com/doldecomp/sms): Super Mario Sunshine (2002), whose notes on MWCC GC/1.2.5 codegen were very useful. I also based my CLAUDE.md on it.
- [dougchansan/pkmn-colosseum](https://github.com/dougchansan/pkmn-colosseum): Pokémon Colosseum (2003), especially for MusyX (WRBS has an older version).
- 1080° Avalanche (2003), the next NST game, which shares sound and engine code with this one and ships with its assert messages (see [docs/1080-avalanche.md](docs/1080-avalanche.md)).
- [rayanht/mwcc](https://github.com/rayanht/mwcc): a matching decompilation of the CodeWarrior compiler itself, to read how it makes its codegen decisions.
- [PrimeDecomp/mwcc-tools](https://github.com/PrimeDecomp/mwcc-tools): tools to trace MWCC's register allocation, some of which I ported.
- [ProjectKero/Kero](https://github.com/ProjectKero/Kero): Ribbit King (2003). I copied its idea of searching register renumberings that keep each value among values of its own kind (its `band_search.py`), as `mwcc_explain.py --bands`.
- [aldelaro5/dolphin-memory-engine](https://github.com/aldelaro5/dolphin-memory-engine): to watch and edit the game's memory while it runs in Dolphin.

And the usual decomp tooling: [decomp-toolkit](https://github.com/encounter/decomp-toolkit), [objdiff](https://github.com/encounter/objdiff), [m2c](https://github.com/matt-kempster/m2c) and [decomp-permuter](https://github.com/simonlindholm/decomp-permuter).

### Tools I developed

Matching a function by hand often comes down to guessing why the compiler chose one register, one instruction order or one stack slot over another.
To stop guessing, I [forked the compiler decompilation above](https://github.com/stuffed9/mwcc/tree/explain) into an instrumented build of GC/1.2.5 (the version this game uses), whose objects are byte-identical to the original compiler's, but which can report why it generated a function's code.

I didn't realize mwcc-tools already existed, so part of the work was duplicated, and mwcc-tools is definitely more robust and its devs actually understand what is going on, unlike me. So take my tools with a grain of salt. All I can say is they helped decomp WRBS.

Two scripts drive my forked compiler:

- `tools/mwcc_explain.py` explains the register colouring, the copies that stayed and the stack frame, and labels each instruction of a diff with the source line that generated it (see [Asking the compiler](docs/matching/tools.md#asking-the-compiler)).
- `tools/mwcc_whatif.py` reverses the compiler's optimizer decisions one at a time, to find the one that the original made differently, such as a common subexpression it didn't reuse (see [Reversing the compiler's decisions](docs/matching/tools.md#reversing-the-compilers-decisions)).

There are also smaller scripts to diff and score functions, pick what to work on next, and generate data tables: see [docs/matching/tools.md](docs/matching/tools.md).
The compiler facts that we learned along the way are collected in [docs/matching-notes.md](docs/matching-notes.md).

Dependencies
============

Windows
--------

On Windows, it's **highly recommended** to use native tooling. WSL or msys2 are **not** required.  
When running under WSL, [objdiff](#diffing) is unable to get filesystem notifications for automatic rebuilds.

- Install [Python](https://www.python.org/downloads/) and add it to `%PATH%`.
  - Also available from the [Windows Store](https://apps.microsoft.com/store/detail/python-311/9NRWMJP3717K).
- Download [ninja](https://github.com/ninja-build/ninja/releases) and add it to `%PATH%`.
  - Quick install via pip: `pip install ninja`

macOS
------

- Install [ninja](https://github.com/ninja-build/ninja/wiki/Pre-built-Ninja-packages):

  ```sh
  brew install ninja
  ```

[wibo](https://github.com/decompals/wibo), a minimal 32-bit Windows binary wrapper, will be automatically downloaded and used.

Linux
------

- Install [ninja](https://github.com/ninja-build/ninja/wiki/Pre-built-Ninja-packages).

[wibo](https://github.com/decompals/wibo), a minimal 32-bit Windows binary wrapper, will be automatically downloaded and used.

Building
========

- Clone the repository:

  ```sh
  git clone https://github.com/stuffed9/wrbs-decomp.git
  ```

- Copy your game's disc image to `orig/GWRE01`.
  - Supported formats: ISO (GCM), RVZ, WIA, WBFS, CISO, NFS, GCZ, TGC
  - After the initial build, the disc image can be deleted to save space.

- Configure:

  ```sh
  python configure.py
  ```

  To use a version other than `GWRE01` (USA), specify it with `--version`. (eventually, maybe)

- Build:

  ```sh
  ninja
  ```

Diffing
=======

Once the initial build succeeds, an `objdiff.json` should exist in the project root.

Download the latest release from [encounter/objdiff](https://github.com/encounter/objdiff). Under project settings, set `Project directory`. The configuration should be loaded automatically.

Select an object from the left sidebar to begin diffing. Changes to the project will rebuild automatically: changes to source files, headers, `configure.py`, `splits.txt` or `symbols.txt`.

![](assets/objdiff.png)
