#!/usr/bin/env python3
"""Count how often each TU is called by other TUs.

Usage: xcalls.py <asm_dir> [tu_path_prefix ...]

Reads every .s file under <asm_dir>, maps each `.fn NAME,` to its file (TU),
and counts `bl NAME` calls that cross TU boundaries.
With prefixes, only TUs whose path (relative to <asm_dir>) starts with one are listed.
Output is sorted by call count, with the most-called functions of each TU.
"""
import collections
import os
import re
import sys

FN_RE = re.compile(r"\s*\.fn (\S+),")
BL_RE = re.compile(r"\bbl\s+(\w+)")


def scan(root):
    fn_tu = {}
    calls = []  # (calling TU, callee name)
    for dirpath, _, files in os.walk(root):
        for name in files:
            if not name.endswith(".s"):
                continue
            path = os.path.join(dirpath, name)
            tu = os.path.relpath(path, root)
            with open(path, encoding="utf-8", errors="replace") as f:
                for line in f:
                    m = FN_RE.match(line)
                    if m:
                        fn_tu[m.group(1)] = tu
                        continue
                    m = BL_RE.search(line)
                    if m:
                        calls.append((tu, m.group(1)))
    return fn_tu, calls


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = sys.argv[1]
    prefixes = tuple(sys.argv[2:])

    fn_tu, calls = scan(root)

    incoming = collections.Counter()
    callers = collections.defaultdict(set)
    per_callee = collections.defaultdict(collections.Counter)
    for tu, target in calls:
        dest = fn_tu.get(target)
        if dest and dest != tu:
            incoming[dest] += 1
            callers[dest].add(tu)
            per_callee[dest][target] += 1

    fn_count = collections.Counter(fn_tu.values())

    for tu in sorted(incoming, key=lambda t: -incoming[t]):
        if prefixes and not tu.startswith(prefixes):
            continue
        top = per_callee[tu].most_common(4)
        print(f"{incoming[tu]:5d} calls from {len(callers[tu]):3d} TUs  "
              f"{fn_count[tu]:4d} fns  {tu}  top: {top}")


if __name__ == "__main__":
    main()
