#!/usr/bin/env python3
# Generates src/wrMainMenuData.h to src/wrMainMenuData4.h from the DOL: the .rodata of wrMainMenu.c,
# 0x80172348-0x80173390, which the unit's
# code addresses from one pooled base (CourseMenuOrder). MWCC puts each object on a 4-byte boundary, so an s16
# array of odd length is followed by 2 bytes of padding; asserts check that the padding is zero and that each object
# ends where the next one starts. Run from wrbs-decomp.
#   usage: gen_mainmenu_data.py
#
# Objects named lbl_<address> whose comment says "layout unknown" are dtk's ranges, or the rest of one after the
# arrays that we know: no function that reads them is written yet, so their boundaries and types are placeholders.
# A static array of 8 bytes or less would go to .sdata2, so those are written as globals declared extern first,
# which keeps them in .rodata (as RiderUpdateRewardCeremony's stunt table) and still pooled.
# The objects from CharMoviesPathArray on go to wrMainMenuData2.h, included just before CharacterSelectUpdate: the
# literals of CharMoviesPathArray are in .data after OptionsSubmenuDescriptors, so the table is defined there, and the
# objects after it with it, since .rodata keeps definition order. None of them is used earlier in the file.
# The initializers of local arrays ("local") are not written: the functions' own initializers are them. They sit
# between the static objects, so the objects after each one go to a later header (see HEADERS).
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dump_data import Dol, DOL, c_float

# address, declaration, kind, number of elements of that kind, comment
SPEC = [
    (0x80172348, "CourseMenuOrder[18]", "s16", 18, ""),
    (0x8017236C, "GhostIconBobOffsets[8]", "s16", 8, "by frame of the bob"),
    (0x8017237C, "ReadyArrowBobOffsets[8]", "f32", 8, "by MultiplayerReadyArrowFrame"),
    (0x8017239C, "CharSelectIconOutScales[8][40]", "f32", 320, "by icon and frame of the transition out"),
    (0x8017289C, "CourseIconOutScales[8][40]", "f32", 320, "by icon and frame of the transition out"),
    (0x80172D9C, "CharMoviesPathArray[8]", "str", 8, ""),
    (0x80172DBC, "CharSelectIconDescriptors[8]", "s16", 8, "the portraits, by character"),
    (0x80172DCC, "CharSelectNameDescriptors[8]", "s16", 8, "the name and crew chief banners, by character"),
    (0x80172DDC, "MenuModeTitleDescriptors[6]", "s16", 6, "by game kind"),
    (0x80172DE8, "MenuDifficultyTitleDescriptors[3]", "s16", 3, "by difficulty"),
    (0x80172DF0, "CustomColorSwatchX[4]", "s16", 4, ""),
    (0x80172DF8, "CustomizeModeTitleDescriptors[6]", "s16", 6, "by game kind"),
    (0x80172E04, "CustomizeDifficultyTitleDescriptors[3]", "s16", 3, "by difficulty"),
    (0x80172E0C, "CustomizeCharNameDescriptors[8]", "s16", 8, "by character"),
    (0x80172E1C, "CustomizeRowDescriptors[3]", "s16", 3, "by customize row"),
    (0x80172E24, "MultiplayerDifficultyTitleDescriptors[3]", "s16", 3, "by difficulty"),
    (0x80172E2C, "MultiplayerCharNameDescriptors[8]", "s16", 8, "the name and crew chief banners, by character"),
    (0x80172E3C, "lbl_80172E3C[4]", "local", 4, "the initializer of used in MultiplayerCharacterSelectUpdate"),
    (0x80172E4C, "MultiplayerCustomizeRowDescriptors[3]", "s16", 3, "color, acceleration, handling"),
    (0x80172E54, "CustomColorDescriptors[32]", "s16", 32, "by character * 4 + custom color"),
    (0x80172E94, "lbl_80172E94[46]", "local", 46, "the initializers of the local position arrays of DrawMultiplayerCharSelectPickPanel"),
    (0x80172F4C, "lbl_80172F4C[4]", "local", 4, "the initializer of xs in DrawMultiplayerCustomColorSwatches"),
    (0x80172F5C, "lbl_80172F5C[4]", "local", 4, "the initializer of ys in DrawMultiplayerCustomColorSwatches"),
    (0x80172F6C, "lbl_80172F6C[68]", "local", 68, "the initializers of the local position arrays of DrawMultiplayerCharSelectCustomizePanel, then xs, ys and used in MultiplayerCharacterSelectDraw"),
    (0x8017307C, "CourseFirstDifficulty[10]", "s16", 10, "by course: the lowest difficulty whose course list has it"),
    (0x80173090, "CourseIconDescriptors[8][2]", "x32", 16, "by course menu position: descriptor, then a color"),
    (0x801730D0, "RankDescriptors[8]", "s16", 8, "by finishing place"),
    (0x801730E0, "DayTableRaceDescriptors[7]", "s16", 7, "the championship day table: by race, the race number of the row"),
    (0x801730F0, "WeatherSelectorLabelDescriptors[5]", "s16", 5, "by weather type"),
    (0x801730FC, "lbl_801730FC[5]", "s16", 5, "layout unknown"),
    (0x80173108, "DayTableWeatherDescriptors[5]", "s16", 5, "by weather type: the small weather icon of a row"),
    (0x80173114, "WeatherIconDescriptors[5]", "s16", 5, "by weather type"),
    (0x80173120, "lbl_80173120[32]", "s16", 32, "layout unknown (four tables of 7 and a padding entry?)"),
    (0x80173160, "lbl_80173160[3]", "s16", 3, "layout unknown"),
    (0x80173168, "DayTableWavesDescriptors[5]", "s16", 5, "by wave strength: the waves of the selected race"),
    (0x80173174, "DayTableRaceTitleDescriptors[7]", "s16", 7, "by race: the title of the selected race"),
    (0x80173184, "DayTableTotalY[3]", "s16", 3, "by difficulty: the total points row"),
    (0x8017318C, "DayTableTotalLabelY[3]", "s16", 3, "by difficulty"),
    (0x80173194, "DayTableFirstSelectedWeatherY[3]", "s16", 3, "by difficulty: the first row's big weather icon"),
    (0x8017319C, "DayTableFirstWeatherY[3]", "s16", 3, "by difficulty: the first row's small weather icon"),
    (0x801731A4, "DayTableFirstFrameY[3]", "s16", 3, "by difficulty: the first row's frame"),
    (0x801731AC, "DayTableFirstRowY[3]", "s16", 3, "by difficulty: the first row's race number and points"),
    (0x801731B4, "WeatherIconSlideX[10]", "s16", 10, "by frame of the slide"),
    (0x801731C8, "WeatherSelectorLabelY[5]", "s16", 5, "by weather type"),
    (0x801731D4, "WeatherSelectorIconY[5]", "s16", 5, "by weather type"),
    (0x801731E0, "WeatherNameDescriptors[5]", "s16", 5, "by weather type"),
    (0x801731EC, "lbl_801731EC[108]", "s16", 108, "layout unknown"),
    (0x801732C4, "CourseTitleSpriteDescriptors[8]", "s16", 8, ""),
    (0x801732D4, "CourseSelectDifficultyTitleDescriptors[3]", "s16", 3, "by difficulty"),
    (0x801732DC, "AudioSettingsVolumeBarY[3]", "s16", 3, "music, sound effects, voice"),
    (0x801732E4, "SoundModeDescriptors[3]", "s16", 3, "by SoundMode"),
    (0x801732EC, "AudioSettingsRowDescriptors[6]", "s16", 6, ""),
    (0x801732F8, "AudioSettingsRowY[6]", "s16", 6, ""),
    (0x80173304, "RecordsTabDescriptors[3]", "s16", 3, "by difficulty, for both kinds of records"),
    (0x8017330C, "RecordsCourseTitleSpriteDescriptors[8]", "s16", 8, ""),
    (0x8017331C, "RecordsCourseIconDescriptors[8]", "s16", 8, "by course menu position"),
    (0x8017332C, "RecordsCourseIconX[8]", "s16", 8, ""),
    (0x8017333C, "RecordsCharacterDescriptors[8]", "s16", 8, "by character"),
    (0x8017334C, "RecordsRowCharacterY[4]", "s16", 4, "by records row (three records, then the best lap)"),
    (0x80173354, "RecordsRowTextY[4]", "s16", 4, "by records row"),
    (0x8017335C, "RecordsTabY[6]", "s16", 6, ""),
    (0x80173368, "RecordsPlaceDescriptors[3]", "s16", 3, "by records row"),
    (0x80173370, "RecordsPlaceY[3]", "s16", 3, "by records row"),
    (0x80173378, "RecordsWeatherDescriptors[5]", "s16", 5, "by weather type"),
    (0x80173384, "RecordsTabArrowY[6]", "s16", 6, ""),
]
END = 0x80173390  # wrPause.c's PauseLineY follows

# The headers: the first address of each, its file, and where the source includes it. The local initializers
# ("local" in SPEC) are emitted by MWCC into .rodata when their function is compiled, so each header that follows
# one is included after that function.
HEADERS = [
    (0x80172348, "src/wrMainMenuData.h", "the .rodata of wrMainMenu.c"),
    (0x80172D9C, "src/wrMainMenuData2.h", "the .rodata of wrMainMenu.c from CharMoviesPathArray\n// on, included just before CharacterSelectUpdate"),
    (0x80172E4C, "src/wrMainMenuData3.h", "the .rodata of wrMainMenu.c from\n// MultiplayerCustomizeRowDescriptors on, included just after MultiplayerCharacterSelectUpdate"),
    (0x8017307C, "src/wrMainMenuData4.h", "the .rodata of wrMainMenu.c from CourseFirstDifficulty\n// on, included just after MultiplayerCharacterSelectDraw"),
]

TYPES = {"s16": ("s16", 2), "f32": ("f32", 4), "x32": ("u32", 4), "str": ("char* const", 4), "local": ("u32", 4)}


def main():
    dol = Dol(DOL)
    outs = [[] for _ in HEADERS]
    for i, (addr, decl, kind, count, comment) in enumerate(SPEC):
        out = outs[max(k for k, h in enumerate(HEADERS) if h[0] <= addr)]
        end = SPEC[i + 1][0] if i + 1 < len(SPEC) else END
        ctype, esize = TYPES[kind]
        size = esize * count
        padded = (size + 3) & ~3
        assert addr + padded == end, "%s: 0x%X + 0x%X != 0x%X" % (decl, addr, padded, end)
        assert not any(dol.read(addr + size, padded - size)), "%s: nonzero padding" % decl
        if kind == "local":
            assert addr not in [h[0] for h in HEADERS], "%s: a header can't start with a local initializer" % decl
            continue
        data = dol.read(addr, size)
        out.append("// 0x%08X" % addr + (": " + comment if comment else ""))
        if size <= 8:
            out.append("extern const %s %s[];" % (ctype, decl.split("[")[0]))
            out.append("const %s %s = {" % (ctype, decl))
        else:
            out.append("static const %s %s = {" % (ctype, decl))
        if kind == "s16":
            vals = struct.unpack(">%dh" % count, data)
            for k in range(0, count, 10):
                out.append("    " + ", ".join(str(v) for v in vals[k : k + 10]) + ",")
        elif kind == "x32":
            vals = struct.unpack(">%dI" % count, data)
            for k in range(0, count, 6):
                out.append("    " + ", ".join("0x%08X" % v for v in vals[k : k + 6]) + ",")
        elif kind == "f32":
            vals = struct.unpack(">%df" % count, data)
            for k in range(0, count, 8):
                out.append("    " + ", ".join(c_float(v) or "0.0f" for v in vals[k : k + 8]) + ",")
        elif kind == "str":
            ptrs = struct.unpack(">%dI" % count, data)
            for k in range(0, count, 4):
                out.append("    " + ", ".join('"%s"' % dol.cstr(p) for p in ptrs[k : k + 4]) + ",")
        out.append("};")
        out.append("")
    for (_, path, desc), out in zip(HEADERS, outs):
        with open(path, "w", newline="\n") as f:
            f.write("// Generated by tools/gen_mainmenu_data.py from the DOL: %s.\n\n" % desc + "\n".join(out))


if __name__ == "__main__":
    main()
