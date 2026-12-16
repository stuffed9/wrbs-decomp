#!/usr/bin/env python3
"""Lists the near-miss functions of many units at once, and what kind of difference each one has.

usage: near_misses.py [--max N] [--kind K] [--no-build] [<unit>...]

Without units it takes every game unit marked NonMatching or Equivalent in configure.py (an Equivalent unit is
linked only in --non-matching builds, so it can still hold functions that don't match).
It builds them with one ninja call, disassembles each .o once, and diffs every function in-process (much faster
than score_unit.py, which starts func_diff.py per function).
For each function with 1 to --max wrong lines (symbol names masked, default 40), it prints the count and a kind:

  regs     only register numbers differ (see docs/matching/register-allocation.md)
  frame    only r1 offsets and the frame size differ (see docs/matching/stack-frame.md and stack-layout.md)
  regs+fr  only registers and the frame differ
  struct   instructions or operands differ; the number after it counts the lines still wrong with registers
           and r1 offsets masked, which is what to fix first

In a function with a `bctr`, label lines and label names are ignored (see func_diff_nolabels.py), so a jump table
in a unit whose .data isn't split doesn't count; such a function can score 0 here and still differ in score_unit.py.
Functions missing from our .o are listed at the end with their size, then the units with 3 or fewer functions
left (candidates to finish and link; their data may still differ, see check_unit_data.py).
`--kind struct` (or regs, frame, regs+fr) keeps one kind; the full table also goes to build/near_misses.md.
Run from wrbs-decomp.
"""
import argparse
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from func_diff import BUILD, mask, read_function, wrong_lines  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = re.compile(r"\b([rf])\d+\b")
R1OFF = re.compile(r"-?0x[0-9a-fA-F]+\(r1\)|-?\d+\(r1\)")
FRAME = re.compile(r"^(stwu r1, |addi r1, r1, )\S+")


def nonmatching_game_units():
    text = open(os.path.join(ROOT, "configure.py"), encoding="utf-8").read()
    return re.findall(r'Object\((?:NonMatching|Equivalent), "([A-Za-z0-9_]+)\.c"\)', text)


def fn_sizes(asm):
    """Function name -> size in bytes, from the `.fn` and `/* address` lines of a dtk .s file."""
    sizes, cur, first, last = {}, None, None, None
    for line in open(asm):
        m = re.match(r"\.fn (\S+),", line)
        if m:
            cur, first, last = m.group(1), None, None
            continue
        if cur is None:
            continue
        if line.startswith(".endfn"):
            sizes[cur] = (last - first + 4) if first is not None else 0
            cur = None
            continue
        m = re.match(r"/\* ([0-9A-F]{8}) ", line)
        if m:
            a = int(m.group(1), 16)
            first = a if first is None else first
            last = a
    return sizes


def strip_frame(lines):
    return [FRAME.sub(r"\1F", R1OFF.sub("N(r1)", l)) for l in lines]


def strip_regs(lines):
    return [REG.sub(r"\1", l) for l in lines]


def strip_labels(lines):
    """Like func_diff_nolabels.py: without .data split, the original has no labels for jump table targets."""
    return [re.sub(r"\bL\d+\b", "L", l) for l in lines if not re.match(r"L\d+:", l)]


def classify(orig, ours):
    o, u = mask(orig), mask(ours)
    if any(l.startswith("bctr") for l in o):
        o, u = strip_labels(o), strip_labels(u)
    n = wrong_lines(o, u)
    if n == 0:
        return 0, "match", 0
    regs = wrong_lines(strip_regs(o), strip_regs(u)) == 0
    frame = wrong_lines(strip_frame(o), strip_frame(u)) == 0
    both = wrong_lines(strip_frame(strip_regs(o)), strip_frame(strip_regs(u)))
    if regs:
        return n, "regs", 0
    if frame:
        return n, "frame", 0
    if both == 0:
        return n, "regs+fr", 0
    return n, "struct", both


def build_units(units):
    """Builds the .o of each unit with one ninja call; exits with the compiler's output on an error."""
    ninja = os.path.join(os.path.dirname(sys.executable), "ninja.exe")
    objs = ["build/GWRE01/src/%s.o" % u for u in units]
    r = subprocess.run([ninja if os.path.exists(ninja) else "ninja"] + objs, capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        sys.exit((r.stdout + r.stderr)[-3000:])


def scan(units, build=True):
    """Yields (unit, function, wrong lines, kind, left, size) for every function of the original in these units.

    kind is match, regs, frame, regs+fr, struct (left = lines still wrong with registers and r1 offsets masked)
    or missing (not in our .o; wrong lines = 0). Also used by decomp_queue.py.
    """
    if build:
        build_units(units)
    dtk = os.path.join(ROOT, "build", "tools", "dtk.exe")
    os.makedirs(os.path.join(ROOT, BUILD, "func_diff"), exist_ok=True)
    for unit in units:
        orig_s = os.path.join(ROOT, BUILD, "asm", unit + ".s")
        ours_s = os.path.join(ROOT, BUILD, "func_diff", unit + ".s")
        if not os.path.exists(orig_s):
            print("no original asm for", unit, file=sys.stderr)
            continue
        r = subprocess.run([dtk, "elf", "disasm", os.path.join(ROOT, BUILD, "src", unit + ".o"), ours_s],
                           capture_output=True, text=True)
        if r.returncode:
            print("dtk could not read", unit, file=sys.stderr)
            continue
        ours_sizes = fn_sizes(ours_s)
        for fn, size in fn_sizes(orig_s).items():
            if fn not in ours_sizes:
                yield unit, fn, 0, "missing", 0, size
                continue
            n, kind, left = classify(read_function(orig_s, fn), read_function(ours_s, fn))
            yield unit, fn, n, kind, left, size


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("units", nargs="*")
    ap.add_argument("--max", type=int, default=40)
    ap.add_argument("--kind")
    ap.add_argument("--no-build", action="store_true")
    args = ap.parse_args()
    os.chdir(ROOT)
    units = args.units or nonmatching_game_units()
    rows, missing, matched, total = [], [], 0, 0
    per_unit = {unit: [] for unit in units}
    for unit, fn, n, kind, left, size in scan(units, build=not args.no_build):
        total += 1
        if kind == "missing":
            missing.append((size, unit, fn))
            per_unit[unit].append("%s (missing)" % fn)
            continue
        if n == 0:
            matched += 1
            continue
        per_unit[unit].append("%s (%d %s)" % (fn, n, kind))
        if n <= args.max:
            rows.append((n, kind, left, size, unit, fn))
    rows.sort(key=lambda x: (x[2] if x[1] == "struct" else 0, x[0], x[3]))
    out = ["%d of %d functions match, %d missing, %d with 1 to %d wrong lines"
           % (matched, total, len(missing), len(rows), args.max), "",
           "| wrong | kind | left | size | unit | function |", "|---:|---|---:|---:|---|---|"]
    out += ["| %d | %s | %s | 0x%X | %s | %s |" % (n, k, l if k == "struct" else "", s, u, f)
            for n, k, l, s, u, f in rows]
    out += ["", "Missing:", ""] + ["- 0x%X %s %s" % m for m in sorted(missing)]
    close = sorted((len(v), u, v) for u, v in per_unit.items() if len(v) <= 3)
    out += ["", "Units with 3 or fewer functions left:", ""]
    out += ["- %s: %s" % (u, ", ".join(v) if v else "every function matches") for _, u, v in close]
    open(os.path.join(BUILD.split(os.sep)[0], "near_misses.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(out[0])
    for n, k, l, s, u, f in rows:
        if args.kind and k != args.kind:
            continue
        print("%4d  %-7s %4s  %6s  %-22s %s" % (n, k, l if k == "struct" else "", "0x%X" % s, u, f))
    if not args.kind:
        print("missing:", ", ".join("%s (0x%X)" % (f, s) for s, u, f in sorted(missing)))
        print("units with 3 or fewer functions left:")
        for _, u, v in close:
            print("  %-22s %s" % (u, ", ".join(v) if v else "every function matches"))


if __name__ == "__main__":
    main()
