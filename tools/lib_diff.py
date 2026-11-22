"""Diffs functions of our .o against the same functions in a reference library object.

The MusyX SDK's musyx.a has the game's MusyX code with every static function kept, so a static
helper that the game's linker dropped after inlining it can still be checked on its own.
Names are compared case-insensitively (we capitalize the MusyX names), relocations are masked.

  usage: lib_diff.py <our .o> <reference .o> [function ...] [--all] [-v]
  e.g.:  lib_diff.py build/GWRE01/src/musyx/synthmacros.o build/musyxlib/rel/synthmacros.o --all
Extract the reference objects with tools/extract_ar.py.
"""
import difflib
import os
import re
import subprocess
import sys

OBJDUMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "binutils", "powerpc-eabi-objdump.exe")


def functions(path):
    out = subprocess.run([OBJDUMP, "-dr", path], capture_output=True, text=True).stdout
    funcs = {}
    cur = None
    for line in out.splitlines():
        m = re.match(r"^[0-9a-f]+ <([^>]+)>:", line)
        if m:
            cur = m.group(1).lower()
            funcs[cur] = []
            continue
        if cur is None:
            continue
        m = re.match(r"^\s+[0-9a-f]+:\s+(?:[0-9a-f]{2} ){4}\s*(.*)$", line)
        if m:
            ins = m.group(1).split("<")[0].strip()
            ins = re.sub(r"\b[0-9a-f]+ $", "", ins)  # branch target address
            if ins.startswith(("b", "bl")) and re.match(r"^b\w*\s+[0-9a-f]+$", ins):
                ins = ins.split()[0]
            funcs[cur].append(re.sub(r"\s+", " ", ins))
        elif "R_PPC" in line and funcs[cur]:
            funcs[cur][-1] += "  ; reloc"
    return funcs


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    verbose = "-v" in sys.argv
    ours, ref = functions(args[0]), functions(args[1])
    names = [n.lower() for n in args[2:]] if len(args) > 2 else sorted(set(ours) & set(ref))
    for n in names:
        if n not in ours or n not in ref:
            print(f"{n}: missing in {'ours' if n not in ours else 'reference'}")
            continue
        a, b = ref[n], ours[n]
        if a == b:
            print(f"{n}: match")
            continue
        diff = [l for l in difflib.unified_diff(a, b, "ref", "ours", n=1, lineterm="") if l[:1] in "+-" and l[:3] not in ("---", "+++")]
        print(f"{n}: {len(diff)} lines differ (ref {len(a)}, ours {len(b)})")
        if verbose:
            for l in difflib.unified_diff(a, b, "ref", "ours", n=2, lineterm=""):
                print("   ", l)


main()
