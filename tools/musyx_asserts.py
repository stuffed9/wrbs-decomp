"""Lists the OSPanic (assert) and OSReport (debug message) calls of each function in a MusyX debug object.

The MusyX SDK's debug library (musyxD.a) keeps the asserts and debug messages that the release
build compiles to nothing; they still count as statements for MWCC's inlining gate, so the
source needs them where the debug build has them.
For each call it prints the function, the offset of the call in the function, the kind, the
assert's source line, and the message string when it can follow the register to `.data`.

  usage: musyx_asserts.py <debug .o>
  e.g.:  musyx_asserts.py build/musyxlib/dbg/stream.o
Extract the debug objects with tools/extract_ar.py.
"""
import os
import re
import struct
import subprocess
import sys

OBJDUMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "binutils", "powerpc-eabi-objdump.exe")
NO_DEST = {"stw", "stb", "sth", "stwu", "stmw", "cmpwi", "cmplwi", "cmpw", "cmplw"}


def read_data(path):
    """The .data section of a big-endian ELF32 object, and its symbols as {name: offset}."""
    d = open(path, "rb").read()
    shoff, = struct.unpack(">I", d[0x20:0x24])
    shentsize, shnum, shstrndx = struct.unpack(">HHH", d[0x2E:0x34])
    secs = [struct.unpack(">IIIIIIIIII", d[shoff + i * shentsize:shoff + (i + 1) * shentsize]) for i in range(shnum)]

    def name_at(tab, off):
        return d[tab[4] + off:d.index(b"\0", tab[4] + off)].decode("latin1")

    idx = next((i for i, s in enumerate(secs) if name_at(secs[shstrndx], s[0]) == ".data"), None)
    if idx is None:
        return b"", {}
    data = d[secs[idx][4]:secs[idx][4] + secs[idx][5]]
    syms = {".data": 0}
    for s in secs:
        if s[1] != 2:  # SHT_SYMTAB
            continue
        for i in range(s[5] // 16):
            nm, value, size, info, other, shndx = struct.unpack(">IIIBBH", d[s[4] + i * 16:s[4] + i * 16 + 16])
            if shndx == idx:
                syms[name_at(secs[s[6]], nm)] = value
    return data, syms


def cstr(data, off):
    if off is None or off >= len(data):
        return None
    end = data.find(b"\0", off)
    return data[off:end].decode("latin1").replace("\n", "\\n")


def main():
    path = sys.argv[1]
    data, syms = read_data(path)
    dis = subprocess.run([OBJDUMP, "-dr", path], capture_output=True, text=True).stdout
    cur = None
    start = 0
    line_no = None
    regs = {}  # register -> offset into .data
    last_dst = None  # destination register of the last lis/addi, for its relocation line
    for line in dis.splitlines():
        m = re.match(r"^([0-9a-f]+) <([^>]+)>:", line)
        if m:
            cur, start, line_no, regs = m.group(2), int(m.group(1), 16), None, {}
            continue
        m = re.search(r"R_PPC_ADDR16_(?:LO|HA)\s+(\S+?)(?:\+0x([0-9a-f]+))?\s*$", line)
        if m:
            if last_dst and m.group(1) in syms:
                regs[last_dst] = syms[m.group(1)] + int(m.group(2) or "0", 16)
            continue
        m = re.search(r"R_PPC_REL24\s+(OSPanic|OSReport)\s*$", line)
        if m:
            addr = int(line.split(":")[0], 16)
            if m.group(1) == "OSPanic":
                print("%-28s +0x%-4X assert line %-5s %s" % (cur, addr - start, line_no, cstr(data, regs.get("r5"))))
            else:
                print("%-28s +0x%-4X report            %s" % (cur, addr - start, cstr(data, regs.get("r3"))))
            continue
        m = re.match(r"^\s*[0-9a-f]+:\s+(?:[0-9a-f]{2} ){4}\s*(\S+)\s*(.*)$", line)
        if not m:
            continue
        op, a = m.group(1), m.group(2).replace(" ", "").split(",")
        last_dst = None
        if op == "li" and a[0] == "r4" and len(a) == 2:
            try:
                line_no = int(a[1])
            except ValueError:
                pass
        if op in ("lis", "addi"):
            if op == "addi" and len(a) == 3 and a[1] in regs and a[1] != a[0]:
                regs[a[0]] = regs[a[1]] + int(a[2], 0)
            else:
                # lis/addi pair or a fresh value: the relocation line, if any, gives the offset
                if op == "lis":
                    regs.pop(a[0], None)
                last_dst = a[0]
        elif op == "mr" and len(a) == 2:
            if a[1] in regs:
                regs[a[0]] = regs[a[1]]
            else:
                regs.pop(a[0], None)
        elif a and re.match(r"r\d+$", a[0]) and op not in NO_DEST and not op.startswith("b"):
            regs.pop(a[0], None)


main()
