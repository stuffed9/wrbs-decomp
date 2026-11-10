#!/usr/bin/env python3
# Sets up a decomp-permuter directory for one function, under build/permuter/<function>.
# Run from wrbs-decomp after building. Then run tools/permuter.sh <function>.
#   usage: permuter_setup.py <unit> <function>
#   e.g.   permuter_setup.py wrSoundQueue QueueVoiceSfx
#
# Unlike the permuter's import.py, this works on Windows and keeps static functions
# in base.c (marked inline, or the permuter drops their bodies), so inlined helpers
# still get inlined.

import json
import os
import re
import shlex
import subprocess
import sys

VERSION = "GWRE01"
BUILD = os.path.join("build", VERSION)


def exe(path):
    # Windows can't start a relative path with forward slashes
    return os.path.abspath(path)


def find_cflags(unit):
    # The compile command for src/<unit>.c, from build.ninja
    ninja = open("build.ninja").read().replace("$\n", "")
    m = re.search(rf"build build\\{VERSION}\\src\\{unit}\.o: .*?\n((?:  .*\n)+)", ninja)
    if not m:
        sys.exit(f"no build rule for src/{unit}.c in build.ninja")
    props = dict(re.findall(r"  (\w+) = (.*)", m.group(1)))
    return props["mw_version"].replace("\\", "/"), " ".join(props["cflags"].split())


def preprocess(c_file):
    # MWCC's own preprocessor, so the source sees the same macros as in the real build.
    # m2c and the permuter can't parse the #line directives it leaves.
    out = subprocess.run(
        [exe("build/compilers/GC/1.2.5/mwcceppc.exe"), "-E", "-nosyspath", "-i", "include",
         "-i", "include/libc",
         "-i", f"{BUILD}/include", "-i", os.path.dirname(c_file) or ".", "-lang=c", c_file],
        check=True, capture_output=True, text=True).stdout
    # math.h declares __fpclassifyf with extern "C", which pycparser can't parse.
    out = out.replace('extern "C"', "extern ")
    return "\n".join(l for l in out.splitlines() if not l.startswith("#")) + "\n"


def strip_other_functions(source, keep):
    # Replace the bodies of non-static functions other than `keep` with prototypes
    out = ""
    pos = 0
    fn_re = re.compile(r"^[^\n;{}#]*?\b(\w+)\([^;{}]*\)\s*\{", re.M)
    while True:
        m = fn_re.search(source, pos)
        if not m:
            return out + source[pos:]
        depth = 0
        for end in range(m.end() - 1, len(source)):
            if source[end] == "{":
                depth += 1
            elif source[end] == "}":
                depth -= 1
                if depth == 0:
                    break
        header = source[m.start():m.end() - 1].rstrip()
        if m.group(1) == keep:
            out += source[pos:end + 1]
        elif header.lstrip().startswith("static"):
            # The permuter drops the bodies of other functions unless they're inline
            if "inline" not in header:
                header = header.replace("static", "static inline", 1)
            out += source[pos:m.start()] + header + source[m.end() - 1:end + 1]
        else:
            out += source[pos:m.start()] + header + ";"
        pos = end + 1


def extract_asm(unit, fn):
    lines = open(f"{BUILD}/asm/{unit}.s").read().splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(f".fn {fn},"))
    end = next(i for i in range(start, len(lines)) if lines[i].startswith(f".endfn {fn}"))
    body = "\n".join(lines[start:end + 1])
    return f'.include "macros.inc"\n.text\n.balign 4\n{body}\n'


def main():
    unit, fn = sys.argv[1], sys.argv[2]
    out_dir = os.path.join("build", "permuter", fn)
    os.makedirs(out_dir, exist_ok=True)
    root = os.getcwd().replace("\\", "/")

    base = strip_other_functions(preprocess(f"src/{unit}.c"), fn)
    with open(os.path.join(out_dir, "base.c"), "w") as f:
        f.write(base)

    with open(os.path.join(out_dir, "target.s"), "w") as f:
        f.write(extract_asm(unit, fn))
    subprocess.run([exe("build/binutils/powerpc-eabi-as.exe"), "-mgekko", "-I", f"{BUILD}/include",
                    "-o", os.path.join(out_dir, "target.o"), os.path.join(out_dir, "target.s")],
                   check=True)

    mw_version, cflags = find_cflags(unit)
    # The permuter runs this with bash as: compile.sh input.c -o output.o
    with open(os.path.join(out_dir, "compile.sh"), "w", newline="\n") as f:
        f.write("#!/bin/bash\n")
        f.write(f'cd {shlex.quote(root)}\n')
        f.write(f'build/compilers/{mw_version}/mwcceppc.exe {cflags} -c "$1" -o "$3"\n')
    # Same command for our patched permuter (../tools/decomp-permuter/src/compiler.py), which
    # runs it directly: starting bash costs ~20 ms per candidate on Windows
    with open(os.path.join(out_dir, "compile.json"), "w") as f:
        argv = [exe(f"build/compilers/{mw_version}/mwcceppc.exe"), *shlex.split(cflags),
                "-c", "{c}", "-o", "{o}"]
        json.dump({"cwd": os.getcwd(), "argv": argv}, f, indent=2)

    with open(os.path.join(out_dir, "settings.toml"), "w") as f:
        f.write(f'func_name = "{fn}"\ncompiler_type = "mwcc"\n')

    print(f"Set up {out_dir}. Run: tools/permuter.sh {fn}")


if __name__ == "__main__":
    main()
