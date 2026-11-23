#!/usr/bin/env python3
# Compiles a MusyX unit the way musyxD.a was built and compares each function with the debug library's copy.
# The debug copy is a second target: a source that matches both it and the game is much more likely right.
#   usage: musyx_debug_diff.py <unit> [function ...] [--opts "flags"] [--cc 1.2.5]
#   e.g.:  musyx_debug_diff.py synthmacros            (one line per function that differs, then the totals)
#          musyx_debug_diff.py synthmacros DoSetPitch (the diff of DoSetPitch)
# Debug flags: our MusyX command line with -opt off (level 0 with the peephole pass) and -g instead of -O4,p,
# -inline off, and MUSY_DEBUG_BUILD instead of NDEBUG, which turns the MUSY_* macros into OSPanic/OSReport calls.
# -g changes the code (parameter copies are kept and used); without it only a quarter of synthmacros matched.
# Call targets are compared without case (musyxD.a has macHandle where the game's names are MacHandle), and the
# line number passed to OSPanic is ignored. Needs build/musyxlib/dbg/<unit>.o (extracted from musyxD.a).
import argparse
import difflib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from func_diff import read_function

DTK = os.path.abspath(os.path.join("build", "tools", "dtk.exe"))
NINJA = os.path.join(os.path.dirname(sys.executable), "ninja.exe")
TMP = os.path.join("build", "musyx_debug")


def norm(lines):
    out = []
    for x in lines:
        x = re.sub(r'("[^"]*"|\S+)@(ha|l|sda21)', r"SYM@\2", x)
        x = re.sub(r"^(bl?) ([\w$]+)", lambda m: m.group(1) + " " + m.group(2).lower(), x)
        out.append(x)
    for i, x in enumerate(out):
        if x.startswith("bl ospanic"):
            for j in range(max(0, i - 6), i):
                if out[j].startswith("li r4, "):
                    out[j] = "li r4, LINE"
    return out


def functions(path):
    return re.findall(r"^\.fn ([\w$]+),", open(path).read(), re.M)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("unit", help="MusyX unit name, e.g. synthmacros")
    ap.add_argument("functions", nargs="*", help="show the diff of these functions")
    ap.add_argument("--opts", default="-opt off -g", help="optimization flags instead of -O4,p")
    ap.add_argument("--cc", default="1.2.5", help="compiler version")
    args = ap.parse_args()

    os.makedirs(TMP, exist_ok=True)
    target_o = os.path.join("build", "musyxlib", "dbg", args.unit + ".o")
    if not os.path.exists(target_o):
        sys.exit(f"{target_o} not found")
    target_s = os.path.join(TMP, args.unit + "_target.s")
    ours_o = os.path.join(TMP, args.unit + ".o")
    ours_s = os.path.join(TMP, args.unit + ".s")
    subprocess.run([DTK, "elf", "disasm", target_o, target_s], capture_output=True, check=True)

    obj = f"build/GWRE01/src/musyx/{args.unit}.o"
    cmds = subprocess.run([NINJA if os.path.exists(NINJA) else "ninja", "-t", "commands", obj],
                          capture_output=True, text=True).stdout.splitlines()
    cmd = [c for c in cmds if "mwcceppc" in c][-1].replace(" -MMD", "")
    cmd = cmd.replace("GC\\1.2.5\\", "GC\\" + args.cc + "\\")
    cmd = cmd.replace("-O4,p", args.opts).replace("-inline auto", "-inline off")
    cmd = cmd.replace("-DNDEBUG=1", "-DMUSY_DEBUG_BUILD")
    cmd = cmd[:cmd.index(" -o ")] + " -o " + ours_o
    if os.path.exists(ours_o):
        os.remove(ours_o)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if not os.path.exists(ours_o):
        sys.exit("compile failed:\n" + r.stdout + r.stderr)
    subprocess.run([DTK, "elf", "disasm", ours_o, ours_s], capture_output=True, check=True)

    ours = {f.lower(): f for f in functions(ours_s)}
    show = {f.lower() for f in args.functions}
    matched, total = 0, 0
    differ = []
    for f in functions(target_s):
        g = ours.get(f.lower())
        if g is None:
            differ.append(f"{f} missing")
            continue
        a = norm(read_function(target_s, f))
        b = norm(read_function(ours_s, g))
        diff = list(difflib.unified_diff(a, b, "debug", "ours", lineterm="", n=3))
        n = sum(1 for x in diff if x[:1] in "+-" and not x.startswith(("+++", "---")))
        total += 1
        if n == 0:
            matched += 1
        else:
            differ.append(f"{g} {n}")
        if f.lower() in show or g.lower() in show:
            print(f"{g}: {n} wrong lines against musyxD.a")
            print("\n".join(diff))
    if not show:
        for line in differ:
            print(line)
        print(f"{args.unit}: {matched} of {total} functions match musyxD.a")


if __name__ == "__main__":
    main()
