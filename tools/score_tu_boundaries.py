#!/usr/bin/env python3
"""Score the possible TU boundaries from find_tu_boundaries.py.

Functions in one TU call each other and share globals much more than they touch
neighbouring TUs. For each possible boundary this counts:

  cross  local links that cross it: calls between functions, and pairs of
         functions using the same global, at most --local bytes apart. A TU
         boundary has few; the middle of a TU has many. Game-wide globals
         (used farther apart than --wide bytes, or by library code) don't
         count: they say nothing about TUs.
  inv    order inversions of globals used only near the boundary. Globals are
         laid out in link order like the code, so a global used just before a
         boundary should sit below one used just after it (same section). A
         real boundary has 0; a global used on both sides isn't counted, nor is
         one whose neighbours in memory are used elsewhere in the code (it's
         defined in another TU), nor one library code uses. Some noise is
         left: a TU borrowing its neighbour's global looks like an inversion.

Boundaries proven by a file name string are marked with the file name.

Reads dtk's disassembly (build/GWRE01/asm), so run `ninja` first.

Usage:
    python tools/score_tu_boundaries.py [--start 0x80011960] [--end 0x80038358]
        [--local 0x4000] [--all | --max-cross 5]

Known boundaries score cross 2-5 and inv 0-1, while most possible boundaries
score around 10-20, so `--max-cross 5` gives a short list of likely TU starts.
"""

import argparse
from bisect import bisect_left

from find_tu_boundaries import (
    ANCHORS,
    drop_cross_tu_refs,
    is_private,
    load_symbols,
    parse_functions,
    possible_boundaries,
    private_refs,
)

DATA_SECTIONS = (".data", ".sdata", ".bss", ".sbss", ".rodata", ".sdata2")


def links(funcs, symbols, local, wide, library_refs):
    """Local links as (index a, index b), a < b."""
    index = {name: i for i, (name, _, _) in enumerate(funcs)}
    addrs = [a for _, a, _ in funcs]
    out = []
    users = {}
    for i, (_, addr, refs) in enumerate(funcs):
        for s in refs:
            if s in index:
                j = index[s]
                if j != i and abs(addrs[j] - addr) <= local:
                    out.append((min(i, j), max(i, j)))
            elif symbols[s]["section"] in DATA_SECTIONS and not is_private(s, symbols[s]):
                users.setdefault(s, []).append(i)
    # A global links each of its users to the next one, if close enough; this
    # keeps a widely used global from linking everything to everything.
    for s, us in users.items():
        if addrs[us[-1]] - addrs[us[0]] > wide or s in library_refs:
            continue
        for a, b in zip(us, us[1:]):
            if addrs[b] - addrs[a] <= local:
                out.append((a, b))
    return out, users


def owned_globals(funcs, symbols, library_refs):
    """Users of each non-private game global, without users far from where its
    neighbours in memory are used (references into another TU's data).
    Globals library code uses (MSL's NaN for inlined sqrt...) are left out."""
    data = [
        (n, a, {
            s for s in refs
            if symbols[s]["section"] in DATA_SECTIONS
            and not is_private(s, symbols[s])
            and s not in library_refs
        })
        for n, a, refs in funcs
    ]
    drop_cross_tu_refs(data, symbols)
    users = {}
    for i, (_, _, refs) in enumerate(data):
        for s in refs:
            users.setdefault(s, []).append(i)
    return users


def inversions(funcs, symbols, users, k, local):
    """Pairs of globals (used only before k, used only after k) in the wrong order."""
    addrs = [a for _, a, _ in funcs]
    cut = addrs[k]
    before, after = {}, {}
    for s, us in users.items():
        lo, hi = addrs[us[0]], addrs[us[-1]]
        section = symbols[s]["section"]
        if us[-1] < k and lo >= cut - local:
            before.setdefault(section, []).append(symbols[s]["addr"])
        elif us[0] >= k and hi < cut + local:
            after.setdefault(section, []).append(symbols[s]["addr"])
    count = 0
    for section, b in before.items():
        a = sorted(after.get(section, []))
        count += sum(bisect_left(a, x) for x in b)  # after-globals below x
    return count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=lambda s: int(s, 0), default=0x80006720)
    ap.add_argument("--end", type=lambda s: int(s, 0), default=0x801080D8)
    ap.add_argument("--local", type=lambda s: int(s, 0), default=0x4000,
                    help="max distance in bytes for a link to count")
    ap.add_argument("--wide", type=lambda s: int(s, 0), default=0x20000,
                    help="globals whose users are farther apart than this don't link")
    ap.add_argument("--all", action="store_true", help="also list functions that can't start a TU")
    ap.add_argument("--max-cross", type=int, help="only list boundaries with at most this many crossings")
    args = ap.parse_args()

    symbols = load_symbols()
    # Boundaries are computed over all game code so the range edges are right.
    all_funcs = parse_functions(0x80006720, 0x801080D8, symbols)
    private = private_refs(all_funcs, symbols)
    drop_cross_tu_refs(private, symbols)
    possible = possible_boundaries(private, symbols)

    library_refs = set().union(*(refs for _, _, refs in parse_functions(0x801080D8, 0x80200000, symbols)))
    lnks, _ = links(all_funcs, symbols, args.local, args.wide, library_refs)
    owned = owned_globals(all_funcs, symbols, library_refs)
    n = len(all_funcs)
    # cross[k] = links (a, b) with a < k <= b, via a difference array.
    diff = [0] * (n + 1)
    for a, b in lnks:
        diff[a + 1] += 1
        diff[b + 1] -= 1
    cross, running = [], 0
    for k in range(n):
        running += diff[k]
        cross.append(running)

    shown = [k for k, (_, addr, _) in enumerate(all_funcs) if args.start <= addr < args.end]
    scale = max([cross[k] for k in shown if possible[k]] + [1])
    print("# b = a TU may start here; cross = local links crossing; inv = global order inversions")
    print(f"# {'':1} {'addr':8} {'cross':>5} {'inv':>3}")
    for k in shown:
        name, addr, _ = all_funcs[k]
        anchor = f"  [{ANCHORS[name]}]" if name in ANCHORS else ""
        if k and possible[k] and (args.max_cross is None or cross[k] <= args.max_cross):
            inv = inversions(all_funcs, symbols, owned, k, args.local)
            bar = "#" * round(20 * cross[k] / scale)
            print(f"b {addr:08X} {cross[k]:5} {inv:3} {bar:20} {name}{anchor}")
        elif args.all and args.max_cross is None:
            print(f"  {addr:08X} {'':5} {'':3} {'':20} {name}{anchor}")


if __name__ == "__main__":
    main()
