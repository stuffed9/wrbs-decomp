"""Find address high halves that dtk didn't relocate, which break a shifted build.

Lists `lis` instructions without a relocation whose immediate is 0x8000-0x806F (the
game's address range) in the objects that dtk extracts and the link uses
(build/GWRE01/obj/*.o). Such a `lis` stays put when the layout moves. dtk misses
them when the function keeps the high half in a register or a stack slot and adds
the low half later: MWCC spills `lis` results to the stack in big functions like
main().

For each one, the script follows the value forward in the function (through stack
spills and reloads and `mr`) to the instructions that add a low half, and prints
the full address with the nearest symbol. Real addresses get an `add_relocations`
entry in config/GWRE01/config.yml (an `ha` on the lis, an `l` on the low half);
constants like 0x80000000 and OS globals at 0x800000xx are fine.

Run it from wrbs-decomp after a build, and again whenever splits change: it only
sees the objects that dtk extracts. See "Shift test" in ../docs/custom courses.md.

usage: python tools/shift_lis_scan.py [build.ninja] [objdump] [symbols.txt]
"""
import bisect
import os
import re
import subprocess
import sys

NINJA = sys.argv[1] if len(sys.argv) > 1 else "build.ninja"
OBJDUMP = sys.argv[2] if len(sys.argv) > 2 else "build/binutils/powerpc-eabi-objdump.exe"
SYMS = sys.argv[3] if len(sys.argv) > 3 else "config/GWRE01/symbols.txt"


def linked_objects(ninja_path, subdir):
    """Objects on the main.elf link line of build.ninja, under build/GWRE01/<subdir>/."""
    text = open(ninja_path, encoding="utf-8").read().replace("$\n", " ").replace("\\", "/")
    line = next(l for l in text.splitlines() if l.startswith("build build/GWRE01/main.elf:"))
    return re.findall(rf"(build/GWRE01/{subdir}/\S+\.o)", line)


syms = []
for line in open(SYMS, encoding="utf8"):
    m = re.match(r"(\S+) = (\.\w+):0x([0-9A-F]+);", line)
    if m:
        syms.append((int(m.group(3), 16), m.group(1), m.group(2)))
syms.sort()
addrs = [s[0] for s in syms]


def nearest(a):
    i = bisect.bisect_right(addrs, a) - 1
    if i < 0:
        return "?"
    s = syms[i]
    off = a - s[0]
    return f"{s[1]}{'+0x%X' % off if off else ''} ({s[2]})"


INS = re.compile(r"^\s*([0-9a-f]+):\s+(?:[0-9a-f]{2} ){4}\s*(\S+)\s*(.*)$")
FUNC = re.compile(r"^([0-9a-f]+) <(.+)>:$")
REL = re.compile(r"^\s*([0-9a-f]+): (R_PPC_\S+)\s+(\S+)")
NOT_A_WRITE = ("stw", "stb", "sth", "stfs", "stfd", "cmpw", "cmplw", "cmpwi", "cmplwi", "mtctr", "mtlr")


def parse(obj):
    """[name, start, [[offset, mnemonic, operands, relocations], ...]] per function."""
    out = subprocess.run([os.path.normpath(OBJDUMP), "-dr", "-j", ".text", obj], capture_output=True, text=True).stdout
    funcs = []
    cur = None
    for line in out.splitlines():
        m = FUNC.match(line)
        if m:
            cur = [m.group(2), int(m.group(1), 16), []]
            funcs.append(cur)
            continue
        m = REL.match(line)
        if m and cur and cur[2]:
            cur[2][-1][3].append((m.group(2), m.group(3)))
            continue
        m = INS.match(line)
        if m and cur is not None:
            cur[2].append([int(m.group(1), 16), m.group(2), m.group(3), []])
    return funcs


def regs(ops):
    return [o.strip() for o in ops.split(",")]


def low_half_uses(ins, i, rd, hi):
    """Follow the high half in rd from instruction i to the instructions that add a low half."""
    live_r = {rd}
    live_s = set()
    uses = []
    for off2, mn2, ops2, rel2 in ins[i + 1:i + 400]:
        r = regs(ops2) if ops2 else []
        if mn2 == "blr":
            break
        m = re.match(r"(r\d+),(-?\d+)\(r1\)", ops2.replace(" ", ""))
        if mn2 == "stw" and m and m.group(1) in live_r:
            live_s.add(int(m.group(2)))
            continue
        if mn2 == "lwz" and m and int(m.group(2)) in live_s:
            live_r.add(m.group(1))
            continue
        if mn2 == "mr" and len(r) == 2 and r[1] in live_r:
            live_r.add(r[0])
            continue
        if mn2 in ("addi", "subi") and len(r) == 3 and r[1] in live_r and not rel2:
            lo = int(r[2], 0) * (-1 if mn2 == "subi" else 1)
            uses.append((off2, mn2, (hi + lo) & 0xFFFFFFFF))
        elif mn2 == "ori" and len(r) == 3 and r[1] in live_r and not rel2:
            uses.append((off2, mn2, hi | int(r[2], 0)))
        elif len(r) == 2 and not rel2:
            m2 = re.match(r"(-?\d+)\((r\d+)\)", r[1])
            if m2 and m2.group(2) in live_r and m2.group(2) != "r1":
                uses.append((off2, mn2, (hi + int(m2.group(1), 0)) & 0xFFFFFFFF))
        # A write to a live register ends its life.
        if r and r[0] in live_r and mn2 not in NOT_A_WRITE:
            live_r.discard(r[0])
        if not live_r and not live_s:
            break
    return uses


def main():
    total = 0
    for obj in linked_objects(NINJA, "obj"):
        for fname, fstart, ins in parse(obj):
            for i, (off, mn, ops, rel) in enumerate(ins):
                if mn != "lis" or rel:
                    continue
                rd, v = regs(ops)
                v = int(v, 0) & 0xFFFF
                if not 0x8000 <= v < 0x8070:
                    continue
                total += 1
                print(f"{obj.split('/')[-1][:-2]:28} {fname}+0x{off - fstart:X}: lis {rd},0x{v:04X}")
                for off2, mn2, a in low_half_uses(ins, i, rd, v << 16):
                    print(f"      +0x{off2 - fstart:X} {mn2:5} -> 0x{a:08X} {nearest(a)}")
    print("total", total)


if __name__ == "__main__":
    main()
