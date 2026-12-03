#!/usr/bin/env python3
"""Tests of tpl.py's decoders against pixels worked out by hand from Dolphin's TextureDecoder_Generic.cpp.

usage: test_tpl.py
Run it after changing a decoder. Each case builds a small TPL in memory and checks a few pixels: the bit
expansions, the channel order, where each block and sub-block lands, cropping, palettes and mip offsets.
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tpl  # noqa: E402

failures = 0


def make_tpl(fmt, w, h, pixels, max_lod=0, palette=None, tlut_fmt=0):
    """A one-descriptor packed TPL: header, descriptor, texture header, palette header, palette, data."""
    tex_off, pal_off = 0x20, 0x60 if palette is not None else 0
    pal_data_off = 0x80
    data_off = 0x100
    out = bytearray(data_off)
    struct.pack_into(">III", out, 0, tpl.MAGIC, 1, 0x0C)
    struct.pack_into(">II", out, 0x0C, tex_off, pal_off)
    struct.pack_into(">HHIIIIIIfBBBB", out, tex_off, h, w, fmt, data_off, 0, 0, 1, 1, 0.0, 0, 0, max_lod, 0)
    if palette is not None:
        struct.pack_into(">HBBII", out, pal_off, len(palette), 0, 0, tlut_fmt, pal_data_off)
        struct.pack_into(">%dH" % len(palette), out, pal_data_off, *palette)
    return bytes(out) + bytes(pixels)


def check(name, data, expect, level=0):
    global failures
    img = tpl.Tpl(data).textures[0].decode(level)
    for (x, y), want in expect.items():
        got = img.getpixel((x, y))
        if got != want:
            failures += 1
            print("FAIL %s: pixel (%d, %d) is %s, want %s" % (name, x, y, got, want))


def u16s(*vals):
    return struct.pack(">%dH" % len(vals), *vals)


# I4: 8x8 blocks, 4 bytes a row, high nibble first; 4 bits -> v * 17
blk = bytearray(32)
blk[0], blk[4], blk[31] = 0x1F, 0x80, 0x0A
check("I4", make_tpl(0, 8, 8, blk), {
    (0, 0): (0x11, 0x11, 0x11, 255), (1, 0): (255, 255, 255, 255),
    (0, 1): (0x88, 0x88, 0x88, 255), (7, 7): (0xAA, 0xAA, 0xAA, 255),
})

# I8: 8x4 blocks; a 9x5 image is 2x2 blocks, cropped
blocks = bytearray(32 * 4)
blocks[0], blocks[32], blocks[64], blocks[64 + 8] = 10, 20, 30, 40
check("I8 tiles", make_tpl(1, 9, 5, blocks), {
    (0, 0): (10, 10, 10, 255), (8, 0): (20, 20, 20, 255),
    (0, 4): (30, 30, 30, 255),
})

# IA4: alpha in the high nibble, intensity in the low one
check("IA4", make_tpl(2, 8, 4, bytes([0x3C]) + bytes(31)), {(0, 0): (0xCC, 0xCC, 0xCC, 0x33)})

# IA8: the first byte is the alpha, the second the intensity
check("IA8", make_tpl(3, 4, 4, bytes([0x40, 0x80]) + bytes(30)), {(0, 0): (0x80, 0x80, 0x80, 0x40)})

# RGB565: 5 bits -> (v << 3) | (v >> 2), 6 bits -> (v << 2) | (v >> 4)
check("RGB565", make_tpl(4, 4, 4, u16s(0xF800, 0x07E0, 0x001F, 0x8410) + bytes(24)), {
    (0, 0): (255, 0, 0, 255), (1, 0): (0, 255, 0, 255), (2, 0): (0, 0, 255, 255),
    (3, 0): (0x84, 0x82, 0x84, 255),
})

# RGB5A3: top bit set is RGB555; clear is A3 RGB444, 3 bits -> (v << 5) | (v << 2) | (v >> 1)
check("RGB5A3", make_tpl(5, 4, 4, u16s(0xFC00, 0x3123, 0x7F00, 0x0000) + bytes(24)), {
    (0, 0): (255, 0, 0, 255), (1, 0): (0x11, 0x22, 0x33, 109), (2, 0): (255, 0, 0, 255),
    (3, 0): (0, 0, 0, 0),
})

# RGBA8: 16 AR pairs, then 16 GB pairs
blk = bytearray(64)
blk[0:2], blk[32:34] = b"\x10\x20", b"\x30\x40"
blk[30:32], blk[62:64] = b"\xFF\x01", b"\x02\x03"
check("RGBA8", make_tpl(6, 4, 4, blk), {(0, 0): (0x20, 0x30, 0x40, 0x10), (3, 3): (1, 2, 3, 255)})

# CMPR: four sub-blocks (top left, top right, bottom left, bottom right), 2 bits a pixel, MSB first.
# c1 > c2: colors 2 and 3 are 3/8 blends; c1 <= c2: color 2 is the midpoint and color 3 the same, transparent.
sub_tl = u16s(0xF800, 0x001F) + bytes([0b00011011, 0, 0, 0])
sub_tr = u16s(0x001F, 0xF800) + bytes([0b11000000, 0, 0, 0])
sub_bl = u16s(0x07E0, 0x0000) + bytes(4)
sub_br = u16s(0x0000, 0x0000) + bytes([0, 0, 0, 0b00000010])
check("CMPR", make_tpl(14, 8, 8, sub_tl + sub_tr + sub_bl + sub_br), {
    (0, 0): (255, 0, 0, 255), (1, 0): (0, 0, 255, 255),
    (2, 0): (159, 0, 95, 255), (3, 0): (95, 0, 159, 255),
    (4, 0): (127, 0, 127, 0), (5, 0): (0, 0, 255, 255),
    (0, 4): (0, 255, 0, 255), (7, 7): (0, 0, 0, 255),
})

# Paletted: C4 nibbles, C8 bytes, C14X2 the low 14 bits; IA8 and RGB5A3 palettes
pal = [0x8000 | (31 << 10), 0x8000 | 31, 0x40FF]
check("C4", make_tpl(8, 8, 8, bytes([0x01, 0x20]) + bytes(30), palette=pal, tlut_fmt=2), {
    (0, 0): (255, 0, 0, 255), (1, 0): (0, 0, 255, 255),
    (2, 0): (0, 0xFF, 0xFF, 146), (3, 0): (255, 0, 0, 255),
})
check("C8", make_tpl(9, 8, 4, bytes([2, 1]) + bytes(30), palette=[0x1234, 0x40FF, 0xFF80], tlut_fmt=0), {
    (0, 0): (0x80, 0x80, 0x80, 0xFF), (1, 0): (0xFF, 0xFF, 0xFF, 0x40),
})
check("C14X2", make_tpl(10, 4, 4, u16s(0xC001) + bytes(30), palette=[0, 0xF800], tlut_fmt=1), {
    (0, 0): (255, 0, 0, 255),
})

# Mips: an 8x8 RGBA8 is 4 blocks (0x100 bytes), its 4x4 level one block, its 2x2 level one block
data = bytearray(0x100 + 64 + 64)
data[0x100:0x102], data[0x100 + 32:0x100 + 34] = b"\xFF\x11", b"\x22\x33"
data[0x140:0x142], data[0x140 + 32:0x140 + 34] = b"\xFF\x44", b"\x55\x66"
mipped = make_tpl(6, 8, 8, data, max_lod=2)
check("mip 1", mipped, {(0, 0): (0x11, 0x22, 0x33, 255)}, level=1)
check("mip 2", mipped, {(0, 0): (0x44, 0x55, 0x66, 255)}, level=2)
t = tpl.Tpl(mipped).textures[0]
if (t.levels, t.data_size(), t.level_dims(2)) != (3, 0x180, (2, 2)):
    failures += 1
    print("FAIL mip sizes: %s" % ((t.levels, hex(t.data_size()), t.level_dims(2)),))

# An embedded TPL at an offset
emb = tpl.Tpl(b"\xAA" * 0x40 + make_tpl(1, 8, 4, bytes([77]) + bytes(31)), 0x40)
if emb.textures[0].decode().getpixel((0, 0)) != (77, 77, 77, 255):
    failures += 1
    print("FAIL offset")

print("%d failures" % failures if failures else "all passed")
sys.exit(1 if failures else 0)
