#!/usr/bin/env python3
# Generates src/wrCourseData.h and src/wrCourseCullData.h from the DOL, following the cull tables' pointers to
# find each grid, wall list, portal list and cell list. Run from wrbs-decomp.
#   usage: gen_course_data.py [--names]
#   --names prints the lbl_XXXXXXXX=name pairs of the cull data, to rename them in symbols.txt, instead of writing wrCourseCullData.h.
import struct
import sys

d = open("orig/GWRE01/sys/main.dol", "rb").read()
off = struct.unpack(">18I", d[:72])
addr = struct.unpack(">18I", d[72:144])
size = struct.unpack(">18I", d[144:216])


def rd(a, n):
    for o, ad, s in zip(off, addr, size):
        if ad <= a < ad + s:
            return d[o + a - ad : o + a - ad + n]
    raise Exception(hex(a))


def u32(a):
    return struct.unpack(">I", rd(a, 4))[0]


def cstr(a):
    out = b""
    while True:
        c = rd(a + len(out), 1)
        if c == b"\0":
            return out.decode("latin1")
        out += c


def flt(a):
    v = struct.unpack(">f", rd(a, 4))[0]
    s = repr(round(v, 6))
    if "." not in s and "e" not in s:
        s += ".0"
    assert struct.pack(">f", float(s)) == rd(a, 4), (hex(a), s)
    return s + "f"


def fixed_str(a, n):
    b = rd(a, n)
    z = b.index(0)
    assert not any(b[z:]), (hex(a), b)
    return '"%s"' % b[:z].decode("latin1")


COURSE_NAMES = 0x802C9A38
MOVIES = 0x802C9D6C
FILES = 0x802C9FC4
STUNT_WEATHER = 0x802CD2A0
REWARD_FILES = 0x802CD2DC
CENTERS = 0x802CD7C8

o = []
o.append("// Generated from the DOL: the per-course tables at the start of wrCourse.c's .data.\n")
o.append("char* CourseNames[10] = {")
for i in range(10):
    o.append('    "%s",' % cstr(u32(COURSE_NAMES + i * 4)))
o.append("};\n")

o.append("// One movie per course, weather and difficulty.")
o.append("char* MovieFilePathList[10][5][3] = {")
for c in range(10):
    o.append("    {")
    row = ['"%s"' % cstr(u32(MOVIES + (c * 15 + i) * 4)) for i in range(15)]
    for i in range(0, 15, 3):
        o.append("        " + ", ".join(row[i : i + 3]) + ",")
    o.append("    },")
o.append("};\n")

o.append("CourseFiles CourseVariantFiles[10][21] = {")
for c in range(10):
    o.append("    {")
    for w in range(21):
        a = FILES + (c * 21 + w) * 0x3E
        o.append(
            "        { %s, %s, %s, %d, %d },"
            % (fixed_str(a, 20), fixed_str(a + 20, 20), fixed_str(a + 40, 20), rd(a + 60, 1)[0], rd(a + 61, 1)[0])
        )
    o.append("    },")
o.append("};\n")

o.append("// Stunt mode weather by course and difficulty.")
o.append("s16 StuntCourseVariants[10][3] = {")
for c in range(10):
    vals = struct.unpack(">3h", rd(STUNT_WEATHER + c * 6, 6))
    o.append("    { %d, %d, %d }," % vals)
o.append("};\n")

o.append("RewardCourseFiles RewardVariantFiles[10][3] = {")
for c in range(10):
    o.append("    {")
    for w in range(3):
        a = REWARD_FILES + (c * 3 + w) * 0x2A
        o.append(
            "        { %d, %s, %s },"
            % (struct.unpack(">h", rd(a, 2))[0], fixed_str(a + 2, 20), fixed_str(a + 22, 20))
        )
    o.append("    },")
o.append("};\n")

o.append("// Added to world positions to get cell coordinates.")
o.append("Vec2 CourseCenters[10] = {")
for c in range(10):
    o.append("    { %s, %s }," % (flt(CENTERS + c * 8), flt(CENTERS + c * 8 + 4)))
o.append("};")
open("src/wrCourseData.h", "w", newline="\n").write("\n".join(o) + "\n")

# The culling data
OFFSETS = 0x802CDBB0
GRIDS = 0x802D2854
WALLS = 0x802D28F4
MAXY = 0x802D291C
PORTALS = 0x802D2944
END = 0x802D29E4

ob = {}
for c in range(10):
    for i in range(4):
        g = u32(GRIDS + c * 16 + i * 4)
        if g:
            ob[g] = "grid"
        p = u32(PORTALS + c * 16 + i * 4)
        if p:
            ob[p] = "portals"
    w = u32(WALLS + c * 4)
    if w:
        ob[w] = "walls"
cells = {}
for p in [k for k, v in ob.items() if v == "portals"]:
    a = p
    while True:
        x, z = rd(a, 2)
        cnt = struct.unpack(">h", rd(a + 2, 2))[0]
        ptr = u32(a + 4)
        if x == 0 or z == 0 or cnt == 0 or ptr == 0:
            break
        cells[ptr] = max(cells.get(ptr, 0), cnt)
        a += 8
for k in cells:
    ob.setdefault(k, "cells")

keys = sorted(ob) + [GRIDS]
assert keys[0] == OFFSETS + 0x960, hex(keys[0])

o = []
o.append("// Generated from the DOL: wrCourseCull.c's .data.\n")
o.append("// Cells to test around the camera's cell, one list per camera direction, nearest first.")
o.append("s8 CullCellOffsets[16][75][2] = {")
for dir in range(16):
    o.append("    {")
    line = []
    for i in range(75):
        x, z = struct.unpack(">2b", rd(OFFSETS + (dir * 75 + i) * 2, 2))
        line.append("{ %d, %d }" % (x, z))
    for i in range(0, 75, 8):
        o.append("        " + ", ".join(line[i : i + 8]) + ",")
    o.append("    },")
o.append("};\n")


# Names from where each object is used: course (by final name), then the difficulties that use it, unless all do.
# Column 3 of the per-course tables is free roam and the tutorial; it is left out of a name shared with a difficulty.
COURSE_IDS = [
    "DolphinPark", "LostTemple", "OceanCity", "Strongwater", "AspenLake",
    "Stadium", "LaRazza", "SouthernIsland", "ArcticBay", "BigWave",
]
DIFFICULTIES = ["Normal", "Hard", "Expert", "FreeRoam"]


def course_name(prefix, course, diffs):
    diffs = sorted(set(diffs))
    if len(diffs) == 4:
        return prefix + COURSE_IDS[course]
    if diffs != [3]:
        diffs = [i for i in diffs if i != 3]
    if diffs == [0, 1, 2]:
        return prefix + COURSE_IDS[course] + "Race"
    return prefix + COURSE_IDS[course] + "".join(DIFFICULTIES[i] for i in diffs)


names = {}
for prefix, table in (("CullGrid", GRIDS), ("CullPortals", PORTALS)):
    uses = {}
    for c in range(10):
        for i in range(4):
            p = u32(table + c * 16 + i * 4)
            if p:
                uses.setdefault(p, []).append((c, i))
    for p, us in uses.items():
        assert len(set(c for c, i in us)) == 1, hex(p)
        names[p] = course_name(prefix, us[0][0], [i for c, i in us])
for c in range(10):
    w = u32(WALLS + c * 4)
    if w:
        names[w] = "CullWalls" + COURSE_IDS[c]
# A cell list is named after the first portal list that uses it and the cell of its portal
for p in sorted(k for k, v in ob.items() if v == "portals"):
    course = names[p][len("CullPortals"):]
    a = p
    while True:
        x, z = rd(a, 2)
        cnt = struct.unpack(">h", rd(a + 2, 2))[0]
        ptr = u32(a + 4)
        if x == 0 or z == 0 or cnt == 0 or ptr == 0:
            break
        names.setdefault(ptr, "CullCells%s_%d_%d" % (course, x, z))
        a += 8
import collections
dups = [n for n, k in collections.Counter(names.values()).items() if k > 1]
assert not dups, dups


def name(a):
    return names.get(a, "lbl_%08X" % a)


if sys.argv[1:] == ["--names"]:
    for a, n in sorted(names.items()):
        print("lbl_%08X=%s" % (a, n))
    raise SystemExit


for a, b in zip(keys, keys[1:]):
    kind = ob[a]
    n = b - a
    if kind == "grid":
        assert n == 0x404, hex(a)
        o.append("static CullGrid %s ATTRIBUTE_ALIGN(4) = {" % name(a))
        o.append("    %d," % struct.unpack(">h", rd(a, 2))[0])
        o.append("    {")
        for z in range(32):
            o.append("        " + ", ".join("0x%02X" % c for c in rd(a + 2 + z * 32, 32)) + ",")
        o.append("    },")
        o.append("};\n")
        assert not any(rd(a + 0x402, 2))
    elif kind == "walls":
        assert n % 16 == 0
        o.append("static CullWallSegment %s[] = {" % name(a))
        for i in range(n // 16):
            o.append("    { %s, %s, %s, %s }," % tuple(flt(a + i * 16 + j * 4) for j in range(4)))
        o.append("};\n")
    elif kind == "cells":
        o.append("CULL_CELLS(%s) = {" % name(a))
        pairs = ["{ %d, %d }" % tuple(rd(a + i, 2)) for i in range(0, n, 2)]
        # Drop the alignment padding after the last used cell
        used = cells[a]
        while len(pairs) > used and pairs[-1] == "{ 0, 0 }":
            pairs.pop()
        for i in range(0, len(pairs), 8):
            o.append("    " + ", ".join(pairs[i : i + 8]) + ",")
        o.append("};\n")
    elif kind == "portals":
        assert n % 8 == 0, hex(a)
        o.append("static CullPortal %s[] = {" % name(a))
        for i in range(n // 8):
            e = a + i * 8
            x, z = rd(e, 2)
            cnt = struct.unpack(">h", rd(e + 2, 2))[0]
            ptr = u32(e + 4)
            o.append("    { %d, %d, %d, %s }," % (x, z, cnt, name(ptr) if ptr else "NULL"))
        o.append("};\n")

o.append("CullGrid* CullGridsPerCourse[10][4] = {")
for c in range(10):
    o.append("    { " + ", ".join("&" + name(u32(GRIDS + c * 16 + i * 4)) for i in range(4)) + " },")
o.append("};\n")
o.append("CullWallSegment* CullWallsPerCourse[10] = {")
for c in range(10):
    p = u32(WALLS + c * 4)
    o.append("    %s," % (name(p) if p else "NULL"))
o.append("};\n")
o.append("f32 CullWallMaxCamYPerCourse[10] = {")
o.append("    " + ", ".join(flt(MAXY + c * 4) for c in range(10)) + ",")
o.append("};\n")
o.append("CullPortal* CullPortalsPerCourse[10][4] = {")
for c in range(10):
    ps = [u32(PORTALS + c * 16 + i * 4) for i in range(4)]
    o.append("    { " + ", ".join(name(p) if p else "NULL" for p in ps) + " },")
o.append("};")
open("src/wrCourseCullData.h", "w", newline="\n").write("\n".join(o) + "\n")
print("ok")
