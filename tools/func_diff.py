#!/usr/bin/env python3
# Diffs one function of a compiled unit against the original asm, ignoring addresses and
# label names. Rebuilds the unit first (a compiler error is printed and exits 1). Run from wrbs-decomp.
#   usage: func_diff.py <unit> <function> [context lines] [--mask] [--no-build]
#   e.g.   func_diff.py wrSoundQueue QueueVoiceSfx 3
#   --mask      hide differences that are only symbol names (`...bss.0` vs `Name`, `@92` strings), for a
#               unit whose data isn't split yet. A wrong global of the same kind is hidden too, so
#               read the unmasked diff before calling a function done.
#   --no-build  skip the ninja step (score_unit.py builds once for all functions).
#   --version V compare with another build (GWRJ01, WR0925KUS, GWRP01); build.ninja must be configured for it
#               (configure.py --version V; configure.py again to go back to GWRE01).
# The last line, on stderr, is "<function>: N wrong lines" (and the masked count when it differs).

import difflib
import os
import re
import subprocess
import sys

BUILD = os.path.join("build", "GWRE01")
# A symbol with an offset (`lbl_806938DC+0x4@sda21`) keeps the offset: `SYM+0x4@sda21`.
SYMBOL = re.compile(r'("[^"]*"|[\w.$]+)(\+0x[0-9a-fA-F]+)?(@ha|@l|@sda21)')


def read_function(path, fn):
    out = []
    labels = {}
    on = False

    def label(m):
        return labels.setdefault(m.group(0), f"L{len(labels)}")

    for line in open(path):
        line = line.rstrip("\n")
        if re.match(rf"\.fn {re.escape(fn)},", line):
            on = True
            continue
        if not on:
            continue
        if line.startswith(".endfn"):
            break
        m = re.search(r"\*/\t(.*)", line)
        if m:
            out.append(re.sub(r"\.L_\w+", label, m.group(1)))
        elif re.match(r"\.L_\w+:", line):
            out.append(re.sub(r"\.L_\w+", label, line))
    return out


def mask(lines):
    return [SYMBOL.sub(r"SYM\2\3", l) for l in lines]


def wrong_lines(orig, ours):
    """Lines that differ, counting a replaced block once per line of the longer side."""
    wrong = 0
    for tag, a, b, c, d in difflib.SequenceMatcher(None, orig, ours, autojunk=False).get_opcodes():
        if tag != "equal":
            wrong += max(b - a, d - c)
    return wrong


def build(unit):
    ninja = os.path.join(os.path.dirname(sys.executable), "ninja.exe")
    obj = os.path.join(BUILD, "src", unit + ".o").replace("\\", "/")
    r = subprocess.run([ninja if os.path.exists(ninja) else "ninja", obj], capture_output=True, text=True)
    if r.returncode:
        out = (r.stdout + r.stderr).strip()
        if "unknown target" in out:
            out += f"\n(src/{unit}.c is new? Run `{sys.executable} configure.py` once so that ninja knows it.)"
        sys.exit(out)


def main():
    global BUILD
    argv = sys.argv[1:]
    if "--version" in argv:
        i = argv.index("--version")
        argv[i:i + 2] = ["--version=" + argv[i + 1].upper()]
    version = next((a.split("=", 1)[1].upper() for a in argv if a.startswith("--version=")), None)
    argv = [a for a in argv if not a.startswith("--version=")]
    if version:
        BUILD = os.path.join("build", version)
        m = re.search(r"^configure_args = .*--version (\w+)", open("build.ninja").read(), re.M)
        if (m.group(1).upper() if m else "GWRE01") != version:
            sys.exit(f"build.ninja isn't configured for {version}: run configure.py --version {version} first")
    args = [a for a in argv if not a.startswith("--")]
    flags = {a for a in argv if a.startswith("--")}
    if len(args) < 2 or not flags <= {"--mask", "--no-build"}:
        sys.exit(__doc__ or "usage: func_diff.py <unit> <function> [context] [--mask] [--no-build]")
    unit, fn = args[0], args[1]
    context = int(args[2]) if len(args) > 2 else 3
    if "--no-build" not in flags:
        build(unit)
    ours_s = os.path.join(BUILD, "func_diff", unit + ".s")
    os.makedirs(os.path.dirname(ours_s), exist_ok=True)
    dtk = os.path.abspath(os.path.join("build", "tools", "dtk.exe"))
    r = subprocess.run([dtk, "elf", "disasm", os.path.join(BUILD, "src", unit + ".o"), ours_s],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"dtk could not read {BUILD}/src/{unit}.o (not built?):\n{r.stdout}{r.stderr}")
    orig = read_function(os.path.join(BUILD, "asm", unit + ".s"), fn)
    ours = read_function(ours_s, fn)
    if not ours:
        sys.exit(f"{fn} not found in our {unit}.o")
    if not orig:
        sys.exit(f"{fn} not found in the original asm of {unit}")
    raw = wrong_lines(orig, ours)
    masked = wrong_lines(mask(orig), mask(ours))
    if "--mask" in flags:
        orig, ours = mask(orig), mask(ours)
    for line in difflib.unified_diff(orig, ours, "orig", "ours", n=context, lineterm=""):
        print(line)
    note = f"{fn}: {raw} wrong lines"
    if masked != raw:
        note += f" ({masked} with symbol names masked)"
    print(note, file=sys.stderr)


if __name__ == "__main__":
    main()
