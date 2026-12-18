#!/usr/bin/env python3
# Compares the data sections of a unit's .o against the ranges of that unit in splits.txt and the DOL, then
# lists the symbols of the .o by address. Words that are 0 in the .o and 0x80xxxxxx in the DOL count as equal,
# because the pointers of a .o are not relocated yet. .bss and .sbss are compared by size. Run from wrbs-decomp
# after building.
#   usage: check_unit_data.py <unit> [--version V]
# With --version, it reads that version's DOL, splits and objects: configure.py --version V and build first.
import os
import re
import struct
import subprocess
import sys

version = "GWRE01"
if "--version" in sys.argv:
    i = sys.argv.index("--version")
    version = sys.argv[i + 1]
    del sys.argv[i : i + 2]
d = open("orig/%s/sys/main.dol" % version, "rb").read()
off = struct.unpack(">18I", d[:72])
addr = struct.unpack(">18I", d[72:144])
size = struct.unpack(">18I", d[144:216])


def rd(a, n):
    for o, ad, s in zip(off, addr, size):
        if ad <= a < ad + s:
            return d[o + a - ad : o + a - ad + n]
    return bytes(n)


OBJCOPY = os.path.abspath("build/binutils/powerpc-eabi-objcopy.exe")
NM = os.path.abspath("build/binutils/powerpc-eabi-nm.exe")
unit = sys.argv[1]
cur = None
ranges = {}
for line in open("config/%s/splits.txt" % version):
    if line.rstrip().endswith(":") and not line.startswith("\t"):
        cur = line.strip()[:-1]
    m = re.match(r"\t(\.\w+)\s+start:0x(\w+) end:0x(\w+)", line)
    if m and cur == unit + ".c":
        ranges[m.group(1)] = (int(m.group(2), 16), int(m.group(3), 16))
o = "build/%s/src/%s.o" % (version, unit)

e = open(o, "rb").read()
shoff = struct.unpack(">I", e[32:36])[0]
shnum = struct.unpack(">H", e[48:50])[0]
shstr = struct.unpack(">H", e[50:52])[0]
strtab = struct.unpack(">10I", e[shoff + shstr * 40 : shoff + shstr * 40 + 40])[4]
sizes = {}
for i in range(shnum):
    h = struct.unpack(">10I", e[shoff + i * 40 : shoff + i * 40 + 40])
    nm = e[strtab + h[0] : e.index(0, strtab + h[0])].decode()
    sizes[nm] = h[5]

for sec, (a, b) in ranges.items():
    if sec in (".text", ".bss", ".sbss"):
        print(sec, "split size 0x%x, ours 0x%x" % (b - a, sizes.get(sec, 0)))
        continue
    tmp = "build/tmp_sec.bin"
    subprocess.run([OBJCOPY, "-O", "binary", "-j", sec, o, tmp], check=True)
    ours = open(tmp, "rb").read()
    orig = rd(a, b - a)
    diffs = []
    for i in range(0, min(len(ours), len(orig)) & ~3, 4):
        if ours[i:i + 4] != orig[i:i + 4] and not (ours[i:i + 4] == bytes(4) and orig[i] == 0x80):
            diffs.append(i)
    print(sec, "split 0x%x, ours 0x%x, differ at %d bytes" % (b - a, len(ours), len(diffs)), [hex(a + i) for i in diffs[:10]])
subprocess.run([NM, "-n", o])
