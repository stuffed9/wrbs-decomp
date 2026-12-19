#!/usr/bin/env python3
# Compares GWRE01 functions with their copies in the Japanese (GWRJ01) and PAL (GWRP01) builds,
# in orig/<version>/sys/main.dol (in a worktree without them, the main tree's orig/). Run from wrbs-decomp.
#   usage: version_diff.py [function ...]          summary (default: the queue's nonmatching functions)
#          version_diff.py --show <function>       the differing instructions, side by side
#          version_diff.py --against <unit> <function> <file.c> [--version V] [--diff] [--variants F [--pairs]]
# Branch targets and the 16-bit offsets of loads, stores and addi/lis are masked, so a function that
# only moved reads as identical. A function that differs was compiled from different source in that
# version: its copy can show the shape of ours (which spelling, which dead code).
# --show numbers the instructions from 1 like func_diff.py's "orig" lines, so the two diffs can be
# laid over each other.
# --against scores a source against the function's copy in another build (default GWRJ01), as a second target:
# write the function as that build had it in a file of its own (kept next to the ledger, as
# variants/<unit>/<function>.<version>.c), and see whether the lines still wrong in GWRE01 are wrong there too.
# A difference that both copies share comes from the code they share, not from the code only one has; a spelling
# that matches both copies is much more likely right. The file replaces the function in src/<unit>.c (a file with
# an #include is a whole unit instead), and is compiled with the unit's flags outside src/. It prints the wrong
# lines with the masks above, and with registers masked too; r1 offsets and the frame size are masked, so the
# frame (stwu) is printed apart. --diff prints the diff; --variants scores a try_variants.py VARIANTS file of text
# replacements on it, each alone (and each pair with --pairs). For declaration orders and block permutations
# against another build, use try_variants.py's --version.
import argparse
import difflib
import itertools
import os
import re
import runpy
import struct
import subprocess
import sys
import tempfile

VERSIONS = ("GWRJ01", "GWRP01", "WR0925KUS")
VERSION_NUMBERS = {"GWRJ01": 0, "GWRE01": 1, "WR0925KUS": 2, "GWRP01": 3}   # configure.py's, include/version.h's


def version_cflags(cflags, version, unit=""):
    """A game unit's cflags from build.ninja, as `version`'s build passes them: its VERSION define and its include
    directory. Without them, a source's #if VERSION blocks compile as the configured build (US) has them, and a
    variant inside a PAL-only block scores the same as the source (WaveBGInit, 2026-12-19).
    A library unit can differ in more (a compiler, -char signed): for those, configure.py --version V."""
    if unit.startswith(("dolphin/", "TRK", "MetroTRK")):
        print(f"warning: {unit} may have other flags in {version} (compiler, -char): only VERSION and the "
              f"include directory are changed; configure.py --version {version} for the exact ones", file=sys.stderr)
    cflags = re.sub(r"-DVERSION=\d+", f"-DVERSION={VERSION_NUMBERS[version]}", cflags)
    return re.sub(r"build/\w+/include", f"build/{version}/include", cflags)
OBJDUMP = os.path.join("build", "binutils", "powerpc-eabi-objdump.exe")
# D-form opcodes whose low 16 bits are an immediate (addi, addis, loads, stores, cmpi...).
DFORM = set(range(7, 16)) | set(range(24, 30)) | set(range(32, 56))


def dol_path(version):
    """orig/<version>/sys/main.dol here, or in the main tree when this is a worktree without it."""
    p = os.path.join("orig", version, "sys", "main.dol")
    if os.path.exists(p):
        return p
    r = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                       capture_output=True, text=True)
    main = os.path.dirname(r.stdout.strip()) if r.returncode == 0 else None
    q = os.path.join(main, p) if main else None
    if q and os.path.exists(q):
        return q
    sys.exit(f"no {p} here" + (f" or in the main tree ({main})" if main else ""))


def load_dol(path):
    d = open(path, "rb").read()
    offs = struct.unpack(">18I", d[0:72])
    addrs = struct.unpack(">18I", d[72:144])
    sizes = struct.unpack(">18I", d[144:216])
    return d, [(a, o, s) for o, a, s in list(zip(offs, addrs, sizes))[:7] if s]


def read_words(dol, addr, count):
    d, segs = dol
    for a, o, s in segs:
        if a <= addr < a + s:
            count = min(count, (a + s - addr) // 4)
            return list(struct.unpack(f">{count}I", d[o + addr - a:o + addr - a + 4 * count]))
    raise KeyError(hex(addr))


def mask(w):
    op = w >> 26
    if op == 18:  # b, bl
        return w & 0xFC000003
    if op == 16:  # bc
        return w & 0xFFFF0003
    if op in DFORM:
        return w & 0xFFFF0000
    return w


def symbols():
    out = {}
    for line in open(os.path.join("config", "GWRE01", "symbols.txt")):
        m = re.match(r"(\S+) = \.text:0x([0-9A-Fa-f]+); // type:function size:0x([0-9A-Fa-f]+)", line)
        if m:
            out[m.group(1)] = (int(m.group(2), 16), int(m.group(3), 16))
    return out


class Version:
    def __init__(self, name):
        self.name = name
        self.dol = load_dol(dol_path(name))
        self.addr = []
        self.words = []
        for a, o, s in self.dol[1]:
            ws = struct.unpack(f">{s // 4}I", self.dol[0][o:o + s])
            self.addr += [a + 4 * i for i in range(len(ws))]
            self.words += ws
        self.masked = [mask(w) for w in self.words]
        self.index = {}
        for i in range(len(self.masked) - 3):
            self.index.setdefault(tuple(self.masked[i:i + 4]), []).append(i)

    def locate(self, mw):
        """Index of the best copy of the masked words mw, and its count of differing words."""
        best = None
        step = max(1, len(mw) // 16)
        for start in range(0, max(1, len(mw) - 3), step):
            for i in self.index.get(tuple(mw[start:start + 4]), []):
                j = i - start
                if j < 0 or j + len(mw) > len(self.masked):
                    continue
                diff = sum(1 for k in range(len(mw)) if self.masked[j + k] != mw[k])
                if best is None or diff < best[1]:
                    best = (j, diff)
            if best and best[1] == 0:
                break
        return best

    def align(self, mw, j, pad=96):
        """Aligned opcodes of mw against this version's words around index j, trimmed to the function."""
        lo = max(0, j - pad)
        other = self.masked[lo:j + len(mw) + pad]
        ops = difflib.SequenceMatcher(None, mw, other, autojunk=False).get_opcodes()
        # Words of the other build before the first or after the last US word belong to neighbours.
        ops = [list(o) for o in ops]
        if ops and ops[0][0] == "insert":
            ops.pop(0)
        if ops and ops[-1][0] == "insert":
            ops.pop()
        return [(t, i1, i2, lo + j1, lo + j2) for t, i1, i2, j1, j2 in ops]


def disasm(words, addr):
    with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as f:
        f.write(struct.pack(f">{len(words)}I", *words))
        path = f.name
    try:
        out = subprocess.run(
            [OBJDUMP, "-D", "-b", "binary", "-m", "powerpc:common", "-EB", f"--adjust-vma={addr:#x}", path],
            capture_output=True, text=True,
        ).stdout
    finally:
        os.unlink(path)
    lines = {}
    for line in out.splitlines():
        m = re.match(r"\s*([0-9a-f]+):\s+(?:[0-9a-f]{2} ){4}\s*(.*)", line)
        if m:
            lines[int(m.group(1), 16)] = re.sub(r"\s+", " ", m.group(2)).strip()
    return [lines.get(addr + 4 * i, "?") for i in range(len(words))]


# ---------------------------------------------------------------------------------------------
# A second target: the function's copy in another build, against our compiled object


def copy_of(fn, version, syms=None, us=None, v=None):
    """(address, words) of fn's copy in another build, trimmed to the function as --show aligns it.
    When the build's own symbols.txt names fn (the port keeps the US names), that symbol is the copy: the search by
    masked words can land on a neighbour when the build changed the function (PAL's MTHPAdvanceFrameAndDecode)."""
    v = v or Version(version)
    own = os.path.join("config", version, "symbols.txt")
    if os.path.exists(own):
        for line in open(own):
            m = re.match(r"(\S+) = \.text:0x([0-9A-Fa-f]+); // type:function size:0x([0-9A-Fa-f]+)", line)
            if m and m.group(1) == fn:
                a, n = int(m.group(2), 16), int(m.group(3), 16) // 4
                if a in v.addr:
                    i = v.addr.index(a)
                    return a, list(v.words[i:i + n])
    addr, size = (syms or symbols())[fn]
    us = us or load_dol(dol_path("GWRE01"))
    mw = [mask(w) for w in read_words(us, addr, size // 4)]
    found = v.locate(mw)
    if found is None:
        sys.exit(f"{fn} not found in {version}")
    ops = v.align(mw, found[0])
    j0, j1 = ops[0][3], ops[-1][4]
    return v.addr[j0], list(v.words[j0:j1])


def elf_function(path, name):
    """The words of function name in an ELF object (big-endian, 32-bit), or None."""
    d = open(path, "rb").read()
    shoff, = struct.unpack(">I", d[0x20:0x24])
    shentsize, shnum = struct.unpack(">HH", d[0x2E:0x32])
    secs = [struct.unpack(">10I", d[shoff + i * shentsize:shoff + i * shentsize + 40]) for i in range(shnum)]
    want = name.encode()
    for s in secs:
        if s[1] != 2:  # SHT_SYMTAB
            continue
        strtab = secs[s[6]]
        for k in range(s[5] // 16):
            nm, val, size, _, _, shn = struct.unpack(">IIIBBH", d[s[4] + 16 * k:s[4] + 16 * k + 16])
            st = strtab[4] + nm
            if d[st:d.index(b"\0", st)] == want and 0 < shn < len(secs):
                sec = secs[shn]
                return list(struct.unpack(f">{size // 4}I", d[sec[4] + val:sec[4] + val + size]))
    return None


def norm(w):
    """mask(), and an sda21 base register (r2, r13 in a DOL) as 0, as it reads in an object before relocation."""
    w = mask(w)
    if w >> 26 in DFORM and (w >> 16) & 0x1F in (2, 13):
        w &= ~(0x1F << 16)
    return w


def word_lines(words):
    """Comparable text lines of words from a DOL or an object: the masks above, branch targets left out."""
    out = disasm([norm(w) for w in words], 0)
    return [re.sub(r"0x[0-9a-f]+", "X", x) if x.startswith("b") else x for x in out]


def object_lines(obj, fn):
    """word_lines() of fn in a compiled object ([] if it isn't there)."""
    words = elf_function(obj, fn)
    return word_lines(words) if words else []


def splice(unit_text, text, fn):
    """text with fn's definition put in place of fn's in the unit, or text itself when it is a whole unit."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import try_variants as tv
    if re.search(r"^\s*#\s*include\b", text, re.M):
        return text
    start, _, end = tv.function_span(unit_text, fn)
    fn_start, _, fn_end = tv.function_span(text, fn)
    return unit_text[:start] + text[fn_start:fn_end] + unit_text[end:]


def against(a):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import try_variants as tv
    from func_diff import wrong_lines
    from near_misses import strip_regs
    unit, fn, path = a.against
    addr, words = copy_of(fn, a.version)
    target = word_lines(words)
    compiler = tv.Compiler(unit, reader=lambda obj, f: elf_function(obj, f) or [], version=a.version)
    with open(os.path.join("src", unit + compiler.ext), encoding="utf-8") as f:
        unit_text = f.read()
    with open(path, encoding="utf-8") as f:
        text = splice(unit_text, f.read(), fn)

    def score(ours):
        return wrong_lines(target, ours), wrong_lines(strip_regs(target), strip_regs(ours))

    if not a.variants:
        res, err = compiler.compile(text, fn)
        if res is None:
            sys.exit(err)
        ours_words = res
        ours = word_lines(ours_words)
        wrong, masked = score(ours)
        print(f"{fn} against its {a.version} copy at {addr:08X}: {len(words)} words, ours {len(ours_words)}; "
              f"stwu {stwu(words)}, ours {stwu(ours_words)}")
        print(f"{wrong} wrong lines ({masked} with registers masked)")
        if a.diff:
            for line in difflib.unified_diff(target, ours, a.version, "ours", n=2, lineterm=""):
                print(line)
        return
    variants = runpy.run_path(a.variants)["VARIANTS"]
    jobs = [("(source)", [])] + list(variants.items())
    if a.pairs:
        jobs += [(x + " + " + y, variants[x] + variants[y]) for x, y in itertools.combinations(variants, 2)]
    texts, skipped = [], []
    for name, reps in jobs:
        out, _ = tv.replace_texts(text, reps, fn)
        if out is None:
            skipped.append(name)
        else:
            texts.append((name, out))
    from concurrent.futures import ThreadPoolExecutor

    def run(job):
        res, _ = compiler.compile(job[1], fn)
        return job[0], (score(word_lines(res)) if res else None)
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as ex:
        results = [r for r in ex.map(run, texts) if r[1]]
    results.sort(key=lambda r: r[1])
    print(f"   wrong  masked  (against the {a.version} copy at {addr:08X})")
    for name, (wrong, masked) in results:
        print(f"{wrong:8d} {masked:7d}  {name}")
    if skipped:
        print(f"skipped (old text not found): {', '.join(skipped)}")


def stwu(words):
    """The frame size of the function's stwu, as hex."""
    for w in words[:8]:
        if w >> 16 == 0x9421:
            return f"{-(w & 0xFFFF) & 0xFFFF:#x}"
    return "none"


# ---------------------------------------------------------------------------------------------


def queue_functions():
    names = []
    for line in open("decompilation_queue.md"):
        p = [x.strip() for x in line.split("|")]
        if len(p) > 9 and p[9] in ("open", "improved", "stuck", "data-blocked"):
            names.append(p[2])
    return names


def summary(names, syms, versions, us):
    for n in names:
        addr, size = syms[n]
        mw = [mask(w) for w in read_words(us, addr, size // 4)]
        cols = []
        for v in versions:
            found = v.locate(mw)
            if found is None:
                cols.append(f"{v.name}: not found")
                continue
            j, _ = found
            changed = sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in v.align(mw, j) if t != "equal")
            cols.append(f"{v.name}: {v.addr[j]:08X} " + ("same" if changed == 0 else f"{changed} words differ"))
        print(f"{n:48s} {size:#7x}  " + " | ".join(cols))


def show(name, syms, versions, us):
    addr, size = syms[name]
    ws = read_words(us, addr, size // 4)
    mw = [mask(w) for w in ws]
    us_asm = disasm(ws, addr)
    for v in versions:
        found = v.locate(mw)
        if found is None:
            print(f"== {v.name}: not found")
            continue
        ops = v.align(mw, found[0])
        if all(t == "equal" for t, *_ in ops):
            print(f"== {v.name}: same (apart from addresses)")
            continue
        j0, j1 = ops[0][3], ops[-1][4]
        print(f"== {v.name}: {v.addr[j0]:08X}..{v.addr[j1 - 1] + 4:08X} (US {addr:08X}..{addr + size:08X})")
        v_asm = disasm(v.words[j0:j1], v.addr[j0])
        for t, i1, i2, k1, k2 in ops:
            if t == "equal":
                continue
            print(f"-- {t}: US #{i1 + 1}..#{i2} ({i2 - i1}), {v.name} {k2 - k1} words")
            for k in range(max(0, i1 - 2), i1):
                print(f"   US #{k + 1:<4d} {us_asm[k]}")
            for k in range(i1, i2):
                print(f" - US #{k + 1:<4d} {us_asm[k]}")
            for k in range(k1, k2):
                print(f" + {v.name} {v.addr[k]:08X} {v_asm[k - j0]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("functions", nargs="*")
    ap.add_argument("--show", metavar="FUNCTION")
    ap.add_argument("--against", nargs=3, metavar=("UNIT", "FUNCTION", "FILE"))
    ap.add_argument("--version", default="GWRJ01", choices=VERSIONS, help="with --against (default GWRJ01)")
    ap.add_argument("--diff", action="store_true", help="with --against, print the diff")
    ap.add_argument("--variants", help="with --against, a VARIANTS file of text replacements to score")
    ap.add_argument("--pairs", action="store_true", help="with --variants, also every pair")
    a = ap.parse_args()
    if a.against:
        return against(a)
    syms = symbols()
    us = load_dol(dol_path("GWRE01"))
    versions = [Version(v) for v in VERSIONS]
    if a.show:
        show(a.show, syms, versions, us)
    else:
        summary(a.functions or queue_functions(), syms, versions, us)


if __name__ == "__main__":
    sys.exit(main())
