"""Find where the data sections of our .o that have no split are in the original, by their bytes.

For each unit that isn't complete and each initialized data section (.data, .rodata, .sdata, .sdata2) that our .o has
and splits.txt doesn't, searches the linked main.elf's section for our bytes, with the words that our .o relocates
masked out. The search stays between the splits of the units before and after it in splits.txt (link order) and
skips ranges that a split already covers. Prints each unit's candidates; a unique one is a split line to add.
Uninitialized sections (.bss, .sbss) have no bytes: place those by their named objects (docs/matching/linking-a-tu.md).
usage: tools/locate_data_splits.py [UNIT...]   (run from wrbs-decomp after building)
"""
import json
import os
import re
import subprocess
import sys

OBJCOPY = os.path.abspath("build/binutils/powerpc-eabi-objcopy.exe")
OBJDUMP = os.path.abspath("build/binutils/powerpc-eabi-objdump.exe")
SECTIONS = (".data", ".rodata", ".sdata", ".sdata2")
TMP = "build/GWRE01/locate_section.bin"

rep = json.load(open("build/GWRE01/report.json"))
units = sys.argv[1:]
if not units:
    for u in rep["units"]:
        if u.get("metadata", {}).get("auto_generated") or u["measures"].get("complete_code_percent", 0) == 100.0:
            continue
        units.append(u["name"].split("/", 1)[1])

order = []  # units in splits.txt order, with their section ranges
cur = None
for line in open("config/GWRE01/splits.txt"):
    if line.rstrip().endswith(":") and not line.startswith("\t") and not line.startswith("Sections"):
        cur = {"name": line.strip()[:-1], "secs": {}}
        order.append(cur)
    m = re.match(r"\t(\.\w+)\s+start:0x(\w+) end:0x(\w+)", line)
    if m and cur:
        cur["secs"][m.group(1)] = (int(m.group(2), 16), int(m.group(3), 16))


def section_bytes(path, sec):
    subprocess.run([OBJCOPY, "-O", "binary", "-j", sec, path, TMP], check=True)
    return open(TMP, "rb").read()


elf_secs = {}
for l in subprocess.run([OBJDUMP, "-h", "build/GWRE01/main.elf"], capture_output=True, text=True).stdout.splitlines():
    p = l.split()
    if len(p) >= 7 and p[1] in SECTIONS:
        elf_secs[p[1]] = (int(p[3], 16), section_bytes("build/GWRE01/main.elf", p[1]))

for unit in units:
    o = "build/GWRE01/src/%s.o" % unit
    idx = next((i for i, u in enumerate(order) if u["name"] == unit + ".c"), None)
    if not os.path.exists(o) or idx is None:
        continue
    have = {}
    for l in subprocess.run([OBJDUMP, "-h", o], capture_output=True, text=True).stdout.splitlines():
        p = l.split()
        if len(p) >= 7 and p[1] in SECTIONS and int(p[2], 16):
            have[p[1]] = (int(p[2], 16), 2 ** int(p[6].split("**")[1]))
    relocs = {}
    sec = None
    for l in subprocess.run([OBJDUMP, "-r", o], capture_output=True, text=True).stdout.splitlines():
        m = re.match(r"RELOCATION RECORDS FOR \[(?:\.rela)?(\.\w+)\]", l)
        if m:
            sec = m.group(1)
            continue
        m = re.match(r"^([0-9a-f]{8}) (R_PPC_\w+)", l)
        if m and sec:
            relocs.setdefault(sec, []).append((int(m.group(1), 16), m.group(2)))
    for sec, (size, align) in have.items():
        if sec in order[idx]["secs"] or sec not in elf_secs:
            continue
        ours = section_bytes(o, sec)
        mask = bytearray(b"\xff" * size)
        for off, kind in relocs.get(sec, []):
            n = 4 if kind == "R_PPC_ADDR32" else 2
            for k in range(n):
                if off + k < size:
                    mask[off + k] = 0
        lo = max((u["secs"][sec][1] for u in order[:idx] if sec in u["secs"]), default=0)
        hi = min((u["secs"][sec][0] for u in order[idx + 1:] if sec in u["secs"]), default=1 << 32)
        covered = sorted(u["secs"][sec] for u in order if sec in u["secs"])
        vma, elf = elf_secs[sec]
        cands = []
        a = max(lo, vma)
        a += -a % align
        while a + size <= min(hi, vma + len(elf)):
            base = a - vma
            if all(elf[base + i] == ours[i] for i in range(size) if mask[i]):
                if not any(s < a + size and a < e for s, e in covered):
                    cands.append(a)
            a += align
        what = "not found" if not cands else ", ".join("0x%08X" % c for c in cands[:4]) + (
            " ..." if len(cands) > 4 else "")
        print("%-20s %-8s 0x%-6X between 0x%08X and 0x%08X: %s" % (unit, sec, size, lo, hi, what))
        if len(cands) == 1:
            print("    %-11s start:0x%08X end:0x%08X" % (sec, cands[0], cands[0] + size))
