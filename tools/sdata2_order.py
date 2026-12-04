"""Compare the order of a unit's .sdata2 constants with the original's.

The original's constants are the .sdata2 symbols that the unit's functions reference in build/GWRE01/asm/<unit>.s,
from the lowest address to the highest (with any unreferenced words between them); ours are the .sdata2 objects of our
.o. Each is listed with its value and the functions that use it, in address order, side by side after aligning the
two sequences by value. A constant's place is its first user's compile order (docs/matching/data-and-sections.md),
so the first line where the users differ points to the function or inline that is compiled elsewhere.
usage: tools/sdata2_order.py UNIT [--all]   (--all prints every line, not only around the differences)
"""
import difflib
import os
import re
import struct
import subprocess
import sys

OBJDUMP = os.path.abspath("build/binutils/powerpc-eabi-objdump.exe")
OBJCOPY = os.path.abspath("build/binutils/powerpc-eabi-objcopy.exe")
unit = sys.argv[1]
show_all = "--all" in sys.argv


def value(b):
    if len(b) == 8:
        d = struct.unpack(">d", b)[0]
        if b[:4] == b"\x43\x30\x00\x00":
            return "int2float %s" % ("signed" if b[4:] == b"\x80\x00\x00\x00" else "unsigned")
        return "%.9gd" % d
    if len(b) == 4:
        return "%.9gf" % struct.unpack(">f", b)[0]
    return b.hex()


# --- the original ---
syms = {}
for l in open("config/GWRE01/symbols.txt"):
    m = re.match(r"(\S+) = \.sdata2:0x(\w+); // .*?size:0x(\w+)", l)
    if m:
        syms[m.group(1)] = (int(m.group(2), 16), int(m.group(3), 16))
# a split unit's asm defines its own .sdata2, whose local @N names repeat in other units: those take precedence
asm = open("build/GWRE01/asm/%s.s" % unit).read()
for m in re.finditer(r"# \.sdata2:0x\w+ \| 0x(\w+) \| size: 0x(\w+)\n\.obj \"?([^\",]+)\"?", asm):
    syms[m.group(3)] = (int(m.group(1), 16), int(m.group(2), 16))
users = {}
doubles = set()  # addresses that the code loads with lfd: a double 0.0 at the end looks like a float and padding
fn = None
for l in open("build/GWRE01/asm/%s.s" % unit):
    m = re.match(r"\.fn (\S+),", l)
    if m:
        fn = m.group(1)
    for name in re.findall(r"\"?([\w@$.]+)\"?@sda21", l):
        if name in syms and fn not in users.setdefault(syms[name][0], []):
            users[syms[name][0]].append(fn)
        if name in syms and re.search(r"\blfd\b", l):
            doubles.add(syms[name][0])
if not users:
    sys.exit("no .sdata2 references in build/GWRE01/asm/%s.s" % unit)
# the biggest cluster of referenced addresses: constants of other units that the code names (shared globals like
# wrRiderPose's SpeedLurchMinSpeed) are elsewhere
clusters = [[]]
for a in sorted(users):
    if clusters[-1] and a - clusters[-1][-1] > 0x40:
        clusters.append([])
    clusters[-1].append(a)
best = max(clusters, key=len)
lo, hi = best[0], best[-1]
hi += syms[next(n for n, (a, s) in syms.items() if a == hi)][1]
h = subprocess.run([OBJDUMP, "-h", "build/GWRE01/main.elf"], capture_output=True, text=True).stdout
vma = next(int(l.split()[3], 16) for l in h.splitlines() if len(l.split()) > 6 and l.split()[1] == ".sdata2")
tmp = "build/GWRE01/sdata2_order.bin"
subprocess.run([OBJCOPY, "-O", "binary", "-j", ".sdata2", "build/GWRE01/main.elf", tmp], check=True)
elf = open(tmp, "rb").read()
target = []
a = lo
for name, (addr, size) in sorted(syms.items(), key=lambda x: x[1]):
    if lo <= addr < hi:
        b = elf[addr - vma:addr - vma + size]
        if size == 8 and (addr % 8 or addr + 8 >= hi) and b[4:] == b"\0\0\0\0" and b[:4] != b"\x43\x30\0\0" \
                and addr not in doubles:
            b = b[:4]  # a float that dtk's symbol extends over the padding after it
        target.append((addr, size, value(b), users.get(addr, [])))

# --- ours ---
o = "build/GWRE01/src/%s.o" % unit
subprocess.run([OBJCOPY, "-O", "binary", "-j", ".sdata2", o, tmp], check=True)
data = open(tmp, "rb").read()
objs = {}
for l in subprocess.run([OBJDUMP, "-t", o], capture_output=True, text=True).stdout.splitlines():
    m = re.match(r"^([0-9a-f]{8}) .{7} \.sdata2\s+([0-9a-f]{8}) (\S+)$", l)
    if m and int(m.group(2), 16):
        objs[m.group(3)] = (int(m.group(1), 16), int(m.group(2), 16))
our_users = {}
fn = None
for l in subprocess.run([OBJDUMP, "-dr", o], capture_output=True, text=True).stdout.splitlines():
    m = re.match(r"^[0-9a-f]+ <(\S+)>:$", l)
    if m:
        fn = m.group(1)
    m = re.search(r"R_PPC_EMB_SDA21\s+(\S+)", l)
    if m and m.group(1) in objs:
        off = objs[m.group(1)][0]
        if fn not in our_users.setdefault(off, []):
            our_users[off].append(fn)
ours = [(off, size, value(data[off:off + size]), our_users.get(off, []))
        for name, (off, size) in sorted(objs.items(), key=lambda x: x[1])]

print("original 0x%08X..0x%08X (0x%X bytes, %d constants), ours 0x%X bytes, %d constants" % (
    lo, hi, hi - lo, len(target), len(data), len(ours)))
sm = difflib.SequenceMatcher(a=[t[2] for t in target], b=[x[2] for x in ours], autojunk=False)
rows = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    for k in range(max(i2 - i1, j2 - j1)):
        t = target[i1 + k] if i1 + k < i2 else None
        x = ours[j1 + k] if j1 + k < j2 else None
        same = tag == "equal" and t[3] == x[3]
        rows.append((same, t, x))
shown = set()
for i, (same, t, x) in enumerate(rows):
    if not same:
        shown.update(range(max(0, i - 2), i + 3))
for i, (same, t, x) in enumerate(rows):
    if not show_all and i not in shown:
        continue
    left = "0x%08X %-18s %s" % (t[0], t[2], ",".join(t[3])) if t else ""
    right = "+0x%03X %-18s %s" % (x[0], x[2], ",".join(x[3])) if x else ""
    print("%s %-80s | %s" % (" " if same else "*", left[:80], right))
print("%d of %d lines differ" % (sum(1 for r in rows if not r[0]), len(rows)))
same = [t[2] for t in target] == [x[2] for x in ours]
print("values: %s" % ("the same, in the same order" if same else "different (order or value)"))
