#!/usr/bin/env python3
# Scores a source of a unit against a function's copy in the Japanese or PAL build (orig/GWRJ01, orig/GWRP01), as a
# second target: when version_diff.py shows that the copy was compiled from other source, write that version's
# function in a file of its own, and see whether the lines still wrong in GWRE01 are wrong there too.
# A difference that the other copy shares (the same block, the same registers wrong) comes from that block itself,
# not from the code that only one version has; a spelling that matches both copies is much more likely right.
#   usage: version_target.py <unit> <function> <file.c> [--version GWRJ01] [--show]
#          version_target.py <unit> <function> <file.c> --variants FILE [--pairs]
# file.c holds the function's definition as that version had it (with a comment above it if you like), and replaces
# the function in src/<unit>.c; with --whole it is a whole unit instead. Kept versions live next to the ledger, as
# variants/<unit>/<function>.<version>.c. Compiled with the unit's flags (try_variants.py's compiler), outside src/.
# Compares words with the 16-bit offsets of loads, stores and addi/lis and the branch targets masked (version_diff.py's
# mask), so r1 offsets, the frame size and relocated addresses don't count; compare the frame (stwu) by hand.
# Prints the wrong lines, and with registers masked too. --variants scores a try_variants.py VARIANTS file of text
# replacements on the source, each alone (and each pair with --pairs).
import argparse
import difflib
import itertools
import os
import re
import runpy
import shutil
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import try_variants as tv  # noqa: E402
import version_diff as vd  # noqa: E402


def elf_function(path, name):
    """The words of function name in an ELF object (big-endian, 32-bit)."""
    d = open(path, "rb").read()
    shoff, = struct.unpack(">I", d[0x20:0x24])
    shentsize, shnum = struct.unpack(">HH", d[0x2E:0x32])
    secs = [struct.unpack(">10I", d[shoff + i * shentsize:shoff + i * shentsize + 40]) for i in range(shnum)]
    for s in secs:
        if s[1] != 2:  # SHT_SYMTAB
            continue
        strtab = secs[s[6]]
        for k in range(s[5] // 16):
            nm, val, size, _, _, shn = struct.unpack(">IIIBBH", d[s[4] + 16 * k:s[4] + 16 * k + 16])
            st = d[strtab[4] + nm:]
            if st[:st.index(b"\0")].decode() == name:
                sec = secs[shn]
                return list(struct.unpack(f">{size // 4}I", d[sec[4] + val:sec[4] + val + size]))
    return None


def lines(words):
    out = vd.disasm([vd.mask(w) for w in words], 0)
    # Branches compare by shape; an sda21 load is (r2) in the DOL and (0) in an object.
    return [re.sub(r"0x[0-9a-f]+", "X", x) if x.startswith("b") else x.replace("(0)", "(r2)") for x in out]


def count(a, b):
    return sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in
               difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != "equal")


def no_regs(ls):
    return [re.sub(r"\b[rf]\d+\b", "R", x) for x in ls]


class Target:
    def __init__(self, unit, fn, version):
        addr, size = vd.symbols()[fn]
        us = vd.load_dol(os.path.join("orig", "GWRE01", "sys", "main.dol"))
        mw = [vd.mask(w) for w in vd.read_words(us, addr, size // 4)]
        v = vd.Version(version)
        found = v.locate(mw)
        if found is None:
            sys.exit(f"{fn} not found in {version}")
        ops = v.align(mw, found[0])
        j0, j1 = ops[0][3], ops[-1][4]
        self.addr = v.addr[j0]
        self.words = v.words[j0:j1]
        self.lines = lines(self.words)
        self.unit, self.fn = unit, fn
        self.compiler = tv.Compiler(unit)
        self.work = os.path.join("build", "version_target")
        os.makedirs(self.work, exist_ok=True)

    def compile(self, text):
        d = tempfile.mkdtemp(dir=self.work)
        try:
            src = os.path.join("src", self.unit + self.compiler.ext)
            os.makedirs(os.path.dirname(os.path.join(d, src)), exist_ok=True)
            with open(os.path.join(d, src), "w", newline="", encoding="utf-8") as f:
                f.write(text)
            r = subprocess.run(self.compiler.argv + ["-c", src, "-o", "o.o"], cwd=d, capture_output=True, text=True,
                               errors="replace")
            if r.returncode:
                return None, (r.stdout + r.stderr).strip()
            return elf_function(os.path.join(d, "o.o"), self.fn), None
        finally:
            shutil.rmtree(d, ignore_errors=True)

    def score(self, words):
        ours = lines(words)
        return count(self.lines, ours), count(no_regs(self.lines), no_regs(ours)), ours


def apply(text, reps):
    for old, new in reps:
        if old not in text:
            return None
        text = text.replace(old, new, 1)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("unit")
    ap.add_argument("function")
    ap.add_argument("source", help="the function as that version had it (or a whole unit, with --whole)")
    ap.add_argument("--whole", action="store_true", help="the source file is a whole unit")
    ap.add_argument("--version", default="GWRJ01", choices=vd.VERSIONS)
    ap.add_argument("--show", action="store_true", help="print the diff")
    ap.add_argument("--variants", help="a VARIANTS file of text replacements to score on the source")
    ap.add_argument("--pairs", action="store_true", help="with --variants, also every pair")
    a = ap.parse_args()
    t = Target(a.unit, a.function, a.version)
    text = open(a.source, encoding="utf-8").read()
    if not a.whole:
        unit = open(os.path.join("src", a.unit + t.compiler.ext), encoding="utf-8").read()
        start, _, end = tv.function_span(unit, a.function)
        fn_start, _, fn_end = tv.function_span(text, a.function)
        text = unit[:start] + text[fn_start:fn_end] + unit[end:]
    if not a.variants:
        words, err = t.compile(text)
        if words is None:
            sys.exit(err or f"{a.function} is not in the object")
        wrong, masked, ours = t.score(words)
        print(f"{a.function} against its {a.version} copy at {t.addr:08X}: {len(t.words)} words, ours {len(words)}; "
              f"stwu {t.words[3] & 0xFFFF:#06x}, ours {words[3] & 0xFFFF:#06x}")
        print(f"{wrong} wrong lines ({masked} with registers masked)")
        if a.show:
            for line in difflib.unified_diff(t.lines, ours, a.version, "ours", n=2, lineterm=""):
                print(line)
        return
    variants = runpy.run_path(a.variants)["VARIANTS"]
    jobs = [("(source)", [])] + list(variants.items())
    if a.pairs:
        jobs += [(x + " + " + y, variants[x] + variants[y]) for x, y in itertools.combinations(variants, 2)]
    jobs = [(n, apply(text, r)) for n, r in jobs]
    skipped = [n for n, s in jobs if s is None]
    jobs = [(n, s) for n, s in jobs if s is not None]

    def run(job):
        words, _ = t.compile(job[1])
        return job[0], (t.score(words)[:2] if words else None)
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as ex:
        results = [r for r in ex.map(run, jobs) if r[1]]
    results.sort(key=lambda r: (r[1][0], r[1][1]))
    print(f"   wrong  masked  (against the {a.version} copy at {t.addr:08X})")
    for name, (wrong, masked) in results:
        print(f"{wrong:8d} {masked:7d}  {name}")
    if skipped:
        print(f"skipped (old text not in the source): {', '.join(skipped)}")


if __name__ == "__main__":
    sys.exit(main())
