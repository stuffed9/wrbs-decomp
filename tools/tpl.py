#!/usr/bin/env python3
"""Lists, decodes and finds GameCube TPL textures (the charPipeline TEXPalette files that the game loads).

usage: tpl.py list  FILE [--offset N | --addr A]
       tpl.py png   FILE [IDS...] -o OUTDIR [--offset N | --addr A] [--mips] [--scale K]
       tpl.py sheet FILE [IDS...] -o OUT.png [--offset N | --addr A] [--mips] [--scale K]
       tpl.py scan  PATH...

list   prints each descriptor: its size, format, palette, mip levels, wrap modes and data offset.
png    writes one PNG per descriptor, OUTDIR/<name>_<id>.png (with --mips, also <name>_<id>_mip<k>.png).
sheet  pastes the descriptors into one labelled image over a checkerboard, in the order given: to compare the
       entries of a descriptor table, list the table's values as IDS. With --mips, each row shows all levels.
scan   finds the TPLs inside files (archives, .bin files, the DOL) and prints where they are as an --offset
       (or an --addr in a .dol) to pass to the other commands. A directory is searched recursively.

FILE is a .tpl, or any file with a TPL inside it at --offset (hex or decimal). --addr reads the TPL at a RAM
address of a DOL (FILE must be the DOL), like the ones embedded in wrMain's .data:
    tpl.py sheet orig/GWRE01/sys/main.dol --addr 0x80181440 -o build/scratchpad/discerror.png
IDS are descriptor indices, or ranges like 17-24; all descriptors by default.

The TPL must be packed, as on the disc and in the DOL: its offsets are relative to its start. TEXGetPalette and
UnpackTexPalette turn them into pointers in RAM, so a TPL read from a RAM dump can't be decoded.

All eleven texture formats and the three palette formats are decoded the way Dolphin does
(tools/dolphin/Source/Core/VideoCommon/TextureDecoder_Generic.cpp), including CMPR's 3/8 blend and its
transparent fourth color. Mip levels follow the base level, one per LOD up to maxLOD.
Run tools/test_tpl.py after changing a decoder.
"""
import argparse
import os
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw

MAGIC = 0x0020AF30

# format: (name, block width, block height, bits per pixel)
FORMATS = {
    0: ("I4", 8, 8, 4),
    1: ("I8", 8, 4, 8),
    2: ("IA4", 8, 4, 8),
    3: ("IA8", 4, 4, 16),
    4: ("RGB565", 4, 4, 16),
    5: ("RGB5A3", 4, 4, 16),
    6: ("RGBA8", 4, 4, 32),
    8: ("C4", 8, 8, 4),
    9: ("C8", 8, 4, 8),
    10: ("C14X2", 4, 4, 16),
    14: ("CMPR", 8, 8, 4),
}
PALETTED = (8, 9, 10)
TLUT_FORMATS = {0: "IA8", 1: "RGB565", 2: "RGB5A3"}
WRAP = {0: "clamp", 1: "repeat", 2: "mirror"}


class TplError(Exception):
    pass


# Bit expansions of LookUpTables.h
def c3(v):
    return (v << 5) | (v << 2) | (v >> 1)


def c4(v):
    return (v << 4) | v


def c5(v):
    return (v << 3) | (v >> 2)


def c6(v):
    return (v << 2) | (v >> 4)


def level_size(fmt, w, h):
    _, bw, bh, bpp = FORMATS[fmt]
    return -(-w // bw) * -(-h // bh) * bw * bh * bpp // 8


# Pixel decoders: each takes an array of big-endian u16 values (or bytes) and returns (..., 4) uint8 RGBA.
def rgba(r, g, b, a):
    return np.stack([r, g, b, a], axis=-1).astype(np.uint8)


def decode_ia8(v):
    # The first byte is the alpha, the second the intensity.
    i = v & 0xFF
    return rgba(i, i, i, v >> 8)


def decode_rgb565(v):
    return rgba(c5((v >> 11) & 0x1F), c6((v >> 5) & 0x3F), c5(v & 0x1F), np.full_like(v, 255))


def decode_rgb5a3(v):
    opaque = (v & 0x8000) != 0
    r = np.where(opaque, c5((v >> 10) & 0x1F), c4((v >> 8) & 0xF))
    g = np.where(opaque, c5((v >> 5) & 0x1F), c4((v >> 4) & 0xF))
    b = np.where(opaque, c5(v & 0x1F), c4(v & 0xF))
    a = np.where(opaque, 255, c3((v >> 12) & 0x7))
    return rgba(r, g, b, a)


TLUT_DECODERS = {0: decode_ia8, 1: decode_rgb565, 2: decode_rgb5a3}


def untile(blocks, nby, nbx, bh, bw, w, h):
    """blocks: (nby * nbx, bh * bw, 4) in tile order -> (h, w, 4) image."""
    img = blocks.reshape(nby, nbx, bh, bw, 4).transpose(0, 2, 1, 3, 4).reshape(nby * bh, nbx * bw, 4)
    return img[:h, :w]


def decode_cmpr(raw, nblocks):
    # Each 8x8 block is four 4x4 DXT1-like sub-blocks: top left, top right, bottom left, bottom right.
    sub = np.frombuffer(raw, dtype=np.uint8).reshape(nblocks * 4, 8)
    c1 = (sub[:, 0].astype(np.int32) << 8) | sub[:, 1]
    c2 = (sub[:, 2].astype(np.int32) << 8) | sub[:, 3]
    p1 = [c5((c1 >> 11) & 0x1F), c6((c1 >> 5) & 0x3F), c5(c1 & 0x1F)]
    p2 = [c5((c2 >> 11) & 0x1F), c6((c2 >> 5) & 0x3F), c5(c2 & 0x1F)]
    gt = c1 > c2
    pal = np.zeros((len(sub), 4, 4), dtype=np.int32)
    for k in range(3):
        mid = (p1[k] + p2[k]) // 2
        pal[:, 0, k] = p1[k]
        pal[:, 1, k] = p2[k]
        pal[:, 2, k] = np.where(gt, (p2[k] * 3 + p1[k] * 5) >> 3, mid)
        pal[:, 3, k] = np.where(gt, (p1[k] * 3 + p2[k] * 5) >> 3, mid)
    pal[:, 0:3, 3] = 255
    pal[:, 3, 3] = np.where(gt, 255, 0)
    lines = sub[:, 4:8].astype(np.int32)
    shifts = np.array([6, 4, 2, 0])
    idx = (lines[:, :, None] >> shifts) & 3  # (n, 4 rows, 4 columns)
    px = np.take_along_axis(pal, idx.reshape(len(sub), 16, 1), axis=1)  # (n, 16, 4)
    # Put the four sub-blocks of each block into one 8x8 block.
    px = px.reshape(nblocks, 2, 2, 4, 4, 4).transpose(0, 1, 3, 2, 4, 5).reshape(nblocks, 64, 4)
    return px.astype(np.uint8)


def decode_image(data, fmt, w, h, palette=None):
    """Decodes one level of a texture from the start of data. palette: (entries, 4) RGBA for C4/C8/C14X2."""
    if fmt not in FORMATS:
        raise TplError("unknown texture format %d" % fmt)
    _, bw, bh, _ = FORMATS[fmt]
    nbx, nby = -(-w // bw), -(-h // bh)
    n = nbx * nby
    size = level_size(fmt, w, h)
    if len(data) < size:
        raise TplError("%s %dx%d needs 0x%X bytes, only 0x%X left" % (FORMATS[fmt][0], w, h, size, len(data)))
    raw = bytes(data[:size])
    b = np.frombuffer(raw, dtype=np.uint8).astype(np.int32)
    if fmt in (0, 8):  # I4, C4: two pixels per byte, high nibble first
        v = np.stack([b >> 4, b & 0xF], axis=-1).reshape(n, 64)
    elif fmt in (1, 2, 9):
        v = b.reshape(n, 32)
    elif fmt in (3, 4, 5, 10):
        v = ((b[0::2] << 8) | b[1::2]).reshape(n, 16)
    if fmt == 0:
        px = rgba(c4(v), c4(v), c4(v), np.full_like(v, 255))
    elif fmt == 1:
        px = rgba(v, v, v, np.full_like(v, 255))
    elif fmt == 2:  # IA4: alpha in the high nibble
        a, i = c4(v >> 4), c4(v & 0xF)
        px = rgba(i, i, i, a)
    elif fmt == 3:
        px = decode_ia8(v)
    elif fmt == 4:
        px = decode_rgb565(v)
    elif fmt == 5:
        px = decode_rgb5a3(v)
    elif fmt == 6:  # RGBA8: 32 bytes of AR pairs, then 32 bytes of GB pairs
        blk = b.reshape(n, 2, 16, 2)
        px = rgba(blk[:, 0, :, 1], blk[:, 1, :, 0], blk[:, 1, :, 1], blk[:, 0, :, 0])
    elif fmt == 14:
        px = decode_cmpr(raw, n)
    else:  # paletted
        if palette is None:
            raise TplError("%s texture without a palette" % FORMATS[fmt][0])
        if fmt == 10:
            v = v & 0x3FFF
        if v.max(initial=0) >= len(palette):
            raise TplError("palette index %d out of %d entries" % (v.max(), len(palette)))
        px = palette[v]
    return untile(px, nby, nbx, bh, bw, w, h)


class Texture:
    def __init__(self, tpl, index):
        self.tpl, self.index = tpl, index
        d = tpl.data
        th, ph = tpl.u32s(tpl.array + 8 * index, 2)
        self.header_off, self.palette_off = th, ph
        (self.height, self.width, self.format, self.data_off, self.wrap_s, self.wrap_t, self.min_filter,
         self.mag_filter, self.lod_bias, self.edge_lod, self.min_lod, self.max_lod,
         self.unpacked) = struct.unpack_from(">HHIIIIIIfBBBB", d, tpl.base + th)
        self.palette = None
        if ph:
            ne, _, _, self.tlut_format, poff = struct.unpack_from(">HBBII", d, tpl.base + ph)
            if self.tlut_format not in TLUT_DECODERS:
                raise TplError("descriptor %d: unknown palette format %d" % (index, self.tlut_format))
            pal = np.frombuffer(d, dtype=">u2", count=ne, offset=tpl.base + poff).astype(np.int32)
            self.palette = TLUT_DECODERS[self.tlut_format](pal)

    @property
    def format_name(self):
        return FORMATS.get(self.format, ("?%d" % self.format,))[0]

    @property
    def levels(self):
        return max(self.max_lod, self.min_lod) + 1

    def level_dims(self, k):
        return max(1, self.width >> k), max(1, self.height >> k)

    def data_size(self):
        return sum(level_size(self.format, *self.level_dims(k)) for k in range(self.levels))

    def decode(self, level=0):
        off = self.tpl.base + self.data_off
        for k in range(level):
            off += level_size(self.format, *self.level_dims(k))
        w, h = self.level_dims(level)
        return Image.fromarray(decode_image(memoryview(self.tpl.data)[off:], self.format, w, h, self.palette), "RGBA")

    def describe(self):
        s = "%3d  %4dx%-4d %-7s" % (self.index, self.width, self.height, self.format_name)
        if self.palette is not None:
            s += " pal %s x%d" % (TLUT_FORMATS[self.tlut_format], len(self.palette))
        s += "  mips %d  wrap %s/%s  data 0x%X+0x%X" % (
            self.levels, WRAP.get(self.wrap_s, self.wrap_s), WRAP.get(self.wrap_t, self.wrap_t),
            self.data_off, self.data_size())
        return s


class Tpl:
    def __init__(self, data, base=0):
        self.data, self.base = data, base
        if len(data) < base + 12:
            raise TplError("no TPL at 0x%X: the file ends" % base)
        magic, self.count, self.array = self.u32s(0, 3)
        if magic != MAGIC:
            raise TplError("no TPL at 0x%X: magic 0x%08X, not 0x%08X" % (base, magic, MAGIC))
        if self.array & 0x80000000:
            raise TplError("the TPL at 0x%X is unpacked (its offsets are RAM pointers)" % base)
        self.textures = [Texture(self, i) for i in range(self.count)]

    def u32s(self, off, n):
        return struct.unpack_from(">%dI" % n, self.data, self.base + off)

    def size(self):
        return max([t.data_off + t.data_size() for t in self.textures] + [self.array + 8 * self.count])


def dol_sections(data):
    offs = struct.unpack(">18I", data[0:72])
    addrs = struct.unpack(">18I", data[72:144])
    sizes = struct.unpack(">18I", data[144:216])
    return [(o, a, s) for o, a, s in zip(offs, addrs, sizes) if s]


def dol_offset(data, addr):
    for o, a, s in dol_sections(data):
        if a <= addr < a + s:
            return o + addr - a
    raise TplError("0x%08X is not in a section of the DOL with data" % addr)


def dol_addr(data, off):
    for o, a, s in dol_sections(data):
        if o <= off < o + s:
            return a + off - o
    return None


def load(args):
    data = open(args.file, "rb").read()
    if args.addr is not None:
        base = dol_offset(data, args.addr)
    else:
        base = args.offset or 0
    return Tpl(data, base)


def parse_ids(specs, count):
    if not specs:
        return list(range(count))
    ids = []
    for spec in specs:
        for part in spec.split(","):
            if "-" in part:
                lo, hi = part.split("-")
                ids.extend(range(int(lo, 0), int(hi, 0) + 1))
            else:
                ids.append(int(part, 0))
    for i in ids:
        if not 0 <= i < count:
            raise TplError("descriptor %d out of range (the TPL has %d)" % (i, count))
    return ids


def scaled(img, k):
    return img if k == 1 else img.resize((img.width * k, img.height * k), Image.NEAREST)


def checkerboard(w, h, cell=8):
    y, x = np.mgrid[0:h, 0:w]
    v = np.where(((x // cell) + (y // cell)) % 2 == 0, 96, 64).astype(np.uint8)
    return Image.fromarray(np.stack([v, v, v, np.full_like(v, 255)], axis=-1), "RGBA")


def cmd_list(args):
    tpl = load(args)
    if args.addr is not None:
        where = " at 0x%08X" % args.addr
    else:
        where = " at 0x%X" % tpl.base if tpl.base else ""
    print("%s%s: %d descriptors, 0x%X bytes" % (args.file, where, tpl.count, tpl.size()))
    for t in tpl.textures:
        print(t.describe())


def stem(args, tpl):
    name = os.path.splitext(os.path.basename(args.file))[0]
    return name + ("_%X" % (args.addr if args.addr is not None else tpl.base) if tpl.base else "")


def cmd_png(args):
    tpl = load(args)
    os.makedirs(args.out, exist_ok=True)
    name = stem(args, tpl)
    for i in parse_ids(args.ids, tpl.count):
        t = tpl.textures[i]
        for k in range(t.levels if args.mips else 1):
            path = os.path.join(args.out, "%s_%d%s.png" % (name, i, "_mip%d" % k if k else ""))
            scaled(t.decode(k), args.scale).save(path)
            print(path)


def mip_row(t, scale):
    levels = [scaled(t.decode(k), scale) for k in range(t.levels)]
    row = Image.new("RGBA", (sum(im.width + 4 for im in levels), levels[0].height), (0, 0, 0, 0))
    x = 0
    for im in levels:
        row.paste(im, (x, 0))
        x += im.width + 4
    return row


def cmd_sheet(args):
    tpl = load(args)
    ids = parse_ids(args.ids, tpl.count)
    if args.mips:
        imgs = [mip_row(tpl.textures[i], args.scale) for i in ids]
    else:
        imgs = [scaled(tpl.textures[i].decode(), args.scale) for i in ids]
    labels = ["%d  %dx%d %s" % (i, tpl.textures[i].width, tpl.textures[i].height, tpl.textures[i].format_name)
              for i in ids]
    label_w, pad = 130, 4
    w = label_w + max(im.width for im in imgs) + pad
    h = sum(max(im.height, 14) + pad for im in imgs) + pad
    sheet = Image.new("RGBA", (w, h), (24, 24, 32, 255))
    draw = ImageDraw.Draw(sheet)
    y = pad
    for im, label in zip(imgs, labels):
        draw.text((pad, y + 2), label, fill=(255, 220, 0, 255))
        sheet.paste(checkerboard(im.width, im.height), (label_w, y))
        sheet.alpha_composite(im, (label_w, y))
        y += max(im.height, 14) + pad
    sheet.save(args.out)
    print(args.out)


def scan_file(path):
    data = open(path, "rb").read()
    magic = struct.pack(">I", MAGIC)
    pos = data.find(magic)
    while pos >= 0:
        try:
            tpl = Tpl(data, pos)
            if 0 < tpl.count < 0x1000 and pos + tpl.size() <= len(data):
                addr = dol_addr(data, pos) if path.lower().endswith(".dol") else None
                where = "--addr 0x%08X" % addr if addr is not None else "--offset 0x%X" % pos
                print("%s  %s  %d descriptors  0x%X bytes" % (path, where, tpl.count, tpl.size()))
        except (TplError, struct.error, ValueError):
            pass
        pos = data.find(magic, pos + 4)


def cmd_scan(args):
    for path in args.paths:
        if os.path.isdir(path):
            for dirpath, _, names in sorted(os.walk(path)):
                for n in sorted(names):
                    scan_file(os.path.join(dirpath, n))
        else:
            scan_file(path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def source(sp):
        sp.add_argument("file")
        g = sp.add_mutually_exclusive_group()
        g.add_argument("--offset", type=lambda s: int(s, 0), help="offset of the TPL in FILE")
        g.add_argument("--addr", type=lambda s: int(s, 0), help="RAM address of the TPL in the DOL FILE")

    sp = sub.add_parser("list")
    source(sp)
    sp.set_defaults(func=cmd_list)
    for name, func in (("png", cmd_png), ("sheet", cmd_sheet)):
        sp = sub.add_parser(name)
        source(sp)
        sp.add_argument("ids", nargs="*")
        sp.add_argument("-o", "--out", required=True)
        sp.add_argument("--scale", type=int, default=1)
        sp.add_argument("--mips", action="store_true", help="also the mip levels")
        sp.set_defaults(func=func)
    sp = sub.add_parser("scan")
    sp.add_argument("paths", nargs="+")
    sp.set_defaults(func=cmd_scan)

    args = p.parse_args()
    try:
        args.func(args)
    except (TplError, OSError) as e:
        sys.exit("tpl.py: %s" % e)


if __name__ == "__main__":
    main()
