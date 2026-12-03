"""Compare the switch jump tables of our .o files with the original's.

objdiff scores a function by its instructions, and a jump table's entries are only relocations in a data section,
so a case label on the wrong case body (SHARK for SWORDFISH in InitAnimalsFromAnimalBuoys) leaves the function at
100%. For every unit with a target object, pairs the data-section words that our .o relocates to a function
(+ offset) with the target's words at the same section offset, and reports the entries whose target differs.
In a function that doesn't match yet, the offsets differ anyway: those are counted, not listed.
usage: tools/check_jump_tables.py [UNIT...]   (run from wrbs-decomp after building)
"""
import json
import os
import re
import subprocess
import sys

OBJDUMP = os.path.abspath("build/binutils/powerpc-eabi-objdump.exe")
DATA = (".data", ".rodata")

rep = json.load(open("build/GWRE01/report.json"))
fuzzy = {}
for u in rep["units"]:
    for f in u.get("functions", []):
        fuzzy[(u["name"].split("/", 1)[1], f["name"])] = f.get("fuzzy_match_percent", 0)
cfg = json.load(open("objdiff.json"))
# linked units are checked by the DOL hash (and dtk's objects of them can name the wrong function)
complete = {u["name"].split("/", 1)[1] for u in rep["units"] if u["measures"].get("complete_code_percent", 0) == 100.0}
units = sys.argv[1:] or [u["name"].split("/", 1)[1] for u in cfg["units"]
                         if u.get("base_path") and u["name"].split("/", 1)[1] not in complete]
paths = {u["name"].split("/", 1)[1]: u for u in cfg["units"]}


def func_relocs(path):
    """{section: {offset: (function, addend)}} for data words relocated to a function + offset."""
    funcs = set()
    for l in subprocess.run([OBJDUMP, "-t", path], capture_output=True, text=True).stdout.splitlines():
        m = re.match(r"^[0-9a-f]{8} .{7} \.text\s+[0-9a-f]{8} (\S+)$", l)
        if m and " F " in l:
            funcs.add(m.group(1))
    res = {}
    sec = None
    for l in subprocess.run([OBJDUMP, "-r", path], capture_output=True, text=True).stdout.splitlines():
        m = re.match(r"RELOCATION RECORDS FOR \[(?:\.rela)?(\.\w+)\]", l)
        if m:
            sec = m.group(1)
            continue
        m = re.match(r"^([0-9a-f]{8}) R_PPC_ADDR32\s+(\S+?)(?:\+0x([0-9a-f]+))?$", l)
        if m and sec in DATA and m.group(2) in funcs:
            res.setdefault(sec, {})[int(m.group(1), 16)] = (m.group(2), int(m.group(3) or "0", 16))
    return res


def tables(relocs):
    """{function: [[addend, ...], ...]}: runs of consecutive words into the same function, in section order."""
    res = {}
    for sec, words in relocs.items():
        prev = None
        for off, (fn, add) in sorted(words.items()):
            if not prev or prev[0] != off - 4 or prev[1] != fn:
                res.setdefault(fn, []).append([])
            res[fn][-1].append(add)
            prev = (off, fn)
    return res


total_bad = 0
for unit in units:
    u = paths.get(unit)
    if not u or not u.get("target_path") or not os.path.exists(u["target_path"]) or not os.path.exists(u["base_path"]):
        continue
    ours, theirs = tables(func_relocs(u["base_path"])), tables(func_relocs(u["target_path"]))
    for fn in sorted(ours):
        a, b = ours[fn], theirs.get(fn, [])
        if a == b:
            continue
        if fuzzy.get((unit, fn), 0) < 100.0:
            print("%-20s %s doesn't match yet, and its jump tables differ" % (unit, fn))
            continue
        if len(a) != len(b) or any(len(x) != len(y) for x, y in zip(a, b)):
            total_bad += 1
            print("%-20s %s: tables of %s entries, the original's of %s" % (
                unit, fn, [len(x) for x in a], [len(y) for y in b]))
            continue
        for k, (x, y) in enumerate(zip(a, b)):
            for i, (p, q) in enumerate(zip(x, y)):
                if p != q:
                    total_bad += 1
                    print("%-20s %s: table %d entry %d goes to +0x%X, the original's to +0x%X" % (unit, fn, k, i, p, q))
print("%d differences in matched functions" % total_bad)
