#!/usr/bin/env python3
# Diffs one function of a compiled unit against the original asm, ignoring addresses and
# label names. Run from wrbs-decomp after building.
#   usage: func_diff.py <unit> <function> [context lines]
#   e.g.   func_diff.py wrSoundQueue QueueVoiceSfx 3

import difflib
import os
import re
import subprocess
import sys

BUILD = os.path.join("build", "GWRE01")


def read_function(path, fn):
    out = []
    labels = {}
    on = False

    def label(m):
        return labels.setdefault(m.group(0), f"L{len(labels)}")

    for line in open(path):
        line = line.rstrip("\n")
        if re.match(rf"\.fn {re.escape(fn)},", line):
            on = True
            continue
        if not on:
            continue
        if line.startswith(".endfn"):
            break
        m = re.search(r"\*/\t(.*)", line)
        if m:
            out.append(re.sub(r"\.L_\w+", label, m.group(1)))
        elif re.match(r"\.L_\w+:", line):
            out.append(re.sub(r"\.L_\w+", label, line))
    return out


def main():
    unit, fn = sys.argv[1], sys.argv[2]
    context = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    ours_s = os.path.join(BUILD, "func_diff", unit + ".s")
    os.makedirs(os.path.dirname(ours_s), exist_ok=True)
    dtk = os.path.abspath(os.path.join("build", "tools", "dtk.exe"))
    subprocess.run([dtk, "elf", "disasm", os.path.join(BUILD, "src", unit + ".o"), ours_s],
                   check=True, capture_output=True)
    orig = read_function(os.path.join(BUILD, "asm", unit + ".s"), fn)
    ours = read_function(ours_s, fn)
    if not ours:
        sys.exit(f"{fn} not found in our {unit}.o")
    for line in difflib.unified_diff(orig, ours, "orig", "ours", n=context, lineterm=""):
        print(line)


if __name__ == "__main__":
    main()
