#!/usr/bin/env python3
"""Finds operands that come from another instruction in ours than in the original, in a function whose only
differences are registers (func_diff.py --mask lines up instruction for instruction).

A register-only diff can hide a real difference: `fmuls f2, f3, f2` is the same text in both, but in ours f3 can
hold the load and f2 the difference, and in the original the reverse (the operands of a commutative operation in
the other order, see compiler-facts.md). This pairs the two listings line by line and, for each instruction, names
the instruction that defined each register it reads, in both; it prints the instructions where they differ:
`swapped` when the same two definitions are read in the other order (a commutative operation: the source's
operand order or a local, see "The operands of a `*` or `+`" in docs/matching/compiler-facts.md), `other` when an
operand comes from another definition.

A label doesn't reset the definitions (the fall-through path is assumed), and a `bl` defines the volatile registers.

usage: operand_flow.py <unit> <function> [--no-build]
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import func_diff  # noqa: E402
from mwcc_sched import defs_uses  # noqa: E402

VOLATILE = ["r%d" % i for i in range(0, 13)] + ["f%d" % i for i in range(0, 14)] + ["cr0", "cr1", "cr5", "cr6",
                                                                                    "cr7"]
COMMUTATIVE = {"fadds", "fadd", "fmuls", "fmul", "add", "mullw", "and", "or", "xor"}


def sources(lines):
    """For each line, the index of the line that defined each register it reads ('in' for a value from before)."""
    last = {}
    out = []
    for i, line in enumerate(lines):
        if line.endswith(":"):
            out.append(())
            continue
        mnem = line.split(" ", 1)[0]
        d, u = defs_uses(line)
        out.append(tuple(last.get(r, "in " + r) for r in u))
        if mnem == "bl":
            for r in VOLATILE:
                last[r] = i
        for r in d:
            last[r] = i
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    unit, fn = args
    if "--no-build" not in sys.argv:
        func_diff.build(unit)
    ours_s = os.path.join(func_diff.BUILD, "func_diff", unit + ".s")
    os.makedirs(os.path.dirname(ours_s), exist_ok=True)
    dtk = os.path.abspath(os.path.join("build", "tools", "dtk.exe"))
    r = subprocess.run([dtk, "elf", "disasm", os.path.join(func_diff.BUILD, "src", unit + ".o"), ours_s],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    orig = func_diff.read_function(os.path.join(func_diff.BUILD, "asm", unit + ".s"), fn)
    ours = func_diff.read_function(ours_s, fn)
    mo, mu = func_diff.mask(orig), func_diff.mask(ours)
    strip = re.compile(r"\b[rf]\d+\b")
    if len(orig) != len(ours) or any(strip.sub("R", a) != strip.sub("R", b) for a, b in zip(mo, mu)):
        sys.exit(f"{fn}: the listings differ in more than registers; fix the structure first (func_diff.py --mask)")
    so, su = sources(orig), sources(ours)
    n = 0
    for i, (a, b) in enumerate(zip(so, su)):
        if a == b:
            continue
        mnem = orig[i].split(" ", 1)[0]
        kind = "swapped" if mnem in COMMUTATIVE and len(a) == 2 and a == b[::-1] else "other"
        n += 1
        print(f"{i:5} {kind:8} orig {orig[i]:<34} reads {a}")
        print(f"      {'':8} ours {ours[i]:<34} reads {b}")
    print(f"{fn}: {n} instructions read other definitions than the original's", file=sys.stderr)


if __name__ == "__main__":
    main()
