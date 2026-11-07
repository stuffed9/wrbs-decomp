"""Convert structs from a Ghidra "Export C header" file into a header in the style of this project.

Usage: ghidra_header_to_c.py <ghidra.h> <out.h> [--config jetski|camera|replayghost|animal|racecontext|buoy|coursecollision|cpuracerstate|weatherparams|staticcollision|wavezone] [--check-c <out check.c>]

Types are mapped to the project's (s32, f32, Vec...), padding is merged into u8 arrays, and the long
Ghidra comments are dropped in favor of offset comments (the comments stay in Ghidra).
Every offset is computed twice, once packed (what Ghidra says) and once with natural alignment
(what the compiler does), and the script fails if they differ.
With --check-c it also writes a C file with an offsetof check for each field, to compile with MWCC.
"""
import re
import sys

# One entry per generated header. "main" is the struct whose size is checked; "name" is the header name
# under include/wr/. "prelude" is emitted before the structs.
CONFIGS = {
    "jetski": dict(
        structs=["PlayerInput", "MovingAvg30", "HullConstraint", "RiderJointLink", "BoneFrame", "PoseSlot",
                 "HullPoint", "RiderJoint", "JetSkiCollisionProbes", "JetSki"],
        main="JetSki", name="jetski", includes=["wr/qvstruct.h"], enum=True,
        prelude=["typedef struct JetSki JetSki;", "typedef struct HullPoint HullPoint;",
                 "typedef struct RiderJoint RiderJoint;", ""]),
    "camera": dict(
        structs=["Camera"], main="Camera", name="camera", includes=[], enum=False,
        prelude=["typedef struct Vec2 {", "    f32 x;", "    f32 y;", "} Vec2;", ""]),
    "replayghost": dict(
        structs=["ReplayGhostPoint", "ReplayGhostAnimal"], main="ReplayGhostAnimal", name="replayghost",
        includes=[], enum=False, prelude=[]),
    "racecontext": dict(
        structs=["LapCheckpointTimes", "RaceContext"], main="RaceContext", name="racecontext", includes=[],
        enum=False, prelude=["typedef struct Buoy Buoy;", ""]),
    "buoy": dict(
        structs=["Buoy"], main="Buoy", name="buoy", includes=["wr/camera.h", "wr/qvstruct.h"],
        enum="BuoyType", prelude=["typedef struct WorldOBB WorldOBB;", ""]),
    "cpuracerstate": dict(
        structs=["CpuRacerState"], main="CpuRacerState", name="cpuracerstate", includes=[], enum=False, prelude=[]),
    "weatherparams": dict(
        structs=["WaterGradientStop", "WaterGradientParams", "WeatherParams"], main="WeatherParams", name="weatherparams",
        includes=[], enum=False, prelude=[]),
    "coursecollision": dict(
        structs=["AABB2", "WorldOBB", "JumpDefinition", "StartLineCollisionInfo", "CourseOutBuoy"],
        main="CourseOutBuoy", name="coursecollision", includes=["wr/qvstruct.h"], enum=False, prelude=[]),
    "animal": dict(
        structs=["AnimalDefinition", "AnimalPrism", "AnimalStruct"], main="AnimalDefinition", name="animal",
        includes=[], enum=False,
        prelude=["typedef struct AnimData AnimData;", "typedef union AnimalCollisionShape AnimalCollisionShape;",
                 "typedef struct WorldOBB WorldOBB;", ""]),
    "staticcollision": dict(
        structs=["StaticCollisionBlock", "CollisionGridDesc", "WallGridHeader", "TerrainGridHeader", "WallSegment",
                 "TerrainTriangle", "RecPipesHeader"],
        main="TerrainTriangle", name="staticcollision", includes=["wr/camera.h"], enum=False, prelude=[]),
    "wavezone": dict(
        structs=["WaveZone"], main="WaveZone", name="wavezone", includes=[], enum=False, prelude=[]),
}
STRUCTS = []
# Not exported: Vector3f is Vec, Matrix34f is Mtx, Matrix44f is Mtx44, Vector2f is Vec2 (defined in the
# camera header) and QvStruct has its own header
EXTERNAL = {"Vec": (12, 4), "QvStruct": (36, 4), "Mtx": (48, 4), "Mtx44": (64, 4), "Vec2": (8, 4),
            "GXColor": (4, 1)}
ALIASES = {"Vector3f": "Vec", "Matrix34f": "Mtx", "Matrix44f": "Mtx44", "Vector2f": "Vec2"}
PRIMS = {
    "float": ("f32", 4), "int": ("s32", 4), "uint": ("u32", 4), "short": ("s16", 2), "ushort": ("u16", 2),
    "byte": ("u8", 1), "sbyte": ("s8", 1), "char": ("char", 1), "bool": ("u8", 1), "s8": ("s8", 1), "u8": ("u8", 1), "u16": ("u16", 2),
    "u32": ("u32", 4), "uchar": ("u8", 1), "s16": ("s16", 2), "s32": ("s32", 4), "f32": ("f32", 4),
    "undefined1": ("u8", 1), "undefined2": ("u16", 2), "undefined4": ("u32", 4), "enum RiderAnim": ("RiderAnim", 4),
    # Ghidra's enum is 2 bytes here: the game stores it as a u16. The header names the enum in a comment
    "enum BuoyType": ("u16", 2),
    "enum CourseOutBuoyType": ("s32", 4),
    "enum AnimalType": ("s16", 2),
}
# Function pointers and other fields that are written by hand
HAND = {
    "riderStateUpdateFunc": ("void (*riderStateUpdateFunc)(JetSki*, s32)", 4),
    "riderStateAnimFrameFunc": ("void (*riderStateAnimFrameFunc)(JetSki*, s32, u32)", 4),
    "updateFunc": ("void (*updateFunc)(s32)", 4),
    "cullAndMatricesFunc": ("void (*cullAndMatricesFunc)(s32)", 4),
}

FIELD_RE = re.compile(r"^\s+(.+?)\s+(\*{0,2})(\w+)((?:\[\d+\])*);(?:\s*/\*.*\*/)?\s*$")


def parse(path):
    text = open(path, encoding="utf-8").read()
    out = {}
    for name in STRUCTS:
        m = re.search(r"^struct %s \{[^\n]*\n(.*?)^\};" % name, text, re.S | re.M)
        if not m:
            sys.exit("struct %s not found" % name)
        fields = []
        for line in m.group(1).splitlines():
            if not line.strip():
                continue
            fname = re.search(r"\(\*(\w+)\)", line)
            if fname and fname.group(1) in HAND:
                decl, size = HAND[fname.group(1)]
                fields.append(dict(ctype=None, decl=decl, name=fname.group(1), count=1, size=size, align=4,
                                   undefined=False))
                continue
            fm = FIELD_RE.match(line)
            if not fm:
                sys.exit("cannot parse in %s: %r" % (name, line))
            gtype, star, fname, dims = fm.groups()
            count = 1
            for d in re.findall(r"\[(\d+)\]", dims):
                count *= int(d)
            fields.append(dict(gtype=gtype, ptr=star, name=fname, count=count, dims=dims,
                               undefined=gtype == "undefined", raw=line))
        out[name] = fields
    return out


def resolve(sizes, f):
    """Fill in the C type, element size and alignment of a field."""
    if f.get("decl"):
        f["elem"] = f["size"]
        return
    g = f["gtype"]
    if f["undefined"]:
        f.update(ctype="u8", elem=1, align=1)
    elif f["ptr"]:
        t = PRIMS[g][0] if g in PRIMS else ALIASES.get(g.replace("struct ", "").replace("union ", ""), g.replace("struct ", "").replace("union ", ""))
        f.update(ctype=t + f["ptr"], elem=4, align=4)
    elif g in PRIMS:
        f.update(ctype=PRIMS[g][0], elem=PRIMS[g][1], align=PRIMS[g][1])
        if g.startswith("enum ") and PRIMS[g][0] != g[5:]:
            f["enumdoc"] = g[5:]
    else:
        sname = ALIASES.get(g.replace("struct ", "").replace("union ", ""), g.replace("struct ", "").replace("union ", ""))
        if sname in EXTERNAL:
            size, align = EXTERNAL[sname]
        elif sname in sizes:
            size, align = sizes[sname]
        else:
            sys.exit("unknown type %r" % g)
        f.update(ctype=sname, elem=size, align=align)


def layout(structs):
    """Compute offsets; return the structs in dependency order with sizes."""
    sizes = {}
    order = []
    pending = list(STRUCTS)
    while pending:
        progress = False
        for name in list(pending):
            try:
                off_packed = 0
                off_nat = 0
                maxalign = 1
                for f in structs[name]:
                    resolve(sizes, f)
                    off_nat = (off_nat + f["align"] - 1) // f["align"] * f["align"] if f.get("align") else off_nat
                    f["offset"] = off_nat
                    if off_nat != off_packed:
                        sys.exit("%s.%s: natural offset 0x%X != packed offset 0x%X" %
                                 (name, f["name"], off_nat, off_packed))
                    f["total"] = f["elem"] * f["count"]
                    off_nat += f["total"]
                    off_packed += f["total"]
                    maxalign = max(maxalign, f.get("align", 4))
                size = (off_nat + maxalign - 1) // maxalign * maxalign
                if size != off_nat:
                    sys.exit("%s: tail padding needed (0x%X -> 0x%X)" % (name, off_nat, size))
                sizes[name] = (size, maxalign)
                order.append(name)
                pending.remove(name)
                progress = True
            except KeyError:
                # needs a struct that is not laid out yet
                pass
            except SystemExit as e:
                if "unknown type" in str(e):
                    continue
                raise
        if not progress:
            sys.exit("cannot resolve: %s" % pending)
    return order, sizes


def parse_enum(path, name, prefix):
    """RiderAnim gets an ANIM_ prefix: names like IDLE and SAD are too generic for the global scope."""
    text = open(path, encoding="utf-8").read()
    m = re.search(r"typedef enum %s \{[^\n]*\n(.*?)\} %s;" % (name, name), text, re.S)
    lines = ["typedef enum %s {" % name]
    ents = re.findall(r"(\w+)=(-?\d+)", m.group(1))
    for i, ent in enumerate(ents):
        lines.append("    %s%s = %s%s" % ((prefix,) + ent + ("," if i < len(ents) - 1 else "",)))
    lines += ["} %s;" % name, ""]
    return lines


def merge_padding(fields):
    """Merge runs of undefined bytes into one u8 array."""
    out = []
    for f in fields:
        # The code indexes this as a 2x2 array (see wrhudmap.c), Ghidra has four fields
        if f["name"].startswith("headingMtx2d_"):
            if f["name"] == "headingMtx2d_1":
                out.append(dict(f, name="headingMtx2d", dims="[2][2]", count=4))
            continue
        if f["undefined"] and out and out[-1]["undefined"]:
            out[-1]["count"] += 1
            out[-1]["total"] += 1
        else:
            out.append(dict(f))
    for f in out:
        if f["undefined"]:
            f["name"] = "unk%X" % f["offset"]
    return out


def emit(structs, order, sizes, enum_lines, cfg):
    main_name = cfg["main"]
    guard = "WR_%s_H" % cfg["name"].upper()
    lines = [
        "#ifndef " + guard,
        "#define " + guard,
        "",
        "// Generated by tools/ghidra_header_to_c.py from the Ghidra export of %s. Field names are Ghidra's;" % main_name,
        "// a Maybe in a name means that it is not certain.",
        "",
        "#include <dolphin.h>",
    ]
    lines += ["#include <%s>" % inc for inc in cfg["includes"]]
    lines += [""] + cfg["prelude"]
    lines += enum_lines
    for name in order:
        fields = merge_padding(structs[name])
        lines.append("typedef struct %s {" % name)
        for f in fields:
            if f.get("decl"):
                lines.append("    %s; // 0x%X" % (f["decl"], f["offset"]))
                continue
            t = f["ctype"]
            sp = " "
            dims = f["dims"] if not f["undefined"] else "[%d]" % f["count"]
            if f["undefined"] and f["count"] == 1:
                dims = ""
            doc = ", ::%s" % f["enumdoc"] if f.get("enumdoc") else ""
            lines.append("    %s%s%s%s; // 0x%X%s" % (t, sp, f["name"], dims, f["offset"], doc))
        lines.append("} %s;" % name)
        lines.append("")
    size = sizes[main_name][0]
    lines += [
        "// Fails to compile (negative array size) when the size is wrong",
        "typedef char %sSizeCheck[sizeof(%s) == 0x%X ? 1 : -1];" % (main_name, main_name, size),
        "",
        "#endif // " + guard,
        "",
    ]
    return "\n".join(lines)


def emit_check(structs, order, sizes, header_include):
    lines = ["#include <stddef.h>", '#include "%s"' % header_include, ""]
    n = 0
    for name in order:
        for f in merge_padding(structs[name]):
            lines.append("typedef char C%d[offsetof(%s, %s) == 0x%X ? 1 : -1];" % (n, name, f["name"], f["offset"]))
            n += 1
        lines.append("typedef char C%d[sizeof(%s) == 0x%X ? 1 : -1];" % (n, name, sizes[name][0]))
        n += 1
    return "\n".join(lines) + "\n"


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    global STRUCTS
    cfg = CONFIGS[sys.argv[sys.argv.index("--config") + 1]] if "--config" in sys.argv else CONFIGS["jetski"]
    STRUCTS = cfg["structs"]
    structs = parse(sys.argv[1])
    order, sizes = layout(structs)
    # cross-check against the offsets Ghidra put in the auto names (fieldN_0xNN)
    for name in order:
        for f in structs[name]:
            m = re.match(r"field\d+_0x([0-9a-f]+)$", f["name"])
            if m and int(m.group(1), 16) != f["offset"]:
                sys.exit("%s.%s is at 0x%X" % (name, f["name"], f["offset"]))
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as fh:
        fh.write(emit(structs, order, sizes, parse_enum(sys.argv[1], "RiderAnim" if cfg["enum"] is True else cfg["enum"],
                                              "ANIM_" if cfg["enum"] is True else "") if cfg["enum"] else [], cfg))
    if "--check-c" in sys.argv:
        with open(sys.argv[sys.argv.index("--check-c") + 1], "w", encoding="utf-8", newline="\n") as fh:
            fh.write(emit_check(structs, order, sizes, "wr/%s.h" % cfg["name"]))
    print("%s size 0x%X, %d structs" % (cfg["main"], sizes[cfg["main"]][0], len(order)))


main()
