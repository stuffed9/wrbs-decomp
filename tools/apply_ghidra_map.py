#!/usr/bin/env python3
"""Apply names from a Ghidra-exported Dolphin-format .map onto dtk's symbols.txt.

The Dolphin map format ("addr size vaddr align name<TAB>Global") carries no
translation-unit info, so it can't be fed to dtk's `map:` config key. Instead,
this script renames symbols at the same address, keeping dtk's own
section/size/type analysis. Names dtk found itself (SDK/runtime signatures,
@etb/@eti) are kept; they are the ones with a `scope:` attribute. Re-running it
after renaming things in Ghidra picks up the new names.

Usage:
    python tools/apply_ghidra_map.py GWRE01.map config/GWRE01/symbols.txt [--write]
"""

import argparse
import re
from collections import Counter

IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
# Names Ghidra generates by itself; these carry no information.
GHIDRA_AUTO_RE = re.compile(
    r"^(FUN|DAT|PTR|LAB|caseD|switchD|switchdataD|s|u|BYTE|WORD|DWORD|"
    r"FLOAT|DOUBLE|UNK|thunk_FUN)_|^switchD$|^[iu]2fmagic$"
)
DTK_AUTO_RE = re.compile(r"^(fn|lbl)_[0-9A-Fa-f]{8}$")
SYMBOL_RE = re.compile(r"^(?P<name>\S+) = (?P<section>[^:]+):0x(?P<addr>[0-9A-Fa-f]+);(?P<rest>.*)$")


def parse_map(path):
    names = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        parts = line.split()
        if len(parts) < 6 or not re.fullmatch(r"[0-9a-fA-F]{8}", parts[0]):
            continue
        addr = int(parts[2], 16)
        name = " ".join(parts[4:-1])
        names.setdefault(addr, []).append(name)
    return names


def is_useful(name, addr, is_function):
    if not IDENT_RE.match(name) or GHIDRA_AUTO_RE.search(name):
        return False
    # Data auto-named after its Ghidra type, e.g. AnimalBuoy_806xxxxx.
    # Functions keep the suffix (we use it to mark uncertain names).
    if not is_function and name.lower().endswith(f"_{addr:08x}"):
        return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("map")
    ap.add_argument("symbols")
    ap.add_argument("--write", action="store_true", help="overwrite symbols.txt")
    args = ap.parse_args()

    map_names = parse_map(args.map)
    lines = open(args.symbols, encoding="utf-8").read().splitlines()

    taken = Counter()
    parsed = []
    for line in lines:
        m = SYMBOL_RE.match(line)
        parsed.append(m)
        if m:
            taken[m["name"]] += 1

    stats = Counter()
    conflicts = []
    out = []
    for line, m in zip(lines, parsed):
        if not m:
            out.append(line)
            continue
        addr = int(m["addr"], 16)
        is_function = "type:function" in m["rest"]
        candidates = [n for n in map_names.get(addr, []) if is_useful(n, addr, is_function)]
        if not candidates:
            out.append(line)
            continue
        new = candidates[0]
        old = m["name"]
        if old == new:
            stats["already same"] += 1
        elif old.startswith("@") or "scope:" in m["rest"]:
            stats["kept dtk name"] += 1
            conflicts.append(f"{addr:08X}: dtk={old} ghidra={new}")
        else:
            if taken[new]:
                new = f"{new}_{addr:08x}" if not new.endswith(f"_{addr:08x}") else new
            if new == old:
                stats["already same"] += 1
                out.append(line)
                continue
            if taken[new]:
                stats["skipped duplicate"] += 1
                out.append(line)
                continue
            taken[old] -= 1
            taken[new] += 1
            kind = "renamed" if DTK_AUTO_RE.match(old) else "updated"
            stats[f"{kind} {'function' if is_function else 'data/label'}"] += 1
            line = f"{new} = {m['section']}:0x{m['addr']};{m['rest']}"
        out.append(line)

    known = {int(m["addr"], 16) for m in parsed if m}
    missing = [
        (a, n) for a, ns in map_names.items() for n in ns[:1]
        if a not in known and 0x80000000 <= a < 0x81800000 and is_useful(n, a, True)
    ]

    for k, v in sorted(stats.items()):
        print(f"{k}: {v}")
    print(f"useful map names with no dtk symbol at that address: {len(missing)}")
    print("\nName conflicts (dtk name kept):")
    for c in conflicts:
        print("  " + c)

    if args.write:
        with open(args.symbols, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
        print(f"\nWrote {args.symbols}")
    else:
        print("\nDry run; pass --write to update symbols.txt")


if __name__ == "__main__":
    main()
