"""Find data in the C-built objects that is 32-byte aligned in the original DOL only by luck.

Hardware DMA needs 32-byte aligned buffers: EFB copies (GXCopyTex), DVD reads, ARAM
transfers (ARStartDMA), display lists. The original DOL has some static buffers at
32-byte aligned addresses only because of where the linker happened to put them.
In a shifted build (a mod that changes a size) they move to an 8-byte boundary,
and Dolphin silently masks the low address bits, so the DMA corrupts nearby memory.

For every object that the link builds from C (build/GWRE01/src/...), the alignment
that the object file guarantees for a data symbol is min(section alignment, lowest
set bit of its offset). The script lists the symbols of 32 bytes or more whose
address in the original is 32-byte aligned but whose guaranteed alignment is less.
Most are CPU-only tables, where alignment doesn't matter; the ones used for DMA need
ATTRIBUTE_ALIGN(32) in the C (which doesn't change the matching DOL).

The objects that dtk extracts keep their original alignment, so only files that link
from C can have this problem: run it again when files start linking from C.
Run it on a matching build, whose main.elf has the original addresses.
See "Shift test" in ../docs/custom courses.md.

usage: python tools/align_scan.py [build.ninja] [main.elf of a matching build]
"""
import re
import struct
import sys

NINJA = sys.argv[1] if len(sys.argv) > 1 else "build.ninja"
ELF = sys.argv[2] if len(sys.argv) > 2 else "build/GWRE01/main.elf"


def linked_objects(ninja_path, subdir):
    """Objects on the main.elf link line of build.ninja, under build/GWRE01/<subdir>/."""
    text = open(ninja_path, encoding="utf-8").read().replace("$\n", " ").replace("\\", "/")
    line = next(l for l in text.splitlines() if l.startswith("build build/GWRE01/main.elf:"))
    return re.findall(rf"(build/GWRE01/{subdir}/\S+\.o)", line)


def data_symbols(path):
    """(name, value, size, section name, section alignment) of every STT_OBJECT symbol."""
    data = open(path, "rb").read()
    shoff, = struct.unpack_from(">I", data, 0x20)
    shentsize, shnum, shstrndx = struct.unpack_from(">HHH", data, 0x2E)
    secs = [struct.unpack_from(">IIIIIIIIII", data, shoff + i * shentsize) for i in range(shnum)]
    shstr = secs[shstrndx]

    def cstr(off):
        return data[off:data.index(b"\0", off)].decode(errors="replace")

    names = [cstr(shstr[4] + s[0]) for s in secs]
    syms = []
    for sh in secs:
        if sh[1] != 2:  # SHT_SYMTAB
            continue
        strtab = secs[sh[6]]
        for j in range(sh[5] // 16):
            name_off, value, size, info, _other, shndx = struct.unpack_from(">IIIBBH", data, sh[4] + j * 16)
            if info & 0xF != 1 or shndx == 0 or shndx >= 0xFF00:
                continue
            syms.append((cstr(strtab[4] + name_off), value, size, names[shndx], secs[shndx][8]))
    return syms


def lowbit(v):
    return v & -v if v else 1 << 31


def main():
    objs = linked_objects(NINJA, "src")
    orig = {(name, size): value for name, value, size, _sec, _align in data_symbols(ELF)}
    count = 0
    for obj in objs:
        for name, off, size, sec, align in data_symbols(obj):
            if size < 32:
                continue
            addr = orig.get((name, size))
            if addr is None or addr % 32:
                continue
            guaranteed = min(align or 1, lowbit(off))
            if guaranteed < 32:
                count += 1
                print(f"{addr:08X} {sec:8} size {size:#7x} align {guaranteed:2}  {name}  ({obj[len('build/GWRE01/src/'):]})")
    print(f"{count} objects from {len(objs)} linked C objects", file=sys.stderr)


if __name__ == "__main__":
    main()
