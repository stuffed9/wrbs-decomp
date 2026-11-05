#!/usr/bin/env python3
# Rebuilds one or more units and prints how many asm lines each of their functions gets wrong, with symbol
# names masked, and how many functions match. Run from wrbs-decomp.
#   usage: score_unit.py <unit> [<unit>...]
import difflib
import re
import subprocess
import sys

PY = "../venv/Scripts/python.exe"
units = sys.argv[1:]
if not units:
    sys.exit("usage: score_unit.py <unit> [<unit>...]")
r = subprocess.run(
    ["../venv/Scripts/ninja.exe"] + ["build/GWRE01/src/%s.o" % u for u in units], capture_output=True, text=True
)
if r.returncode:
    print(r.stdout[-3000:])
    sys.exit(1)
for u in units:
    fns = re.findall(r"^\.fn (\S+),", open("build/GWRE01/asm/%s.s" % u).read(), re.M)
    total = 0
    matched = 0
    for fn in fns:
        out = subprocess.run([PY, "tools/func_diff.py", u, fn], capture_output=True, text=True).stdout
        out = re.sub(r'("[^"]*"|[\w.$]+)(@ha|@l|@sda21)', r"SYM\2", out)
        # A changed line that is the same after masking is no difference.
        ls = out.splitlines()
        minus = [l[1:] for l in ls if l.startswith("-") and not l.startswith("---")]
        plus = [l[1:] for l in ls if l.startswith("+") and not l.startswith("+++")]
        wrong = 0
        for tag, a, b, c, d in difflib.SequenceMatcher(None, minus, plus, autojunk=False).get_opcodes():
            if tag != "equal":
                wrong += max(b - a, d - c)
        total += wrong
        matched += wrong == 0
        print("%-40s %d" % (fn, wrong))
    print(u, "total", total, "matched", matched, "of", len(fns))
