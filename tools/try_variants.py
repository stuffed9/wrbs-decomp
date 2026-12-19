#!/usr/bin/env python3
"""Scores source variants of one function, compiled in parallel outside src/.

usage:
  try_variants.py <unit> <function> <variants.py> [options]     your own text replacements
  try_variants.py <unit> <function> --decl-orders [options]     every order of the declarations at the top
  try_variants.py <unit> <function> --permute-block A B [opts]  every legal order of the statements from A to before B

<variants.py> defines VARIANTS, a dict of name -> list of (old, new) text replacements applied to the source (each
old text must be found; write line ends as \\n). An old text found inside the function is replaced there, otherwise
at its first place in the file; but one that was in the function before an earlier replacement of the variant changed
it is an error, not looked for elsewhere (with duplicated code it would land in another function). For example:
  VARIANTS = {
      "s32 idx": [("    s16 idx;\\n", "    s32 idx;\\n")],
      "swap": [("a = 1;\\n    b = 2;\\n", "b = 2;\\n    a = 1;\\n")],
  }
--decl-orders tries every order of the declarations at the top of the function (up to 7 of them).
--permute-block A B takes the statements from line A to before line B (A and B are line numbers, or a text found on
exactly one line of the function), works out from their reads and writes which orders keep the meaning, and tries
them all (--show-deps prints the analysis and stops). It is conservative: what it can't analyse (control flow, a
block, a declaration, a preprocessor line, a function-like macro, an access through a cast or a call's result) is a
barrier that nothing moves across, a call is ordered against every other call and every access to memory, to a
global or to a local whose address is taken, and accesses through two different pointer expressions may alias.
Fields of the same base (`p->a`, `p->b`, `v.x`, `v.y`) and constant indices (`a[0]`, `a[1]`) don't.
--pure F,G declares functions or macros that only read their arguments (sqrtf, fabs, fabsf, __fabs are already).

Options:
  --src FILE         variants of FILE instead of src/<unit>.c; it is compiled as src/<unit>.c would be (an old
                     version: `git show HASH:src/<unit>.c > build/scratchpad/old.c`)
  -j N               parallel compiles (default: half the logical CPUs)
  --region A-B       also count the wrong lines over the original's instructions A to B of the function only
                     (indices from 0, or byte offsets in the function as 0x...); a hunk that touches the range
                     counts whole
  --region-lines A-B[,C-D]  the same over the original's instructions that our code for these source lines (of the
                     source as it is) lines up with; needs the mwcc_explain compiler
  --sort KEY         rank by masked, left, raw, rmasked or rleft (default: rleft with a region, else masked)
  --sample N         --permute-block: N random legal orders (uniformly), for when there are too many to try all
  --seed S           seed for --sample (default 1)
  --max-orders N     --permute-block: without --sample, stop when there are more orders than this (default 20000)
  --top N            print the N best (default 15)
  --full             compile the whole unit (by default the bodies of the functions that the target doesn't call
                     are left out, after checking at the start that the target's code stays the same)
  --no-cache         compile everything again (results are cached by the hash of the compiled text, the flags and
                     the headers, in build/permuter/tmp/try_variants/cache)
  --keep             write the best variant into the source file
  --gen-count A B    also count, with the explain compiler (mwcc_explain.py --count), the instructions that code
                     generation emits from the statement on line A to before line B, before any optimization (A
                     and B as in --permute-block; B is looked for after A): the compiler cuts a block at a statement
                     once it holds over 100, which this measures. Printed as `gen`, with `kept`, how many of
                     them the final code keeps; --sort gen ranks by gen first
  --version V        score against the function's copy in another build (GWRJ01, GWRP01 or WR0925KUS, as version_diff.py
                     finds it) instead of the original asm, compiling with V's VERSION define and include directory,
                     so that src/<unit>.c's #if VERSION blocks are V's (needs build.ninja configured for GWRE01).
                     A function that the source doesn't yet write for V can go in a file of its own
                     (variants/<unit>/<function>.<version>.c), passed with --src; a --src file without an
                     #include is the function alone, put in place of the one in src/<unit>.c. The lines compared
                     are version_diff.py's: offsets, branch targets and the frame size are masked, so `masked` is
                     the wrong lines with registers and `left` without; --region-lines is not available

Scores (lower is better):
  masked   wrong lines with symbol names masked, as func_diff.py counts them ("with symbol names masked")
  left     the same with registers and r1 offsets masked too, as near_misses.py's `left` (labels ignored in a
           function with a jump table): what is left once the registers and the frame are right
  raw      wrong lines with nothing masked, as func_diff.py's first count: symbol names count, so two stores to
           different globals in swapped order count (masked hides them)
  rmasked, rleft   the same two over the region only
  gen      with --gen-count: the instructions generated from A to before B (9999 when the count failed)
  kept     with --gen-count: how many of those the final code keeps (by the source line of each instruction)
The current source is scored too and its rank printed. When the other bodies were left out, the best 3 are compiled
again with the whole unit at the end, and a warning is printed if a score differs.
Run from wrbs-decomp after building once. The source file is never written, except by --keep.
"""

import argparse
import atexit
import concurrent.futures
import difflib
import glob
import hashlib
import itertools
import json
import os
import random
import re
import runpy
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from func_diff import BUILD, mask, read_function, wrong_lines  # noqa: E402
from near_misses import strip_frame, strip_labels, strip_regs  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_DECLS = 7
# Where rewrite_search.py works too (the main tree's build/permuter/tmp is excluded from antivirus scanning).
WORK = os.path.join(ROOT, "build", "permuter", "tmp", "try_variants")
VERIFY_TOP = 3
BATCH = 16      # texts per compiler call at most


# ---------------------------------------------------------------------------------------------
# Compiling


def retry(f, tries=6):
    """Runs f, retrying an OSError (a file that another process, such as a virus scanner, holds for a moment)."""
    for k in range(tries):
        try:
            return f()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(0.05 * 2 ** k)


class Compiler:
    """Compiles a unit's text with the unit's flags from build.ninja, each thread in a temp dir of its own."""

    def __init__(self, unit, mw_version=None, reader=None, version=None):
        # reader(obj, fn) -> lines of fn in the object ([] if it isn't there), instead of dtk's disassembly
        # version: compile with that build's VERSION define and include directory (version_diff.version_cflags)
        self.reader = reader
        text = open(os.path.join(ROOT, "build.ninja"), encoding="utf-8").read().replace("$\n", "")
        target = os.path.join(BUILD, "src", unit.replace("/", os.sep) + ".o")
        for block in re.split(r"\n(?=build )", text):
            m = re.match(r"build (\S+\.o):\s+(mwcc\w*)\s+(\S+)", block)
            if m and m.group(1) == target:
                props = dict(re.findall(r"^  (\w+) = (.*)$", block, re.M))
                rule = m.group(2)
                self.ext = os.path.splitext(m.group(3))[1]     # .c, or .cpp/.cp for C++
                break
        else:
            sys.exit("no build statement for %s in build.ninja (run configure.py?)" % target)
        if rule.startswith("mwcc_pch"):
            sys.exit("%s is a precompiled header rule" % unit)
        # The copy compiles elsewhere, so the unit's own directory goes first, where -cwd source would look.
        flags = ["-i", os.path.dirname(os.path.join(ROOT, "src", unit)), "-i", os.path.join(ROOT, "src")]
        cflags = " ".join(props["cflags"].split())
        if version:
            import version_diff as vd
            cflags = vd.version_cflags(cflags, version, unit)
        it = iter(shlex.split(cflags))
        for a in it:
            flags += [a, os.path.join(ROOT, next(it))] if a in ("-i", "-ir", "-I") else [a]
        exe = [os.path.join(ROOT, "build", "compilers", mw_version or props["mw_version"], "mwcceppc.exe")]
        if "sjis" in rule:
            exe = [os.path.join(ROOT, "build", "tools", "sjiswrap.exe")] + exe
        self.unit, self.argv = unit, exe + flags
        self.dtk = os.path.join(ROOT, "build", "tools", "dtk.exe")
        self.local = threading.local()
        self.counter = itertools.count()
        self.slots = []
        self.lock = threading.Lock()
        os.makedirs(os.path.join(WORK, "tmp"), exist_ok=True)
        atexit.register(self.cleanup)
        for d in os.listdir(os.path.join(WORK, "tmp")):     # left by a run that was killed, a day ago or more
            p = os.path.join(WORK, "tmp", d)
            try:
                if time.time() - os.path.getmtime(p) > 86400:
                    shutil.rmtree(p, ignore_errors=True)
            except OSError:
                pass

    def slot(self):
        d = getattr(self.local, "dir", None)
        if d is None:
            # mkdtemp names are unique, so two runs at once never share a directory.
            d = tempfile.mkdtemp(prefix="%d_" % os.getpid(), dir=os.path.join(WORK, "tmp"))
            os.makedirs(os.path.dirname(os.path.join(d, "src", self.unit)), exist_ok=True)
            self.local.dir = d
            with self.lock:
                self.slots.append(d)
        return d

    def cleanup(self):
        for d in self.slots:
            shutil.rmtree(d, ignore_errors=True)

    def compile(self, text, fn):
        """(our asm lines of fn, None), or (None, error message)."""
        err = ""
        for attempt in range(3):
            d = self.slot()
            n = next(self.counter)
            src = os.path.join(d, "src", self.unit + self.ext)
            obj, asm = os.path.join(d, "o%d.o" % n), os.path.join(d, "o%d.s" % n)

            def write():
                with open(src, "w", newline="", encoding="utf-8") as f:
                    f.write(text)
            retry(write)
            r = subprocess.run(self.argv + ["-c", os.path.join("src", self.unit + self.ext).replace("/", "\\"),
                                            "-o", os.path.basename(obj)], cwd=d, capture_output=True, text=True,
                               errors="replace")
            out = (r.stdout + r.stderr).strip()
            if r.returncode or not os.path.exists(obj):
                if re.search(r"^#\s+(Error|Warning)", out, re.M) or "rror:" in out:
                    return None, out      # a real compile error: no point in trying again
                err = "the compiler failed (exit code %d): %s" % (r.returncode, out[-300:])
                continue                  # a crash: try again
            lines, why = self.read(obj, asm, fn)
            if lines is None:
                err = why
                continue
            for p in (obj, asm):
                try:
                    os.remove(p)
                except OSError:
                    pass
            if not lines:
                return None, "%s is not in the object (inlined, renamed, or static and unused?)" % fn
            return lines, None
        return None, err

    def read(self, obj, asm, fn):
        """(lines of fn in the object, None), or (None, why)."""
        if self.reader:
            return retry(lambda: self.reader(obj, fn)), None
        d2 = subprocess.run([self.dtk, "elf", "disasm", obj, asm], capture_output=True, text=True)
        if d2.returncode:
            return None, "dtk failed: %s" % (d2.stdout + d2.stderr)[-300:]
        return retry(lambda: read_function(asm, fn)), None

    def compile_batch(self, texts, fn):
        """compile() of several texts in one compiler call (the compiler's start costs more than a small unit), as
        files next to src/<unit>.c; one at a time if the call fails."""
        if len(texts) == 1:
            return [self.compile(texts[0], fn)]
        d = self.slot()
        n = next(self.counter)
        stem = os.path.join("src", self.unit + "_b%d_" % n)
        names = [stem + "%d%s" % (i, self.ext) for i in range(len(texts))]
        for name, text in zip(names, texts):
            def write(name=name, text=text):
                with open(os.path.join(d, name), "w", newline="", encoding="utf-8") as f:
                    f.write(text)
            retry(write)
        r = subprocess.run(self.argv + ["-c"] + [x.replace("/", "\\") for x in names] + ["-o", "."], cwd=d,
                           capture_output=True, text=True, errors="replace")
        objs = [os.path.join(d, os.path.splitext(os.path.basename(x))[0] + ".o") for x in names]
        out = []
        if r.returncode == 0 and all(os.path.exists(o) for o in objs):
            for o in objs:
                lines, _ = self.read(o, o[:-2] + ".s", fn)
                if lines is None:
                    out = None
                    break
                out.append((lines, None) if lines else
                           (None, "%s is not in the object (inlined, renamed, or static and unused?)" % fn))
        else:
            out = None
        for p in [os.path.join(d, x) for x in names] + objs + [o[:-2] + ".s" for o in objs]:
            try:
                os.remove(p)
            except OSError:
                pass
        if out is None:      # a compile error in one of them (or a crash): each alone
            out = [self.compile(t, fn) for t in texts]
        return out


def inputs_hash(argv):
    """A hash of the compiler, its flags and every header, for the cache key."""
    h = hashlib.sha1("\0".join(argv[1:]).encode())
    files = [a for a in argv if a.endswith(".exe")]
    for d in ("include", "src", os.path.join("build", "GWRE01", "include")):
        files += sorted(glob.glob(os.path.join(ROOT, d, "**", "*.h"), recursive=True))
    for p in files:
        try:
            st = os.stat(p)
            h.update(("%s %d %d\n" % (p, st.st_size, st.st_mtime_ns)).encode())
        except OSError:
            pass
    return h.hexdigest()


# ---------------------------------------------------------------------------------------------
# Source model


# rewrite_search.py's function headers; the braces found with one regex scan (it is called for every variant)
FN_HEADER = re.compile(r"^(?![ \t#/])(?!typedef\b|struct\b|union\b|enum\b)[^;{}()\n=]*?\b(\w+)\s*\([^;{}]*\)\s*\{",
                       re.M)
BRACES = re.compile(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|//[^\n]*|/\*.*?\*/|[{}]', re.S)
C_KEYWORDS = {"return", "goto", "break", "continue", "case", "default", "else", "do", "sizeof", "if", "while", "for",
              "switch"}


def find_functions(src):
    """name -> (start, body start, end) offsets of each function definition (header line to closing brace)."""
    fns = {}
    pos = 0
    for m in FN_HEADER.finditer(src):
        if m.start() < pos or m.group(1) in C_KEYWORDS:
            continue
        depth = 0
        for t in BRACES.finditer(src, m.end() - 1):
            g = t.group()
            if g == "{":
                depth += 1
            elif g == "}":
                depth -= 1
                if depth == 0:
                    break
        pos = t.end()
        fns[m.group(1)] = (m.start(), m.end() - 1, pos)
    return fns


def strip_bodies(src, fn):
    """The unit without the bodies of the functions that fn doesn't call, directly or not (their prototypes stay,
    and the preprocessor lines of the bodies). None if fn isn't found."""
    fns = find_functions(src)
    if fn not in fns:
        return None
    calls = {n: set(re.findall(r"\b(\w+)\s*\(", src[b:e])) & set(fns) for n, (a, b, e) in fns.items()}
    keep, todo = set(), [fn]
    while todo:
        n = todo.pop()
        if n not in keep:
            keep.add(n)
            todo += calls[n] - keep
    out, pos = [], 0
    for name, (a, b, e) in sorted(fns.items(), key=lambda kv: kv[1][0]):
        if name in keep:
            continue
        pp = [l for l in src[b:e].split("\n") if l.lstrip().startswith("#")]
        out += [src[pos:b].rstrip() + ";\n"] + [l + "\n" for l in pp]
        pos = e
    out.append(src[pos:])
    return "".join(out)


def function_span(src, fn):
    fns = find_functions(src)
    if fn not in fns:
        sys.exit("%s is not defined in the source" % fn)
    return fns[fn]


def decl_order_variants(src, fn):
    m = re.search(r"^[^\n;]*\b%s\([^)]*\)\s*\{\n((?:    [^\n(]*;[^\n]*\n)+)" % re.escape(fn), src, re.M)
    if not m:
        sys.exit(f"no declarations found at the top of {fn}")
    decls = m.group(1).splitlines(keepends=True)
    if len(decls) > MAX_DECLS:
        sys.exit(f"{len(decls)} declarations, too many orders to try (max {MAX_DECLS})")
    variants = {}
    for perm in itertools.permutations(decls):
        if list(perm) == decls:
            continue
        name = " ".join(re.findall(r"(\w+)(?:\[[^\]]*\])?\s*(?:=[^;]*)?;", d)[0] for d in perm)
        variants[name] = src[: m.start(1)] + "".join(perm) + src[m.end(1):]
    return variants


_base_body = [None, None, None]     # base, fn, fn's text in base: a chain passes the same base for every pair


def replace_texts(src, replacements, fn, base=None):
    """(new text, None), or (None, why) when an old text can't be placed.

    An old text inside fn is replaced there. An old text that isn't in fn is replaced at its first place in the file
    (a declaration at file scope, a macro, a helper), but only if base's fn didn't have it either: base is the source
    before any edit (src itself by default, or the source before the earlier entries of a chain). A text that was in
    fn and that an earlier replacement changed is not looked for elsewhere: in a unit with duplicated code it would
    land in another function (DrawTurboHUD's pips edit in DrawTurboMultiplayerHUD)."""
    fns = find_functions(src)
    if fn not in fns:
        return None, "%s is not defined in the source" % fn
    a, _, e = fns[fn]
    if base is None or base is src:
        body = src[a:e]
    elif _base_body[:2] == [base, fn]:
        body = _base_body[2]
    else:
        bfns = find_functions(base)
        body = base[bfns[fn][0]:bfns[fn][2]] if fn in bfns else ""
        _base_body[:] = [base, fn, body]
    for old, new in replacements:
        k = src.find(old, a, e)
        if k < 0:
            if old in body:
                return None, "text no longer in %s after the earlier replacements: %r" % (fn, old)
            k = src.find(old)
        if k < 0:
            return None, "text not found: %r" % old
        src = src[:k] + new + src[k + len(old):]
        if k < a:
            a += len(new) - len(old)
        if k < e:
            e += len(new) - len(old)
    # A variant that writes DEBUG_PRINT in a unit without its header compiles it as a call to an undeclared function,
    # and its score says nothing about the stripped print (wrEffects' and wrMain's ledgers, 2026-12-16): add the
    # include after the first one (a later #include can be inside an initializer, as wrMain's .inc files are).
    if any("DEBUG_PRINT" in new for _, new in replacements) and \
            not re.search(r"^#include\s*[<\"]wr/debugprint\.h[>\"]", src, re.M):
        m = re.search(r"^#include[^\n]*\n", src, re.M)
        k = m.end() if m else 0
        src = src[:k] + "#include <wr/debugprint.h>\n" + src[k:]
    return src, None


def apply(src, replacements, name, fn):
    out, why = replace_texts(src, replacements, fn)
    if out is None:
        sys.exit(f"variant {name!r}: {why}")
    return out


# ---------------------------------------------------------------------------------------------
# Statement dependences for --permute-block

TOKEN = re.compile(r"""\s*(?:(?P<num>(?:0[xX][0-9a-fA-F]+|\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?)[uUlLfF]*)
                    |(?P<str>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')
                    |(?P<id>[A-Za-z_]\w*)
                    |(?P<op>->|\+\+|--|<<=|>>=|<<|>>|<=|>=|==|!=|&&|\|\||[-+*/%&|^]=|[-+*/%&|^!~<>=?:;,.()\[\]{}]))""",
                   re.X)
ASSIGN = {"=", "+=", "-=", "*=", "/=", "%=", "&=", "|=", "^=", "<<=", ">>="}
CONTROL = {"if", "else", "for", "while", "do", "switch", "case", "default", "return", "goto", "break", "continue"}
QUALIFIERS = {"static", "const", "volatile", "register", "struct", "union", "enum", "unsigned", "signed", "extern"}
PURE = {"sqrtf", "sqrt", "fabs", "fabsf", "__fabs", "__fabsf"}
_macros = None


def macro_names(src):
    """Names of the function-like macros of the source and of every header of the project."""
    global _macros
    if _macros is None:
        _macros = set(re.findall(r"^\s*#\s*define\s+(\w+)\(", src, re.M))
        for d in ("include", "src"):
            for p in glob.glob(os.path.join(ROOT, d, "**", "*.h"), recursive=True):
                try:
                    _macros.update(re.findall(r"^\s*#\s*define\s+(\w+)\(",
                                              open(p, encoding="utf-8", errors="replace").read(), re.M))
                except OSError:
                    pass
    return _macros


def tokenize(code):
    out, pos = [], 0
    code = code.rstrip()
    while pos < len(code):
        m = TOKEN.match(code, pos)
        if not m or m.end() == pos:
            raise ValueError("can't read %r" % code[pos:pos + 20])
        kind = m.lastgroup
        out.append((kind, m.group(kind)))
        pos = m.end()
    return out


def code_of(text):
    """The text without comments, strings kept."""
    return re.sub(r"/\*.*?\*/|//[^\n]*|(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')",
                  lambda m: m.group(1) or " ", text, flags=re.S)


def path_text(path):
    return "".join(("[%s]" % v) if k == "[" else k + v for k, v in path)


class Access:
    """A read or write of storage: a variable (with a field path), or memory through a base expression."""

    def __init__(self, kind, root, path, write):
        self.kind, self.root, self.path, self.write = kind, root, tuple(path), write

    def __repr__(self):
        return self.root + path_text(self.path)


def is_decl(toks):
    if toks[0][0] != "id" or toks[0][1] in CONTROL:
        return False
    if toks[0][1] in QUALIFIERS:
        return True
    k = 1
    while k < len(toks) and toks[k][1] == "*":
        k += 1
    return k < len(toks) and toks[k][0] == "id" and (k + 1 == len(toks) or toks[k + 1][1] in {"=", ";", ",", "["})


class Statement:
    def __init__(self, text, line, macros):
        self.text, self.line = text, line
        self.reads, self.writes, self.calls, self.barrier = [], [], [], None
        self.macros = macros
        code = code_of(text).strip()
        if not code:
            self.barrier = "no statement"
            return
        if code.startswith("#"):
            self.barrier = "a preprocessor line"
            return
        try:
            toks = tokenize(code)
        except ValueError as e:
            self.barrier = str(e)
            return
        if toks[0][1] in CONTROL:
            self.barrier = "control flow (%s)" % toks[0][1]
        elif any(t[1] in "{}" for t in toks):
            self.barrier = "a block"
        elif len(toks) > 1 and toks[0][0] == "id" and toks[1][1] == ":":
            self.barrier = "a label"
        elif is_decl(toks):
            self.barrier = "a declaration"
        elif toks[-1][1] != ";" or any(t[1] == ";" for t in toks[:-1]):
            self.barrier = "not one statement"
        else:
            try:
                self.scan(toks[:-1])
            except (ValueError, IndexError) as e:
                self.barrier = "can't analyse it: %s" % e

    def scan(self, toks):
        """Records the reads, writes and calls of an expression."""
        i, prev = 0, None
        while i < len(toks):
            kind, v = toks[i]
            if kind == "id" and v == "sizeof":
                i = self.skip_sizeof(toks, i)
                prev = ("id", "sizeof")
                continue
            if v in (".", "->", "["):
                raise ValueError("an access through a parenthesized expression or a call's result")
            # After ), a * or & is unary only after a cast: (f32)*p, (u32)&x.
            unary = prev is None or (prev[0] == "op" and prev[1] not in (")", "]", "++", "--")) or                 (prev == ("op", ")") and self.after_cast(toks, i - 1))
            if kind == "id" or (v == "*" and unary) or (v in ("++", "--") and unary) or \
                    (v == "&" and unary):
                i = self.chain(toks, i)
                prev = ("id", "")
                continue
            prev = toks[i]
            i += 1

    @staticmethod
    def after_cast(toks, k):
        """Whether the ) at k closes a cast: only names and * inside."""
        depth = 0
        for j in range(k, -1, -1):
            if toks[j][1] == ")":
                depth += 1
            elif toks[j][1] == "(":
                depth -= 1
                if depth == 0:
                    inner = toks[j + 1:k]
                    return bool(inner) and all(t[0] == "id" or t[1] == "*" for t in inner) and                         (j == 0 or toks[j - 1][0] != "id")
        return False

    def skip_sizeof(self, toks, i):
        i += 1
        if i < len(toks) and toks[i][1] == "(":
            return self.matching(toks, i) + 1
        while i < len(toks) and (toks[i][0] == "id" or toks[i][1] in (".", "->")):
            i += 1
        return i

    @staticmethod
    def matching(toks, i):
        open_ = toks[i][1]
        close = {"(": ")", "[": "]"}[open_]
        depth = 0
        for k in range(i, len(toks)):
            if toks[k][1] == open_:
                depth += 1
            elif toks[k][1] == close:
                depth -= 1
                if depth == 0:
                    return k
        raise ValueError("unbalanced %s" % open_)

    def chain(self, toks, i):
        """One operand: unary * & ++ --, then root { .f | ->f | [index] }, then maybe a call."""
        pre_inc, addr, derefs = False, False, 0
        while toks[i][1] in ("*", "&", "++", "--"):
            if toks[i][1] == "*":
                derefs += 1
            elif toks[i][1] == "&":
                addr = True
            else:
                pre_inc = True
            i += 1
        if toks[i][1] == "(":
            k = self.matching(toks, i)
            inner = toks[i + 1:k]
            if all(t[0] == "id" or t[1] == "*" for t in inner):
                raise ValueError("a cast under a unary operator")
            if derefs or addr or pre_inc:
                raise ValueError("a unary operator on a parenthesized expression")
            self.scan(inner)
            return k + 1
        if toks[i][0] != "id":
            raise ValueError("unexpected %r" % toks[i][1])
        root = toks[i][1]
        i += 1
        sels = []
        while i < len(toks):
            v = toks[i][1]
            if v in (".", "->") and i + 1 < len(toks) and toks[i + 1][0] == "id":
                sels.append((v, toks[i + 1][1]))
                i += 2
            elif v == "[":
                k = self.matching(toks, i)
                self.scan(toks[i + 1:k])
                sels.append(("[", "".join(t[1] for t in toks[i + 1:k])))
                i = k + 1
            else:
                break
        if i < len(toks) and toks[i][1] == "(":
            k = self.matching(toks, i)
            if derefs or addr or pre_inc:
                raise ValueError("a unary operator on a call")
            if sels:
                self.reads += self.path_accesses(root, sels)
                self.calls.append("(*%s)" % (root + path_text(sels)))
            elif root in self.macros or (root.isupper() and root not in PURE):
                if root not in PURE:
                    raise ValueError("a function-like macro, %s (--pure %s if it only reads its arguments)"
                                     % (root, root))
            elif root not in PURE:
                self.calls.append(root)
            self.scan(toks[i + 1:k])
            return k + 1
        sels += [("[", "0")] * derefs     # *p is p[0]
        accs = self.path_accesses(root, sels)
        own = accs[-1]
        self.reads += accs[:-1]
        if addr:
            return i
        nxt = toks[i][1] if i < len(toks) else None
        if nxt in ASSIGN or pre_inc or nxt in ("++", "--"):
            self.writes.append(Access(own.kind, own.root, own.path, True))
            if nxt != "=":
                self.reads.append(own)
        else:
            self.reads.append(own)
        return i

    @staticmethod
    def path_accesses(root, sels):
        """The reads that evaluating root+sels needs, then its own storage last."""
        last = None
        for k, (op, v) in enumerate(sels):
            if op in ("->", "["):
                last = k
        if last is None:
            return [Access("var", root, sels, False)]
        out = Statement.path_accesses(root, sels[:last]) if last else [Access("var", root, [], False)]
        op, v = sels[last]
        off = [("[", v)] if op == "[" else [("->", v)]
        return out + [Access("mem", root + path_text(sels[:last]), off + list(sels[last + 1:]), False)]


def literal_int(s):
    return re.fullmatch(r"\d+|0[xX][0-9a-fA-F]+", s.strip()) is not None


def offsets_disjoint(a, b):
    """Two offsets from the same base that can't overlap: another field, or another constant index, first."""
    for (ka, va), (kb, vb) in zip(a, b):
        if (ka, va) == (kb, vb):
            continue
        if ka in (".", "->") and kb in (".", "->") and va != vb:
            return True
        if ka == "[" and kb == "[" and literal_int(va) and literal_int(vb) and int(va, 0) != int(vb, 0):
            return True
        return False
    return False


class Block:
    """The statements of a block and the order constraints between them."""

    def __init__(self, src, fn, start, end, pure=()):
        PURE.update(pure)
        lines = src.split("\n")
        a, b, e = function_span(src, fn)
        first, last = src.count("\n", 0, b) + 1, src.count("\n", 0, e) + 1
        self.start, self.end = self.line_of(lines, start, first, last), self.line_of(lines, end, first, last)
        if not first < self.start < self.end <= last:
            sys.exit("the block must be inside %s (lines %d to %d), its start before its end" % (fn, first, last))
        self.locals, self.addressed = self.declared(src[a:e])
        macros = macro_names(src)
        # Cut the lines into statements; blank and comment lines go with the statement after them.
        self.stmts, cur, cur_line, depth = [], [], None, 0
        for n in range(self.start, self.end):
            line = lines[n - 1]
            cur.append(line)
            code = code_of(line).strip()
            if not code:
                continue
            if cur_line is None:
                cur_line = n
            depth += code.count("(") - code.count(")") + code.count("{") - code.count("}")
            nxt = code_of(lines[n]).strip() if n < len(lines) else ""
            if depth == 0 and (code.endswith(";") or code.endswith("}") or code.startswith("#")) \
                    and not nxt.startswith("else") and not (code.endswith("}") and nxt.startswith("while")):
                self.stmts.append(Statement("\n".join(cur) + "\n", cur_line, macros))
                cur, cur_line = [], None
        if cur_line is not None:
            sys.exit("the block ends inside a statement (from line %d): end it after a whole statement" % cur_line)
        self.tail = "".join(l + "\n" for l in cur)
        self.prefix = "".join(l + "\n" for l in lines[:self.start - 1])
        self.suffix = "\n".join(lines[self.end - 1:])
        if len(self.stmts) > 24:
            sys.exit("%d statements: too many to order (24 at most)" % len(self.stmts))
        self.labels = self.make_labels()
        self.before = [set() for _ in self.stmts]   # before[j]: the statements that must come before j
        self.reasons = {}
        for j in range(len(self.stmts)):
            for i in range(j):
                why = self.conflict(self.stmts[i], self.stmts[j])
                if why:
                    self.before[j].add(i)
                    self.reasons[(i, j)] = why

    @staticmethod
    def line_of(lines, spec, first, last):
        if re.fullmatch(r"\d+", spec):
            return int(spec)
        hits = [n for n in range(first, last + 1) if spec in lines[n - 1]]
        if len(hits) != 1:
            sys.exit("%r is on %d lines of the function: it must be on exactly one" % (spec, len(hits)))
        return hits[0]

    @staticmethod
    def declared(fn_text):
        """The function's parameters and locals (not static), and the names whose address is taken or that are
        arrays: those can be reached through a pointer."""
        code = code_of(fn_text)
        head, body = code.split("{", 1)
        params = head[head.find("(") + 1:head.rfind(")")]
        names, addressed = set(), set()
        for p in params.split(","):
            m = re.search(r"(\w+)\s*(\[[^\]]*\])?\s*$", p.strip())
            if m and p.strip() != "void":
                names.add(m.group(1))
                if m.group(2):
                    addressed.add(m.group(1))
        for stmt in re.split(r"[;{}]", body):
            s = stmt.strip()
            try:
                toks = tokenize(s) if s else None
            except ValueError:
                continue
            if not toks or not is_decl(toks) or toks[0][1] in ("static", "extern"):
                continue
            for decl in re.split(r",(?![^(]*\))", s):
                m = re.search(r"(\w+)\s*(\[[^=]*)?$", decl.split("=")[0].strip())
                if m:
                    names.add(m.group(1))
                    if m.group(2):
                        addressed.add(m.group(1))
        addressed |= set(re.findall(r"(?<![&\w])&\s*(\w+)\b(?!\s*(?:->|\[))", body))
        return names, addressed

    def local(self, name):
        return name in self.locals and name not in self.addressed

    def conflict(self, s, t):
        """Why s (first) must stay before t, or None."""
        if s.barrier or t.barrier:
            x = s if s.barrier else t
            return "line %d is a barrier: %s" % (x.line, x.barrier)
        if s.calls and t.calls:
            return "both call (%s, %s)" % (s.calls[0], t.calls[0])
        for x, y in ((s, t), (t, s)):
            if x.calls:
                for acc in y.reads + y.writes:
                    if acc.kind == "mem" or not self.local(acc.root):
                        return "%s() may touch %r" % (x.calls[0], acc)
        for w in s.writes:
            for acc in t.reads + t.writes:
                if self.alias(w, acc):
                    return "%r written, then %s" % (w, "written" if acc.write else "read as %r" % acc)
        for w in t.writes:
            for acc in s.reads:
                if self.alias(w, acc):
                    return "%r read, then %r written" % (acc, w)
        return None

    def alias(self, a, b):
        if a.kind == "var" and b.kind == "var":
            n = min(len(a.path), len(b.path))
            return a.root == b.root and a.path[:n] == b.path[:n]
        if a.kind == "mem" and b.kind == "mem":
            if repr(a) == b.root or repr(b) == a.root:
                return False    # assumed: a store through a pointer doesn't change that pointer itself
            return a.root != b.root or not offsets_disjoint(a.path, b.path)
        var = a if a.kind == "var" else b
        return not self.local(var.root)

    def make_labels(self):
        labels, seen = [], {}
        for s in self.stmts:
            if s.barrier:
                lab = "[line %d]" % s.line
            elif s.writes:
                lab = repr(s.writes[0])
            elif s.calls:
                lab = s.calls[0] + "()"
            else:
                lab = "line %d" % s.line
            seen[lab] = seen.get(lab, 0) + 1
            labels.append(lab if seen[lab] == 1 else "%s#%d" % (lab, seen[lab]))
        return labels

    def ready(self, done):
        return [j for j in range(len(self.stmts))
                if not done >> j & 1 and all(done >> i & 1 for i in self.before[j])]

    def count(self, done=0):
        """The number of legal orders of the statements not in done (a bit set)."""
        if not hasattr(self, "memo"):
            self.memo = {(1 << len(self.stmts)) - 1: 1}
        stack = [done]
        while stack:        # iterative, so that a long block doesn't hit the recursion limit
            d = stack[-1]
            if d in self.memo:
                stack.pop()
                continue
            nxt = [d | 1 << j for j in self.ready(d)]
            missing = [x for x in nxt if x not in self.memo]
            if missing:
                stack += missing
            else:
                self.memo[d] = sum(self.memo[x] for x in nxt)
                stack.pop()
        return self.memo[done]

    def orders(self):
        n = len(self.stmts)

        def rec(done, order):
            if len(order) == n:
                yield tuple(order)
                return
            for j in self.ready(done):
                order.append(j)
                yield from rec(done | 1 << j, order)
                order.pop()
        return rec(0, [])

    def sample(self, k, seed):
        """k distinct orders chosen uniformly at random (each next statement weighted by the orders after it)."""
        rng = random.Random(seed)
        total = self.count()
        out = set()
        while len(out) < min(k, total):
            done, order = 0, []
            while len(order) < len(self.stmts):
                ready = self.ready(done)
                j = rng.choices(ready, [self.count(done | 1 << x) for x in ready])[0]
                order.append(j)
                done |= 1 << j
            out.add(tuple(order))
        return sorted(out)

    def text(self, order):
        return self.prefix + "".join(self.stmts[j].text for j in order) + self.tail + self.suffix

    def describe(self):
        out = []
        for k, s in enumerate(self.stmts):
            if s.barrier:
                what = "BARRIER: " + s.barrier
            else:
                what = "reads %s; writes %s%s" % (
                    ", ".join(sorted({repr(a) for a in s.reads})) or "-",
                    ", ".join(repr(a) for a in s.writes) or "-",
                    "; calls " + ", ".join(s.calls) if s.calls else "")
            out.append("  %-16s line %d: %s" % (self.labels[k], s.line, what))
        cons = []
        for (i, j), why in sorted(self.reasons.items(), key=lambda kv: (kv[0][1], kv[0][0])):
            # only the direct ones, not those implied through another statement
            if not any(i in self.before[m] and m in self.before[j] for m in range(i + 1, j)):
                cons.append("  %s before %s: %s" % (self.labels[i], self.labels[j], why))
        out.append("order constraints:" + ("" if cons else " none"))
        out += cons
        calls = sorted({c for s in self.stmts for c in s.calls})
        if calls:
            out.append("calls, ordered against memory, globals and each other (--pure to free them): "
                       + ", ".join(calls))
        return "\n".join(out)


# ---------------------------------------------------------------------------------------------
# Scoring


def region_count(o, u, lo, hi):
    """Wrong lines of the hunks that touch the original's lines lo..hi (inclusive)."""
    n = 0
    for tag, a, b, c, d in difflib.SequenceMatcher(None, o, u, autojunk=False).get_opcodes():
        if tag != "equal" and a <= hi and (b > lo or (a == b and a >= lo)):
            n += max(b - a, d - c)
    return n


def is_label(line):
    return re.match(r"L\d+:", line) is not None


class Scorer:
    def __init__(self, unit, fn, orig=None):
        self.unit, self.fn = unit, fn
        self.orig = orig or read_function(os.path.join(ROOT, BUILD, "asm", unit + ".s"), fn)
        if not self.orig:
            sys.exit("%s is not in the original asm of %s" % (fn, unit))
        self.mo = mask(self.orig)
        self.jump = any(l.startswith("bctr") for l in self.mo)
        self.lo = self.left_lines(self.mo)
        self.region = None
        self.ins_line = [k for k, l in enumerate(self.orig) if not is_label(l)]   # instruction -> line

    def left_lines(self, m):
        """As near_misses.py: labels out in a function with a jump table, then registers and the frame masked."""
        if self.jump:
            m = strip_labels(m)
        return strip_frame(strip_regs(m))

    def set_region(self, lo, hi):
        """lo, hi: instruction indices of the original."""
        lo, hi = max(0, lo), min(hi, len(self.ins_line) - 1)
        a, b = self.ins_line[lo], self.ins_line[hi]
        ra, rb = (lo, hi) if self.jump else (a, b)     # the left lines have no labels with a jump table
        self.region = (a, b, ra, rb, lo, hi)

    def score(self, ours):
        mu = mask(ours)
        lu = self.left_lines(mu)
        s = {"masked": wrong_lines(self.mo, mu), "left": wrong_lines(self.lo, lu),
             "raw": wrong_lines(self.orig, ours)}
        if self.region:
            a, b, ra, rb, _, _ = self.region
            s["rmasked"] = region_count(self.mo, mu, a, b)
            s["rleft"] = region_count(self.lo, lu, ra, rb)
        return s


_scorer = None


def _init_scorer(unit, fn, region, orig=None):
    global _scorer
    _scorer = Scorer(unit, fn, orig)
    _scorer.region = region


def _score(lines):
    return _scorer.score(lines)


def score_many(scorer, outputs, jobs):
    """The scores of many outputs (None stays None): each distinct asm once, in parallel processes when there are
    many (a diff of a large function takes about 0.07 s)."""
    distinct = {}
    for lines in outputs:
        if lines is not None:
            distinct.setdefault(id(lines), lines)     # equal outputs are one object (Runner.get)
    keys = list(distinct)
    if len(keys) > 16 and jobs > 1:
        with concurrent.futures.ProcessPoolExecutor(min(jobs, (len(keys) + 7) // 8), initializer=_init_scorer,
                                                    initargs=(scorer.unit, scorer.fn, scorer.region,
                                                              scorer.orig)) as ex:
            vals = list(ex.map(_score, [distinct[k] for k in keys], chunksize=4))
    else:
        vals = [scorer.score(distinct[k]) for k in keys]
    by = dict(zip(keys, vals))
    return [None if lines is None else by[id(lines)] for lines in outputs]


def explain_compile(compiler, fn, text, d):
    """Compiles text as the unit with the explain compiler (mwcc_explain.py) in directory d: the report's sections
    for fn, or None with the compiler's output if the compile failed."""
    import mwcc_explain as mx
    src = os.path.join(d, "src", compiler.unit + compiler.ext)
    os.makedirs(os.path.dirname(src), exist_ok=True)
    with open(src, "w", newline="", encoding="utf-8") as f:
        f.write(text)
    argv = [os.path.abspath(mx.EXE) if a.endswith("mwcceppc.exe") else a for a in compiler.argv]
    report = os.path.join(d, "report.txt")
    env = dict(os.environ, MWCC_EXPLAIN=fn, MWCC_EXPLAIN_OUT=report, MWCC_EXPLAIN_IR="0")
    r = subprocess.run(argv + ["-c", os.path.join("src", compiler.unit + compiler.ext).replace("/", "\\"), "-o",
                               "out.o"], cwd=d, env=env, capture_output=True, text=True)
    if r.returncode:
        return None, r.stdout + r.stderr
    return mx.read_report(report, fn), None


def gen_counts(compiler, fn, texts, spec, jobs):
    """For each text, (generated, kept): the instructions that code generation emitted from the statement on the
    line that spec[0] names to before the line that spec[1] names after it (mwcc_explain.generated_between), and
    how many of them the final code keeps (mwcc_explain.kept_between); (None, None) if it fails. Cached."""
    import mwcc_explain as mx
    mx.ensure_compiler()
    h0 = hashlib.sha1(open(mx.EXE, "rb").read()).hexdigest() + inputs_hash(compiler.argv) + "\0".join(spec) + fn
    cache = os.path.join(WORK, "cache", "gencount2")

    def one(text):
        k = hashlib.sha1((h0 + "\0" + text).encode()).hexdigest()
        path = os.path.join(cache, k[:2], k)
        try:
            with open(path) as f:
                v = f.read().split()
            return tuple(None if x == "None" else int(x) for x in v)
        except (OSError, ValueError):
            pass
        d = tempfile.mkdtemp(prefix="%d_gen_" % os.getpid(), dir=os.path.join(WORK, "tmp"))
        try:
            sections, _ = explain_compile(compiler, fn, text, d)
            n = (None, None)
            if sections:
                a = mx.find_line(text, fn, spec[0])
                b = mx.find_line(text, fn, spec[1], a)
                n = (mx.generated_between(sections, a, b)[0], mx.kept_between(sections, a, b))
        except SystemExit:
            n = (None, None)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        Runner.save(path, "%s %s" % n)
        return n
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        return list(ex.map(one, texts))


def region_from_lines(compiler, fn, text, spec, scorer):
    """The original's instructions (first, last) that our code for these source lines lines up with."""
    import mwcc_explain as mx
    want = set()
    for part in spec.split(","):
        a, _, b = part.partition("-")
        want.update(range(int(a), int(b or a) + 1))
    mx.ensure_compiler()
    d = tempfile.mkdtemp(prefix="%d_explain_" % os.getpid(), dir=os.path.join(WORK, "tmp"))
    try:
        sections, err = explain_compile(compiler, fn, text, d)
        if sections is None:
            sys.exit("the explain compile failed:\n" + err)
        pcode = [(t, b) for t, b in sections if t.startswith("PCODE")]
        final = mx.emitted(pcode[-1][1])
        tags = mx.line_tags(sections)
        subprocess.run([compiler.dtk, "elf", "disasm", os.path.join(d, "out.o"), os.path.join(d, "out.s")],
                       check=True, capture_output=True)
        ours = [l for l in read_function(os.path.join(d, "out.s"), fn) if not is_label(l)]
    finally:
        shutil.rmtree(d, ignore_errors=True)
    if len(final) != len(ours):
        sys.exit("--region-lines: the explain report doesn't map onto the object")
    lines = [tags.get(iid, (None, False))[0] for iid, _, _ in final]
    orig = [l for l in scorer.orig if not is_label(l)]
    o, u = strip_frame(strip_regs(mask(orig))), strip_frame(strip_regs(mask(ours)))
    hit = []
    for tag, a, b, c, d in difflib.SequenceMatcher(None, o, u, autojunk=False).get_opcodes():
        if any(lines[k] in want for k in range(c, d)):
            hit += [a, max(a, b - 1)]
    if not hit:
        sys.exit("--region-lines: no instruction of ours comes from those lines")
    return min(hit), max(hit)


# ---------------------------------------------------------------------------------------------
# Running


class Runner:
    def __init__(self, args):
        self.args = args
        if args.version:
            import version_diff as vd
            self.compiler = Compiler(args.unit, args.mw_version, reader=vd.object_lines, version=args.version)
            self.target_addr, words = vd.copy_of(args.function, args.version)
            self.scorer = Scorer(args.unit, args.function, vd.word_lines(words))
        else:
            self.compiler = Compiler(args.unit, args.mw_version)
            self.scorer = Scorer(args.unit, args.function)
        self.fn = args.function
        self.full = args.full
        self.mem = {}
        self.cache_dir = os.path.join(WORK, "cache", args.unit.replace("/", "_"), self.fn)
        self.hits = self.compiled = 0
        self.asm = {}
        self.lock = threading.Lock()
        self.inputs = inputs_hash(self.compiler.argv) + ("\0" + args.version if args.version else "")
        self.splice = None
        self.batching = False

    def prepare(self, text, full):
        if full:
            return text
        # Most variants change only the target: put their text of it into the stripped current source.
        if self.splice:
            base, a, e, sbase, sa, se, called = self.splice
            tail = len(base) - e
            if len(text) >= a + tail and text.startswith(base[:a]) and text.endswith(base[e:]):
                body = text[a:len(text) - tail]
                if body.endswith("}") and set(re.findall(r"\b(\w+)\s*\(", body)) & self.fn_names == called:
                    return sbase[:sa] + body + sbase[se:]
        return strip_bodies(text, self.fn) or text

    def key(self, ctext):
        return hashlib.sha1((self.inputs + "\0" + self.fn + "\0" + ctext).encode()).hexdigest()

    def lookup(self, ctext):
        """The cached result of a compiled text, or None. The cache keeps, for each text's hash, the hash of its
        asm, and each distinct asm once; equal outputs are one list object."""
        k = self.key(ctext)
        if k in self.mem:
            return self.mem[k]
        if self.args.no_cache:
            return None
        try:
            with open(os.path.join(self.cache_dir, k[:2], k)) as f:
                kind, val = f.read().split("\n", 1)
            res = (self.load_asm(val), None) if kind == "asm" else (None, val)
        except (OSError, ValueError):
            return None
        self.mem[k] = res
        return res

    def store(self, ctext, res):
        k = self.key(ctext)
        path = os.path.join(self.cache_dir, k[:2], k)
        if res[0] is not None:
            text = "\n".join(res[0])
            h = hashlib.sha1(text.encode()).hexdigest()
            with self.lock:
                res = (self.asm.setdefault(h, res[0]), None)
            self.save(os.path.join(self.cache_dir, "asm", h), text)
            self.save(path, "asm\n" + h)
        elif res[1].startswith("#") or "rror" in res[1]:     # a compile error, not a crash: worth keeping
            self.save(path, "err\n" + res[1])
        self.mem[k] = res
        return res

    def load_asm(self, h):
        if h not in self.asm:
            with open(os.path.join(self.cache_dir, "asm", h)) as f:
                lines = f.read().split("\n")
            with self.lock:
                self.asm.setdefault(h, lines)
        return self.asm[h]

    @staticmethod
    def save(path, text):
        """Writes atomically: another run reads all of it or nothing."""
        if os.path.exists(path):
            return
        tmp = "%s.%d.%d" % (path, os.getpid(), threading.get_ident())
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(tmp, "w") as f:
                f.write(text)
            retry(lambda: os.replace(tmp, path))
        except OSError:
            pass

    def compile_texts(self, ctexts):
        """Compiles and caches (in the worker thread: writing the cache can wait on a virus scanner)."""
        try:
            if self.batching:
                res = self.compiler.compile_batch(ctexts, self.fn)
            else:
                res = [self.compiler.compile(c, self.fn) for c in ctexts]
        except Exception as e:  # one batch never stops the run
            res = [(None, "%s: %s" % (type(e).__name__, e))] * len(ctexts)
        return [self.store(c, r) for c, r in zip(ctexts, res)]

    def run_all(self, texts, full=None, progress=True, ctexts=None):
        """[(our lines or None, error)] for the texts, from the cache or compiled in parallel, in batches of up to
        BATCH texts per compiler call."""
        full = self.full if full is None else full
        if ctexts is None:
            ctexts = [self.prepare(t, full) for t in texts]
        out = [None] * len(ctexts)
        misses = {}
        for i, c in enumerate(ctexts):
            res = self.lookup(c)
            if res is None:
                misses.setdefault(c, []).append(i)
            else:
                out[i] = res
                self.hits += 1
        todo = list(misses)
        size = max(1, min(BATCH if self.batching else 1, -(-len(todo) // (2 * self.args.jobs))))
        batches = [todo[i:i + size] for i in range(0, len(todo), size)]
        t0 = last = time.time()
        done = 0
        with concurrent.futures.ThreadPoolExecutor(self.args.jobs) as ex:
            futs = {ex.submit(self.compile_texts, b): b for b in batches}
            for f in concurrent.futures.as_completed(futs):
                for c, res in zip(futs[f], f.result()):
                    for i in misses[c]:
                        out[i] = res
                done += len(futs[f])
                self.compiled += len(futs[f])
                if progress and time.time() - last > 15:
                    last = time.time()
                    print("  %d of %d compiled, %.0f s" % (done, len(todo), last - t0), file=sys.stderr, flush=True)
        return out

    def check_strip(self, base):
        """Leaves the other bodies out only if the current source's code of the target stays the same, and compiles
        in batches only if a text compiled after another in one call gets the same code as alone."""
        stripped = base if self.full else strip_bodies(base, self.fn)
        if stripped is None or stripped == base:
            self.full, stripped = True, base
        self.batching = False
        alone = self.run_all(None, ctexts=[base, stripped], progress=False)
        if alone[0][0] is None:
            sys.exit("the current source doesn't compile:\n%s" % alone[0][1])
        if alone[1][0] is None or mask(alone[0][0]) != mask(alone[1][0]):
            print("(without the other functions' bodies, %s's code changes: compiling the whole unit)" % self.fn)
            self.full, stripped = True, base
        if not self.full:
            fns, sfns = find_functions(base), find_functions(stripped)
            a, _, e = fns[self.fn]
            sa, _, se = sfns[self.fn]
            self.fn_names = set(fns)
            called = set(re.findall(r"\b(\w+)\s*\(", base[a:e])) & self.fn_names
            self.splice = (base, a, e, stripped, sa, se, called)
        pair = self.compiler.compile_batch([stripped + "\n/* first */\n", stripped], self.fn)
        self.batching = pair[1][0] is not None and mask(pair[1][0]) == mask(alone[0][0])
        if not self.batching:
            print("(a text compiled after another in one compiler call gets other code: compiling one per call)")


def main():
    ap = argparse.ArgumentParser(usage="\n" + __doc__.split("\n\n")[1].split("\n", 1)[1] + "\n(see the docstring)")
    ap.add_argument("unit")
    ap.add_argument("function")
    ap.add_argument("variants", nargs="?")
    ap.add_argument("--decl-orders", action="store_true")
    ap.add_argument("--permute-block", nargs=2, metavar=("A", "B"))
    ap.add_argument("--show-deps", action="store_true")
    ap.add_argument("--pure", default="")
    ap.add_argument("--src")
    ap.add_argument("-j", "--jobs", type=int, default=max(1, (os.cpu_count() or 4) // 2))
    ap.add_argument("--region")
    ap.add_argument("--region-lines")
    ap.add_argument("--sort", choices=["masked", "left", "raw", "rmasked", "rleft", "gen"])
    ap.add_argument("--sample", type=int)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--max-orders", type=int, default=20000)
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--mw-version", help="another compiler in build/compilers, like GC/1.2.5n")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--version", choices=["GWRJ01", "GWRP01", "WR0925KUS"])
    ap.add_argument("--gen-count", nargs=2, metavar=("A", "B"))
    args = ap.parse_args()
    if sum(map(bool, (args.variants, args.decl_orders, args.permute_block))) != 1:
        ap.error("pass one of: a variants file, --decl-orders, --permute-block A B")
    if args.region and args.region_lines:
        ap.error("--region or --region-lines, not both")
    if args.version and args.region_lines:
        ap.error("--region-lines is not available with --version")
    if args.variants:
        args.variants = os.path.abspath(args.variants)
    src_arg = os.path.abspath(args.src) if args.src else None
    os.chdir(ROOT)
    runner = Runner(args)
    path = src_arg or os.path.join(ROOT, "src", args.unit + runner.compiler.ext)
    with open(path, newline="", encoding="utf-8") as f:
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    base = raw.replace("\r\n", "\n")
    if args.version and src_arg and not re.search(r"^\s*#\s*include\b", base, re.M):
        import version_diff as vd
        with open(os.path.join(ROOT, "src", args.unit + runner.compiler.ext), encoding="utf-8") as f:
            base = vd.splice(f.read(), base, args.function)
        if args.keep:
            ap.error("--keep with a --src file of the function alone would write the whole unit into it")
    if args.version:
        print("scoring against the %s copy at %08X" % (args.version, runner.target_addr))
    function_span(base, args.function)   # exits if it is not defined

    names = None
    if args.decl_orders:
        variants = decl_order_variants(base, args.function)
    elif args.permute_block:
        block = Block(base, args.function, args.permute_block[0], args.permute_block[1],
                      [p for p in args.pure.split(",") if p])
        ident = tuple(range(len(block.stmts)))
        if block.text(ident) != base:
            sys.exit("internal error: the statements don't rebuild the source")
        print("%d statements, lines %d to %d:" % (len(block.stmts), block.start, block.end - 1))
        print(block.describe())
        total = block.count()
        print("%d legal orders" % total, flush=True)
        if args.show_deps:
            return
        if args.sample:
            orders = block.sample(args.sample, args.seed)
            print("trying %d of them, chosen at random" % len(orders))
        elif total > args.max_orders:
            sys.exit("too many to try them all (--max-orders %d): pass --sample N" % args.max_orders)
        else:
            orders = list(block.orders())
        variants = {" ".join(block.labels[j] for j in o): block.text(o) for o in orders if o != ident}
        names = " ".join(block.labels)
    else:
        variants = {k: apply(base, v, k, args.function) for k, v in runpy.run_path(args.variants)["VARIANTS"].items()}

    if args.region:
        a, _, b = args.region.partition("-")
        conv = (lambda x: int(x, 16) // 4) if a.lower().startswith("0x") else int
        runner.scorer.set_region(conv(a), conv(b or a))
    elif args.region_lines:
        lo, hi = region_from_lines(runner.compiler, args.function, base, args.region_lines, runner.scorer)
        runner.scorer.set_region(lo, hi)
    region = runner.scorer.region is not None
    sort = args.sort or ("rleft" if region else "masked")
    if sort in ("rmasked", "rleft") and not region:
        ap.error("--sort %s needs a region" % sort)
    if sort == "gen" and not args.gen_count:
        ap.error("--sort gen needs --gen-count A B")

    t0 = time.time()
    runner.check_strip(base)
    t1 = time.time()
    print("%d variants, -j %d, %s%s" % (len(variants), args.jobs, "the whole unit" if runner.full else
                                       "without the bodies of the functions it doesn't call (same code, checked)",
                                       ", several per compiler call" if runner.batching else ""), flush=True)
    items = [("(current source)", base)] + list(variants.items())
    compiled0, hits0 = runner.compiled, runner.hits
    res = runner.run_all([t for _, t in items])
    t2 = time.time()
    compiled, hits = runner.compiled - compiled0, runner.hits - hits0
    scores = score_many(runner.scorer, [lines for lines, _ in res], args.jobs)
    scored, errors = [], []
    for (name, text), (lines, err), sc in zip(items, res, scores):
        if lines is None:
            errors.append((name, err))
        else:
            scored.append((sc, name, text))
    if args.gen_count:
        for (sc, _, _), n in zip(scored, gen_counts(runner.compiler, args.function, [t for _, _, t in scored],
                                                     args.gen_count, args.jobs)):
            sc["gen"] = n[0] if n[0] is not None else 9999
            sc["kept"] = n[1] if n[1] is not None else 9999

    def key(r):
        if sort == "gen":
            return r[0]["gen"], r[0]["masked"], r[0]["left"]
        return r[0][sort], r[0]["left"], r[0]["masked"]
    scored.sort(key=key)
    cur = next((r for r in scored if r[1] == "(current source)"), None)

    warnings = []
    if not runner.full and scored:
        top = scored[:VERIFY_TOP]
        for r, (lines, err) in zip(top, runner.run_all([r[2] for r in top], full=True, progress=False)):
            s = runner.scorer.score(lines) if lines else None
            if s is not None and "gen" in r[0]:
                s["gen"], s["kept"] = r[0]["gen"], r[0]["kept"]
            if s != r[0]:
                warnings.append("WARNING: %s scores %s with the whole unit, %s without the other bodies"
                                % (r[1], s, r[0]))
    t3 = time.time()

    cols = (["gen", "kept"] if args.gen_count else []) + ["masked", "left"] + (["raw"] if sort == "raw" else []) + \
        (["rmasked", "rleft"] if region else [])

    def fmt(s):
        return "".join("%8s" % s[c] for c in cols)
    if region:
        _, _, _, _, lo, hi = runner.scorer.region
        print("region: the original's instructions %d to %d (0x%X to 0x%X)" % (lo, hi, lo * 4, hi * 4))
    if names:
        print("source order: " + names)
    print("".join("%8s" % c for c in cols))
    for s, name, _ in scored[:args.top]:
        print("%s  %s" % (fmt(s), name))
    if cur:
        rank = 1 + sum(1 for r in scored if key(r) < key(cur))
        print("current source: %s, rank %d of %d by %s" % (fmt(cur[0]).strip(), rank, len(scored), sort))
    if errors:
        print("%d did not compile, e.g. %s: %s" % (len(errors), errors[0][0], (errors[0][1] or "")[-400:]))
    for w in warnings:
        print(w)
    print("%d variants in %.1f s: %d compiled (%.1f per second), %d from the cache; checks %.1f s"
          % (len(items), t2 - t1, compiled, compiled / (t2 - t1) if compiled else 0, hits,
             (t1 - t0) + (t3 - t2)))
    if args.keep and scored:
        with open(path, "w", newline="", encoding="utf-8") as f:
            f.write(scored[0][2].replace("\n", nl))
        print("kept in %s: %s" % (os.path.relpath(path), scored[0][1]))


if __name__ == "__main__":
    main()
