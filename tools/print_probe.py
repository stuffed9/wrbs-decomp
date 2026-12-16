#!/usr/bin/env python3
"""Print-probe sweep: tries a DEBUG_PRINT of each memory read of a function at each statement boundary of it.

usage:
  print_probe.py <unit> <function> [options]     one function
  print_probe.py --queue [options]                every function of decompilation_queue.md

DEBUG_PRINT (include/wr/debugprint.h) is an empty stand-in for a compiled-out debug print. `DEBUG_PRINT("fmt", x);`
leaves the dead expression `("fmt", x);`, and a dead read of memory there can change the registers, the schedule or
the branches around it (docs/matching/regalloc-named-locals.md, the dead-read section). This tool generates
`DEBUG_PRINT("...", <read>);` for every pair of a statement boundary and a read, and scores them all with
try_variants.py's compiler, cache and scorer (compiled outside src/, in parallel; src/ is never written).

The reads: every chain of the function's code that reads memory (a global, `p->field`, `s.field`, `a[i]`, and each
prefix of such a chain that has a member or an index), and a cast `(int)x` of each scalar or pointer local and
parameter. Left out: chains with a call, an assignment or `++`/`--` in an index, and chains that name a volatile
variable or field (a volatile read changes the code by itself, FadeOutMusic).
The boundaries: before each line that starts a statement, after the declarations of its block, and before the
closing brace of a block. Left out: inside an empty block (`if (c) {}` changes the code when a print goes in,
OnMusicStreamStatusFetched), before an `else`, and before the first `case` of a switch.
A read that names a local is only tried after the local's first appearance in the function, so it is never a read
of an uninitialised value. With --early it is tried everywhere: in a loop, a read above the local's assignment sees
the previous iteration's value and keeps the local live across the back edge (CourseSelectCycleCourse matched with
one); results go to build/print_probe_early/ (or _arith_early).
When reads x boundaries is more than --max-variants, each read is only tried within --window boundaries of a line
that uses it (the mode is printed).

With --arith it tries arithmetic instead of plain reads: `x / 2`, `x / 10`, `x / 1000` and `x % 10` of each integer
local and parameter (cast to s32 when unsigned), and `(s32)<read> / 2` and `/ 10` of each memory read. A signed
division by a constant leaves a carry instruction that is deleted only after colouring, so it holds a register
(docs/matching/dead-values.md; RaceResultsScreenInit). A hit says the original
had a dead value there, not which one: the printed value is a stand-in until something plausible fits.
Results go to build/print_probe_arith/ instead.

With --casts it tries cast reads of globals instead: `(int)`, `(u8)`, `(s16)` and the global's own type (when known
and different) of each read that starts at a global. The front end drops a plain read of a global in a dead
expression, but keeps a cast one, whose load then takes a slot in the first scheduling run before colouring deletes
it (docs/matching/dead-values.md; DrawCharacterSelect). With --more-globals it also tries the scalar and pointer
globals that the unit names but the function doesn't read. Results go to build/print_probe_casts/ instead.

Options:
  -j N              parallel compiles (default: half the logical CPUs)
  --arith           arithmetic of locals and reads instead of plain reads (see above)
  --status S,...    with --queue, only the functions with these statuses (e.g. stuck)
  --max-variants N  above this, use the window (default 6000)
  --window W        boundaries on each side of a use, in window mode (default 4)
  --top N           improvements to print (default 15)
  --queue           every function of decompilation_queue.md, one after the other
  --resume          with --queue, skip the functions that already have a result file
  --only-unit U     with --queue, only this unit (repeatable)
  --src FILE        probe FILE instead of src/<unit>.c, compiled as src/<unit>.c would be
  --early           also reads of a local before its first appearance (see above)
  --casts           cast reads of globals instead of plain reads (see above)
  --more-globals    with --casts, also the unit's globals that the function doesn't read

It prints the variants that lower the masked count (try_variants.py's `masked`), best first, with `left` (registers
and r1 offsets masked too). The best 3 are compiled again with the whole unit when the other bodies were left out.
Results go to build/print_probe/<unit>.<function>.json; with --queue, build/print_probe/summary.md lists the best of
each function.
"""

import argparse
import json
import os
import re
import sys
import time
import traceback
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import try_variants as tv  # noqa: E402

ROOT = tv.ROOT
OUT = os.path.join(ROOT, "build", "print_probe")
OUT_ARITH = os.path.join(ROOT, "build", "print_probe_arith")
OUT_CASTS = os.path.join(ROOT, "build", "print_probe_casts")
EARLY = False  # --early: also reads of a local before its first appearance
INCLUDE = "#include <wr/debugprint.h>\n"

SCALARS = {"s8", "u8", "s16", "u16", "s32", "u32", "s64", "u64", "f32", "f64", "int", "short", "char", "long",
           "float", "double", "BOOL", "bool", "unsigned", "signed", "size_t", "vu8", "vu16", "vu32", "vs32"}
SIGNED_SCALARS = {"s8", "s16", "s32", "s64", "int", "short", "char", "long", "BOOL", "bool", "signed", "vs32"}
INT_SCALARS = SIGNED_SCALARS | {"u8", "u16", "u32", "u64", "unsigned", "size_t", "vu8", "vu16", "vu32"}
ARITH_LOCAL = ("/ 2", "/ 10", "/ 1000", "% 10")     # --arith, on integer locals and parameters
ARITH_READ = ("/ 2", "/ 10")                        # --arith, on memory reads (cast: their type isn't known)
CASTS = ("int", "u8", "s16")                        # --casts, on reads that start at a global
KEYWORDS = tv.C_KEYWORDS | tv.CONTROL | {"sizeof", "return", "typedef"}
DECL = re.compile(r"^\s*(?:(?:const|static|volatile|register|unsigned|signed|struct|union|enum)\s+)*"
                  r"([A-Za-z_]\w*)\b\s*((?:\*\s*)*)([A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)*(?:=|,|;)")
TOK = re.compile(r"\s*(?:(?P<num>(?:0[xX][0-9a-fA-F]+|\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?)[uUlLfF]*)"
                 r"|(?P<id>[A-Za-z_]\w*)"
                 r"|(?P<op>->|\+\+|--|<<=|>>=|<<|>>|<=|>=|==|!=|&&|\|\||[-+*/%&|^]=|[-+*/%&|^!~<>=?:;,.()\[\]{}]))")


# ---------------------------------------------------------------------------------------------
# Reading the function

def blank_comments(text):
    """The text with comments, strings and char literals replaced by spaces (newlines kept, so offsets stay)."""
    def rep(m):
        return re.sub(r"[^\n]", " ", m.group())
    return re.sub(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|//[^\n]*|/\*.*?\*/', rep, text, flags=re.S)


def is_decl_line(code):
    s = code.strip()
    if not s or s.startswith("PAD_STACK"):
        return bool(s)
    m = DECL.match(s)
    return bool(m) and m.group(1) not in KEYWORDS and m.group(3) not in KEYWORDS


def decl_names(code):
    """[(name, type, is_pointer)] declared on a declaration line."""
    s = code.strip().rstrip(";")
    m = DECL.match(code.strip())
    if not m:
        return []
    base = m.group(1)
    out = []
    depth, cur = 0, ""
    parts = []
    for ch in s[s.find(base) + len(base):]:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    for p in parts:
        p = p.split("=")[0]
        mm = re.match(r"\s*((?:\*\s*)*)([A-Za-z_]\w*)\s*(\[)?", p)
        if mm:
            out.append((mm.group(2), base, bool(mm.group(1)) or bool(mm.group(3))))
    return out


class Function:
    def __init__(self, src, fn):
        a, b, e = tv.function_span(src, fn)
        self.src, self.fn = src, fn
        self.code_all = blank_comments(src)
        head = src[a:b]
        # Lines of the body: from the line after the opening brace to the line of the closing brace.
        self.first_line = src.count("\n", 0, b) + 1          # 0-based index of the line after "{"
        self.last_line = src.count("\n", 0, e - 1)           # index of the line of the closing brace
        self.lines = src.split("\n")
        self.code = self.code_all.split("\n")
        self.params = {}
        for p in re.sub(r"^[^(]*\(|\)\s*\{?\s*$", "", head.strip(), flags=re.S).split(","):
            m = re.match(r"\s*(?:const\s+|struct\s+|unsigned\s+)*(\w+)\s*((?:\*\s*)*)(\w+)\s*(\[)?", p)
            if m and m.group(1) != "void":
                self.params[m.group(3)] = (m.group(1), bool(m.group(2)) or bool(m.group(4)))
        self.locals = {}
        self.first_use = {}
        for i in range(self.first_line, self.last_line):
            c = self.code[i]
            if is_decl_line(c):
                for name, typ, ptr in decl_names(c):
                    self.locals.setdefault(name, (typ, ptr))
        for i in range(self.first_line, self.last_line):
            c = self.code[i]
            if is_decl_line(c) and "=" not in c:
                continue
            for name in re.findall(r"[A-Za-z_]\w*", c):
                self.first_use.setdefault(name, i)
        for name in self.params:
            self.first_use[name] = self.first_line - 1

    # --- boundaries

    def boundaries(self):
        """[(line index X, indent)]: insert a statement before line X with this indent."""
        out = []
        paren = 0
        stack = []          # 'b' block brace, 'i' initializer brace
        prev = None         # code of the last significant line before X, stripped
        prev_depth = 0
        for i in range(self.first_line, self.last_line + 1):
            raw = self.lines[i]
            c = self.code[i].strip()
            if not c or c.startswith("#"):
                continue
            if prev is not None and prev_depth == 0:
                ok = prev.endswith((";", "{", "}")) or re.match(r"^(case\b.*|default|[A-Za-z_]\w*)\s*:$", prev)
                if c.startswith("else") or c.startswith("{"):
                    ok = False
                if c.startswith("}") and prev.endswith("{"):
                    ok = False      # an empty block
                if re.match(r"(case\b|default\b)", c) and prev.endswith("{"):
                    ok = False      # before the first case of a switch
                if not c.startswith("}") and is_decl_line(self.code[i]):
                    ok = False      # C89: no statement before a declaration
                if ok:
                    indent = re.match(r"\s*", raw).group()
                    if c.startswith("}"):
                        indent += "    "
                    out.append((i, indent))
            # update depth
            code = self.code[i]
            for m in re.finditer(r"[()\[\]{}]", code):
                ch = m.group()
                if ch in "([":
                    paren += 1
                elif ch in ")]":
                    paren -= 1
                elif ch == "{":
                    before = code[:m.start()].rstrip() or (prev or "")
                    stack.append("i" if before.endswith("=") or (stack and stack[-1] == "i") else "b")
                else:
                    if stack:
                        stack.pop()
            prev = c
            prev_depth = paren + stack.count("i")
        return out

    # --- reads

    def reads(self, globals_, volatiles):
        """{expression: [line indices of its uses]}"""
        found = {}
        # `volatiles` is project-wide names: a local of this function is volatile only if declared so here
        # (a `volatile s32 i;` elsewhere must not leave out every chain indexed by i)
        own = set(self.locals) | set(self.params)
        own_volatile = {name for i in range(self.first_line, self.last_line + 1)
                        if "volatile" in self.code[i] and is_decl_line(self.code[i])
                        for name, _, _ in decl_names(self.code[i])}
        volatiles = (volatiles - own) | (own & own_volatile)
        for i in range(self.first_line, self.last_line):
            code = self.code[i]
            if is_decl_line(code) and "=" not in code:
                continue
            toks = [(m.lastgroup, m.group(m.lastgroup), m.start(m.lastgroup), m.end())
                    for m in TOK.finditer(code) if m.lastgroup]
            k = 0
            while k < len(toks):
                kind, val, s, e = toks[k]
                if kind != "id" or val in KEYWORDS:
                    k += 1
                    continue
                if k > 0 and toks[k - 1][1] in (".", "->"):
                    k += 1
                    continue
                if k + 1 < len(toks) and toks[k + 1][1] == "(":
                    k += 1
                    continue
                is_local = val in self.locals or val in self.params
                if not is_local and val not in globals_:
                    k += 1
                    continue
                names = [val]
                prefixes = []
                if not is_local:
                    prefixes.append(code[s:e])
                j = k + 1
                bad = False
                while j < len(toks):
                    t = toks[j][1]
                    if t in (".", "->") and j + 1 < len(toks) and toks[j + 1][0] == "id":
                        names.append(toks[j + 1][1])
                        j += 2
                    elif t == "[":
                        depth, jj = 0, j
                        while jj < len(toks):
                            if toks[jj][1] == "[":
                                depth += 1
                            elif toks[jj][1] == "]":
                                depth -= 1
                                if depth == 0:
                                    break
                            jj += 1
                        if jj >= len(toks):
                            bad = True
                            break
                        inner = toks[j + 1:jj]
                        if any(t2[1] in tv.ASSIGN or t2[1] in ("++", "--", "(") and
                               (t2[1] != "(" or (inner.index(t2) > 0 and inner[inner.index(t2) - 1][0] == "id"))
                               for t2 in inner):
                            bad = True
                            break
                        names += [t2[1] for t2 in inner if t2[0] == "id"]
                        j = jj + 1
                    else:
                        break
                    prefixes.append(re.sub(r"\s+", " ", code[s:toks[j - 1][3]]).strip())
                if not bad and not (set(names) & volatiles):
                    for p in prefixes:
                        found.setdefault(p, set()).add(i)
                k = max(j, k + 1)
        # casts of scalar and pointer locals
        for name, (typ, ptr) in list(self.locals.items()) + list(self.params.items()):
            if (ptr or typ in SCALARS) and name not in volatiles:
                uses = {i for i in range(self.first_line, self.last_line)
                        if re.search(r"\b%s\b" % re.escape(name), self.code[i]) and not is_decl_line(self.code[i])}
                if uses:
                    found.setdefault("(int)" + name, set()).update(uses)
        return {k: sorted(v) for k, v in found.items()}

    def arith_reads(self, globals_, volatiles):
        """{expression: [line indices]}: signed divisions and remainders by constants of the integer locals and
        parameters and of the memory reads, for --arith. A signed division by a constant leaves a carry
        instruction (srawi, addze) that the compiler deletes only after colouring, so it holds a register
        (docs/matching/dead-values.md)."""
        found = {}
        own_volatile = {name for i in range(self.first_line, self.last_line + 1)
                        if "volatile" in self.code[i] and is_decl_line(self.code[i])
                        for name, _, _ in decl_names(self.code[i])}
        for name, (typ, ptr) in list(self.locals.items()) + list(self.params.items()):
            if ptr or typ not in INT_SCALARS or name in own_volatile:
                continue
            uses = {i for i in range(self.first_line, self.last_line)
                    if re.search(r"\b%s\b" % re.escape(name), self.code[i]) and not is_decl_line(self.code[i])}
            if not uses:
                continue
            x = name if typ in SIGNED_SCALARS else "(s32)" + name
            for op in ARITH_LOCAL:
                found.setdefault("%s %s" % (x, op), set()).update(uses)
        for expr, uses in self.reads(globals_, volatiles).items():
            if expr.startswith("(int)"):
                continue
            for op in ARITH_READ:
                found.setdefault("(s32)%s %s" % (expr, op), set()).update(uses)
        return {k: sorted(v) for k, v in found.items()}

    def cast_reads(self, globals_, volatiles, types_, unit_globals=()):
        """{expression: [line indices]}: casts of the reads that start at a global, for --casts. The front end
        drops a plain read of a global in a dead expression, but keeps a cast one, so its load reaches the first
        scheduling run (docs/matching/dead-values.md, DrawCharacterSelect). Each read gets (int), (u8), (s16) and
        its own type if known and different. With unit_globals, also the scalar and pointer globals that the
        unit names but this function doesn't read; in window mode they are tried near the function's global reads."""
        found = {}
        own = set(self.locals) | set(self.params)

        def casts(expr):
            out = list(CASTS)
            t = types_.get(expr)
            if t and t[0] in SCALARS and not t[1] and t[0] not in out:
                out.append(t[0])
            return out
        read_roots, global_uses = set(), set()
        for expr, uses in self.reads(globals_, volatiles).items():
            if expr.startswith("(int)"):
                continue
            root = re.match(r"[A-Za-z_]\w*", expr).group()
            if root in own or root not in globals_:
                continue
            read_roots.add(root)
            global_uses.update(uses)
            t = types_.get(expr)
            if expr == root and t and not (t[0] in SCALARS or t[1]):
                continue        # a struct or an array named whole: not a load
            for c in casts(expr):
                found.setdefault("(%s)%s" % (c, expr), set()).update(uses)
        for name in sorted(unit_globals):
            if name in read_roots or name in own or name in volatiles or name == self.fn:
                continue
            t = types_.get(name)
            if not t or not (t[0] in SCALARS or t[1]) or t[2]:
                continue
            for c in casts(name):
                found.setdefault("(%s)%s" % (c, name), set()).update(global_uses)
        return {k: sorted(v) for k, v in found.items()}

    def ids_ready(self, expr, line):
        """Every local that expr names has appeared before line."""
        if EARLY:
            return True
        for name in re.findall(r"[A-Za-z_]\w*", expr):
            if name in self.locals or name in self.params:
                if self.first_use.get(name, 1 << 30) >= line:
                    return False
        return True


# ---------------------------------------------------------------------------------------------
# Project-wide names

_globals = None
_volatiles = None


def project_names():
    """(names of global variables, names declared volatile) from symbols.txt, the sources and the headers."""
    global _globals, _volatiles
    if _globals is not None:
        return _globals, _volatiles
    g, v = set(), set()
    with open(os.path.join(ROOT, "config", "GWRE01", "symbols.txt"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"(\w+)\s*=.*type:object", line)
            if m:
                g.add(m.group(1))
    files = []
    for d in ("include", "src"):
        for dp, _, fs in os.walk(os.path.join(ROOT, d)):
            files += [os.path.join(dp, x) for x in fs if x.endswith((".h", ".c"))]
    for p in files:
        try:
            text = blank_comments(open(p, encoding="utf-8", errors="replace").read())
        except OSError:
            continue
        for line in text.split("\n"):
            if "volatile" in line:
                for name in re.findall(r"volatile\b[^;(]*?\b([A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)*(?:;|=|,)", line):
                    v.add(name)
            if line[:1].isspace() or "(" in line or not line.rstrip().endswith(";"):
                continue
            if line.startswith(("typedef", "#")):
                continue
            m = re.match(r"(?:extern\s+|static\s+)?(?:(?:const|volatile|unsigned|signed|struct|union|enum)\s+)*"
                         r"\w+\s*(?:\*\s*)*([A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)*(?:=.*)?;", line)
            if m:
                g.add(m.group(1))
    _globals, _volatiles = g, v
    return g, v


GLOBAL_DECL = re.compile(r"^(?:extern\s+|static\s+)?(?:(?:const|volatile|struct|union|enum)\s+)*"
                         r"((?:(?:unsigned|signed)\s+)?\w+)\s*((?:\*\s*)*)([A-Za-z_]\w*)\s*(\[)?[^;(]*;", re.M)


def global_types(first_text=""):
    """{name: (type, is_pointer, is_array)} of the file-scope declarations, from first_text (the unit) first,
    then the headers and the other sources."""
    out = {}
    texts = [first_text]
    for d in ("include", "src"):
        for dp, _, fs in os.walk(os.path.join(ROOT, d)):
            for x in fs:
                if x.endswith((".h", ".c")):
                    try:
                        texts.append(open(os.path.join(dp, x), encoding="utf-8", errors="replace").read())
                    except OSError:
                        pass
    for text in texts:
        for m in GLOBAL_DECL.finditer(blank_comments(text)):
            if m.group(1) in ("typedef", "return") or m.group(1) in KEYWORDS - SCALARS:
                continue
            out.setdefault(m.group(3), (m.group(1).split()[-1], bool(m.group(2)), bool(m.group(4))))
    return out


def unit_globals(src, globals_):
    """The globals that the unit's code names (not called)."""
    code = blank_comments(src)
    return {m.group(1) for m in re.finditer(r"\b([A-Za-z_]\w*)\b(?!\s*\()", code) if m.group(1) in globals_}


# ---------------------------------------------------------------------------------------------
# The sweep

def fmt_for(expr):
    return expr.replace("\\", "").replace('"', "'") + " %d\\n"


def probe(unit, fn, jobs, max_variants, window, top, quiet=False, src_file=None, arith=False, casts=False,
          more_globals=False):
    t0 = time.time()
    args = types.SimpleNamespace(unit=unit, function=fn, mw_version=None, version=None, full=False, no_cache=False, jobs=jobs)
    os.chdir(ROOT)
    runner = tv.Runner(args)
    path = src_file or os.path.join(ROOT, "src", unit + runner.compiler.ext)
    with open(path, newline="", encoding="utf-8") as f:
        orig = f.read().replace("\r\n", "\n")
    src = orig
    added_at = None     # the line index of the include we add, if any: reported line numbers are the source's
    if not re.search(r"^#include\s*[<\"]wr/debugprint\.h[>\"]", src, re.M):
        # after the first include: a later one can be inside an initializer (wrMain's .inc files)
        m = re.search(r"^#include[^\n]*\n", src, re.M)
        k = m.end() if m else 0
        src = src[:k] + INCLUDE + src[k:]
        added_at = src.count("\n", 0, k)
    func = Function(src, fn)
    globals_, volatiles = project_names()
    bounds = func.boundaries()
    if casts:
        reads = func.cast_reads(globals_, volatiles, global_types(src),
                                unit_globals(src, globals_) if more_globals else ())
    elif arith:
        reads = func.arith_reads(globals_, volatiles)
    else:
        reads = func.reads(globals_, volatiles)
    pairs = []
    for expr, uses in reads.items():
        for x, ind in bounds:
            if func.ids_ready(expr, x):
                pairs.append((x, ind, expr))
    mode = "every boundary"
    if len(pairs) > max_variants:
        mode = "window %d" % window
        bidx = {x: n for n, (x, _) in enumerate(bounds)}
        xs = [x for x, _ in bounds]

        def near(x, uses):
            n = bidx[x]
            for u in uses:
                # the boundary index of the use's line: the first boundary at or after it
                m = next((k for k, bx in enumerate(xs) if bx > u), len(xs))
                if m - 1 - window <= n <= m + window - 1:
                    return True
            return False
        pairs = [p for p in pairs if near(p[0], reads[p[2]])]
    lines = src.split("\n")
    variants = {}
    for x, ind, expr in pairs:
        stmt = '%sDEBUG_PRINT("%s", %s);' % (ind, fmt_for(expr), expr)
        text = "\n".join(lines[:x] + [stmt] + lines[x:])
        shown = x + 1 - (1 if added_at is not None and x > added_at else 0)
        variants["L%d: %s" % (shown, expr)] = (text, shown - 1, expr)

    runner.check_strip(src)
    items = [("(current source)", src)] + [(k, v[0]) for k, v in variants.items()]
    if not quiet:
        print("%s %s: %d boundaries, %d reads, %d variants (%s), %s" % (
            unit, fn, len(bounds), len(reads), len(variants), mode,
            "whole unit" if runner.full else "other bodies left out"), flush=True)
    res = runner.run_all([t for _, t in items])
    scores = tv.score_many(runner.scorer, [r[0] for r in res], jobs)
    base = scores[0]
    if base is None:
        raise RuntimeError("the current source doesn't compile: %s" % res[0][1])
    errors = sum(1 for r in res if r[0] is None)
    better = []
    for (name, text), sc in zip(items[1:], scores[1:]):
        if sc is not None and sc["masked"] < base["masked"]:
            better.append((sc, name, text))
    better.sort(key=lambda r: (r[0]["masked"], r[0]["left"], r[1]))
    if not runner.full and better:
        top3 = better[:tv.VERIFY_TOP]
        for k, (r, (lines_, err)) in enumerate(zip(top3, runner.run_all([r[2] for r in top3], full=True,
                                                                         progress=False))):
            s = runner.scorer.score(lines_) if lines_ else None
            if s != r[0]:
                print("WARNING: %s scores %s with the whole unit, %s without the other bodies" % (r[1], s, r[0]))
                better[k] = (s or {"masked": 9999, "left": 9999}, r[1], r[2])
        better.sort(key=lambda r: (r[0]["masked"], r[0]["left"], r[1]))
    out = {
        "unit": unit, "function": fn, "before": base, "boundaries": len(bounds), "reads": len(reads),
        "variants": len(variants), "errors": errors, "mode": mode, "seconds": round(time.time() - t0, 1),
        "better": [{"name": n, "line": variants[n][1] + 1, "expr": variants[n][2],
                    "context": orig.split("\n")[variants[n][1] - 1].strip() if variants[n][1] > 0 else "",
                    "masked": s["masked"], "left": s["left"]} for s, n, _ in better[:200]],
    }
    out_dir = out_dir_for(arith, casts)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "%s.%s.json" % (unit.replace("/", "_"), fn)), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    if not quiet or better:
        print("  before: masked %d, left %d; %d did not compile; %d lower the count; %.0f s" % (
            base["masked"], base["left"], errors, len(better), out["seconds"]), flush=True)
        for b in out["better"][:top]:
            print("  %6d %6d  %s    (after: %s)" % (b["masked"], b["left"], b["name"], b["context"]))
    return out


def out_dir_for(arith, casts):
    return OUT_CASTS if casts else OUT_ARITH if arith else OUT


def queue_functions(statuses=None):
    rows = []
    with open(os.path.join(ROOT, "decompilation_queue.md"), encoding="utf-8") as f:
        for line in f:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) > 3 and line.startswith("|") and cells[0] not in ("unit", "---") \
                    and not cells[0].startswith("-"):
                if not statuses or (len(cells) > 8 and cells[8] in statuses):
                    rows.append((cells[0], cells[1]))
    return rows


def write_summary(results, arith=False, casts=False):
    lines = ["# Print-probe sweep" + (" (--casts)" if casts else " (--arith)" if arith else ""), "",
             "| unit | function | before | best | left before | left after | variants | best variant |",
             "|---|---|---|---|---|---|---|---|"]
    for r in results:
        if "error" in r:
            lines.append("| %s | %s | | | | | | error: %s |" % (r["unit"], r["function"], r["error"][:80]))
            continue
        b = r["better"][0] if r["better"] else None
        lines.append("| %s | %s | %d | %s | %d | %s | %d | %s |" % (
            r["unit"], r["function"], r["before"]["masked"], b["masked"] if b else "-", r["before"]["left"],
            b["left"] if b else "-", r["variants"], ("`%s`" % b["name"]) if b else ""))
    with open(os.path.join(out_dir_for(arith, casts), "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(usage=__doc__.split("\n\n")[1])
    ap.add_argument("unit", nargs="?")
    ap.add_argument("function", nargs="?")
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--only-unit", action="append")
    ap.add_argument("-j", "--jobs", type=int, default=max(1, (os.cpu_count() or 4) // 2))
    ap.add_argument("--max-variants", type=int, default=6000)
    ap.add_argument("--window", type=int, default=4)
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--src", help="probe this file instead of src/<unit>.c, compiled as it would be")
    ap.add_argument("--arith", action="store_true")
    ap.add_argument("--early", action="store_true")
    ap.add_argument("--casts", action="store_true")
    ap.add_argument("--more-globals", action="store_true")
    ap.add_argument("--status", help="with --queue, only these statuses (comma-separated)")
    args = ap.parse_args()
    if args.early:
        global EARLY, OUT, OUT_ARITH, OUT_CASTS
        EARLY = True
        OUT += "_early"
        OUT_ARITH += "_early"
        OUT_CASTS += "_early"
    if args.more_globals and not args.casts:
        ap.error("--more-globals goes with --casts")
    if args.casts and args.arith:
        ap.error("--casts and --arith are separate sweeps")
    if args.queue == bool(args.function):
        ap.error("pass <unit> <function> or --queue")
    if not args.queue:
        probe(args.unit, args.function, args.jobs, args.max_variants, args.window, args.top,
              src_file=os.path.abspath(args.src) if args.src else None, arith=args.arith, casts=args.casts,
              more_globals=args.more_globals)
        return
    results = []
    todo = queue_functions(args.status.split(",") if args.status else None)
    if args.only_unit:
        todo = [t for t in todo if t[0] in args.only_unit]
    for n, (unit, fn) in enumerate(todo):
        jpath = os.path.join(out_dir_for(args.arith, args.casts), "%s.%s.json" % (unit.replace("/", "_"), fn))
        print("[%d/%d] " % (n + 1, len(todo)), end="", flush=True)
        if args.resume and os.path.exists(jpath):
            print("%s %s: done before" % (unit, fn))
            results.append(json.load(open(jpath, encoding="utf-8")))
            continue
        try:
            results.append(probe(unit, fn, args.jobs, args.max_variants, args.window, args.top, arith=args.arith,
                                 casts=args.casts, more_globals=args.more_globals))
        except (Exception, SystemExit) as e:
            msg = "%s: %s" % (type(e).__name__, e)
            print("%s %s: FAILED %s" % (unit, fn, msg), flush=True)
            traceback.print_exc()
            results.append({"unit": unit, "function": fn, "error": msg})
        write_summary(results, args.arith, args.casts)
    write_summary(results, args.arith, args.casts)
    print("summary: %s" % os.path.relpath(os.path.join(out_dir_for(args.arith, args.casts), "summary.md")))


if __name__ == "__main__":
    main()
