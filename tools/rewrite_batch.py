#!/usr/bin/env python3
"""Runs rewrite_search.py on every near-miss function of some units and lists the ones a rewrite improves.

usage: rewrite_batch.py [--min N] [--max N] [<unit>...]

Without units it takes every game unit marked NonMatching or Equivalent in configure.py (not wrMain, whose data isn't split).
It scores them with score_unit.py, then searches each function with between --min and --max wrong lines (default
1 to 40), smallest first. The full output of each search goes to build/rewrite_batch.txt, and stdout gets one
block per improved function with its candidates, leaving out those marked STRUCTURE WORSE.
Each search's candidates stay in build/rewrite/<function>.json, so `rewrite_search.py <unit> <function> --apply
<id>` works afterwards, until that unit's source changes.
"""
import argparse
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable


def nonmatching_game_units():
    text = open(os.path.join(ROOT, "configure.py"), encoding="utf-8").read()
    units = re.findall(r'Object\((?:NonMatching|Equivalent), "([A-Za-z0-9_]+)\.c"\)', text)
    return [u for u in units if u != "wrMain"]


def score(units):
    r = subprocess.run([PY, "tools/score_unit.py"] + units, cwd=ROOT, capture_output=True, text=True)
    out, funcs = r.stdout + r.stderr, []
    pending = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "total":
            funcs += [(parts[0], fn, n) for fn, n in pending]
            pending = []
        elif len(parts) == 2 and parts[1].isdigit():
            pending.append((parts[0], int(parts[1])))
    return funcs


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("units", nargs="*")
    ap.add_argument("--min", type=int, default=1)
    ap.add_argument("--max", type=int, default=40)
    args = ap.parse_args()
    units = args.units or nonmatching_game_units()
    funcs = sorted((f for f in score(units) if args.min <= f[2] <= args.max), key=lambda f: f[2])
    print("%d functions with %d to %d wrong lines" % (len(funcs), args.min, args.max), flush=True)
    log = open(os.path.join(ROOT, "build", "rewrite_batch.txt"), "w", encoding="utf-8")
    for unit, fn, n in funcs:
        r = subprocess.run([PY, "tools/rewrite_search.py", unit, fn, "--show-diffs", "0"], cwd=ROOT,
                           capture_output=True, text=True)
        out = r.stdout + r.stderr
        log.write("===== %s %s %d\n%s\n" % (unit, fn, n, out))
        log.flush()
        better = [l for l in out.splitlines() if re.match(r"\s+#\d+\s+score", l) and "STRUCTURE WORSE" not in l]
        if better:
            print("%s %s (%d):" % (unit, fn, n))
            for l in better[:3]:
                print("  " + l.strip()[:200])
            sys.stdout.flush()


if __name__ == "__main__":
    main()
