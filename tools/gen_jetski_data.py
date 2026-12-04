#!/usr/bin/env python3
# Generates src/wrjetskiData.h from the DOL: the per-character tuning tables of wrjetski.c's .rodata.
# Every table is 8 values wide, one per character. Run from wrbs-decomp.
#   usage: gen_jetski_data.py
import struct

DOL = "orig/GWRE01/sys/main.dol"
OUT = "src/wrjetskiData.h"
START = 0x80171788
END = 0x80172348

# offset from START, name, type, leading dimensions (before the [8]), comment
# Gaps are filled with lbl_<address> tables, which no function found uses.
# The lbl_ tables listed here are read by other TUs at their own address (the original folds their offset
# from the pool base into the relocation, as for a separate object), so they are separate globals.
TABLES = [
    (0x000, "ImpactAnimThresholds", "f32", (3, 6), "TODO"),
    (0x240, "TipOverMinUpY", "f32", (), "CheckJetSkiCrash (wrRiderAnim): the jet ski tips over below this up y, without the triggers held"),
    (0x260, "StandingFallMinUpY", "f32", (), "The rider falls below this up y in a handstand or standing"),
    (0x280, "BackwardsFallMinUpY", "f32", (), "The rider falls below this up y riding backwards or in a flip sub"),
    (0x2A0, "DefaultImpactThresholds", "f32", (3, 6), "TODO"),
    (0x4E0, "WetTipOverMinUpY", "f32", (), "The jet ski tips over below this up y while it is wet (wrRiderPlayer, wrRiderCpu, wrRaceSfx)"),
    (0x500, "AirGravityScale", "f32", (), "Scales the gravity in the air"),
    (0x520, "TurboAirGravityDrag", "f32", (), "Times the speed, taken off the gravity in the air with a turbo"),
    (0x560, "CrouchStickLimit", "f32", (), "The stick x limit when crouching, and the full turn with a turbo (wrRiderPlayer too)"),
    (0x580, "TriggerTurnRange", "f32", (), "The trigger value that gives the whole extra turn past ThrottleStickLimit"),
    (0x5A0, "ThrottleStickLimit", "f32", (), "The stick x limit with the throttle held, and the full turn (wrRiderPlayer too)"),
    (0x5C0, "HoldOnThrottleScale", "f32", (), "Scales the throttle force in these rider animations"),
    (0x5E0, "StandingThrottleScale", "f32", (), "Standing or riding backwards"),
    (0x600, "HandstandThrottleScale", "f32", (), None),
    (0x620, "PitchTorqueOffAxisFalloff", "f32", (), None),
    (0x640, "PitchTorqueGainFwd", "f32", (), None),
    (0x660, "PitchTorqueGainBack", "f32", (), None),
    (0x680, "RampRollTrickTorque", "f32", (), "The torque of a barrel roll from a ramp, and of every CPU roll (wrJetSkiCpu)"),
    (0x6A0, "RollTrickTorque", "f32", (), "The torque of a barrel roll off a wave"),
    (0x6C0, "FlipTrickTorque", "f32", (), "The torque of a flip (wrJetSkiCpu too)"),
    (0x6E0, "StationFactorNear", "f32", (), None),
    (0x700, "StationFactorFar", "f32", (), None),
    (0x720, "CpuStationFactorNear", "f32", (), None),
    (0x740, "CpuStationFactorFar", "f32", (), None),
    (0x760, "TurnBoostMaxSpeed", "f32", (), None),
    (0x780, "TurnBoostAmount", "f32", (), None),
    (0x7A0, "LowSpeedYawGain", "f32", (), "Times the stick x, the yaw force below 30 km/h or against a wall"),
    (0x7C0, "lbl_80171F48", "f32", (), "Copied to JetSki.field147_0xea8"),
    (0x7E0, "TurnTightnessLoose", "f32", (), "The turn tightness goes from Loose to Tight with the handling setting"),
    (0x800, "TurnTightnessTight", "f32", (), None),
    (0x820, "NoThrottleTurnTightness", "f32", (), None),
    (0x840, "CpuTurnTightness", "f32", (), None),
    (0x860, "ZeroSpeedThrustRatioMin", "f32", (), "Min to Max with the acceleration setting"),
    (0x880, "ZeroSpeedThrustRatioMax", "f32", (), None),
    (0x8A0, "CpuZeroSpeedThrustRatio", "f32", (), None),
    (0x8C0, "TurboEffectModifierMin", "f32", (), None),
    (0x8E0, "TurboEffectModifierMax", "f32", (), None),
    (0x900, "CpuTurboEffectModifier", "f32", (), None),
    (0x920, "PeakThrustSpeedMax", "f32", (), "km/h"),
    (0x940, "PeakThrustSpeedMin", "f32", (), None),
    (0x960, "CpuPeakThrustSpeed", "f32", (), None),
    (0x980, "LateralVelocityRetentionMin", "f32", (), "Min to Max with the grip setting"),
    (0x9A0, "LateralVelocityRetentionMax", "f32", (), None),
    (0x9C0, "CpuLateralVelocityRetention", "f32", (), None),
    (0x9E0, "MaxSpeedModifierMin", "f32", (), None),
    (0xA00, "MaxSpeedModifierMax", "f32", (), None),
    (0xA20, "CpuMaxSpeedModifier", "f32", (), None),
    (0xA40, "BaseSpeedFactorOffset", "f32", (), None),
    (0xA60, "CpuBaseSpeedFactorOffset", "f32", (), None),
    (0xA80, "SlipRollGainMin", "f32", (), None),
    (0xAA0, "SlipRollGainMax", "f32", (), None),
    (0xAC0, "CpuSlipRollGain", "f32", (), None),
    (0xAE0, "SideSlipGainMin", "f32", (), None),
    (0xB00, "SideSlipGainMax", "f32", (), None),
    (0xB20, "CpuSideSlipGain", "f32", (), None),
    (0xB40, "lbl_801722C8", "f32", (), "Times lbl_801722E8, the stun frames per unit of a hit by another jet ski"),
    (0xB60, "lbl_801722E8", "f32", (), None),
    (0xB80, "lbl_80172308", "s32", (), None),
    (0xBA0, "AirTrickGravityScale", "f32", (), "Scales the gravity in a roll windup and in dive states 1, 2 and 4"),
]


GLOBALS = {"TipOverMinUpY", "StandingFallMinUpY", "BackwardsFallMinUpY", "WetTipOverMinUpY", "CrouchStickLimit",
           "ThrottleStickLimit", "RampRollTrickTorque", "FlipTrickTorque"}


def main():
    d = open(DOL, "rb").read()
    offs = struct.unpack(">18I", d[0:72])
    addrs = struct.unpack(">18I", d[72:144])
    sizes = struct.unpack(">18I", d[144:216])

    def read(addr, n, kind):
        for o, a, s in zip(offs, addrs, sizes):
            if a <= addr < a + s:
                return struct.unpack(">%d%s" % (n, kind), d[o + addr - a : o + addr - a + 4 * n])
        raise ValueError(hex(addr))

    def fmt(x):
        if isinstance(x, int):
            return str(x)
        for digits in range(1, 10):
            s = "%.*g" % (digits, x)
            if struct.pack(">f", float(s)) == struct.pack(">f", x):
                break
        if "e" in s:
            s = ("%.10f" % float(s)).rstrip("0")
            if s.endswith("."):
                s += "0"
            return s + "f"
        if "." in s:
            return s + "f"
        return s + ".0f"

    def row(addr, typ):
        return "{%s}" % ", ".join(fmt(v) for v in read(addr, 8, "i" if typ == "s32" else "f"))

    def emit(out, off, name, typ, dims, comment):
        if comment:
            out.append("// " + comment)
        addr = START + off
        storage = "" if name in GLOBALS else "static "
        prefix = "%sconst %s %s%s[8]" % (storage, typ, name, "".join("[%d]" % n for n in dims))
        if not dims:
            out.append("%s = %s;" % (prefix, row(addr, typ)))
            return 0x20
        out.append(prefix + " = {")
        if len(dims) == 1:
            for i in range(dims[0]):
                out.append("    %s," % row(addr + i * 0x20, typ))
            n = dims[0]
        else:
            for i in range(dims[0]):
                out.append("    {")
                for j in range(dims[1]):
                    out.append("        %s," % row(addr + (i * dims[1] + j) * 0x20, typ))
                out.append("    },")
            n = dims[0] * dims[1]
        out.append("};")
        return n * 0x20

    out = ["// Generated by tools/gen_jetski_data.py from the DOL.", "",
           "// Tuning tables, each for [character] in its last dimension.", ""]
    off = 0
    for toff, name, typ, dims, comment in TABLES + [(END - START, None, None, None, None)]:
        assert toff >= off, name
        if toff > off:
            n = (toff - off) // 0x20
            off += emit(out, off, "lbl_%08X" % (START + off), "f32", (n,) if n > 1 else (), "Not used by any function found")
            out.append("")
        if name is None:
            break
        off += emit(out, toff, name, typ, dims, comment)
        out.append("")
    with open(OUT, "w", newline="\n") as f:
        f.write("\n".join(out))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
