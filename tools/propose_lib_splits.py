#!/usr/bin/env python3
"""Propose .text splits for library code (Dolphin SDK, MusyX, MSL, Runtime, MetroTRK).

Builds a function name -> translation unit table from other decomps' splits.txt
and symbols.txt, then walks our symbols.txt and groups consecutive functions that
belong to the same TU.

Usage:
    python tools/propose_lib_splits.py [--report]
"""

import argparse
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT.parent / "refs"
OURS = ROOT / "config" / "GWRE01" / "symbols.txt"

# Ordered by priority: Animal Crossing is the closest in time to Wave Race.
REF_CONFIGS = [
    REFS / "ac-decomp" / "config" / "GAFE01_00",
    REFS / "melee" / "config" / "GALE01",
    REFS / "tww" / "config" / "GZLE01",
]
MUSYX_LIB = REFS / "MusyX" / "MusyXSDK_1.5" / "HW2" / "lib" / "musyx.a"

# Library code starts here; earlier matches (acos, AXFXAllocFunction...) are
# game functions that Ghidra's function ID mislabeled.
LIB_START = 0x801080D8

# Unknown functions placed by hand, checked against Melee/AC sizes and order.
MANUAL = {
    0x8010E37C: "dolphin/os/OSSync.c",  # SystemCallVector
    0x8010F620: "dolphin/os/OSTime.c",  # static helpers before
    0x8010F668: "dolphin/os/OSTime.c",  # OSTicksToCalendarTime
    0x8010F670: "dolphin/os/OSTime.c",  # OSTicksToCalendarTime
    0x8010F9F0: "dolphin/mtx/mtx.c",  # PSMTXIdentity
    0x801100B0: "dolphin/mtx/mtx44.c",  # C_MTXFrustum
    0x80110560: "dolphin/mtx/mtxvec.c",  # MTXMultVecSR
    0x801167B0: "dolphin/pad/Pad.c",  # PAD_DoReset
    0x80118960: "dolphin/pad/Pad.c",  # PADOnReset
    0x8011C5E4: "dolphin/card/CARDBios.c",  # OnReset
    0x80120AF8: "dolphin/card/CARDWrite.c",  # WriteCallback
    0x80120C68: "dolphin/card/CARDWrite.c",  # EraseCallback
    0x801256D0: "dolphin/gx/GXTexture.c",  # GXGetTexBufferSize
    0x80126334: "dolphin/gx/GXTexture.c",  # __GXSetSUTexSize
}
# Ranges of unknown functions, [start, end).
MANUAL_RANGES = [
    (0x801500E4, 0x80151234, "TRK_MINNOW_DOLPHIN/msghndlr.c"),  # TRKDo* handlers
]
# Uncertain single-function matches inside the MSL math block; left unsplit.
IGNORE_TUS = {"MSL_C.PPCEABI.bare.H/math_ppc.c", "MSL_C.PPCEABI.bare.H/math_1.c"}

SYMBOL_RE = re.compile(r"^(\S+) = ([^:]+):0x([0-9A-Fa-f]+);")
SIZE_RE = re.compile(r"size:0x([0-9A-Fa-f]+)")
SPLIT_RE = re.compile(r"^\s+(\S+)\s+start:0x([0-9A-Fa-f]+) end:0x([0-9A-Fa-f]+)")
AUTO_NAME_RE = re.compile(r"^(fn|lbl)_[0-9A-Fa-f]{8}$|^@")


def normalize_tu(tu):
    """Map a reference TU path to AC-style library naming. None if game code."""
    parts = tu.split("/")
    base = parts[-1]
    if base == "pad.c":
        base = "Pad.c"  # "Pad.c" is in our DOL's strings
    if parts[0] == "dolphin" or parts[0] in ("amcstubs", "OdemuExi2", "odenotstub"):
        if parts[0] != "dolphin":
            return f"dolphin/{parts[0]}/{base}"
        return f"dolphin/{parts[1]}/{base}" if len(parts) > 2 else f"dolphin/{base}"
    if parts[0].startswith("Runtime") or "/Runtime/" in tu:
        return f"Runtime.PPCEABI.H/{base}"
    if parts[0].startswith("MSL") or "/MSL/" in tu:
        return f"MSL_C.PPCEABI.bare.H/{base}"
    if parts[0].startswith(("TRK", "MetroTRK")):
        return f"TRK_MINNOW_DOLPHIN/{base}"
    return None


def parse_symbols(path):
    out = []
    for line in open(path, encoding="utf-8"):
        m = SYMBOL_RE.match(line)
        if m and "type:function" in line:
            size = SIZE_RE.search(line)
            out.append((m[1], m[2], int(m[3], 16), int(size[1], 16) if size else 0))
    return out


def parse_splits(path):
    ranges = []
    tu = None
    for line in open(path, encoding="utf-8"):
        if line and not line[0].isspace() and line.rstrip().endswith(":"):
            tu = line.rstrip()[:-1]
        elif tu and tu != "Sections":
            m = SPLIT_RE.match(line)
            if m and m[1] == ".text":
                ranges.append((int(m[2], 16), int(m[3], 16), tu))
    return ranges


def archive_members(path):
    """Yield (member name, bytes) from a GNU/SVR4 .a archive."""
    data = open(path, "rb").read()
    pos, longnames = 8, b""
    while pos + 60 <= len(data):
        header = data[pos : pos + 60]
        name = header[:16].decode().strip()
        size = int(header[48:58])
        body = data[pos + 60 : pos + 60 + size]
        if name == "//":
            longnames = body
        elif name not in ("/", ""):
            if name.startswith("/"):
                off = int(name[1:])
                name = longnames[off : longnames.index(b"/", off)].decode()
            yield name.rstrip("/"), body
        pos += 60 + size + (size & 1)


def elf_functions(elf):
    """Names of defined STT_FUNC symbols in a big-endian ELF32 object."""
    if elf[:4] != b"\x7fELF":
        return []
    (shoff,) = struct.unpack(">I", elf[32:36])
    shentsize, shnum = struct.unpack(">HH", elf[46:50])
    sections = [
        struct.unpack(">10I", elf[shoff + i * shentsize : shoff + i * shentsize + 40])
        for i in range(shnum)
    ]
    names = []
    for sec in sections:
        if sec[1] != 2:  # SHT_SYMTAB
            continue
        stroff = sections[sec[6]][4]
        for i in range(sec[5] // 16):
            entry = elf[sec[4] + i * 16 : sec[4] + i * 16 + 16]
            name_off, _, _, info, _, shndx = struct.unpack(">IIIBBH", entry)
            if info & 0xF == 2 and shndx != 0:
                end = elf.index(b"\0", stroff + name_off)
                names.append(elf[stroff + name_off : end].decode())
    return names


def build_table():
    table = {}
    # MusyX first: its reverb/chorus names collide with AXFX in other games.
    for member, elf in archive_members(MUSYX_LIB):
        for name in elf_functions(elf):
            table.setdefault(name, "musyx/" + member.replace(".o", ".c"))
    for cfg in REF_CONFIGS:
        ranges = parse_splits(cfg / "splits.txt")
        for name, section, addr, _ in parse_symbols(cfg / "symbols.txt"):
            if section != ".text" or AUTO_NAME_RE.match(name) or name in table:
                continue
            for start, end, tu in ranges:
                if start <= addr < end:
                    norm = normalize_tu(tu)
                    if norm:
                        table[name] = norm
                    break
    return table


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true", help="print every function with its TU")
    args = ap.parse_args()

    table = build_table()
    funcs = sorted(
        (f for f in parse_symbols(OURS) if f[1] == ".text" and f[2] >= LIB_START),
        key=lambda f: f[2],
    )

    # Assign TUs, then fill in unknown functions sandwiched between two known
    # functions of the same TU (static helpers etc.).
    # Case-insensitive fallback: our Ghidra names are TitleCase (SeqStartPlay)
    # where MusyX's are camelCase (seqStartPlay).
    table_lower = {k.lower(): v for k, v in table.items()}
    def manual(addr):
        for start, end, tu in MANUAL_RANGES:
            if start <= addr < end:
                return tu
        return MANUAL.get(addr)

    tus = [
        manual(addr) or table.get(name) or table_lower.get(name.lower())
        for name, _, addr, _ in funcs
    ]
    tus = [None if tu in IGNORE_TUS else tu for tu in tus]
    last_known = None
    for i, tu in enumerate(tus):
        if tu:
            if last_known is not None and tus[last_known] == tu:
                for j in range(last_known + 1, i):
                    tus[j] = tu
            last_known = i

    if args.report:
        for (name, _, addr, size), tu in zip(funcs, tus):
            print(f"{addr:08X} {size:5X} {tu or '-':45} {name}")
        return

    # Group runs. A TU ends where the next function (of any TU) starts.
    runs = []
    for i, ((name, _, addr, size), tu) in enumerate(zip(funcs, tus)):
        if not tu:
            continue
        if runs and runs[-1][0] == tu and runs[-1][3] == i - 1:
            runs[-1][3] = i
        else:
            runs.append([tu, i, i, i])
    seen = set()
    for tu, first, _, last in runs:
        start = funcs[first][2]
        end = funcs[last + 1][2] if last + 1 < len(funcs) else funcs[last][2] + funcs[last][3]
        dup = "  # DUPLICATE TU" if tu in seen else ""
        seen.add(tu)
        print(f"{tu}:{dup}\n\t.text       start:0x{start:08X} end:0x{end:08X}\n")


if __name__ == "__main__":
    main()
