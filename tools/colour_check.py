#!/usr/bin/env python3
"""Checks whether the original's registers are a possible colouring of OUR interference graph.

usage:
  colour_check.py <unit> <function>

For a function whose instructions match and whose registers don't (asm_equiv.py: EQUIVALENT), the usual question is
whether the values are only numbered in another order, or the graph itself differs (a value that lives longer, two
values that are one, a value that is two). mwcc_explain.py's searches assume the first; this tool tests it.
`Coloring_SelectColors` gives each value the lowest-numbered free register of those available, so with the
original's registers written on our graph:

- an edge between two values that hold the same register in the original can't be: the original has no such edge
  (in ours one of the two lives longer, or they overlap where the original's don't);
- a value in register N, with a lower volatile register that none of its neighbours holds in the original, can't
  be either: the original has a neighbour there that ours lacks (its value lives longer, or starts earlier, e.g. as
  one variable written twice, `y = a; y += b;`, where ours writes `y = a + b` or keeps the first part in a temp).

No contradiction means that the graph can be the original's and only the numbering is left (which values are named
locals, later webs, IR temps or codegen temps, and in which order they were made). A contradiction names the values
to look at, and no renumbering, declaration order or statement order that keeps the graph can match.
Seen here: WaveLinearizeTexData's `y = tile / (width / 8); y = pixel / 8 + y * 4;` had 5 contradictions on the y of
three copies of the unrolled loop (their `pixel / 8` lives beside the column's product in the original), and of 331
spellings with the same instructions only `y = pixel / 8; y += ...` had none; the match followed from there.

The check is sound only for the values that pair with the original's (mwcc_explain.py's pairing through the
instructions): a neighbour that has no pair is counted as a possible holder of the lower register and reported as
"unpaired neighbours" instead of a contradiction.
Only the first-claimed registers are checked (the volatile ones, r0 and r3-r12, f0-f13): for a callee-saved
register the claim order would have to be known.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mwcc_explain  # noqa: E402


def contradictions(g, target, defs, lines, cls):
    tg = {v: r for v, r in target.items() if v in g.nodes}
    first = [r for r in range(32) if g.mask >> r & 1]   # available before any callee-saved register is claimed
    out = []

    def name(v):
        d = defs.get((cls, v))
        ln = lines.get((cls, v))
        return f"{cls}{v} [{g.nodes[v][0]}]" + (f" `{d}`" if d else "") + (f" line {ln}" if ln else "")

    for v, c in sorted(tg.items()):
        nb = g.nodes[v][3]
        for u in nb:
            if u in tg and tg[u] == c and u > v:
                out.append(f"edge between two values in {cls}{c} in the original: {name(v)} and {name(u)}")
            elif u < 32 and u == c:
                out.append(f"{name(v)} is in {cls}{c} in the original, which our graph says is taken beside it")
        unpaired = sum(1 for u in nb if u >= 32 and u in g.nodes and u not in tg)
        for r in first:
            if c in first and r >= c:
                break
            if not any((u in tg and tg[u] == r) or u == r for u in nb):
                if unpaired:
                    out.append(f"(unpaired neighbours: {unpaired}) {name(v)} is in {cls}{c} in the original, "
                               f"and no paired neighbour holds {cls}{r}")
                else:
                    out.append(f"{name(v)} is in {cls}{c} in the original, but no neighbour of ours holds {cls}{r}: "
                               f"the original has a value beside it that ours lacks")
    return out, len(tg)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    unit, fn = sys.argv[1], sys.argv[2]
    got = {}

    def grab(cls_name, graphs, target, edits, defs, def_lines):
        got[cls_name] = (graphs, target, defs, def_lines)

    mwcc_explain.replay_edits = grab
    for cls in ("r", "f"):
        sys.argv = ["mwcc_explain.py", unit, fn, "--replay", f"degree {cls}32 +0"]
        stdout = sys.stdout
        sys.stdout = open(os.devnull, "w")
        try:
            mwcc_explain.main()
        except SystemExit:
            pass
        finally:
            sys.stdout.close()
            sys.stdout = stdout
    if not got:
        print(f"{fn}: no register differs (or the structure does: run mwcc_explain.py)")
        return
    for cls, (graphs, target, defs, lines) in sorted(got.items()):
        g = graphs[-1]
        out, n = contradictions(g, target, defs, lines, cls)
        hard = [o for o in out if not o.startswith("(unpaired")]
        print(f"{fn} ({cls}): {n} values paired with the original's, {len(hard)} contradictions"
              + (f", {len(out) - len(hard)} unsure" if len(out) != len(hard) else "")
              + (": the graph can be the original's, the numbering is what differs" if not out else ""))
        for o in out:
            print("  " + o)


if __name__ == "__main__":
    main()
