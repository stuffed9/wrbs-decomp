#!/usr/bin/env python3
"""Prints the comment block above each function's definition, where its TODO lives.

usage:
  show_todos.py UNIT:FUNCTION [UNIT:FUNCTION...]
  show_todos.py --group NAME      (every function of a group in decompilation_queue.md)

Used to find functions whose TODOs name the same cause (see the decomp-parallel skill).
Run from wrbs-decomp, with ../venv/Scripts/python.exe.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from near_misses import ROOT  # noqa: E402


def comment_above(unit, fn):
    path = os.path.join(ROOT, "src", unit + ".c")
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    pat = re.compile(r"^[A-Za-z_].*\b%s\s*\(" % re.escape(fn))
    for i, line in enumerate(lines):
        if pat.match(line) and not line.rstrip().endswith(";"):
            j = i
            while j > 0 and lines[j - 1].lstrip().startswith(("//", "/*", "*")):
                j -= 1
            return i + 1, lines[j:i]
    return None, None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("functions", nargs="*", help="UNIT:FUNCTION")
    ap.add_argument("--group", help="every function of this group in the queue")
    args = ap.parse_args()
    names = list(args.functions)
    if args.group:
        from decomp_queue import load
        names += ["%s:%s" % k for k, e in load().items() if e["group"] == args.group]
    for name in names:
        unit, fn = name.split(":")
        line, comment = comment_above(unit, fn)
        if line is None:
            print("=== %s: not found\n" % name)
            continue
        print("=== %s (src/%s.c:%d)" % (name, unit, line))
        print("\n".join(comment) if comment else "(no comment)")
        print()


if __name__ == "__main__":
    main()
