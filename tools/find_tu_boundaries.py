#!/usr/bin/env python3
"""Find where translation units (source files) can start in game code.

Compiler-generated data (.sdata2 float constants, string literals, jump tables)
is private to its TU, and each TU's block of it is laid out in link order, the
same order as the code. So a TU boundary can only sit between functions k-1 and
k if every private address used by functions before k is below every private
address used by functions from k on.

.sdata2 also holds real `const float` globals that other TUs use. A reference
is dropped when the function making it is far (in .text) from the functions
that use the neighbouring constants, since it is then a cross-TU reference.

Identical constants are NOT merged across functions in this game, so duplicate
values say nothing about TUs.

Reads dtk's disassembly (build/GWRE01/asm), so run `ninja` first.

Usage:
    python tools/find_tu_boundaries.py [--start 0x80006720] [--end 0x801080D8]
"""

import argparse
import re
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent.parent
SYMBOLS = ROOT / "config" / "GWRE01" / "symbols.txt"
ASM_DIR = ROOT / "build" / "GWRE01" / "asm"

SYMBOL_RE = re.compile(r"^(\S+) = ([^:]+):0x([0-9A-Fa-f]+);(.*)$")
FN_RE = re.compile(r"^\.fn (\S+),")
INSN_RE = re.compile(r"^/\* ([0-9A-F]{8}) [0-9A-F]{8}  (?:[0-9A-F]{2} ){4}\*/\t\S+\s*(.*)$")
OPERAND_SPLIT_RE = re.compile(r"[\s,()]+")

# Functions referencing a file name string (OSPanic / DVD error messages), and
# the file they prove. Found with Ghidra xrefs to the strings.
ANCHORS = {
    "WaveRaceHWInit": "wrMain.c",
    "LoadFileAsync": "wrMain.c",
    "InitDiscErrorMsgTextures": "wrMain.c",
    "WaveGenInit": "wave.c",
    "WaveLinearizeTexData": "wave.c",
    "WaveBGInit": "waveBG.c",
    "PushAsyncLoadedSoundGroup": "soundstack.c",
    "LoadSoundStateStack": "soundstack.c",
    "QvInitDynamicNODVDLOAD": "quickView.c",
    "QvLoadTexture": "quickView.c",
    "BinViewInitDynamic": "binView.c",
    "BinViewMakeObjSetupDL": "binView.c",
    "PtclObjInit": "ptclObj.c",
    "InitAnimalsFromAnimalBuoys": "wrAnimal.c",
    "VerifyQuickViewScene": "wrAnimal.c",
    "CopyAnimFromARAMToSRAM": "wrAnimData.c",
    "InitDeformableObjects": "wrBuoy.c",
    "InitCourseNST": "wrCourse.c",
    "SpriteInit": "wrCourse.c",
    "CourseSelectUpdate": "wrMainMenu.c",
    "InitCourseMenu": "wrMainMenu.c",
    "InitParticleTextures": "wrParticle.c",
    "PSCreate": "wrParticle.c",
    "InitRaceSessionAndPlayers": "wrRace.c",
    "InitJumpQv": "wrSetCourse.c",
    "InitStartSignal": "wrStatus.c",
    "InitMultiPlayerBorder": "wrStatus.c",
    "encryptData": "wrMemCard.c",
    "ClearCardSaveFileBuffers": "wrMemCard.c",
    "NameEntryInit": "wrNameEntry.c",
    "PasswordEntryInit": "wrNameEntry.c",
    "EndOfChallengeScreenUpdate": "wrNameEntry.c",
    "InitWeatherParticleTextures": "wrWeather.c",
    "SetWeather": "wrWeather.c",
    "InitTutorial": "wrTutorial.c",
    "InitLighthouse": "wrLighthouse.c",
    "ResultStateInit": "wrResult.c",
    "UnpackTexPalette_image": "image.c",
    "InitHudData": "image.c",
    "UnpackTexPalette_wrGuiDrawText": "wrGuiDrawText.c",
    "InitJetSkiMemory": "wrjetskidraw.c",
    "InitMenuJetSki": "wrjetskidraw.c",
    "InitJetSkiShadow": "wrjetskishadow.c",
    "OnTHPMovieFrameTableLoaded": "MTHPMain.c",
    "LoadTPHMovie": "MTHPMain.c",
    "LoaderAddFile": "wrLoader.c",
    "InitHudMap": "wrhudmap.c",
}

# A reference farther than this (in .text bytes) from the users of the
# neighbouring constants is treated as a cross-TU reference.
MAX_DISTANCE = 0x8000
NEIGHBOURS = 4


def load_symbols():
    by_name = {}
    for line in open(SYMBOLS, encoding="utf-8"):
        m = SYMBOL_RE.match(line)
        if m:
            by_name[m[1]] = {"section": m[2], "addr": int(m[3], 16), "attrs": m[4]}
    return by_name


def is_private(name, sym):
    if sym["section"] == ".sdata2":
        return True
    if sym["section"] in (".data", ".sdata"):
        return name.startswith("jumptable_") or "data:string" in sym["attrs"]
    return False


def parse_functions(start, end, symbols):
    """[(name, addr, set of referenced symbol names)] for functions in [start, end)."""
    funcs = []
    seen = set()  # stale asm files from before a split repeat functions
    for path in sorted(ASM_DIR.rglob("*.s")):
        current = None
        for line in open(path, encoding="utf-8"):
            m = FN_RE.match(line)
            if m:
                current = None
                name = m[1].strip('"')
                sym = symbols.get(name)
                if sym and start <= sym["addr"] < end and name not in seen:
                    seen.add(name)
                    current = (name, sym["addr"], set())
                    funcs.append(current)
                continue
            if current is None:
                continue
            m = INSN_RE.match(line)
            if not m:
                continue
            for token in OPERAND_SPLIT_RE.split(m[2]):
                token = token.split("@")[0].strip('"')
                if token in symbols and token != current[0]:
                    current[2].add(token)
    funcs.sort(key=lambda f: f[1])
    return funcs


def private_refs(funcs, symbols):
    """Same list, keeping only references to TU-private data."""
    return [(n, a, {s for s in refs if is_private(s, symbols[s])}) for n, a, refs in funcs]


def drop_cross_tu_refs(funcs, symbols):
    """Remove references whose user is far from the neighbouring constants' users."""
    users = {}
    for _, addr, refs in funcs:
        for s in refs:
            users.setdefault(s, []).append(addr)
    dropped = 0
    by_section = {}
    for s in users:
        by_section.setdefault(symbols[s]["section"], []).append(s)
    for names in by_section.values():
        names.sort(key=lambda s: symbols[s]["addr"])
        for idx, s in enumerate(names):
            around = names[max(0, idx - NEIGHBOURS) : idx] + names[idx + 1 : idx + 1 + NEIGHBOURS]
            if not around:
                continue
            centre = median(a for n in around for a in users[n])
            for _, addr, refs in funcs:
                if s in refs and abs(addr - centre) > MAX_DISTANCE:
                    refs.discard(s)
                    dropped += 1
    return dropped


def possible_boundaries(funcs, symbols):
    n = len(funcs)
    possible = [True] * n
    for section in {symbols[s]["section"] for f in funcs for s in f[2]}:
        addrs = [[symbols[s]["addr"] for s in f[2] if symbols[s]["section"] == section] for f in funcs]
        prefix_max, running = [], -1
        for a in addrs:
            running = max([running, *a])
            prefix_max.append(running)
        suffix_min, running = [0] * n, 1 << 33
        for k in range(n - 1, -1, -1):
            running = min([running, *addrs[k]])
            suffix_min[k] = running
        for k in range(1, n):
            if prefix_max[k - 1] > suffix_min[k]:
                possible[k] = False
    return possible


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=lambda s: int(s, 0), default=0x80006720)
    ap.add_argument("--end", type=lambda s: int(s, 0), default=0x801080D8)
    args = ap.parse_args()

    symbols = load_symbols()
    funcs = private_refs(parse_functions(args.start, args.end, symbols), symbols)
    dropped = drop_cross_tu_refs(funcs, symbols)
    possible = possible_boundaries(funcs, symbols)

    print(f"# {len(funcs)} functions, {sum(possible[1:])} possible boundaries "
          f"({dropped} cross-TU references ignored)")
    print("# b = a TU may start at this function; [file.c] = proven by a file name string")
    for k, (name, addr, refs) in enumerate(funcs):
        mark = "b" if k and possible[k] else " "
        anchor = f"  [{ANCHORS[name]}]" if name in ANCHORS else ""
        print(f"{mark} {addr:08X} {name}{anchor}")


if __name__ == "__main__":
    main()
