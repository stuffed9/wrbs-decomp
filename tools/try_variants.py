#!/usr/bin/env python3
# Tries source variants of one function and prints how many asm lines each one gets wrong, ignoring
# symbol names (so pooled `...bss.0` or `"@92"` don't count). src/<unit>.c is always restored; pass
# --keep to leave the best variant in place. Run from wrbs-decomp after building once.
#   usage: try_variants.py <unit> <function> <variants.py> [--keep]
#          try_variants.py <unit> <function> --decl-orders [--keep]
#
# variants.py defines VARIANTS, a dict of name -> list of (old, new) text replacements applied to
# src/<unit>.c (each old text must be found; write line ends as \n). For example:
#   VARIANTS = {
#       "s32 idx": [("    s16 idx;\n", "    s32 idx;\n")],
#       "swap": [("a = 1;\n    b = 2;\n", "b = 2;\n    a = 1;\n")],
#   }
# --decl-orders tries every order of the declarations at the top of the function (up to 6 of them).

import argparse
import difflib
import itertools
import os
import re
import runpy
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from func_diff import BUILD, read_function

MAX_DECLS = 6


def ninja():
    exe = os.path.join(os.path.dirname(sys.executable), "ninja.exe")
    return exe if os.path.exists(exe) else "ninja"


def normalize(line):
    return re.sub(r'("[^"]*"|\S+)@(ha|l|sda21)', r"SYM@\2", line)


def score(unit, fn):
    obj = os.path.join(BUILD, "src", unit + ".o")
    r = subprocess.run([ninja(), obj.replace("\\", "/")], capture_output=True, text=True)
    if r.returncode:
        return None
    ours_s = os.path.join(BUILD, "try_variants", unit + ".s")
    os.makedirs(os.path.dirname(ours_s), exist_ok=True)
    dtk = os.path.abspath(os.path.join("build", "tools", "dtk.exe"))
    subprocess.run([dtk, "elf", "disasm", obj, ours_s], check=True, capture_output=True)
    orig = [normalize(l) for l in read_function(os.path.join(BUILD, "asm", unit + ".s"), fn)]
    ours = [normalize(l) for l in read_function(ours_s, fn)]
    if not ours:
        return None
    return sum(1 for l in difflib.unified_diff(orig, ours, n=0, lineterm="")
               if l[:1] in "+-" and not l.startswith(("+++", "---")))


def decl_order_variants(src, fn):
    m = re.search(r"^[^\n;]*\b%s\([^)]*\)\s*\{\n((?:    [^\n(]*;[^\n]*\n)+)" % re.escape(fn), src, re.M)
    if not m:
        sys.exit(f"no declarations found at the top of {fn}")
    decls = m.group(1).splitlines(keepends=True)
    if len(decls) > MAX_DECLS:
        sys.exit(f"{len(decls)} declarations, too many orders to try (max {MAX_DECLS})")
    variants = {}
    for perm in itertools.permutations(decls):
        name = " ".join(re.findall(r"(\w+)(?:\[[^\]]*\])?\s*(?:=[^;]*)?;", d)[0] for d in perm)
        variants[name] = src[: m.start(1)] + "".join(perm) + src[m.end(1) :]
    return variants


def apply(src, replacements, name):
    for old, new in replacements:
        if old not in src:
            sys.exit(f"variant {name!r}: text not found: {old!r}")
        src = src.replace(old, new, 1)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("unit")
    ap.add_argument("function")
    ap.add_argument("variants", nargs="?")
    ap.add_argument("--decl-orders", action="store_true")
    ap.add_argument("--keep", action="store_true", help="leave the best variant in src/<unit>.c")
    args = ap.parse_args()
    if bool(args.variants) == args.decl_orders:
        ap.error("pass a variants file or --decl-orders")

    path = os.path.join("src", args.unit + ".c")
    with open(path, newline="") as f:
        base = f.read()
    nl = "\r\n" if "\r\n" in base else "\n"
    base = base.replace("\r\n", "\n")

    def write(src):
        with open(path, "w", newline="") as f:
            f.write(src.replace("\n", nl))

    if args.decl_orders:
        variants = decl_order_variants(base, args.function)
    else:
        variants = {k: apply(base, v, k) for k, v in runpy.run_path(args.variants)["VARIANTS"].items()}

    results = []
    try:
        results.append((score(args.unit, args.function), "(current source)", base))
        print(f"{results[0][0]}\t(current source)", flush=True)
        for name, src in variants.items():
            write(src)
            s = score(args.unit, args.function)
            print(f"{'error' if s is None else s}\t{name}", flush=True)
            results.append((s, name, src))
    finally:
        valid = [r for r in results if r[0] is not None]
        best = min(valid, key=lambda r: r[0]) if valid else None
        keep = best[2] if args.keep and best else base
        write(keep)
        subprocess.run([ninja(), os.path.join(BUILD, "src", args.unit + ".o").replace("\\", "/")],
                       capture_output=True)
    if best:
        print(f"best: {best[0]}\t{best[1]}" + (" (kept)" if args.keep else ""))


if __name__ == "__main__":
    main()
