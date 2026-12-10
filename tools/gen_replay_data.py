#!/usr/bin/env python3
# Generates src/wrReplayData.h from the DOL: the camera shot tables at the start of wrReplay.c's .data,
# laid out back to back from 0x80254870, the base that the unit's code addresses them from.
# The object boundaries come from how the code indexes them and from the pointer table at 0x8025AC1C;
# asserts check that each object ends where the next one starts. Run from wrbs-decomp.
#   usage: gen_replay_data.py
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dump_data import Dol, DOL, c_float

BASE = 0x80254870
SHOT = 0xD0

# The 30 shot lists that the table at 0x8025AC1C points to, with their number of shots.
LISTS = [
    0x80256758, 0x802569C8, 0x80256C38, 0x80256EA8, 0x80257118, 0x80257388, 0x802575F8, 0x80257868,
    0x80257AD8, 0x80257D48, 0x80257FB8, 0x80258228, 0x80258498, 0x80258708, 0x80258978, 0x80258BE8,
    0x80258CB8, 0x80258D88, 0x80258E58, 0x802590C8, 0x80259338, 0x802595A8, 0x80259818, 0x80259A88,
    0x80259CF8, 0x80259F68, 0x8025A1D8, 0x8025A448, 0x8025A6B8, 0x8025A928,
]
COUNTS_ADDR = 0x8025AB98
LISTS_ADDR = 0x8025AC1C
END = 0x8025ACA0  # UpdateReplayCameraFunctionArray follows, defined in wrReplay.c


def f(x):
    return c_float(x) or "0.0f"


def vec(vals):
    return "{ %s }" % ", ".join(f(v) for v in vals)


def shot(raw):
    assert len(raw) == SHOT
    ctype = struct.unpack(">b", raw[0:1])[0]
    assert raw[1:4] == bytes(3), "pad after cameraType"
    fl = struct.unpack(">20f", raw[4:0x54])
    b54, b55 = struct.unpack(">bb", raw[0x54:0x56])
    assert raw[0x56:0x58] == bytes(2), "pad after 0x55"
    fl2 = struct.unpack(">18f", raw[0x58:0xA0])
    trig = struct.unpack(">8h", raw[0xA0:0xB0])
    fl3 = struct.unpack(">8f", raw[0xB0:0xD0])
    parts = [
        str(ctype),
        vec(fl[0:3]), vec(fl[3:6]), vec(fl[6:9]), vec(fl[9:12]),
        vec(fl[12:15]),
        f(fl[15]), f(fl[16]), f(fl[17]), f(fl[18]), f(fl[19]),
        str(b54), str(b55),
        f(fl2[0]), f(fl2[1]), f(fl2[2]), f(fl2[3]), f(fl2[4]), f(fl2[5]),
        "{ %s }" % ", ".join(vec(fl2[6 + 3 * k : 9 + 3 * k]) for k in range(4)),
        "{ %s }" % ", ".join(str(t) for t in trig[0:4]),
        "{ %s }" % ", ".join(str(t) for t in trig[4:8]),
        f(fl3[0]), f(fl3[1]), f(fl3[2]), f(fl3[3]),
        f(fl3[4]), f(fl3[5]), f(fl3[6]), f(fl3[7]),
    ]
    return "    { " + ", ".join(parts) + " },"


def shots(dol, addr, n, indent=""):
    return [indent + shot(dol.read(addr + k * SHOT, SHOT)) for k in range(n)]


# IntroCamShotLists[course][group]: the group is the racer's starting rank (first, 2nd to 7th, last).
# Row 9 is Lost Temple Lagoon on Hard and Expert.
INTRO_ROWS = [
    "DolphinPark", "LostTemple", "OceanCity", "Strongwater", "AspenLake",
    "Stadium", "LaRazza", "SouthernIsland", "ArcticBay", "LostTempleHardExpert",
]
INTRO_GROUPS = ["First", "Middle", "Last"]


def intro_list_name(i):
    return "IntroCamShots%s_%s" % (INTRO_ROWS[i // 3], INTRO_GROUPS[i % 3])


def main():
    dol = Dol(DOL)
    out = []
    pos = BASE

    def header(addr, decl):
        nonlocal pos
        assert addr == pos, "%s: at 0x%X, expected 0x%X" % (decl, addr, pos)
        out.append("// 0x%08X (base + 0x%X)" % (addr, addr - BASE))
        out.append(decl + " = {")

    header(0x80254870, "static CameraShot ReplayCStickCamShots[3]")
    out += shots(dol, 0x80254870, 3)
    out += ["};", ""]
    pos = 0x80254870 + 3 * SHOT

    header(pos, "static CameraShot EndOfRaceCamShots[5]")
    out += shots(dol, pos, 5)
    out += ["};", ""]
    pos += 5 * SHOT

    out.append("extern s16 PlayerCamOverrideMaybe[];")
    header(0x80254EF0, "s16 PlayerCamOverrideMaybe[4]")
    out.append("    %s," % ", ".join(str(v) for v in struct.unpack(">4h", dol.read(pos, 8))))
    out += ["};", ""]
    pos += 8

    header(0x80254EF8, "static CameraShot EndOfRaceCourseCamShots[10][3]")
    for c in range(10):
        out.append("    {")
        out += shots(dol, pos + c * 3 * SHOT, 3, "    ")
        out.append("    },")
    out += ["};", ""]
    pos += 30 * SHOT

    counts = struct.unpack(">33i", dol.read(COUNTS_ADDR, 33 * 4))
    ptrs = struct.unpack(">33I", dol.read(LISTS_ADDR, 33 * 4))
    nonzero = [p for p in ptrs if p]
    assert nonzero == LISTS, "pointer table differs from LISTS"
    for i, addr in enumerate(LISTS):
        n = counts[i]
        header(addr, "static CameraShot %s[%d]" % (intro_list_name(i), n))
        out += shots(dol, addr, n)
        out += ["};", ""]
        pos += n * SHOT

    header(COUNTS_ADDR, "static s32 IntroCamShotCounts[11][3]")
    for c in range(11):
        out.append("    { %s }," % ", ".join(str(v) for v in counts[c * 3 : c * 3 + 3]))
    out += ["};", ""]
    pos += 33 * 4

    header(LISTS_ADDR, "static CameraShot* IntroCamShotLists[11][3]")
    for c in range(11):
        out.append("    { %s }," % ", ".join(intro_list_name(LISTS.index(p)) if p else "NULL" for p in ptrs[c * 3 : c * 3 + 3]))
    out += ["};", ""]
    pos += 33 * 4
    assert pos == END, "ends at 0x%X, expected 0x%X" % (pos, END)

    with open("src/wrReplayData.h", "w", newline="\n") as fh:
        fh.write("// Generated by tools/gen_replay_data.py from the DOL: the camera shot tables of wrReplay.c.\n\n" + "\n".join(out))


if __name__ == "__main__":
    main()
