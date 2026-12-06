#!/usr/bin/env python3
# Compares GWRE01 functions with their copies in the Japanese (GWRJ01) and PAL (GWRP01) builds,
# in orig/<version>/sys/main.dol. Run from wrbs-decomp.
#   usage: version_diff.py [function ...]          summary (default: the queue's nonmatching functions)
#          version_diff.py --show <function>       the differing instructions, side by side
# Branch targets and the 16-bit offsets of loads, stores and addi/lis are masked, so a function that
# only moved reads as identical. A function that differs was compiled from different source in that
# version: its copy can show the shape of ours (which spelling, which dead code).
# --show numbers the instructions from 1 like func_diff.py's "orig" lines, so the two diffs can be
# laid over each other.
import argparse
import difflib
import os
import re
import struct
import subprocess
import sys
import tempfile

VERSIONS = ("GWRJ01", "GWRP01")
OBJDUMP = os.path.join("build", "binutils", "powerpc-eabi-objdump.exe")
# D-form opcodes whose low 16 bits are an immediate (addi, addis, loads, stores, cmpi...).
DFORM = set(range(7, 16)) | set(range(24, 30)) | set(range(32, 56))


def load_dol(path):
    d = open(path, "rb").read()
    offs = struct.unpack(">18I", d[0:72])
    addrs = struct.unpack(">18I", d[72:144])
    sizes = struct.unpack(">18I", d[144:216])
    return d, [(a, o, s) for o, a, s in list(zip(offs, addrs, sizes))[:7] if s]


def read_words(dol, addr, count):
    d, segs = dol
    for a, o, s in segs:
        if a <= addr < a + s:
            count = min(count, (a + s - addr) // 4)
            return list(struct.unpack(f">{count}I", d[o + addr - a:o + addr - a + 4 * count]))
    raise KeyError(hex(addr))


def mask(w):
    op = w >> 26
    if op == 18:  # b, bl
        return w & 0xFC000003
    if op == 16:  # bc
        return w & 0xFFFF0003
    if op in DFORM:
        return w & 0xFFFF0000
    return w


def symbols():
    out = {}
    for line in open(os.path.join("config", "GWRE01", "symbols.txt")):
        m = re.match(r"(\S+) = \.text:0x([0-9A-Fa-f]+); // type:function size:0x([0-9A-Fa-f]+)", line)
        if m:
            out[m.group(1)] = (int(m.group(2), 16), int(m.group(3), 16))
    return out


class Version:
    def __init__(self, name):
        self.name = name
        self.dol = load_dol(os.path.join("orig", name, "sys", "main.dol"))
        self.addr = []
        self.words = []
        for a, o, s in self.dol[1]:
            ws = struct.unpack(f">{s // 4}I", self.dol[0][o:o + s])
            self.addr += [a + 4 * i for i in range(len(ws))]
            self.words += ws
        self.masked = [mask(w) for w in self.words]
        self.index = {}
        for i in range(len(self.masked) - 3):
            self.index.setdefault(tuple(self.masked[i:i + 4]), []).append(i)

    def locate(self, mw):
        """Index of the best copy of the masked words mw, and its count of differing words."""
        best = None
        step = max(1, len(mw) // 16)
        for start in range(0, max(1, len(mw) - 3), step):
            for i in self.index.get(tuple(mw[start:start + 4]), []):
                j = i - start
                if j < 0 or j + len(mw) > len(self.masked):
                    continue
                diff = sum(1 for k in range(len(mw)) if self.masked[j + k] != mw[k])
                if best is None or diff < best[1]:
                    best = (j, diff)
            if best and best[1] == 0:
                break
        return best

    def align(self, mw, j, pad=96):
        """Aligned opcodes of mw against this version's words around index j, trimmed to the function."""
        lo = max(0, j - pad)
        other = self.masked[lo:j + len(mw) + pad]
        ops = difflib.SequenceMatcher(None, mw, other, autojunk=False).get_opcodes()
        # Words of the other build before the first or after the last US word belong to neighbours.
        ops = [list(o) for o in ops]
        if ops and ops[0][0] == "insert":
            ops.pop(0)
        if ops and ops[-1][0] == "insert":
            ops.pop()
        return [(t, i1, i2, lo + j1, lo + j2) for t, i1, i2, j1, j2 in ops]


def disasm(words, addr):
    with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as f:
        f.write(struct.pack(f">{len(words)}I", *words))
        path = f.name
    try:
        out = subprocess.run(
            [OBJDUMP, "-D", "-b", "binary", "-m", "powerpc:common", "-EB", f"--adjust-vma={addr:#x}", path],
            capture_output=True, text=True,
        ).stdout
    finally:
        os.unlink(path)
    lines = {}
    for line in out.splitlines():
        m = re.match(r"\s*([0-9a-f]+):\s+(?:[0-9a-f]{2} ){4}\s*(.*)", line)
        if m:
            lines[int(m.group(1), 16)] = re.sub(r"\s+", " ", m.group(2)).strip()
    return [lines.get(addr + 4 * i, "?") for i in range(len(words))]


def queue_functions():
    names = []
    for line in open("decompilation_queue.md"):
        p = [x.strip() for x in line.split("|")]
        if len(p) > 9 and p[9] in ("open", "improved", "stuck", "data-blocked"):
            names.append(p[2])
    return names


def summary(names, syms, versions, us):
    for n in names:
        addr, size = syms[n]
        mw = [mask(w) for w in read_words(us, addr, size // 4)]
        cols = []
        for v in versions:
            found = v.locate(mw)
            if found is None:
                cols.append(f"{v.name}: not found")
                continue
            j, _ = found
            changed = sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in v.align(mw, j) if t != "equal")
            cols.append(f"{v.name}: {v.addr[j]:08X} " + ("same" if changed == 0 else f"{changed} words differ"))
        print(f"{n:48s} {size:#7x}  " + " | ".join(cols))


def show(name, syms, versions, us):
    addr, size = syms[name]
    ws = read_words(us, addr, size // 4)
    mw = [mask(w) for w in ws]
    us_asm = disasm(ws, addr)
    for v in versions:
        found = v.locate(mw)
        if found is None:
            print(f"== {v.name}: not found")
            continue
        ops = v.align(mw, found[0])
        if all(t == "equal" for t, *_ in ops):
            print(f"== {v.name}: same (apart from addresses)")
            continue
        j0, j1 = ops[0][3], ops[-1][4]
        print(f"== {v.name}: {v.addr[j0]:08X}..{v.addr[j1 - 1] + 4:08X} (US {addr:08X}..{addr + size:08X})")
        v_asm = disasm(v.words[j0:j1], v.addr[j0])
        for t, i1, i2, k1, k2 in ops:
            if t == "equal":
                continue
            print(f"-- {t}: US #{i1 + 1}..#{i2} ({i2 - i1}), {v.name} {k2 - k1} words")
            for k in range(max(0, i1 - 2), i1):
                print(f"   US #{k + 1:<4d} {us_asm[k]}")
            for k in range(i1, i2):
                print(f" - US #{k + 1:<4d} {us_asm[k]}")
            for k in range(k1, k2):
                print(f" + {v.name} {v.addr[k]:08X} {v_asm[k - j0]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("functions", nargs="*")
    ap.add_argument("--show", metavar="FUNCTION")
    a = ap.parse_args()
    syms = symbols()
    us = load_dol(os.path.join("orig", "GWRE01", "sys", "main.dol"))
    versions = [Version(v) for v in VERSIONS]
    if a.show:
        show(a.show, syms, versions, us)
    else:
        summary(a.functions or queue_functions(), syms, versions, us)


if __name__ == "__main__":
    sys.exit(main())
