#!/usr/bin/env python3
# Prints C initializers for the data objects starting in an address range of the original DOL, one object per
# symbol in symbols.txt. Pointers become the names of what they point to, and strings pointed to
# become literals. Run from wrbs-decomp. The output is a first draft: rename and retype by hand.
#   usage: dump_data.py <start> <end> [--fmt FMT | --strings [--min N]] [--name NAME]
#   e.g.   dump_data.py 0x802D29E8 0x802D4EC0 --fmt fff
#          dump_data.py 0x802D507C 0x802D5E68 --fmt ffffhhhhhhpsII
#
# FMT describes one array element, one letter per field:
#   f f32   i s32   I u32 (hex)   h s16   H u16 (hex)   b s8   B u8 (hex)
#   p pointer (symbol name)   s char* (string literal)
# Without --fmt, each 4-byte word is printed as a pointer, a float or hex, whichever looks right.
# --strings lists the NUL-terminated printable strings inside each object instead (a blob of packed string
# literals shows up as floats and hex otherwise): the offset in the object, the address and the text, and a
# note for every gap that isn't plain NUL padding. --min is the shortest string listed (default 4).
#   e.g.   dump_data.py 0x802E5380 0x802E54A0 --strings
# --name only filters the symbols to those whose name contains NAME.

import argparse
import bisect
import re
import struct

DOL = "orig/GWRE01/sys/main.dol"
SYMBOLS = "config/GWRE01/symbols.txt"

FIELD_SIZES = {"f": 4, "i": 4, "I": 4, "h": 2, "H": 2, "b": 1, "B": 1, "p": 4, "s": 4}


class Dol:
    def __init__(self, path):
        self.data = open(path, "rb").read()
        offs = struct.unpack(">18I", self.data[0:72])
        addrs = struct.unpack(">18I", self.data[72:144])
        sizes = struct.unpack(">18I", self.data[144:216])
        self.sections = [(a, s, o) for o, a, s in zip(offs, addrs, sizes) if s]

    def read(self, addr, n):
        for a, s, o in self.sections:
            if a <= addr and addr + n <= a + s:
                return self.data[o + addr - a : o + addr - a + n]
        if any(a <= addr < a + s for a, s, o in self.sections):
            raise ValueError(f"0x{addr:08X}+{n} crosses a section end")
        return bytes(n)  # .bss and friends

    def cstr(self, addr):
        out = b""
        while True:
            c = self.read(addr + len(out), 1)
            if c == b"\0":
                return out.decode("latin1")
            out += c


def load_symbols():
    syms = []
    for line in open(SYMBOLS):
        m = re.match(r"(\S+) = \.(\w+):0x(\w+); // (.*)", line)
        if not m:
            continue
        size = re.search(r"size:0x(\w+)", m.group(4))
        kind = re.search(r"data:(\w+)", m.group(4))
        syms.append((int(m.group(3), 16), m.group(1), int(size.group(1), 16) if size else 0,
                     kind.group(1) if kind else None))
    syms.sort()
    return syms


def c_float(x):
    if x != x or x in (float("inf"), float("-inf")):
        return None
    for digits in range(0, 10):
        s = "%.*f" % (digits, x)
        if struct.unpack(">f", struct.pack(">f", float(s)))[0] == x:
            return (s if "." in s else s + ".0") + "f"
    return None


def c_string(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t") + '"'


class Namer:
    def __init__(self, syms, dol):
        self.syms = syms
        self.addrs = [s[0] for s in syms]
        self.dol = dol

    def find(self, value):
        i = bisect.bisect_right(self.addrs, value) - 1
        if i < 0:
            return None
        addr, name, size, kind = self.syms[i]
        if value == addr:
            return name, 0, kind
        if value < addr + size:
            return name, value - addr, kind
        return None

    def pointer(self, value):
        if value == 0:
            return "NULL"
        found = self.find(value)
        if not found:
            return "(void*)0x%08X" % value
        name, off, _ = found
        return name if off == 0 else "(u8*)%s + 0x%X" % (name, off)

    def string(self, value):
        if value == 0:
            return "NULL"
        found = self.find(value)
        if found and found[1] == 0 and found[2] == "string":
            return c_string(self.dol.cstr(value))
        return self.pointer(value)

    def guess_word(self, value):
        if value and self.find(value):
            return self.string(value)
        f = c_float(struct.unpack(">f", struct.pack(">I", value))[0])
        if value == 0:
            return "0"
        if f is not None and len(f) <= 12 and 1e-3 <= abs(float(f[:-1])) < 1e6:
            return f
        return "0x%X" % value


def field(namer, raw, kind):
    if kind == "f":
        v = struct.unpack(">f", raw)[0]
        return c_float(v) or "/* 0x%08X */ 0.0f" % struct.unpack(">I", raw)[0]
    if kind == "i":
        return str(struct.unpack(">i", raw)[0])
    if kind == "I":
        return "0x%X" % struct.unpack(">I", raw)[0]
    if kind == "h":
        return str(struct.unpack(">h", raw)[0])
    if kind == "H":
        return "0x%X" % struct.unpack(">H", raw)[0]
    if kind == "b":
        return str(struct.unpack(">b", raw)[0])
    if kind == "B":
        return "0x%X" % raw[0]
    if kind == "p":
        return namer.pointer(struct.unpack(">I", raw)[0])
    if kind == "s":
        return namer.string(struct.unpack(">I", raw)[0])
    raise ValueError(kind)


def dump(dol, namer, addr, name, size, kind, fmt):
    print(f"// 0x{addr:08X}, size 0x{size:X}")
    data = dol.read(addr, size)
    if kind == "string" and not fmt:
        print(f"char {name}[] = {c_string(dol.cstr(addr))};\n")
        return
    if fmt:
        elem = sum(FIELD_SIZES[c] for c in fmt)
        if size % elem:
            print(f"// size isn't a multiple of the element size 0x{elem:X}, the rest is skipped")
        print(f"{name}[{size // elem}] = {{")
        for i in range(size // elem):
            raw = data[i * elem : (i + 1) * elem]
            if not any(raw):
                print("    { 0 },")
                continue
            pos, parts = 0, []
            for c in fmt:
                parts.append(field(namer, raw[pos : pos + FIELD_SIZES[c]], c))
                pos += FIELD_SIZES[c]
            print("    " + ("{ %s }," % ", ".join(parts) if len(fmt) > 1 else parts[0] + ","))
        print("};\n")
        return
    words = [struct.unpack(">I", data[i : i + 4])[0] for i in range(0, size - size % 4, 4)]
    print(f"{name}[{len(words)}] = {{")
    for i in range(0, len(words), 4):
        print("    " + ", ".join(namer.guess_word(w) for w in words[i : i + 4]) + ",")
    if size % 4:
        print(f"    // + {size % 4} bytes: {data[size - size % 4:].hex()}")
    print("};\n")


def dump_strings(dol, addr, name, size, min_len):
    print(f"// {name}: 0x{addr:08X}, size 0x{size:X}")
    data = dol.read(addr, size)
    i = 0
    end_of_last = 0
    while i < size:
        j = i
        while j < size and (0x20 <= data[j] < 0x7F or data[j] in (9, 10)):
            j += 1
        if j < size and data[j] == 0 and j - i >= min_len and (i == 0 or data[i - 1] == 0):
            if i != end_of_last and any(data[end_of_last:i]):
                print(f"  // 0x{end_of_last:X}..0x{i:X}: not NUL padding: {data[end_of_last:i].hex()}")
            print(f"  +0x{i:03X}  0x{addr + i:08X}  {c_string(data[i:j].decode('latin1'))}")
            i = end_of_last = j + 1
        else:
            i += 1
    print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("start", type=lambda s: int(s, 0))
    ap.add_argument("end", type=lambda s: int(s, 0))
    ap.add_argument("--fmt")
    ap.add_argument("--name")
    ap.add_argument("--strings", action="store_true")
    ap.add_argument("--min", type=int, default=4)
    args = ap.parse_args()
    if args.fmt and any(c not in FIELD_SIZES for c in args.fmt):
        ap.error("unknown letter in --fmt")
    dol = Dol(DOL)
    syms = load_symbols()
    namer = Namer(syms, dol)
    for addr, name, size, kind in syms:
        if args.start <= addr < args.end and (not args.name or args.name in name):
            if args.strings:
                dump_strings(dol, addr, name, size, args.min)
            else:
                dump(dol, namer, addr, name, size, kind, args.fmt)


if __name__ == "__main__":
    main()
