#!/usr/bin/env python3
"""Extract a .tgc (a game image embedded in a GameCube demo disc) to sys/ and files/.

The layout is Dolphin's (Source/Core/DiscIO/TGCBlob.cpp): a header, the disc header area
(boot.bin, bi2.bin, apploader), the FST, the DOL and the file area. File offsets in the FST
are virtual: real = virtual + file_area_real_offset - file_area_virtual_offset.

Usage: extract_tgc.py <file.tgc> <out_dir>
"""

import argparse
import os
import struct


def u32(b, o):
    return struct.unpack_from(">I", b, o)[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tgc")
    ap.add_argument("out")
    args = ap.parse_args()

    with open(args.tgc, "rb") as f:
        data = f.read()

    if u32(data, 0) != 0xAE0F38A2:
        raise SystemExit("not a TGC file")
    hdr_size = u32(data, 0x08)
    disc_hdr_size = u32(data, 0x0C)
    fst_off, fst_size = u32(data, 0x10), u32(data, 0x14)
    dol_off, dol_size = u32(data, 0x1C), u32(data, 0x20)
    area_real = u32(data, 0x24)
    area_virtual = u32(data, 0x34)
    shift = area_real - area_virtual

    sys_dir = os.path.join(args.out, "sys")
    files_dir = os.path.join(args.out, "files")
    os.makedirs(sys_dir, exist_ok=True)
    os.makedirs(files_dir, exist_ok=True)

    disc = data[hdr_size : hdr_size + disc_hdr_size]
    with open(os.path.join(sys_dir, "boot.bin"), "wb") as f:
        f.write(disc[0:0x440])
    with open(os.path.join(sys_dir, "bi2.bin"), "wb") as f:
        f.write(disc[0x440:0x2440])
    with open(os.path.join(sys_dir, "apploader.img"), "wb") as f:
        f.write(disc[0x2440:])
    with open(os.path.join(sys_dir, "main.dol"), "wb") as f:
        f.write(data[dol_off : dol_off + dol_size])
    fst = data[fst_off : fst_off + fst_size]
    with open(os.path.join(sys_dir, "fst.bin"), "wb") as f:
        f.write(fst)

    count = u32(fst, 8)
    names = count * 12

    def name_at(i):
        o = names + (u32(fst, i * 12) & 0xFFFFFF)
        return fst[o : fst.index(b"\0", o)].decode("shift_jis")

    # Walk the FST: a directory entry's size field is the index after its last child.
    stack = [(count, files_dir)]
    for i in range(1, count):
        while i >= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        path = os.path.join(parent, name_at(i))
        if fst[i * 12] & 1:
            os.makedirs(path, exist_ok=True)
            stack.append((u32(fst, i * 12 + 8), path))
        else:
            off = u32(fst, i * 12 + 4) + shift
            size = u32(fst, i * 12 + 8)
            with open(path, "wb") as f:
                f.write(data[off : off + size])
    print(f"{count - 1} entries, DOL {dol_size:#x} bytes, to {args.out}")


if __name__ == "__main__":
    main()
