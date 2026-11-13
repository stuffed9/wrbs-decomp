#!/usr/bin/env python3
# Diffs one function like func_diff.py --mask, but ignores label names and label lines.
# For a function with a jump table in a unit whose .data isn't split: the original asm has no labels
# for the table's targets, so every label after the first case is numbered differently.
# Run from wrbs-decomp; it doesn't build (run func_diff.py or ninja first).
#   usage: func_diff_nolabels.py <unit> <function> [max lines]
import difflib
import re
import subprocess
import sys

unit, fn = sys.argv[1:3]
limit = int(sys.argv[3]) if len(sys.argv) > 3 else 80
out = subprocess.run([sys.executable, "tools/func_diff.py", unit, fn, "100000", "--mask", "--no-build"],
                     capture_output=True, text=True).stdout
orig, ours = [], []
for line in out.splitlines()[2:]:
    if line.startswith("@@"):
        continue
    text = re.sub(r"\bL\d+\b", "L", line[1:])
    if text.startswith("L:"):
        continue
    if line[:1] in " -":
        orig.append(text)
    if line[:1] in " +":
        ours.append(text)
diff = list(difflib.unified_diff(orig, ours, "orig", "ours", lineterm="", n=2))
print("\n".join(diff[:limit]))
print(f"{fn}: {sum(1 for l in diff[2:] if l[:1] in '+-')} wrong lines ignoring labels", file=sys.stderr)
