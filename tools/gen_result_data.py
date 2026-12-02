#!/usr/bin/env python3
# Generates src/wrResultData.h from the DOL: the .data tables of wrResult.c, laid out back to back from
# 0x803324A8, the base that the unit's code addresses them from. The object boundaries come from how the code
# indexes them; asserts check that each object ends where the next one starts. Run from wrbs-decomp.
#   usage: gen_result_data.py
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dump_data import Dol, DOL, c_float

BASE = 0x803324A8

# address, declaration, kind, number of elements of that kind
SPEC = [
    (0x803324A8, "GXColor ResultHeaderColors[5]", "color", 5),
    (0x803324BC, "SpriteDrawEntry ResultHeaderSprites[11]", "sprite", 11),
    (0x80332674, "SpriteDrawEntry QualifyingPointsSprites[10]", "sprite", 10),
    (0x80332804, "SpriteDrawEntry RaceResultsSprites[64]", "sprite", 64),
    (0x80333204, "SpriteDrawEntry ChampionshipRaceResultsSprites[26]", "sprite", 26),
    (0x80333614, "SpriteDrawEntry ChampionshipStandingsSprites[26]", "sprite", 26),
    (0x80333A24, "SpriteDrawEntry MultiplayerRaceResultsSprites[31]", "sprite", 31),
    (0x80333EFC, "SpriteDrawEntry MultiplayerStuntResultsSprites[52]", "sprite", 52),
    (0x8033471C, "SpriteDrawEntry NewRecordSprites[31]", "sprite", 31),
    (0x80334BF4, "SpriteDrawEntry NewStuntRecordSprites[28]", "sprite", 28),
    (0x80335054, "SpriteDrawEntry GameOverSprites[5]", "sprite", 5),
    (0x8033511C, "ScreenPos ChampionshipIconPosByPlace[8]", "s16pair", 8),
    (0x8033513C, "DigitPos ChampionshipScoreDigitPos[8]", "digitpos", 8),
    (0x8033516C, "DigitPos ChampionshipPointsDigitPos[8]", "digitpos", 8),
    (0x8033519C, "ScreenPos ChampionshipPlusSignPos[8]", "s16pair", 8),
    (0x803351BC, "ScreenPos StandingsPlaceSpritePos[8]", "s16pair", 8),
    (0x803351DC, "DigitPos StandingsScoreDigitPos[8]", "digitpos", 8),
    (0x8033520C, "ScreenPos RaceResultsTimePos[9]", "s16pair", 9),
    (0x80335230, "s16 ResultRowSlideX[18]", "s16", 18),
    (0x80335254, "s32 ResultRowStartFrame[8]", "s32", 8),
    (0x80335274, "ScreenPos lbl_80335274[4]", "s16pair", 4),
    (0x80335284, "ScreenPos NewRecordTimePos[4]", "s16pair", 4),
    (0x80335294, "ScreenPos NewRecordIconPos[4]", "s16pair", 4),
    (0x803352A4, "ScreenPos NewRecordNamePos[4]", "s16pair", 4),
    (0x803352B4, "ScreenPos NewRecordWeatherIconPos[4]", "s16pair", 4),
    (0x803352C4, "ScreenPos NewStuntRecordIconPos[3]", "s16pair", 3),
    (0x803352D0, "ScreenPos NewStuntRecordNamePos[3]", "s16pair", 3),
    (0x803352DC, "ScreenPos NewStuntRecordScorePos[3]", "s16pair", 3),
    (0x803352E8, "ScreenPos QualifyingPointsDigitPos[3]", "s16pair", 3),
    (0x803352F4, "DigitPos GameOverDigitPos[2]", "digitpos", 2),
    (0x80335300, "GameOverLetterAnim GameOverLetterAnimFrames[16]", "f32", 48),
    (0x803353C0, "s32 GameOverLetterStartFrames[8]", "s32", 8),
    (0x803353E0, "ScreenPos GameOverLetterPos[8]", "s16pair", 8),
    (0x80335400, "s32 GameOverLetterTexIdx[8]", "s32", 8),
    (0x80335420, "ScreenPos StuntScoreTextPos[4]", "s16pair", 4),
    (0x80335430, "ScreenPos MultiplayerIconPosByRank[4]", "s16pair", 4),
    (0x80335440, "ScreenPos MultiplayerLabelPosByRank[4]", "s16pair", 4),
    (0x80335450, "ScreenPos MultiplayerTimePosByRank[4]", "s16pair", 4),
    (0x80335460, "ScreenPos MultiplayerStuntRankSpritePos[4]", "s16pair", 4),
    (0x80335470, "ScreenPos MultiplayerStuntIconPos[4]", "s16pair", 4),
    (0x80335480, "f32 MultiplayerStuntScoreTextPos[4][5]", "f32", 20),
    (0x803354D0, "f32 MultiplayerStuntEmptyPlayerRects[4][4]", "f32", 16),
]
END = 0x80335510  # the strings of ResultStateInit follow, as literals

SIZES = {"sprite": 0x28, "color": 4, "s16": 2, "s16pair": 4, "digitpos": 6, "s32": 4, "f32": 4}


def sprite(raw):
    x, y, tex, frame, nframes, flags = struct.unpack(">hhiiiI", raw[:20])
    r, g, b, a = raw[20:24]
    assert not any(struct.unpack(">4i", raw[24:40]))
    fl = "0" if flags == 0 else ("SPRITE_HIDDEN" if flags == 0x80000000 else "0x%X" % flags)
    return "{ %d, %d, %d, %d, %d, %s, { 0x%02X, 0x%02X, 0x%02X, 0x%02X } }," % (x, y, tex, frame, nframes, fl, r, g, b, a)


def main():
    dol = Dol(DOL)
    out = []
    for i, (addr, decl, kind, count) in enumerate(SPEC):
        end = SPEC[i + 1][0] if i + 1 < len(SPEC) else END
        size = SIZES[kind] * count
        assert addr + size == end, "%s: 0x%X + 0x%X != 0x%X" % (decl, addr, size, end)
        data = dol.read(addr, size)
        out.append("// 0x%08X (base + 0x%X)" % (addr, addr - BASE))
        out.append(decl + " = {")
        if kind == "sprite":
            for k in range(count):
                out.append("    " + sprite(data[k * 0x28 : (k + 1) * 0x28]))
        elif kind == "color":
            for k in range(count):
                out.append("    { 0x%02X, 0x%02X, 0x%02X, 0x%02X }," % tuple(data[k * 4 : k * 4 + 4]))
        elif kind == "s16pair":
            for k in range(count):
                out.append("    { %d, %d }," % struct.unpack(">hh", data[k * 4 : k * 4 + 4]))
        elif kind == "digitpos":
            for k in range(count):
                out.append("    { %d, %d, %d }," % struct.unpack(">hhh", data[k * 6 : k * 6 + 6]))
        elif kind in ("s16", "s32"):
            vals = struct.unpack(">%d%s" % (count, "h" if kind == "s16" else "i"), data)
            for k in range(0, count, 8):
                out.append("    " + ", ".join(str(v) for v in vals[k : k + 8]) + ",")
        elif kind == "f32":
            vals = struct.unpack(">%df" % count, data)
            for k in range(0, count, 4):
                out.append("    " + ", ".join(c_float(v) or "0.0f" for v in vals[k : k + 4]) + ",")
        out.append("};")
        out.append("")
    with open("src/wrResultData.h", "w", newline="\n") as f:
        f.write("// Generated by tools/gen_result_data.py from the DOL: the .data tables of wrResult.c.\n\n" + "\n".join(out))


if __name__ == "__main__":
    main()
