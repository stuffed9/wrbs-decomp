#!/usr/bin/env python3
"""Propose data section splits (.data, .bss, .sdata, .sbss, .sdata2, .rodata) for library TUs.

The DOL has no relocations, but dtk's analysis turns every `lis/addi` and `@sda21` into a
named reference in build/GWRE01/asm/*.s.
For each library TU with a .text split, this collects the data symbols its code references
and proposes the range [lowest referenced symbol, end of highest one] per section.
Data is laid out in the same order as .text, so ranges must not overlap between TUs.
Gaps between neighbours are reported: they are unreferenced data (or a symbol dtk didn't
see) that has to be assigned by hand.

Usage:
    python tools/propose_sdk_data_splits.py [--prefix dolphin/] [--write]
"""

import argparse
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SYMBOLS = ROOT / "config" / "GWRE01" / "symbols.txt"
SPLITS = ROOT / "config" / "GWRE01" / "splits.txt"
ASM = ROOT / "build" / "GWRE01" / "asm"

SYMBOL_RE = re.compile(r"^(\S+) = ([^:]+):0x([0-9A-Fa-f]+);")
SIZE_RE = re.compile(r"size:0x([0-9A-Fa-f]+)")
SPLIT_RE = re.compile(r"^\s+(\S+)\s+start:0x([0-9A-Fa-f]+) end:0x([0-9A-Fa-f]+)")
REF_RE = re.compile(r'("[^"]+"|[\w.$@]+)(?:\+0x([0-9A-Fa-f]+))?@(?:ha|l|h|sda21|sda2)\b')
ADDR_SUFFIX_RE = re.compile(r"_([0-9A-F]{8})$")
LINE_ADDR_RE = re.compile(r"^/\* ([0-9A-F]{8}) ")

# Symbols whose definer isn't the first TU that uses them: name -> TU
# (checked against refs/dolsdk2001).
OVERRIDES = {
    "GXNtsc480IntDf": "dolphin/gx/GXFrameBuf.c",
    "GXMpal480IntDf": "dolphin/gx/GXFrameBuf.c",
    "GXPal528IntDf": "dolphin/gx/GXFrameBuf.c",
}

DATA_SECTIONS = (".rodata", ".data", ".bss", ".sdata", ".sbss", ".sdata2")


def parse_symbols():
    by_name = defaultdict(list)
    by_addr = {}
    for line in open(SYMBOLS, encoding="utf-8"):
        m = SYMBOL_RE.match(line)
        if not m or m[2] not in DATA_SECTIONS:
            continue
        size = SIZE_RE.search(line)
        sym = (m[1], m[2], int(m[3], 16), int(size[1], 16) if size else 0)
        by_name[m[1]].append(sym)
        by_addr[sym[2]] = sym
    return by_name, by_addr


def parse_splits():
    """Return ordered [(tu, {section: (start, end)})]."""
    tus = []
    for line in open(SPLITS, encoding="utf-8"):
        if line and not line[0].isspace() and line.rstrip().endswith(":"):
            name = line.rstrip()[:-1]
            if name != "Sections":
                tus.append((name, {}))
        elif tus:
            m = SPLIT_RE.match(line)
            if m:
                tus[-1][1][m[1]] = (int(m[2], 16), int(m[3], 16))
    return tus


def resolve(name, off, by_name, by_addr):
    name = name.strip('"')
    m = ADDR_SUFFIX_RE.search(name)
    if m and int(m[1], 16) in by_addr:
        sym = by_addr[int(m[1], 16)]
    elif name in by_name and len(by_name[name]) == 1:
        sym = by_name[name][0]
    else:
        return None
    return sym[0], sym[1], sym[2] + off, sym[3]


def write_splits(tus, proposals, prefixes):
    """Add data ranges to the TUs of splits.txt that start with one of the prefixes."""
    text = open(SPLITS, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in text else "\n"
    wanted = {
        name: proposals[i]
        for i, (name, _) in enumerate(tus)
        if name.startswith(tuple(prefixes)) and i in proposals
    }
    out, tu, have = [], None, set()

    def flush():
        # new sections go right after the TU's last line, before the blank line
        for sec in DATA_SECTIONS:
            if tu in wanted and sec in wanted[tu] and sec not in have:
                start, end = wanted[tu][sec]
                out.append(f"\t{sec:<11} start:0x{start:08X} end:0x{end:08X}")

    for line in text.split(nl):
        if line and not line[0].isspace() and line.endswith(":"):
            tu, have = line[:-1], set()
        elif not line.strip():
            flush()
            tu = None
        else:
            m = SPLIT_RE.match(line)
            if m:
                have.add(m[1])
        out.append(line)
    open(SPLITS, "w", encoding="utf-8", newline="").write(nl.join(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="", help="only TUs whose name starts with this")
    ap.add_argument("--gaps", action="store_true", help="list the symbols inside gaps")
    ap.add_argument("--write", nargs="+", metavar="PREFIX", help="add the proposals to splits.txt for TUs starting with these prefixes")
    args = ap.parse_args()

    by_name, by_addr = parse_symbols()
    tus = parse_splits()
    text = sorted((s[".text"], i) for i, (_, s) in enumerate(tus) if ".text" in s)

    def tu_of(addr):
        lo, hi = 0, len(text)
        while lo < hi:
            mid = (lo + hi) // 2
            if text[mid][0][1] <= addr:
                lo = mid + 1
            else:
                hi = mid
        if lo < len(text) and text[lo][0][0] <= addr < text[lo][0][1]:
            return text[lo][1]
        return None

    # refs[tu][section] = list of (name, addr, size)
    refs = defaultdict(lambda: defaultdict(dict))
    for path in ASM.rglob("*.s"):
        for line in open(path, encoding="utf-8", errors="replace"):
            m = LINE_ADDR_RE.match(line)
            if not m:
                continue
            tu = tu_of(int(m[1], 16))
            if tu is None:
                continue
            for r in REF_RE.finditer(line):
                res = resolve(r[1], int(r[2] or "0", 16), by_name, by_addr)
                if res:
                    name, sec, addr, size = res
                    refs[tu][sec][name] = (addr, size)

    LIB = ("dolphin/", "MSL_C", "Runtime", "TRK_", "musyx/")
    is_lib = [name.startswith(LIB) for name, _ in tus]
    tu_index = {name: i for i, (name, _) in enumerate(tus)}
    order = {i: n for n, (_, i) in enumerate(text)}

    # referrers[(sec, name)] = (addr, size, set of lib TUs that reference it)
    referrers = {}
    for tu, secs in refs.items():
        if not is_lib[tu]:
            continue
        for sec, syms in secs.items():
            for name, (addr, size) in syms.items():
                referrers.setdefault((sec, name), (addr, size, set()))[2].add(tu)

    proposals = {}  # tu index -> {section: (start, end)}
    for sec in DATA_SECTIONS:
        used = sorted((a, sz, tuset, n) for (s, n), (a, sz, tuset) in referrers.items() if s == sec)
        if not used:
            continue
        lo, hi = used[0][0], max(a + sz for a, sz, _, _ in used)
        # every symbol of the section inside the library region, in address order
        syms = sorted((v for v in by_addr.values() if v[1] == sec and lo <= v[2] < hi), key=lambda v: v[2])
        users = {a: tuset for a, _, tuset, _ in used}
        print(f"== {sec}  {lo:08X}-{hi:08X}")
        cur = None  # TU that owns the data so far
        owners = []  # (addr, end, tu)
        for name, _, addr, size in syms:
            forced = OVERRIDES.get(name)
            if forced:
                cand = tu_index[forced]
            else:
                cand = None
                tuset = users.get(addr)
                if tuset:
                    # first referrer at or after the current TU; failing that, stay on the current one
                    later = [t for t in tuset if cur is None or order[t] >= order[cur]]
                    cand = min(later, key=lambda t: order[t]) if later else None
            if cand is not None and (cur is None or order[cand] >= order[cur]):
                cur = cand
            elif cand is not None:
                print(f"  ORDER {name} {addr:08X}: wants {tus[cand][0]}, but already in {tus[cur][0]}")
            if cur is not None:
                owners.append((addr, addr + max(size, 1), cur))
        for addr, end, tu in owners:
            lo_, hi_ = proposals.setdefault(tu, {}).get(sec, (addr, end))
            proposals[tu][sec] = (min(lo_, addr), max(hi_, end))

        # Data between two ranges is pooled data the first TU reaches by offset (or padding):
        # make the ranges contiguous by extending each one to the start of the next.
        in_sec = sorted((t for t in proposals if sec in proposals[t]), key=lambda t: proposals[t][sec][0])
        for tu, nxt in zip(in_sec, in_sec[1:]):
            proposals[tu][sec] = (proposals[tu][sec][0], proposals[nxt][sec][0])
        prev = None
        for tu in in_sec:
            start, end = proposals[tu][sec]
            if not tus[tu][0].startswith(args.prefix):
                continue
            note = ""
            if prev and start < prev[1]:
                note = f"  OVERLAPS {prev[0]} (ends {prev[1]:08X})"
            print(f"{tus[tu][0]:50} {start:08X}-{end:08X}  {end - start:#x}{note}")
            prev = (tus[tu][0], end)

    if args.write:
        write_splits(tus, proposals, args.write)
    return proposals, tus


if __name__ == "__main__":
    main()
