#!/usr/bin/env python3
"""Rebuilds one or more units and prints how many asm lines each of their functions gets wrong, with symbol
names masked, and how many functions match. A function that isn't in our .o prints as "missing" and doesn't
count as a match. Run from wrbs-decomp.
  usage: score_unit.py <unit> [<unit>...]
"""
import difflib
import re
import subprocess
import sys

PY = "../venv/Scripts/python.exe"


def build(units):
    """Builds the units' .o files. Returns the ninja output on failure, None on success."""
    r = subprocess.run(
        ["../venv/Scripts/ninja.exe"] + ["build/GWRE01/src/%s.o" % u for u in units], capture_output=True, text=True
    )
    return r.stdout[-3000:] if r.returncode else None


def functions(unit):
    return re.findall(r"^\.fn (\S+),", open("build/GWRE01/asm/%s.s" % unit).read(), re.M)


def wrong_lines(unit, fn):
    """How many asm lines of fn differ from the original, with symbol names masked. None if fn isn't in our .o."""
    r = subprocess.run([PY, "tools/func_diff.py", unit, fn, "--no-build"], capture_output=True, text=True)
    if r.returncode:
        return None
    out = re.sub(r'("[^"]*"|[\w.$]+)(@ha|@l|@sda21)', r"SYM\2", r.stdout)
    # A changed line that is the same after masking is no difference.
    ls = out.splitlines()
    minus = [l[1:] for l in ls if l.startswith("-") and not l.startswith("---")]
    plus = [l[1:] for l in ls if l.startswith("+") and not l.startswith("+++")]
    wrong = 0
    for tag, a, b, c, d in difflib.SequenceMatcher(None, minus, plus, autojunk=False).get_opcodes():
        if tag != "equal":
            wrong += max(b - a, d - c)
    return wrong


def main():
    units = sys.argv[1:]
    if not units:
        sys.exit(__doc__)
    err = build(units)
    if err:
        print(err)
        sys.exit(1)
    for u in units:
        fns = functions(u)
        total = 0
        matched = 0
        missing = 0
        for fn in fns:
            wrong = wrong_lines(u, fn)
            if wrong is None:
                missing += 1
                print("%-40s missing" % fn)
                continue
            total += wrong
            matched += wrong == 0
            print("%-40s %d" % (fn, wrong))
        print(u, "total", total, "matched", matched, "of", len(fns), "missing", missing)


if __name__ == "__main__":
    main()
