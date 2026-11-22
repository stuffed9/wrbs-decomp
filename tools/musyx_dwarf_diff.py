"""Lists where our MusyX functions differ from musyxD.a's DWARF: return and parameter types, and the
names and types of the locals declared at the top of each function.

The debug library's DWARF has every function's signature and locals; a return type or a local that
differs can change the code of a caller that inlines the function, even when the function itself
matches (see docs/matching/headers-and-sdk.md).

  usage: musyx_dwarf_diff.py [<unit> ...]      (default: every unit with a DWARF dump)
  e.g.:  musyx_dwarf_diff.py seq stream

It reads build/musyxlib/dwarf/<unit>.c; make one with
  build/tools/dtk.exe dwarf dump build/musyxlib/dbg/<unit>.o -o build/musyxlib/dwarf/<unit>.c
after extracting musyxD.a with tools/extract_ar.py.
The debug build is a slightly newer MusyX than the game's, so some differences are real version
differences: compare against the asm before you change a function that already matches.
Typedef names are mapped to the DWARF's base types (u32 -> unsigned long...); enums print as
their body in the DWARF and always differ.
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TYPES = {"u32": "unsigned long", "s32": "long", "u8": "unsigned char", "s8": "signed char", "u16": "unsigned short",
         "s16": "signed short", "f32": "float", "f64": "double", "int": "int", "u64": "unsigned long long",
         "BOOL": "int", "SND_VOICEID": "unsigned long", "SND_SEQID": "unsigned long", "SND_STREAMID": "unsigned long",
         "SND_GROUPID": "unsigned short", "SND_SONGID": "unsigned short", "SND_FXID": "unsigned short",
         "SND_SAMPLEID": "unsigned short", "char": "char", "void": "void"}
DECL = re.compile(r"^    ((?:static |const |volatile )*(?:struct |union )?\w+)(\s+\**\s*|\s*\*+\s*)(\w+)((?:\[[^\]]*\])*)( = [^;]*)?;\s*(//.*)?$")
FUNC_DW = re.compile(r"^(?:static )?([\w\s\*]+?)\b(\w+)\(([^)]*(?:\([^)]*\)[^)]*)*)\) \{\n((?:    .*\n)*?)\}", re.M)
FUNC_SRC = re.compile(r"^(?:static )?(?:inline )?([\w\*]+(?:\s*\*)*)\s+(\**)(\w+)\(([^)]*(?:\([^)]*\)[^)]*)*)\)\s*\{\n(.*?)^\}", re.M | re.S)


def norm(t):
    t = re.sub(r"\b(struct|union|enum|const|volatile|static|register|inline)\b", "", t).strip()
    stars = t.count("*")
    base = t.replace("*", "").strip()
    return TYPES.get(base, base) + "*" * stars


def params(p):
    p = p.strip()
    if p in ("", "void"):
        return []
    out = []
    depth = 0
    cur = ""
    for ch in p:  # split on top-level commas only (function pointer parameters have their own)
        depth += ch == "("
        depth -= ch == ")"
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    res = []
    for a in out:
        a = re.sub(r"/\*.*?\*/", "", a).strip()
        if "(" in a:
            res.append("fnptr")
            continue
        m = re.match(r"(.*?)(\w+)$", a)
        res.append(norm(m.group(1)) if m else norm(a))
    return res


def unit_diff(unit):
    dwf = os.path.join(ROOT, "build", "musyxlib", "dwarf", unit + ".c")
    srcf = os.path.join(ROOT, "src", "musyx", unit + ".c")
    if not (os.path.exists(dwf) and os.path.exists(srcf)):
        return
    dw = open(dwf, encoding="utf-8", errors="replace").read()
    src = open(srcf, encoding="utf-8").read()
    dfuncs = {}
    for m in FUNC_DW.finditer(dw):
        locs = [(lm.group(2), norm(lm.group(1)) + lm.group(3))
                for lm in re.finditer(r"^    ([^/].*?)\b(\w+)((?:\[\w+\])*); //", m.group(4), re.M)]
        dfuncs[m.group(2).lower()] = (norm(m.group(1)), params(m.group(3)), locs)
    for m in FUNC_SRC.finditer(src):
        name = m.group(3)
        d = dfuncs.get(name.lower())
        if d is None:
            continue
        ret = norm(m.group(1) + m.group(2))
        sig = params(m.group(4))
        if (ret, sig) != (d[0], d[1]):
            print("%s.%s: signature\n    dwarf: %s (%s)\n    ours:  %s (%s)" % (unit, name, d[0], ", ".join(d[1]), ret, ", ".join(sig)))
        locs = []
        for line in m.group(5).split("\n"):
            if line.strip() == "":
                continue
            lm = DECL.match(line)
            if not lm:
                break
            locs.append((lm.group(3), norm(lm.group(1) + lm.group(2)) + lm.group(4)))
        # The DWARF also lists the locals of nested blocks after the function's own, so ours only
        # have to be a prefix of its list; a missing last local doesn't show (McmdSetAgeCounterSpeed's `time`).
        if [(a.lower(), b) for a, b in locs] != [(a.lower(), b) for a, b in d[2][:len(locs)]]:
            print("%s.%s: locals\n    dwarf: %s\n    ours:  %s" % (unit, name, d[2], locs))


def main():
    units = sys.argv[1:] or sorted(os.path.basename(f)[:-2] for f in glob.glob(os.path.join(ROOT, "build", "musyxlib", "dwarf", "*.c")))
    for u in units:
        unit_diff(u)


main()
