#!/usr/bin/env python3
"""Propose data section splits for game TUs that have a .text split but no data ranges yet.

Like propose_sdk_data_splits.py, but for the gaps between ranges that splits.txt already has.
Data is laid out in the same order as .text, so for each section:
  - the existing ranges are fixed,
  - the symbols in a gap between two fixed ranges go to the TUs that lack the section and lie
    between the two owners in text order,
  - each symbol goes to the first TU at or after the current one that references it (from
    build/GWRE01/asm); unreferenced data goes to the current TU.
Ranges are made contiguous (each one is extended to the start of the next).
Review the output: pooled data reached by offset and padding is guessed, not known.

The output is a hint only, don't --write it unchecked.
Known failures (found on wrMain):
  - .sbss/.bss globals are in reverse declaration order with statics first, so a symbol used only
    by a later TU can sit below a TU's own globals, and that TU gets no range (wrMain got no .sbss).
  - globals defined in one TU but first used by a later one (PadStatus) cut the range short.
  - some ranges are plainly wrong (wrEffects .bss of 2 MB, waveDraw .rodata of 0x19fd8).
The .data ranges that follow pooled-base evidence, and the first .sdata/.sdata2 ranges, looked right.
Confirm a range by defining the TU's globals in C and running check_unit_data.py.

Usage:
    python tools/propose_game_data_splits.py [--tu NAME ...] [--write]
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import propose_sdk_data_splits as base  # noqa: E402

DATA_SECTIONS = base.DATA_SECTIONS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tu", nargs="*", default=[], help="only print/write these TUs")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    by_name, by_addr = base.parse_symbols()
    tus = base.parse_splits()
    text = sorted((s[".text"][0], i) for i, (_, s) in enumerate(tus) if ".text" in s)
    order = {i: n for n, (_, i) in enumerate(text)}

    def tu_of(addr):
        for (start, i) in reversed(text):
            if start <= addr:
                s, e = tus[i][1][".text"]
                return i if addr < e else None
        return None

    refs = defaultdict(lambda: defaultdict(dict))  # tu -> sec -> name -> (addr, size)
    for path in base.ASM.rglob("*.s"):
        for line in open(path, encoding="utf-8", errors="replace"):
            m = base.LINE_ADDR_RE.match(line)
            if not m:
                continue
            tu = tu_of(int(m[1], 16))
            if tu is None:
                continue
            for r in base.REF_RE.finditer(line):
                res = base.resolve(r[1], int(r[2] or "0", 16), by_name, by_addr)
                if res:
                    name, sec, addr, size = res
                    refs[tu][sec][name] = (addr, size)

    users = defaultdict(lambda: defaultdict(set))  # sec -> addr -> tus
    for tu, secs in refs.items():
        for sec, syms in secs.items():
            for name, (addr, size) in syms.items():
                users[sec][addr].add(tu)

    proposals = defaultdict(dict)
    for sec in DATA_SECTIONS:
        fixed = sorted(
            (s[sec][0], s[sec][1], i) for i, (_, s) in enumerate(tus) if sec in s and i in order
        )
        if not fixed:
            continue
        syms = sorted((v for v in by_addr.values() if v[1] == sec), key=lambda v: v[2])
        # gaps: before the first range, between ranges, after the last one
        bounds = [(None, fixed[0][0], None, fixed[0][2])]
        for a, b in zip(fixed, fixed[1:]):
            bounds.append((a[1], b[0], a[2], b[2]))
        for gap_lo, gap_hi, prev_tu, next_tu in bounds:
            if gap_lo is not None and gap_lo >= gap_hi:
                continue
            lo_order = order[prev_tu] + 1 if prev_tu is not None else 0
            hi_order = order[next_tu]
            cands = [i for i, _ in sorted(((i, order[i]) for i in order if lo_order <= order[i] < hi_order), key=lambda x: x[1])]
            cands = [i for i in cands if sec not in tus[i][1]]
            if not cands:
                continue
            in_gap = [v for v in syms if (gap_lo is None or v[2] >= gap_lo) and v[2] < gap_hi]
            if not in_gap:
                continue
            cur = cands[0]
            owners = []
            for name, _, addr, size in in_gap:
                tuset = [t for t in users[sec].get(addr, ()) if t in cands and order[t] >= order[cur]]
                if tuset:
                    cur = min(tuset, key=lambda t: order[t])
                owners.append((addr, addr + max(size, 1), cur))
            for addr, end, tu in owners:
                lo_, hi_ = proposals[tu].get(sec, (addr, end))
                proposals[tu][sec] = (min(lo_, addr), max(hi_, end))
            # make contiguous inside the gap
            mine = sorted((t for t in cands if sec in proposals[t]), key=lambda t: proposals[t][sec][0])
            for t, n in zip(mine, mine[1:]):
                proposals[t][sec] = (proposals[t][sec][0], proposals[n][sec][0])
            if mine:
                first, last = mine[0], mine[-1]
                if gap_lo is not None:
                    proposals[first][sec] = (gap_lo, proposals[first][sec][1])
                proposals[last][sec] = (proposals[last][sec][0], gap_hi)

    for i in sorted(proposals, key=lambda i: order[i]):
        name = tus[i][0]
        if args.tu and name not in args.tu:
            continue
        print(name)
        for sec in DATA_SECTIONS:
            if sec in proposals[i]:
                s, e = proposals[i][sec]
                print(f"\t{sec:<11} start:0x{s:08X} end:0x{e:08X}  ({e - s:#x})")

    if args.write:
        wanted = {i: p for i, p in proposals.items() if not args.tu or tus[i][0] in args.tu}
        base.write_splits(tus, {i: p for i, p in wanted.items()}, [tus[i][0] for i in wanted])


if __name__ == "__main__":
    main()
