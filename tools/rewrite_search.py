#!/usr/bin/env python3
"""Searches source rewrites of one function, taken from the fixes recorded in docs/matching/.

Each rewrite is a spelling that a developer could have written (declaration order, block locals
moved to the top, ternary vs if or an if/else if chain, split or merged initializers, chained assignments, x++ forms,
integer types, swapped independent statements, an inlined local, a re-read instead of a local copy,
a flipped if/else, PAD_STACK removed, a sum done as a statement before its use, a chained initializer
in a for, an assignment moved into or out of an if condition, OSRoundUp32B as a division). Unlike the permuter, it never adds dead code, so a result
can be committed once its caveat is checked. It tries every single rewrite, then pairs of the most
promising ones, then (if something improved) another round on top of the best.

Candidates are compiled in parallel outside src/ (src/<unit>.c is never touched unless --apply).
Scores are wrong asm lines with symbol names masked, like func_diff.py --mask, summed over the target
and any other function whose text the rewrite changes (or that calls such a function).

Run from wrbs-decomp after a build:
  rewrite_search.py <unit> <function> [-j N] [--rounds N] [--top N] [--only kind,kind] [--max N]
  rewrite_search.py <unit> <function> --apply <id>     write candidate <id> of the last search into src/
  rewrite_search.py --list                             list the rewrite kinds and the notes they come from

Output: a short summary on stdout; every improving candidate with its source diff in
build/rewrite/<function>.md; the candidates in build/rewrite/<function>.json (for --apply).
Read the summary like this:
  score   wrong lines of the target, symbol names masked (what func_diff.py --mask counts)
  regs    the same with register numbers masked too: what is left once the registers are right.
          If it is higher than the current source's, the rewrite changed the structure (marked).
  net     when the rewrite changes another function (a callee that MWCC inlines, and so every
          function that inlines it), the change summed over all of them; candidates rank by it.
  check:  what the tool could not verify (aliasing, value ranges, a value changing in between).
  STYLE RISK  the result uses a kind in STYLE_RISK (an assignment moved into a condition): it matches
          more often than a person would write it, so keep it only if it reads naturally.
The source is parsed line by line (clang-format style: one statement or declaration per line,
4-space indents), not as C, so a rewrite can fail to compile; those are listed at the end of the report.

To add a rewrite kind (do it when a new source-level fix goes into docs/matching/): write a
gen_<kind>(fname, lines, ll) generator that yields (kind, description, caveat, {fname: new lines}),
add it to GENERATORS, and describe it in KINDS (with the note it comes from) and PLAUSIBILITY.
Add it to CALLEE_KINDS if it makes sense in an inlined callee too.
"""

import argparse
import atexit
import concurrent.futures
import difflib
import hashlib
import itertools
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from func_diff import BUILD, mask, read_function, wrong_lines  # noqa: E402

OUT_DIR = os.path.join("build", "rewrite")
TMP_DIR = os.path.join("build", "permuter", "tmp", "rewrite")  # excluded from antivirus scanning

# kind -> (what it does, where the idea comes from)
KINDS = {
    "decl_order": ("moves one declaration of a block, or a run of 2 or 3 of one type together "
                   "(every order when the block has at most 5)",
                   "stack-layout.md: Locals that live in registers still move a stack array; "
                   "register-allocation.md: Declaration order"),
    "hoist_block_decls": ("moves the declarations of an inner block to the top of the function, at each "
                          "position, with their initializers left as assignments",
                          "stack-layout.md: Block-scope locals moved to the top of the function"),
    "split_init": ("`T x = e;` becomes `T x;` and `x = e;` after the declarations",
                   "stack-frame-inlines.md: `T x = f();` vs `T x; x = f();`"),
    "merge_init": ("a leading `x = e;` becomes the initializer of `x`",
                   "stack-frame-inlines.md: `T x = f();` vs `T x; x = f();`"),
    "ternary_to_if": ("`x = c ? a : b;` becomes an if/else", "stack-frame.md: A ternary assigned to a local costs a 4-byte slot"),
    "if_to_ternary": ("an if/else (or an if/else if/.../else chain) that assigns one variable becomes a "
                      "(nested) ternary",
                      "stack-frame.md: A ternary assigned to a local costs a 4-byte slot; switches-and-ternaries.md: One `extsh` and one store "
                      "after a chain of compares"),
    "chain_split": ("`a = b = e;` becomes `b = e; a = b;`",
                    "stack-frame.md: A clamp ternary chained into a global's assignment costs no slot"),
    "chain_merge": ("`b = e; a = b;` becomes `a = b = e;`",
                    "stack-frame.md: A clamp ternary chained into a global's assignment costs no slot"),
    "incdec": ("`x++;`, `++x;`, `x += 1;` and `x = x + 1;` (and the `--` forms) as each other",
               "loads-stores-cse.md (reloads after a store)"),
    "int_type": ("changes the integer type of a local (s16, s32, u16, u32, u8, s8)",
                 "types-and-arguments.md, regalloc-case-log-2.md (types)"),
    "swap_stmts": ("swaps two adjacent statements that don't depend on each other",
                   "loads-stores-cse.md: Loads through pointers ... were written before those stores"),
    "pad_remove": ("removes `PAD_STACK(n);` or `u8 _[n];`", "CLAUDE.md: Fakematches (PAD_STACK is a placeholder)"),
    "inline_local": ("replaces a local that is set once by its expression, in the function or in a "
                     "unit-local callee that may be inlined",
                     "stack-frame-inlines.md: one local too many in the inline (GetCubicBezier's `u`)"),
    "reread": ("reads the source expression again instead of a local copy of it, in one run of statements",
               "loads-stores-cse.md: Values stored from the registers of an earlier load"),
    "if_flip": ("`if (c) A else B` becomes `if (!c) B else A`", "control-flow.md"),
    "sum_stmt": ("`f(k + a + b)` becomes `a += b; f(k + a)` for an integer local `a` that is dead afterwards",
                 "scheduling-spellings.md: An argument's `li` after the `addi` of a sum"),
    "for_chain_init": ("`v = c; for (i = c; ...)` (or `T v = c;`) becomes `for (i = v = c; ...)`, both orders",
                       "loops.md: Chained initializers"),
    "for_chain_split": ("`for (i = v = c; ...)` becomes `v = c; for (i = c; ...)`", "loops.md: Chained initializers"),
    "assign_in_cond": ("`x = e; if (x ...)` becomes `if ((x = e) ...)`, when `x` is in the first operand",
                       "regalloc-case-log-3.md: Assignment in a condition"),
    "assign_out_cond": ("`if ((x = e) ...)` becomes `x = e; if (x ...)`",
                        "regalloc-case-log-3.md: Assignment in a condition"),
    "byte_mask": ("`b = x >> n;` and `b = (x >> n) & 0xFF;` as each other, one at a time and all at once",
                  "regalloc-case-log-2.md: `(c >> 16) & 0xFF` vs `c >> 16` into a `u8`"),
    "round_div": ("`OSRoundUp32B(x)` becomes `(x + 31) / 32 * 32` (a `srwi`/`slwi` pair before colouring, "
                  "one node more on the chain), one at a time and all at once",
                  "scheduling-spellings.md: A chain one node short before colouring"),
    "assign_split": ("`x = a - b;` becomes `x = a; x -= b;` (also `+`, `*`, `/`), for a scalar local `x`",
                     "regalloc-case-log.md: Statement order and splitting (a compound assignment stays where it is)"),
    "assign_merge": ("`x = a; x -= b;` becomes `x = a - b;` (also `+=`, `*=`, `/=`)",
                     "regalloc-case-log.md: Statement order and splitting (a compound assignment stays where it is)"),
}

# Higher is more likely to be what a developer wrote; shown so the reader weighs equal scores.
PLAUSIBILITY = {
    "decl_order": "high", "hoist_block_decls": "high", "split_init": "high", "merge_init": "high",
    "ternary_to_if": "high", "if_to_ternary": "high", "chain_split": "high", "chain_merge": "medium",
    "incdec": "high", "int_type": "medium", "swap_stmts": "medium", "pad_remove": "high",
    "inline_local": "medium", "reread": "medium", "if_flip": "medium", "sum_stmt": "medium",
    "for_chain_init": "medium", "for_chain_split": "high", "assign_in_cond": "low", "assign_out_cond": "high",
    "byte_mask": "high", "round_div": "medium", "assign_split": "medium", "assign_merge": "high",
}

# Kinds that often match by moving a value into the variable's register in a spelling a person would not
# write. A result that uses one is flagged STYLE RISK: keep it only if it reads naturally (a loop condition,
# `if ((p = f()) != NULL)`); if the plain spelling doesn't match, leave the function nonmatching
# (CLAUDE.md: Fakematches).
STYLE_RISK = {
    "assign_in_cond": "an assignment moved into the condition: idiomatic for a lookup or a call tested against "
                      "NULL/0, a fakematch for arithmetic that a person writes as a statement",
}

KEYWORDS = {"return", "goto", "break", "continue", "case", "default", "else", "do", "sizeof", "if",
            "while", "for", "switch"}
SCALARS = {"s8", "u8", "s16", "u16", "s32", "u32", "s64", "u64", "f32", "f64", "int", "char", "short",
           "long", "float", "double", "BOOL", "bool", "unsigned", "signed", "size_t", "uint", "ushort",
           "uchar", "vs8", "vu8", "vs16", "vu16", "vs32", "vu32", "vf32"}
INT_TYPES = ["s16", "s32", "u16", "u32", "u8", "s8"]
DECL_RE = re.compile(
    r"^((?:(?:static|const|volatile|register|unsigned|signed|struct|union|enum)\s+)*)([A-Za-z_]\w*)"
    r"((?:\s*\*)+\s*|\s+)([A-Za-z_]\w*)\s*((?:\[[^\]]*\])*)\s*(?:=\s*(.+))?;$")
ASSIGN_OPS = r"(?:<<|>>|[-+*/%&|^])?="


# ---------------------------------------------------------------------------------------------
# Source model


def strip_comment(line):
    """The code of a line without // and /* */ comments (strings kept)."""
    out, i, n = [], 0, len(line)
    while i < n:
        c = line[i]
        if c in "\"'":
            j = i + 1
            while j < n and line[j] != c:
                j += 2 if line[j] == "\\" else 1
            out.append(line[i:j + 1])
            i = j + 1
        elif line.startswith("//", i):
            break
        elif line.startswith("/*", i):
            j = line.find("*/", i + 2)
            i = n if j < 0 else j + 2
        else:
            out.append(c)
            i += 1
    return "".join(out).rstrip()


def depth_delta(code, open_ch="(", close_ch=")"):
    d, i, n = 0, 0, len(code)
    while i < n:
        c = code[i]
        if c in "\"'":
            j = i + 1
            while j < n and code[j] != c:
                j += 2 if code[j] == "\\" else 1
            i = j + 1
            continue
        if c in open_ch:
            d += 1
        elif c in close_ch:
            d -= 1
        i += 1
    return d


def find_functions(src):
    """name -> (start, end) offsets of each function definition (header line to closing brace)."""
    fns = {}
    for m in re.finditer(r"^(?![ \t#/])(?!typedef\b|struct\b|union\b|enum\b)[^;{}()\n=]*?\b(\w+)\s*\([^;{}]*\)\s*\{",
                         src, re.M):
        name = m.group(1)
        if name in KEYWORDS:
            continue
        depth, i = 0, m.end() - 1
        while i < len(src):
            c = src[i]
            if c in "\"'":
                j = i + 1
                while j < len(src) and src[j] != c:
                    j += 2 if src[j] == "\\" else 1
                i = j + 1
                continue
            if src.startswith("//", i):
                i = src.find("\n", i)
                continue
            if src.startswith("/*", i):
                i = src.find("*/", i) + 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        fns[name] = (m.start(), i + 1)
    return fns


class LLine:
    """A logical line: one statement, declaration, block opener or closer, possibly over several lines."""

    def __init__(self, a, b, lines):
        self.a, self.b = a, b  # physical line range [a, b)
        self.raw = lines[a:b]
        self.code = " ".join(strip_comment(l).strip() for l in self.raw).strip()
        self.indent = len(lines[a]) - len(lines[a].lstrip(" "))
        self.decl = None
        c = self.code
        if not c or c.startswith("#"):
            self.kind = "blank"
        elif c.startswith("}"):
            self.kind = "else" if re.match(r"^\}\s*else\b.*\{$", c) else "close"
        elif c.endswith("{"):
            self.kind = "open"
        elif re.match(r"^(case\b.*|default\s*|\w+\s*):$", c):
            self.kind = "label"
        else:
            m = DECL_RE.match(c)
            if m and m.group(2) not in KEYWORDS and not (m.group(1) == "" and m.group(2) == "return"):
                self.kind = "decl"
                quals, base, stars, name, arr, init = m.groups()
                stars = stars.replace(" ", "")
                self.decl = dict(quals=quals, base=base, stars=stars, name=name, arr=arr, init=init,
                                 static="static" in quals,
                                 aggregate=bool(arr) or (init or "").startswith("{")
                                 or (not stars and base not in SCALARS))
            elif re.match(r"^[A-Za-z_]\w*\s+\**\s*[A-Za-z_]\w*\s*,", c):
                self.kind = "declmulti"
            else:
                self.kind = "stmt"


def parse_body(lines):
    """Logical lines of a function's text (lines[0] is the header, the last line the closing brace)."""
    out, i = [], 1
    while i < len(lines) - 1:
        j, depth = i, 0
        while True:
            code = strip_comment(lines[j]).strip()
            depth += depth_delta(code, "([", ")]")
            j += 1
            if depth <= 0 and (not code or code.startswith("#") or code.endswith((";", "{", "}", ":"))):
                break
            if j >= len(lines) - 1:
                break
        out.append(LLine(i, j, lines))
        i = j
    return out


def blocks_of(ll):
    """Lists of indices of the logical lines directly inside each block (the body is the first)."""
    result, stack = [[]], [0]
    for k, l in enumerate(ll):
        if l.kind in ("close", "else"):
            if len(stack) > 1:
                stack.pop()
            if l.kind == "else":
                result.append([])
                stack.append(len(result) - 1)
            continue
        result[stack[-1]].append(k)
        if l.kind == "open":
            result.append([])
            stack.append(len(result) - 1)
    return result


def decl_runs(ll):
    """Runs of consecutive declarations at the start of each block: (block index, [ll indices])."""
    runs = []
    for bi, blk in enumerate(blocks_of(ll)):
        run = []
        for k in blk:
            if ll[k].kind == "decl":
                run.append(k)
            elif ll[k].kind == "blank" and not run:
                continue
            else:
                break
        if run:
            runs.append((bi, run))
    return runs


def replace_ranges(lines, repl):
    """repl: list of (a, b, new_lines) over physical lines, non-overlapping."""
    out, pos = [], 0
    for a, b, new in sorted(repl, key=lambda r: r[0]):
        out += lines[pos:a] + new
        pos = b
    return out + lines[pos:]


def top_level_split(code, sep):
    """Splits code at the first occurrence of sep at paren depth 0 (outside strings)."""
    d, i, n = 0, 0, len(code)
    while i < n:
        c = code[i]
        if c in "\"'":
            j = i + 1
            while j < n and code[j] != c:
                j += 2 if code[j] == "\\" else 1
            i = j + 1
            continue
        if c in "([{":
            d += 1
        elif c in ")]}":
            d -= 1
        elif d == 0 and code.startswith(sep, i):
            return code[:i], code[i + len(sep):]
        i += 1
    return None


def split_assign(code):
    """`lhs op= rhs;` -> (lhs, op, rhs) for a plain assignment statement, else None."""
    if not code.endswith(";"):
        return None
    body = code[:-1]
    d, i, n = 0, 0, len(body)
    while i < n:
        c = body[i]
        if c in "\"'":
            j = i + 1
            while j < n and body[j] != c:
                j += 2 if body[j] == "\\" else 1
            i = j + 1
            continue
        if c in "([{":
            d += 1
        elif c in ")]}":
            d -= 1
        elif d == 0 and c == "=" and body[i + 1:i + 2] != "=" and (i == 0 or body[i - 1] not in "=!<>"
                                                                   or body[i - 2:i] in ("<<", ">>")):
            op_start = i
            while op_start > 0 and body[op_start - 1] in "-+*/%&|^<>":
                op_start -= 1
            op = body[op_start:i + 1]
            if op in ("<=", ">=") and op_start == i - 1 and body[i - 2:i] not in ("<<", ">>"):
                i += 1
                continue
            return body[:op_start].strip(), op, body[i + 1:].strip()
        i += 1
    return None


def has_call(code):
    for m in re.finditer(r"\b([A-Za-z_]\w*)\s*\(", code):
        if m.group(1) not in KEYWORDS and m.group(1) not in SCALARS and m.group(1) != "PAD_STACK":
            return True
    return False


def idents(code):
    return set(re.findall(r"(?<![\w.>])[A-Za-z_]\w*", re.sub(r'"(?:\\.|[^"\\])*"', "", code)))


def root_ident(lvalue):
    m = re.match(r"\s*\(*\s*\*?\s*([A-Za-z_]\w*)", lvalue)
    return m.group(1) if m else None


def sub_word(text, word, repl):
    return re.sub(r"(?<![\w.>])%s\b" % re.escape(word), lambda _: repl, text)


def paren(e):
    return e if re.fullmatch(r"[\w.\[\]>-]+", e.replace("->", ">")) else "(" + e + ")"


# ---------------------------------------------------------------------------------------------
# Rewrites. Each yields (kind, description, caveat, {function: new text}).


def gen_decl_order(fname, lines, ll, max_perm):
    for bi, run in decl_runs(ll):
        if len(run) < 2:
            continue
        texts = [ll[k].raw for k in run]
        a, b = ll[run[0]].a, ll[run[-1]].b
        names = [ll[k].decl["name"] for k in run]
        calls = [has_call(ll[k].decl["init"] or "") for k in run]
        orders = {}
        if len(run) <= max_perm:
            for o in itertools.permutations(range(len(run))):
                if o != tuple(range(len(run))):
                    orders[o] = "order " + " ".join(names[i] for i in o)
        else:
            for i in range(len(run)):
                for j in range(len(run)):
                    o = list(range(len(run)))
                    o.insert(j, o.pop(i))
                    if i != j and tuple(o) not in orders:
                        where = "first" if j == 0 else "after `%s`" % names[o[j - 1]]
                        orders[tuple(o)] = "move `%s` %s" % (names[i], where)
            # a run of 2 or 3 consecutive declarations of one type, moved together
            bases = [(ll[k].decl["base"], ll[k].decl["stars"], ll[k].decl["arr"]) for k in run]
            for i in range(len(run)):
                for n in (2, 3):
                    if i + n > len(run) or len(set(bases[i:i + n])) != 1:
                        continue
                    rest = [x for x in range(len(run)) if not i <= x < i + n]
                    for j in range(len(rest) + 1):
                        o = tuple(rest[:j] + list(range(i, i + n)) + rest[j:])
                        if o != tuple(range(len(run))) and o not in orders:
                            where = "first" if j == 0 else "after `%s`" % names[rest[j - 1]]
                            orders[o] = "move %s %s" % (", ".join("`%s`" % names[x] for x in range(i, i + n)), where)
        # register-sized locals before or after the stack objects, keeping the order inside each group
        aggr = [ll[k].decl["aggregate"] for k in run]
        for first, label in ((False, "scalars and pointers first"), (True, "structs and arrays first")):
            o = tuple([i for i in range(len(run)) if aggr[i] == first] + [i for i in range(len(run)) if aggr[i] != first])
            if o != tuple(range(len(run))):
                orders.setdefault(o, label)
        # no initializer may use a local declared after it
        uses = [idents(ll[k].decl["init"] or "") & set(names) for k in run]
        def valid(o):
            pos = {names[i]: p for p, i in enumerate(o)}
            return all(pos[u] < pos[names[i]] for i in range(len(run)) for u in uses[i])
        for o, desc in sorted(orders.items()):
            if not valid(o):
                continue
            cav = ""
            moved_calls = [i for i in range(len(o)) if calls[o[i]] and o[i] != i]
            if moved_calls:
                cav = "initializers with calls change order: check the call order in the asm"
            new = replace_ranges(lines, [(a, b, sum((texts[i] for i in o), []))])
            yield "decl_order", desc + ("" if bi == 0 else " (inner block)"), cav, {fname: new}


def gen_hoist(fname, lines, ll):
    runs = decl_runs(ll)
    if not runs:
        return
    top = runs[0][1] if runs[0][0] == 0 else []
    top_names = {ll[k].decl["name"] for k in top}
    body_indent = ll[0].indent if ll else 4
    for bi, run in runs:
        if bi == 0:
            continue
        decls = [ll[k].decl for k in run]
        if any(d["static"] or (d["init"] or "").startswith("{") for d in decls):
            continue
        if any(d["name"] in top_names for d in decls):
            continue
        decl_lines = [" " * body_indent + "%s%s%s %s%s;" % (d["quals"], d["base"], d["stars"], d["name"], d["arr"])
                      for d in decls]
        assigns = [(ll[k], d) for k, d in zip(run, decls)]
        inner = []
        for l, d in assigns:
            if d["init"]:
                inner.append(" " * l.indent + "%s = %s;" % (d["name"], d["init"]))
        positions = range(len(top) + 1) if top else [0]
        for pos in positions:
            if top:
                at = ll[top[pos]].a if pos < len(top) else ll[top[-1]].b
            else:
                at = ll[0].a
            repl = [(at, at, decl_lines), (ll[run[0]].a, ll[run[-1]].b, inner)]
            new = replace_ranges(lines, repl)
            where = "first" if pos == 0 else "after `%s`" % ll[top[pos - 1]].decl["name"]
            yield ("hoist_block_decls", "move %s to the top, %s" % (", ".join("`%s`" % d["name"] for d in decls), where),
                   "", {fname: new})


def gen_init(fname, lines, ll):
    runs = decl_runs(ll)
    for bi, run in runs:
        split = [k for k in run if ll[k].decl["init"] and not ll[k].decl["aggregate"] and not ll[k].decl["static"]]
        end = ll[run[-1]].b

        def split_lines(ks):
            repl = []
            assigns = []
            for k in ks:
                d, l = ll[k].decl, ll[k]
                repl.append((l.a, l.b, [" " * l.indent + "%s%s%s %s%s;" % (d["quals"], d["base"], d["stars"], d["name"], d["arr"])]))
                assigns.append(" " * l.indent + "%s = %s;" % (d["name"], d["init"]))
            blank = [""] if ll[run[-1]].b < len(lines) and lines[ll[run[-1]].b].strip() == "" else []
            if blank:
                repl.append((end + 1, end + 1, assigns))
            else:
                repl.append((end, end, assigns))
            return replace_ranges(lines, repl)

        for k in split:
            cav = "the initializer now runs after the other initializers" if len(split) > 1 or any(
                ll[j].decl["init"] for j in run if j > k) else ""
            yield "split_init", "split `%s`" % ll[k].code, cav, {fname: split_lines([k])}
        if len(split) > 1:
            yield "split_init", "split every scalar initializer of the block", "", {fname: split_lines(split)}

        # merge_init: leading `x = e;` statements after the run
        blk = blocks_of(ll)[bi]
        after = [k for k in blk if k > run[-1]]
        names = {ll[k].decl["name"]: k for k in run if not ll[k].decl["init"] and not ll[k].decl["arr"]}
        seen = set()
        for k in after:
            l = ll[k]
            if l.kind == "blank" or l.code.startswith("PAD_STACK"):
                continue
            if l.kind != "stmt":
                break
            sa = split_assign(l.code)
            if not sa or sa[1] != "=" or sa[0] not in names or sa[0] in seen:
                break
            seen.add(sa[0])
            dk = names[sa[0]]
            d = ll[dk].decl
            later = [ll[j].decl["name"] for j in run if j > dk]
            if idents(sa[2]) & set(later):
                continue
            new = replace_ranges(lines, [(ll[dk].a, ll[dk].b, [" " * ll[dk].indent + "%s%s%s %s = %s;" % (
                d["quals"], d["base"], d["stars"], d["name"], sa[2])]), (l.a, l.b, [])])
            yield "merge_init", "initialize `%s` in its declaration" % sa[0], \
                "the assignment moves before the statements above it" if k != after[0] else "", {fname: new}


def gen_ternary(fname, lines, ll):
    for k, l in enumerate(ll):
        if l.kind != "stmt":
            continue
        sa = split_assign(l.code)
        if sa and sa[1] == "=":
            q = top_level_split(sa[2], "?")
            if q:
                ab = top_level_split(q[1], ":")
                if ab:
                    lhs, c = sa[0], q[0].strip()
                    a_, b_ = ab[0].strip(), ab[1].strip()
                    ind = " " * l.indent
                    if c.startswith("(") and depth_delta(c[1:-1]) == 0 and c.endswith(")"):
                        c = c[1:-1]
                    if b_ == lhs:
                        new = [ind + "if (%s) {" % c, ind + "    %s = %s;" % (lhs, a_), ind + "}"]
                    elif a_ == lhs:
                        new = [ind + "if (%s) {" % invert(c), ind + "    %s = %s;" % (lhs, b_), ind + "}"]
                    else:
                        new = [ind + "if (%s) {" % c, ind + "    %s = %s;" % (lhs, a_), ind + "} else {",
                               ind + "    %s = %s;" % (lhs, b_), ind + "}"]
                    yield "ternary_to_if", "`%s` as an if" % short(l.code, 60), "", {fname: replace_ranges(lines, [(l.a, l.b, new)])}
    for k, l in enumerate(ll):
        m = re.match(r"^if \((.*)\) \{$", l.code)
        if not m or l.kind != "open" or k + 2 >= len(ll):
            continue
        s1, nxt = ll[k + 1], ll[k + 2]
        sa1 = split_assign(s1.code) if s1.kind == "stmt" else None
        if not sa1 or sa1[1] != "=":
            continue
        c = m.group(1)
        ind = " " * l.indent
        if nxt.code == "} else {" and k + 4 < len(ll) and ll[k + 4].code == "}" and ll[k + 3].kind == "stmt":
            sa2 = split_assign(ll[k + 3].code)
            if sa2 and sa2[1] == "=" and sa2[0] == sa1[0]:
                new = [ind + "%s = %s ? %s : %s;" % (sa1[0], c, sa1[2], sa2[2])]
                yield "if_to_ternary", "if/else on `%s` as a ternary" % sa1[0], "", \
                    {fname: replace_ranges(lines, [(l.a, ll[k + 4].b, new)])}
        elif nxt.code == "}" and (k + 3 >= len(ll) or not ll[k + 3].code.startswith("else")):
            new = [ind + "%s = %s ? %s : %s;" % (sa1[0], c, sa1[2], sa1[0])]
            yield "if_to_ternary", "`if (%s) %s = ...` as a ternary" % (c, sa1[0]), "", \
                {fname: replace_ranges(lines, [(l.a, nxt.b, new)])}
        # if / else if / ... / else, each arm assigning the same variable: a nested ternary
        arms, j = [(c, sa1[2])], k + 2
        while j + 1 < len(ll) and ll[j + 1].kind == "stmt":
            me = re.match(r"^\} else if \((.*)\) \{$", ll[j].code)
            sa = split_assign(ll[j + 1].code)
            if not sa or sa[1] != "=" or sa[0] != sa1[0]:
                break
            if me:
                arms.append((me.group(1), sa[2]))
                j += 2
            elif ll[j].code == "} else {" and j + 2 < len(ll) and ll[j + 2].code == "}":
                if len(arms) >= 2:
                    expr = sa[2]
                    for cond, val in reversed(arms):
                        expr = "%s ? %s : %s" % (cond, val, expr)
                    yield "if_to_ternary", "if/else if chain on `%s` as nested ternaries" % sa1[0], "", \
                        {fname: replace_ranges(lines, [(l.a, ll[j + 2].b, [ind + "%s = %s;" % (sa1[0], expr)])])}
                break
            else:
                break


INV = {"<": ">=", ">=": "<", ">": "<=", "<=": ">", "==": "!=", "!=": "=="}


def invert(c):
    if "&&" not in c and "||" not in c and "?" not in c:
        for op in ("<=", ">=", "==", "!=", "<", ">"):
            parts = top_level_split(c, " %s " % op)
            if parts:
                return "%s %s %s" % (parts[0], INV[op], parts[1])
    if re.fullmatch(r"!\s*[\w.\[\]>-]+", c.replace("->", ">")):
        return c.lstrip("!").strip()
    if re.fullmatch(r"[\w.\[\]>-]+", c.replace("->", ">")):
        return "!" + c
    return "!(%s)" % c


def gen_chain(fname, lines, ll):
    for k, l in enumerate(ll):
        if l.kind != "stmt":
            continue
        sa = split_assign(l.code)
        if sa and sa[1] == "=":
            sb = split_assign(sa[2] + ";")
            if sb and sb[1] == "=":
                ind = " " * l.indent
                new = [ind + "%s = %s;" % (sb[0], sb[2]), ind + "%s = %s;" % (sa[0], sb[0])]
                yield "chain_split", "split `%s`" % l.code, "", {fname: replace_ranges(lines, [(l.a, l.b, new)])}
        if k + 1 < len(ll) and ll[k + 1].kind == "stmt" and ll[k + 1].indent == l.indent:
            s1, s2 = split_assign(l.code), split_assign(ll[k + 1].code)
            if s1 and s2 and s1[1] == "=" and s2[1] == "=" and s2[2] == s1[0] and s2[0] != s1[0]:
                new = [" " * l.indent + "%s = %s = %s;" % (s2[0], s1[0], s1[2])]
                yield "chain_merge", "merge into `%s = %s = ...`" % (s2[0], s1[0]), "", \
                    {fname: replace_ranges(lines, [(l.a, ll[k + 1].b, new)])}


def gen_incdec(fname, lines, ll):
    for l in ll:
        if l.kind != "stmt":
            continue
        c = l.code
        m = (re.fullmatch(r"([\w.\[\]>-]+?)\s*(\+\+|--);", c.replace("->", "\x01")) or
             re.fullmatch(r"(\+\+|--)\s*([\w.\[\]>-]+);", c.replace("->", "\x01")))
        x = sign = None
        if m:
            if m.group(1) in ("++", "--"):
                x, sign = m.group(2), m.group(1)[0]
            else:
                x, sign = m.group(1), m.group(2)[0]
            x = x.replace("\x01", "->")
        else:
            sa = split_assign(c)
            if sa and sa[1] in ("+=", "-=") and sa[2] == "1":
                x, sign = sa[0], sa[1][0]
            elif sa and sa[1] == "=" and re.fullmatch(r"%s\s*([+-])\s*1" % re.escape(sa[0]), sa[2]):
                x, sign = sa[0], re.fullmatch(r"%s\s*([+-])\s*1" % re.escape(sa[0]), sa[2]).group(1)
        if not x:
            continue
        forms = ["%s%s%s;" % (x, sign, sign), "%s%s%s;" % (sign, sign, x), "%s %s= 1;" % (x, sign),
                 "%s = %s %s 1;" % (x, x, sign)]
        for f in forms:
            if f != c:
                yield "incdec", "`%s` as `%s`" % (c, f), "", \
                    {fname: replace_ranges(lines, [(l.a, l.b, [" " * l.indent + f])])}


def gen_byte_mask(fname, lines, ll):
    # `b = x >> n;` and `b = (x >> n) & 0xFF;` as each other, one statement at a time and all of the
    # function's at once (wrGuiDrawText's colour bytes only matched with every one of them changed)
    plain = re.compile(r"([\w.]+)\s*>>\s*(\d+)")
    masked = re.compile(r"\(\s*([\w.]+)\s*>>\s*(\d+)\s*\)\s*&\s*0x[fF][fF]")
    edits = {"mask": [], "unmask": []}
    for l in ll:
        if l.kind != "stmt":
            continue
        sa = split_assign(l.code)
        if not sa or sa[1] != "=":
            continue
        m = masked.fullmatch(sa[2])
        if m:
            new, way = "%s = %s >> %s;" % (sa[0], m.group(1), m.group(2)), "unmask"
        else:
            m = plain.fullmatch(sa[2])
            if not m:
                continue
            new, way = "%s = (%s >> %s) & 0xFF;" % (sa[0], m.group(1), m.group(2)), "mask"
        edit = (l.a, l.b, [" " * l.indent + new])
        edits[way].append(edit)
        yield "byte_mask", "`%s` as `%s`" % (l.code, new), "", {fname: replace_ranges(lines, [edit])}
    for way, es in edits.items():
        if len(es) > 1:
            yield "byte_mask", "every `x >> n` byte assignment (%d) %sed" % (len(es), way), "", \
                {fname: replace_ranges(lines, es)}


def last_top_level(code, seps):
    """(index, sep) of the last occurrence of any of seps at paren depth 0 (outside strings), else None."""
    d, i, n, found = 0, 0, len(code), None
    while i < n:
        c = code[i]
        if c in "\"'":
            j = i + 1
            while j < n and code[j] != c:
                j += 2 if code[j] == "\\" else 1
            i = j + 1
            continue
        if c in "([{":
            d += 1
        elif c in ")]}":
            d -= 1
        elif d == 0:
            for sep in seps:
                if code.startswith(sep, i):
                    found = (i, sep)
                    break
        i += 1
    return found


LOW_PRECEDENCE = (" ? ", " && ", " || ", " == ", " != ", " < ", " > ", " <= ", " >= ", " & ", " | ", " ^ ",
                  " << ", " >> ", " = ")


def root_operator(rhs):
    """(a, op, b) for the operator at the root of rhs when it is +, -, * or /, else None."""
    if last_top_level(rhs, LOW_PRECEDENCE):
        return None
    for seps in ((" + ", " - "), (" * ", " / ")):
        f = last_top_level(rhs, seps)
        if f:
            i, sep = f
            return rhs[:i].strip(), sep.strip(), rhs[i + len(sep):].strip()
    return None


def scalar_locals(ll):
    return {l.decl["name"] for l in ll if l.decl and not l.decl["aggregate"] and not l.decl["stars"]}


def gen_assign_split(fname, lines, ll):
    # `x = a - b;` as `x = a; x -= b;`: the expression propagation forwards plain assignments only,
    # so the second statement keeps `a - b` where it is (BuildWavePatchGrid's lerp target)
    names = scalar_locals(ll)
    floats = {l.decl["name"] for l in ll if l.decl and l.decl["base"] in ("f32", "f64", "float", "double")}
    for l in ll:
        if l.kind != "stmt" or len(l.raw) != 1:
            continue
        sa = split_assign(l.code)
        if not sa or sa[1] != "=" or sa[0] not in names:
            continue
        r = root_operator(sa[2])
        if not r:
            continue
        a, op, b = r
        if re.search(r"(?<![\w.>])%s\b" % re.escape(sa[0]), b) or has_call(b):
            continue
        ind = " " * l.indent
        new = [ind + "%s = %s;" % (sa[0], a), ind + "%s %s= %s;" % (sa[0], op, b)]
        cav = "" if sa[0] in floats else \
            "`%s` is converted to the type of `%s` before the `%s`" % (short(a, 30), sa[0], op)
        yield "assign_split", "`%s` as `%s %s= %s;`" % (short(l.code, 40), sa[0], op, short(b, 30)), cav, \
            {fname: replace_ranges(lines, [(l.a, l.b, new)])}


def gen_assign_merge(fname, lines, ll):
    # `x = a; x -= b;` as `x = a - b;`, the reverse of assign_split
    names = scalar_locals(ll)
    stmts = [k for k, l in enumerate(ll) if l.kind != "blank"]
    for k, k2 in zip(stmts, stmts[1:]):
        l, l2 = ll[k], ll[k2]
        if l.kind != "stmt" or l2.kind != "stmt" or len(l.raw) != 1 or len(l2.raw) != 1:
            continue
        sa, sb = split_assign(l.code), split_assign(l2.code)
        if not sa or not sb or sa[1] != "=" or sb[1] not in ("+=", "-=", "*=", "/=") or sa[0] != sb[0] \
                or sa[0] not in names:
            continue
        x, op, a, b = sa[0], sb[1][0], sa[2], sb[2]
        if re.search(r"(?<![\w.>])%s\b" % re.escape(x), b) or last_top_level(a, LOW_PRECEDENCE) \
                or last_top_level(b, LOW_PRECEDENCE):
            continue
        if op in "*/" and last_top_level(a, (" + ", " - ")):
            a = "(%s)" % a
        if op != "+" and last_top_level(b, (" + ", " - ") if op == "-" else (" + ", " - ", " * ", " / ")):
            b = "(%s)" % b
        new = [" " * l.indent + "%s = %s %s %s;" % (x, a, op, b)]
        yield "assign_merge", "`%s %s` as `%s`" % (short(l.code, 30), short(l2.code, 30), short(new[0].strip(), 40)), \
            "", {fname: replace_ranges(lines, [(l.a, l2.b, new)])}


def gen_round_div(fname, lines, ll):
    # `OSRoundUp32B(x)` as `(x + 31) / 32 * 32`: the same `clrrwi` in the end, but a shift pair until the
    # peephole merges it, so the scheduler before colouring sees a chain one longer
    # (InitReplayCameraShotsMaybe_800253d4)
    edits = []
    for l in ll:
        if l.kind != "stmt" or len(l.raw) != 1 or "OSRoundUp32B(" not in l.raw[0]:
            continue
        raw = l.raw[0]
        out, pos = [], 0
        while True:
            i = raw.find("OSRoundUp32B(", pos)
            if i < 0:
                break
            j, depth = i + len("OSRoundUp32B("), 1
            while j < len(raw) and depth:
                depth += {"(": 1, ")": -1}.get(raw[j], 0)
                j += 1
            if depth:
                break
            arg = raw[i + len("OSRoundUp32B("):j - 1].strip()
            out.append(raw[pos:i] + "((%s + 31) / 32 * 32)" % arg)
            pos = j
        if not out:
            continue
        new = "".join(out) + raw[pos:]
        edit = (l.a, l.b, [new])
        edits.append(edit)
        yield "round_div", "`OSRoundUp32B` as `/ 32 * 32` in `%s`" % short(l.code, 40),             "only the same where the operand is unsigned (a signed division by 32 is not a shift)",             {fname: replace_ranges(lines, [edit])}
    if len(edits) > 1:
        yield "round_div", "every `OSRoundUp32B` (%d) as `/ 32 * 32`" % len(edits),             "only the same where the operands are unsigned", {fname: replace_ranges(lines, edits)}


def gen_int_type(fname, lines, ll):
    for l in ll:
        d = l.decl
        if not d or d["stars"] or d["arr"] or d["base"] not in INT_TYPES + ["int"]:
            continue
        for t in INT_TYPES:
            if t == d["base"]:
                continue
            text = l.raw[0]
            new0 = re.sub(r"\b%s\b" % d["base"], t, text, count=1)
            yield "int_type", "`%s %s` as `%s`" % (d["base"], d["name"], t), \
                "check that the values fit and the sign is right", \
                {fname: replace_ranges(lines, [(l.a, l.a + 1, [new0])])}


def writes_of(code):
    sa = split_assign(code)
    if sa:
        return sa[0]
    m = re.fullmatch(r"(?:\+\+|--)?\s*([^;]+?)\s*(?:\+\+|--)?;", code)
    if m and ("++" in code or "--" in code):
        return m.group(1)
    return None


def gen_swap(fname, lines, ll):
    for blk in blocks_of(ll):
        for x, y in zip(blk, blk[1:]):
            a, b = ll[x], ll[y]
            if a.kind != "stmt" or b.kind != "stmt" or y != x + 1:
                continue
            if "PAD_STACK" in a.code or "PAD_STACK" in b.code or has_call(a.code) or has_call(b.code):
                continue
            wa, wb = writes_of(a.code), writes_of(b.code)
            if wa is None or wb is None:
                continue
            ra, rb = root_ident(wa), root_ident(wb)
            if ra in idents(b.code) or rb in idents(a.code):
                continue
            mem = any(s in w for w in (wa, wb) for s in ("->", "[", "*"))
            cav = "both touch memory: check that they can't alias" if mem else ""
            new = replace_ranges(lines, [(a.a, b.b, b.raw + a.raw)])
            yield "swap_stmts", "swap `%s` and `%s`" % (short(a.code), short(b.code)), cav, {fname: new}


def short(c, n=50):
    return c if len(c) <= n else c[:n - 3] + "..."


def gen_pad(fname, lines, ll):
    for l in ll:
        if re.fullmatch(r"PAD_STACK\(\s*\w+\s*\);", l.code) or (l.decl and l.decl["name"] == "_" and l.decl["base"] == "u8"):
            yield "pad_remove", "remove `%s`" % l.code, "", {fname: replace_ranges(lines, [(l.a, l.b, [])])}


def assigned_again(text, name):
    return re.search(r"(?<![\w.>])%s\s*%s(?!=)" % (re.escape(name), ASSIGN_OPS), text) or \
        re.search(r"(\+\+|--)\s*%s\b|(?<![\w.>])%s\s*(\+\+|--)" % (re.escape(name), re.escape(name)), text) or \
        re.search(r"&\s*%s\b" % re.escape(name), text)


def gen_inline_local(fname, lines, ll):
    for k, l in enumerate(ll):
        d = l.decl
        if not d or d["aggregate"] or d["static"] or d["arr"]:
            continue
        name, init = d["name"], d["init"]
        rest_lines = lines[l.b:]
        rest = "\n".join(strip_comment(x) for x in rest_lines)
        if init:
            if has_call(init) or assigned_again(rest, name):
                continue
            expr, drop = init, [(l.a, l.b, [])]
            start = l.b
        else:
            # set once by a statement in the same block as the declaration
            sets = [j for j in range(k + 1, len(ll)) if ll[j].kind == "stmt" and (split_assign(ll[j].code) or ("",))[0] == name]
            if len(sets) != 1:
                continue
            s = ll[sets[0]]
            sa = split_assign(s.code)
            if sa[1] != "=" or has_call(sa[2]) or s.indent != l.indent:
                continue
            before = "\n".join(strip_comment(x) for x in lines[l.b:s.a])
            after = "\n".join(strip_comment(x) for x in lines[s.b:])
            if re.search(r"(?<![\w.>])%s\b" % re.escape(name), before) or assigned_again(after, name):
                continue
            expr, drop, start = sa[2], [(l.a, l.b, []), (s.a, s.b, [])], s.b
        used = [i for i in range(start, len(lines) - 1) if re.search(r"(?<![\w.>])%s\b" % re.escape(name), strip_comment(lines[i]))]
        if not used:
            continue
        repl = drop + [(i, i + 1, [sub_word(lines[i], name, paren(expr))]) for i in used]
        yield "inline_local", "replace `%s` by `%s` on the %d line(s) that use it" % (name, short(expr, 40), len(used)), \
            "the value of the expression must not change between the assignment and the uses", \
            {fname: replace_ranges(lines, repl)}


def gen_reread(fname, lines, ll):
    local_names = {l.decl["name"] for l in ll if l.decl}
    for k, l in enumerate(ll):
        if l.kind != "stmt":
            continue
        sa = split_assign(l.code)
        if not sa or sa[1] != "=":
            continue
        lhs, e = sa[0], sa[2]
        m = re.fullmatch(r"([A-Za-z_]\w*)(\.\w+)?", lhs)
        if not m or m.group(1) not in local_names or has_call(e) or "=" in e:
            continue
        if not re.fullmatch(r"[\w.\[\]>()\s+*-]+", e.replace("->", ">")) or not (idents(e) - local_names) and "->" not in e:
            continue
        # cluster: x.a = Ea; x.b = Eb; ... consecutive, same struct
        root = m.group(1)
        if m.group(2):
            if k > 0 and ll[k - 1].kind == "stmt":
                p = split_assign(ll[k - 1].code)
                if p and p[1] == "=" and re.fullmatch(r"%s\.\w+" % root, p[0]):
                    continue  # not the first of its cluster
            fam = {}
            j = k
            while j < len(ll) and ll[j].kind == "stmt":
                p = split_assign(ll[j].code)
                if not (p and p[1] == "=" and re.fullmatch(r"%s\.\w+" % root, p[0])) or has_call(p[2]):
                    break
                fam[p[0]] = p[2]
                j += 1
        else:
            fam, j = {lhs: e}, k + 1
        e_roots = set().union(*(idents(v) for v in fam.values()))
        runs, cur = [], []
        for q in range(j, len(ll)):
            c = ll[q]
            w = writes_of(c.code) if c.kind == "stmt" else None
            if c.kind == "stmt" and w and (root_ident(w) == root or root_ident(w) in e_roots):
                break
            if c.kind in ("decl",) and c.decl["name"] in e_roots:
                break
            reads = c.kind in ("stmt", "decl", "open") and any(
                re.search(r"(?<![\w.>])%s(?![\w\[])" % re.escape(f), c.code.split("=", 1)[-1] if c.kind == "decl" else c.code)
                for f in fam)
            if reads and (not cur or cur[-1] == q - 1):
                cur.append(q)
            else:
                if cur:
                    runs.append(cur)
                cur = [q] if reads else []
            if c.kind in ("open", "close", "else") and ("&" + root) in c.code:
                break
        if cur:
            runs.append(cur)
        for run in runs[:6]:
            repl = []
            for q in run:
                c = ll[q]
                new = []
                for line in c.raw:
                    for f, v in fam.items():
                        if c.kind == "stmt" and split_assign(c.code) and line is c.raw[0]:
                            lhs_text, op, _ = split_assign(c.code)
                            pre, post = line.split(op, 1) if op in line else (line, "")
                            post = re.sub(r"(?<![\w.>])%s(?![\w\[])" % re.escape(f), lambda _: paren(v), post)
                            line = pre + op + post if op in c.raw[0] else line
                        else:
                            line = re.sub(r"(?<![\w.>])%s(?![\w\[])" % re.escape(f), lambda _: paren(v), line)
                    new.append(line)
                repl.append((c.a, c.b, new))
            yield "reread", "read %s again instead of `%s` in %d statement(s) from `%s`" % (
                short(" / ".join(sorted(set(fam.values()))), 50), "`, `".join(fam), len(run), short(ll[run[0]].code, 40)), \
                "the source must not change between the copy and these reads", {fname: replace_ranges(lines, repl)}


def gen_if_flip(fname, lines, ll):
    for k, l in enumerate(ll):
        m = re.match(r"^if \((.*)\) \{$", l.code)
        if not m or l.kind != "open":
            continue
        depth, els, end = 0, None, None
        for j in range(k + 1, len(ll)):
            c = ll[j]
            if c.kind == "open":
                depth += 1
            elif c.kind in ("close", "else"):
                if depth == 0:
                    if c.kind == "else" and c.code == "} else {" and els is None:
                        els = j
                        continue
                    if c.kind == "close":
                        end = j
                    break
                if c.kind == "close":
                    depth -= 1
        if els is None or end is None or (k > 0 and ll[k - 1].kind == "else"):
            continue
        a_body, b_body = lines[l.b:ll[els].a], lines[ll[els].b:ll[end].a]
        ind = " " * l.indent
        new = [ind + "if (%s) {" % invert(m.group(1))] + b_body + [ind + "} else {"] + a_body + [ind + "}"]
        yield "if_flip", "flip `if (%s)`" % short(m.group(1), 40), "", {fname: replace_ranges(lines, [(l.a, ll[end].b, new)])}


def enclosing_opens(ll, k):
    """Indices of the block openers (and `} else {` lines) that enclose logical line k."""
    stack = []
    for j in range(k):
        c = ll[j]
        if c.kind == "open":
            stack.append(j)
        elif c.kind in ("close", "else"):
            if stack:
                stack.pop()
            if c.kind == "else":
                stack.append(j)
    return stack


def word_re(text):
    return r"(?<![\w.>])%s(?![\w\[(])" % re.escape(text)


def dead_after(lines, b, name):
    """True if `name` is not read after physical line b: no use at all, or a plain assignment first."""
    rest = "\n".join(strip_comment(x) for x in lines[b:])
    m = re.search(r"(?<![\w.>])%s\b" % re.escape(name), rest)
    if not m:
        return True
    return bool(re.match(r"\s*=(?!=)", rest[m.end():])) and rest[:m.start()].rstrip().endswith((";", "{", "}"))


def int_locals(ll):
    return {l.decl["name"] for l in ll if l.decl and not l.decl["stars"] and not l.decl["arr"]
            and l.decl["base"] in INT_TYPES + ["int", "u8", "s8"]}


def arg_spans(code):
    """(start, end) of each top-level argument of each call in code, and of the right side of an assignment."""
    spans = []
    sa = split_assign(code)
    if sa:
        i = code.find(sa[1], len(sa[0])) + len(sa[1])
        spans.append((i, len(code) - 1))
    for m in re.finditer(r"\b([A-Za-z_]\w*)\s*\(", code):
        if m.group(1) in KEYWORDS or m.group(1) in SCALARS:
            continue
        i, d, start = m.end(), 1, m.end()
        while i < len(code) and d:
            c = code[i]
            if c in "([":
                d += 1
            elif c in ")]":
                d -= 1
                if d == 0:
                    spans.append((start, i))
            elif c == "," and d == 1:
                spans.append((start, i))
                start = i + 1
            i += 1
    return spans


def is_literal(e):
    return bool(re.fullmatch(r"-?(0x[0-9A-Fa-f]+|\d+(\.\d*)?[fF]?)[uUlL]*", e))


def split_terms(expr):
    terms, rest = [], expr
    while True:
        p = top_level_split(rest, " + ")
        if not p:
            terms.append(rest.strip())
            return terms
        terms.append(p[0].strip())
        rest = p[1]


def gen_sum_stmt(fname, lines, ll):
    """`f(k + a + b)` becomes `a += b; f(k + a)` for an integer local `a` that is dead after the statement."""
    ints = int_locals(ll)
    pointers = {l.decl["name"] for l in ll if l.decl and (l.decl["stars"] or l.decl["arr"])}
    for k, l in enumerate(ll):
        if l.kind != "stmt" or len(l.raw) != 1:
            continue
        code = l.code
        loops = [j for j in enclosing_opens(ll, k) if re.match(r"^(\}\s*)?(for|while|do)\b", ll[j].code)]
        for s, e in arg_spans(code):
            expr = code[s:e]
            terms = split_terms(expr)
            if len(terms) < 2:
                continue
            for i, a in enumerate(terms):
                if a not in ints or not dead_after(lines, l.b, a):
                    continue
                if loops:
                    body = "\n".join(strip_comment(x) for x in lines[ll[loops[-1]].b:l.a])
                    if not re.search(r"(?m)^\s*%s = " % re.escape(a), body):
                        continue
                for j, b in enumerate(terms):
                    if j == i or has_call(b) or is_literal(b) or re.search(r"(?<![\w.>])%s\b" % re.escape(a), b) \
                            or "*)" in b or root_ident(b) in pointers and not re.search(r"[\[>]|->", b):
                        continue
                    kept = [t for n, t in enumerate(terms) if n != j]
                    lead = expr[:len(expr) - len(expr.lstrip())]
                    new_code = code[:s] + lead + " + ".join(kept) + code[e:]
                    ind = " " * l.indent
                    new = [ind + "%s += %s;" % (a, b), l.raw[0].replace(code, new_code) if code in l.raw[0]
                           else ind + new_code]
                    cav = "`%s` is now read before the statement" % b if has_call(code) and not re.fullmatch(r"\w+", b) else ""
                    yield "sum_stmt", "`%s += %s;` before `%s`" % (a, b, short(code, 40)), cav, \
                        {fname: replace_ranges(lines, [(l.a, l.b, new)])}


FOR_RE = re.compile(r"^for \((\w+) = ([^;]+);(.*)\) \{$")


def gen_for_chain(fname, lines, ll):
    """`v = 0; for (i = 0; ...)` as `for (i = v = 0; ...)` (both orders), and back."""
    blocks = blocks_of(ll)
    where = {k: blk for blk in blocks for k in blk}
    for k, l in enumerate(ll):
        m = FOR_RE.match(l.code) if l.kind == "open" else None
        if not m:
            continue
        i, init, tail = m.group(1), m.group(2).strip(), m.group(3)
        ind = " " * l.indent
        chained = split_assign(init + ";")
        if chained and chained[1] == "=" and re.fullmatch(r"\w+", chained[0]):
            v, c = chained[0], chained[2]
            new = [ind + "%s = %s;" % (v, c), ind + "for (%s = %s;%s) {" % (i, c, tail)]
            yield "for_chain_split", "`%s = %s;` before the `for` of `%s`" % (v, c, i), "", \
                {fname: replace_ranges(lines, [(l.a, l.b, new)])}
            continue
        # a statement `v = init;` a few statements before, in the same block, with no use of v in between
        blk = where.get(k, [])
        prev = [j for j in blk if j < k and ll[j].kind != "blank"][-4:]
        for j in reversed(prev):
            p = ll[j]
            sa = split_assign(p.code) if p.kind == "stmt" else None
            between = "\n".join(strip_comment(x) for x in lines[p.b:l.a])
            if sa and sa[1] == "=" and re.fullmatch(r"\w+", sa[0]) and sa[0] != i and sa[2] == init:
                v = sa[0]
                if re.search(r"(?<![\w.>])%s\b" % re.escape(v), between):
                    break
                for a, b in ((i, v), (v, i)):
                    new = [ind + "for (%s = %s = %s;%s) {" % (a, b, init, tail)]
                    yield "for_chain_init", "`for (%s = %s = %s; ...)`" % (a, b, init), "", \
                        {fname: replace_ranges(lines, [(p.a, p.b, []), (l.a, l.b, new)])}
                break
            if p.kind != "stmt" or (sa and (root_ident(sa[0]) == i)):
                break
        # or the initializer of a declaration of the function, with no use of v before the loop
        for d in ll:
            if not d.decl or d.decl["init"] != init or d.decl["name"] == i or d.decl["aggregate"] or d.a >= l.a:
                continue
            v = d.decl["name"]
            if re.search(r"(?<![\w.>])%s\b" % re.escape(v), "\n".join(strip_comment(x) for x in lines[d.b:l.a])):
                continue
            dd = d.decl
            decl = [" " * d.indent + "%s%s%s %s%s;" % (dd["quals"], dd["base"], dd["stars"], v, dd["arr"])]
            for a, b in ((i, v), (v, i)):
                new = [ind + "for (%s = %s = %s;%s) {" % (a, b, init, tail)]
                yield "for_chain_init", "`for (%s = %s = %s; ...)` (from the initializer of `%s`)" % (a, b, init, v), "", \
                    {fname: replace_ranges(lines, [(d.a, d.b, decl), (l.a, l.b, new)])}


def gen_assign_cond(fname, lines, ll):
    """`x = e; if (x ...)` as `if ((x = e) ...)`, and back, when the assignment is evaluated first either way."""
    for k, l in enumerate(ll):
        m = re.match(r"^if \((.*)\) \{$", l.code) if l.kind == "open" else None
        if not m:
            continue
        cond = m.group(1)
        ind = " " * l.indent
        prev = [j for j in range(k) if ll[j].kind != "blank"]
        p = ll[prev[-1]] if prev else None
        sa = split_assign(p.code) if p is not None and p.kind == "stmt" and p.indent == l.indent else None
        if sa and sa[1] == "=" and re.fullmatch(r"[\w.\[\]>-]+", sa[0].replace("->", ">")) and not has_call(sa[0]):
            occ = re.search(word_re(sa[0]), cond)
            # a whole operand of a compare, `!`, `&&`/`||` or the condition, not the base of an access
            whole = occ and re.match(r"\s*($|\)|[=!<>]=|[<>](?!>)|&&|\|\|)", cond[occ.end():]) \
                and re.search(r"(^|(?<![\w\s])\(|(?<!\w)\s+\(|!|[=!<>]=|[<>]|&&|\|\|)\s*$", cond[:occ.start()])
            if whole and not re.search(r"&&|\|\||\?", cond[:occ.start()]):
                new_cond = cond[:occ.start()] + "(%s = %s)" % (sa[0], sa[2]) + cond[occ.end():]
                yield "assign_in_cond", "`%s = ...` inside `if (%s)`" % (sa[0], short(cond, 40)), "", \
                    {fname: replace_ranges(lines, [(p.a, p.b, []), (l.a, l.b, [ind + "if (%s) {" % new_cond])])}
        # back: `if ((x = e) ...)` as `x = e; if (x ...)`
        for mm in re.finditer(r"\(((?:[\w.\[\]]|->)+?) = (?!=)", cond):
            start = mm.start()
            if re.search(r"&&|\|\||\?", cond[:start]):
                break
            d, q = 0, start
            while q < len(cond):
                d += 1 if cond[q] in "([" else -1 if cond[q] in ")]" else 0
                if d == 0:
                    break
                q += 1
            group = cond[start + 1:q]
            gsa = split_assign(group + ";")
            if not gsa or gsa[1] != "=":
                continue
            new_cond = cond[:start] + gsa[0] + cond[q + 1:]
            yield "assign_out_cond", "`%s = ...` before `if`" % gsa[0], "", \
                {fname: replace_ranges(lines, [(l.a, l.b, [ind + "%s = %s;" % (gsa[0], gsa[2]),
                                                          ind + "if (%s) {" % new_cond])])}
            break


# Rewrites also tried in the unit's functions that the target calls, which MWCC may inline into it
CALLEE_KINDS = {"inline_local", "decl_order", "split_init", "merge_init"}

GENERATORS = [
    ("decl_order", None), ("hoist_block_decls", gen_hoist), ("split_init", gen_init),
    ("ternary_to_if", gen_ternary), ("chain_split", gen_chain), ("incdec", gen_incdec),
    ("int_type", gen_int_type), ("swap_stmts", gen_swap), ("pad_remove", gen_pad),
    ("inline_local", gen_inline_local), ("reread", gen_reread), ("if_flip", gen_if_flip),
    ("sum_stmt", gen_sum_stmt), ("for_chain_init", gen_for_chain), ("assign_in_cond", gen_assign_cond),
    ("byte_mask", gen_byte_mask), ("round_div", gen_round_div), ("assign_split", gen_assign_split),
    ("assign_merge", gen_assign_merge),
]


# ---------------------------------------------------------------------------------------------
# Compiling and scoring


class Compiler:
    def __init__(self, unit):
        ninja = open("build.ninja").read().replace("$\n", "")
        path = re.escape(unit.replace("/", "\\"))  # build.ninja has musyx\hardware for musyx/hardware
        m = re.search(r"build build\\GWRE01\\src\\%s\.o: (\w+) +src\\%s\.c.*?\n((?:  .*\n)+)" % (path, path), ninja)
        if not m:
            sys.exit("no build rule for src/%s.c in build.ninja (run configure.py?)" % unit)
        rule, props = m.group(1), dict(re.findall(r"  (\w+) = (.*)", m.group(2)))
        root = os.getcwd()
        # The unit's own directory too: the copy compiles elsewhere, so `#include "msgbuf.h"` next to
        # src/TRK_MINNOW_DOLPHIN/msgbuf.c wouldn't be found otherwise.
        flags = ["-i", os.path.join(root, "src"), "-i", os.path.dirname(os.path.join(root, "src", unit))]
        it = iter(shlex.split(" ".join(props["cflags"].split())))
        for a in it:
            flags += ["-i", os.path.join(root, next(it))] if a == "-i" else [a]
        exe = [os.path.join(root, "build", "compilers", props["mw_version"], "mwcceppc.exe")]
        if rule == "mwcc_sjis":
            exe = [os.path.join(root, "build", "tools", "sjiswrap.exe")] + exe
        elif rule != "mwcc":
            sys.exit("unsupported build rule %s for %s" % (rule, unit))
        self.unit, self.argv = unit, exe + flags
        self.dtk = os.path.join(root, "build", "tools", "dtk.exe")
        self.slots = []
        self.lock = threading.Lock()
        atexit.register(lambda: [shutil.rmtree(d, ignore_errors=True) for d in self.slots])

    def compile(self, src):
        """Returns the disassembly's text, or None and the compiler's output if it doesn't compile.

        Each slot is a fresh mkdtemp directory and each compile writes new file names: two runs at once never share
        a directory (thread ids, which named the slots before, are reused across processes), and a file that a
        virus scanner still holds is never written again or removed in the way of the next compile."""
        with self.lock:
            slot = self.slots.pop() if self.slots else tempfile.mkdtemp(prefix="%d_" % os.getpid(), dir=TMP_DIR)
            n = self.count = getattr(self, "count", 0) + 1
        try:
            path = os.path.join(slot, "src", self.unit + ".c")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            retry(lambda: open(path, "w", newline="").write(src))
            obj, asm = os.path.join(slot, "o%d.o" % n), os.path.join(slot, "o%d.s" % n)
            r = subprocess.run(self.argv + ["-c", "src\\%s.c" % self.unit, "-o", os.path.basename(obj)], cwd=slot,
                               capture_output=True, text=True)
            if r.returncode or not os.path.exists(obj):
                return None, (r.stdout + r.stderr).strip() or "the compiler failed (exit code %d)" % r.returncode
            d = subprocess.run([self.dtk, "elf", "disasm", obj, asm], capture_output=True, text=True)
            if d.returncode:
                return None, "dtk failed: " + (d.stdout + d.stderr).strip()
            text = retry(lambda: open(asm).read())
            for p in (obj, asm):
                try:
                    os.remove(p)
                except OSError:
                    pass
            return text, None
        finally:
            with self.lock:
                self.slots.append(slot)


def retry(f, tries=6):
    """Runs f, retrying an OSError (a file that another process, such as a virus scanner, holds for a moment)."""
    for k in range(tries):
        try:
            return f()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(0.05 * 2 ** k)


def read_fn_from_text(text, fn, cache_path):
    with open(cache_path, "w") as f:
        f.write(text)
    return read_function(cache_path, fn)


REG = re.compile(r"\b[rf]\d+\b")
R1 = re.compile(r"-?0x[0-9a-f]+\(r1\)")


def frame_of(lines):
    for l in lines[:8]:
        m = re.match(r"stwu r1, -(0x[0-9a-f]+)\(r1\)", l)
        if m:
            return m.group(1)
    return "-"


class Scorer:
    def __init__(self, unit):
        self.unit = unit
        self.orig_cache = {}
        self.orig_asm = os.path.join(BUILD, "asm", unit + ".s")

    def orig(self, fn):
        if fn not in self.orig_cache:
            self.orig_cache[fn] = read_function(self.orig_asm, fn)
        return self.orig_cache[fn]

    def score(self, asm_text, fns):
        """{fn: (masked, regs_masked, frame_and_regs_masked, frame)} and the target's asm hash."""
        out = {}
        tmp = os.path.join(TMP_DIR, "score_%d_%d.s" % (os.getpid(), threading.get_ident()))
        retry(lambda: open(tmp, "w").write(asm_text))
        h = None
        for fn in fns:
            o = self.orig(fn)
            if not o:
                continue
            ours = read_function(tmp, fn)
            if not ours:
                out[fn] = None
                continue
            mo, mu = mask(o), mask(ours)
            ro, ru = [REG.sub("R", l) for l in mo], [REG.sub("R", l) for l in mu]
            so, su = [R1.sub("S(r1)", l) for l in ro], [R1.sub("S(r1)", l) for l in ru]
            out[fn] = (wrong_lines(mo, mu), wrong_lines(ro, ru), wrong_lines(so, su), frame_of(ours))
            if h is None:
                h = hashlib.md5("\n".join(mu).encode()).hexdigest()
        return out, h


# ---------------------------------------------------------------------------------------------
# Candidates


def merge3(base, a, b):
    """Merges two line lists that both changed base; None if their changes overlap."""
    def ops(x):
        return [(i1, i2, x[j1:j2]) for tag, i1, i2, j1, j2 in
                difflib.SequenceMatcher(None, base, x, autojunk=False).get_opcodes() if tag != "equal"]
    oa, ob = ops(a), ops(b)
    for a1, a2, _ in oa:
        for b1, b2, _ in ob:
            if a1 <= b2 and b1 <= a2:
                return None
    return replace_ranges(base, [(i1, i2, new) for i1, i2, new in oa + ob])


class Search:
    def __init__(self, args):
        self.args = args
        self.unit, self.fn = args.unit, args.function
        self.path = os.path.join("src", self.unit + ".c")
        with open(self.path, newline="") as f:
            raw = f.read()
        self.nl = "\r\n" if "\r\n" in raw else "\n"
        self.src = raw.replace("\r\n", "\n")
        self.fns = find_functions(self.src)
        if self.fn not in self.fns:
            sys.exit("%s is not defined in %s" % (self.fn, self.path))
        self.compiler = Compiler(self.unit)
        self.scorer = Scorer(self.unit)
        self.fn_lines = {n: self.src[a:b].split("\n") for n, (a, b) in self.fns.items()}
        self.calls = {n: set(re.findall(r"\b(\w+)\s*\(", "\n".join(l))) & set(self.fns) - {n}
                      for n, l in self.fn_lines.items()}

    def unit_text(self, fn_texts):
        out, pos = [], 0
        for name, (a, b) in sorted(self.fns.items(), key=lambda kv: kv[1][0]):
            if name in fn_texts:
                out += [self.src[pos:a], "\n".join(fn_texts[name])]
                pos = b
        out.append(self.src[pos:])
        return "".join(out).replace("\n", self.nl)

    def affected(self, fn_texts):
        fns = {self.fn} | set(fn_texts)
        changed = set(fn_texts) - {self.fn}
        if changed:
            fns |= {n for n, c in self.calls.items() if c & changed}
        return sorted(fns, key=lambda n: (n != self.fn, n))

    def generate(self, fn_texts_base):
        """Single rewrites of the target and of its unit-local callees (inline_local only)."""
        only = set(self.args.only.split(",")) if self.args.only else None
        cands = []
        targets = [(self.fn, True)] + [(c, False) for c in sorted(self.calls[self.fn])]
        for name, is_target in targets:
            lines = fn_texts_base.get(name, self.fn_lines[name])
            ll = parse_body(lines)
            gens = [("decl_order", lambda f, li, l_: gen_decl_order(f, li, l_, self.args.max_perm))] + \
                [g for g in GENERATORS if g[1]]
            for kind, gen in gens:
                if not is_target and kind not in CALLEE_KINDS:
                    continue
                for k, desc, cav, texts in gen(name, lines, ll):
                    if only and k not in only:
                        continue
                    if not is_target:
                        desc += " (in %s)" % name
                    cands.append(dict(kinds=[k], desc=[desc], caveats=[cav] if cav else [], texts=texts))
        return cands

    def base_scores(self, fns):
        with self.compiler.lock:
            missing = [n for n in fns if n not in self.base_cache]
        if missing:
            sc, _ = self.scorer.score(self.base_asm, missing)
            with self.compiler.lock:
                self.base_cache.update({n: v or (0, 0, 0, "-") for n, v in sc.items()})
                for n in missing:
                    self.base_cache.setdefault(n, (0, 0, 0, "-"))
        return self.base_cache

    def evaluate(self, cands, base_texts):
        """Compiles each candidate (with base_texts applied under it) and scores it."""
        results = []
        seen = {}

        def run(c):
            texts = dict(base_texts)
            texts.update(c["texts"])
            key = hashlib.md5(json.dumps(texts, sort_keys=True).encode()).hexdigest()
            if key in seen:
                return None
            seen[key] = True
            asm, err = self.compiler.compile(self.unit_text(texts))
            if asm is None:
                msg = [l.strip() for l in (err or "").splitlines() if "rror" in l or l.strip().startswith("#")]
                return dict(c, error=" / ".join(msg[:2]) if msg else "compile error")
            fns = self.affected(texts)
            sc, h = self.scorer.score(asm, fns)
            if any(v is None for v in sc.values()):
                return dict(c, error="a function went missing (inlined or renamed)")
            # the target's score plus the net change in every other function the rewrite touches
            bs = self.base_scores(fns)
            tot = [sc[self.fn][i] + sum(sc[n][i] - bs[n][i] for n in sc if n != self.fn) for i in range(3)]
            return dict(c, all_texts=texts, scores=sc, total=tot[0], regs=tot[1], stack=tot[2], hash=h)

        def safe(c):   # one candidate never stops the search
            try:
                return run(c)
            except Exception as e:
                return dict(c, error="%s: %s" % (type(e).__name__, e))

        with concurrent.futures.ThreadPoolExecutor(self.args.jobs) as ex:
            for r in ex.map(safe, cands):
                if r is not None:
                    results.append(r)
        return results

    def run(self):
        os.makedirs(OUT_DIR, exist_ok=True)
        os.makedirs(TMP_DIR, exist_ok=True)
        asm, err = self.compiler.compile(self.unit_text({}))
        if asm is None:
            sys.exit("the current source doesn't compile: " + (err or ""))
        self.base_asm, self.base_cache = asm, {}
        sc, h = self.scorer.score(asm, [self.fn])
        if sc.get(self.fn) is None:
            sys.exit("%s is not in the original asm of %s, or not in our .o" % (self.fn, self.unit))
        base = self.base = dict(kinds=[], desc=["(current source)"], caveats=[], texts={}, all_texts={}, scores=sc,
                                total=sc[self.fn][0], regs=sc[self.fn][1], stack=sc[self.fn][2], hash=h)
        best_texts, all_results, rounds_done = {}, [], 0
        self.errors = []
        n_single = n_pairs = n_err = 0
        for rnd in range(self.args.rounds):
            ref = base if rnd == 0 else best
            cands = self.generate(best_texts)
            cands = cands[: self.args.max]
            res = self.evaluate(cands, best_texts)
            for r in res:
                if rnd:
                    r["kinds"] = best["kinds"] + r["kinds"]
                    r["desc"] = best["desc"] + r["desc"]
                    r["caveats"] = best["caveats"] + r["caveats"]
            n_single += len(cands)
            ok = [r for r in res if "error" not in r]
            n_err += len(res) - len(ok)
            self.errors += [r for r in res if "error" in r]
            changed = [r for r in ok if r["hash"] != ref["hash"]]
            # pairs of the most promising single rewrites that changed the asm
            uniq, hashes = [], set()
            for r in sorted(changed, key=lambda r: (r["total"], r["regs"])):
                if r["hash"] not in hashes:
                    hashes.add(r["hash"])
                    uniq.append(r)
            top = uniq[: self.args.pair_pool]
            pairs = []
            for x, y in itertools.combinations(top, 2):
                texts = {}
                okm = True
                for name in set(x["texts"]) | set(y["texts"]):
                    b0 = best_texts.get(name, self.fn_lines[name])
                    xa, ya = x["texts"].get(name, b0), y["texts"].get(name, b0)
                    m = merge3(b0, xa, ya)
                    if m is None:
                        okm = False
                        break
                    texts[name] = m
                if okm:
                    pairs.append(dict(kinds=x["kinds"][-1:] + y["kinds"][-1:], desc=x["desc"][-1:] + y["desc"][-1:],
                                      caveats=x["caveats"][len(best["caveats"]) if rnd else 0:] + y["caveats"][len(best["caveats"]) if rnd else 0:],
                                      texts=texts))
            pres = self.evaluate(pairs, best_texts)
            for r in pres:
                if rnd:
                    r["kinds"] = best["kinds"] + r["kinds"]
                    r["desc"] = best["desc"] + r["desc"]
                    r["caveats"] = best["caveats"] + r["caveats"]
            n_pairs += len(pairs)
            ok += [r for r in pres if "error" not in r]
            all_results += ok
            rounds_done = rnd + 1
            cur = min(ok, key=lambda r: (r["total"], r["regs"], len(r["kinds"]))) if ok else None
            if not cur or cur["total"] >= ref["total"]:
                break
            best = cur
            best_texts = dict(cur["all_texts"])
        self.report(all_results, n_single, n_pairs, n_err, rounds_done)

    # -----------------------------------------------------------------------------------------

    def src_diff(self, r, context=1, limit=None):
        out = []
        for name, new in r["all_texts"].items():
            old = self.fn_lines[name]
            d = list(difflib.unified_diff(old, new, "a/" + name, "b/" + name, n=context, lineterm=""))[2:]
            out += d
        if limit and len(out) > limit:
            out = out[:limit] + ["... (%d more lines in the report)" % (len(out) - limit)]
        return out

    def report(self, results, n_single, n_pairs, n_err, rounds):
        b = self.base
        bt = b["scores"][self.fn]
        rank = {"high": 0, "medium": 1, "low": 2}

        def plaus(e):
            return max((PLAUSIBILITY[k] for k in e["kinds"]), key=lambda x: rank[x])

        def key(r):  # lowest score, then fewest and most plausible rewrites
            return (r["total"], r["regs"], len(r["kinds"]), rank[plaus(r)], len(r["caveats"]))

        # one entry per distinct result (asm and per-function scores), with its best description
        groups = {}
        for r in sorted(results, key=key):
            groups.setdefault((r["hash"], tuple(sorted((n, v[0]) for n, v in r["scores"].items()))), []).append(r)
        entries = [dict(g[0], same_asm=len(g) - 1) for g in groups.values()]
        better = []
        for e in sorted([e for e in entries if e["total"] < b["total"]], key=key):
            # drop a candidate that only adds rewrites to one that is at least as good
            if not any(set(o["desc"]) < set(e["desc"]) and o["total"] <= e["total"]
                       and o["scores"][self.fn][0] <= e["scores"][self.fn][0] for o in better):
                better.append(e)
        # rewrites of a callee that help the target but cost the callee or its other callers
        matched = any(e["scores"][self.fn][0] == 0 for e in better)
        trade = [] if matched else sorted([e for e in entries if e["total"] >= b["total"] and len(e["scores"]) > 1
                        and e["scores"][self.fn][0] < bt[0]], key=lambda e: (e["scores"][self.fn][0],) + key(e))
        neutral = [e for e in entries if e["total"] == b["total"] and e["hash"] != b["hash"] and e not in trade]
        for i, e in enumerate(better + trade[:10]):
            e["id"] = i + 1

        lines = []
        p = lines.append

        def show(e):
            per = ""
            if len(e["scores"]) > 1:
                bs = self.base_scores(list(e["scores"]))
                per = "  [" + ", ".join("%s %d (was %d)" % (n, v[0], bs[n][0]) for n, v in e["scores"].items()) + "]"
            t = e["scores"][self.fn]
            net = "" if len(e["scores"]) == 1 else "  net %+d" % (e["total"] - b["total"])
            worse = "" if t[1] <= bt[1] else " (STRUCTURE WORSE: was %d, so likely not the real fix)" % bt[1]
            risky = [k for k in dict.fromkeys(e["kinds"]) if k in STYLE_RISK]
            p("  #%d  score %d  regs %d%s%s  frame %s  %s%s  %s%s" % (e["id"], t[0], t[1], worse, net, t[3], plaus(e),
                                                                     "  STYLE RISK" if risky else "",
                                                                     " + ".join(e["desc"]), per))
            for c in dict.fromkeys(e["caveats"]):
                p("       check: " + c)
            for k in risky:
                p("       style risk: " + STYLE_RISK[k])

        p("rewrite_search %s %s: current score %d (wrong asm lines, symbol names masked); %d with registers "
          "masked too; %d with registers and r1 offsets masked; frame %s, original %s"
          % (self.unit, self.fn, b["total"], b["regs"], b["stack"], bt[3], frame_of(self.scorer.orig(self.fn))))
        p("tried %d single rewrites and %d pairs in %d round(s); %d did not compile; %d gave other asm with the same score"
          % (n_single, n_pairs, rounds, n_err, len(neutral)))
        if better:
            p("better (score/regs = the target's; net = the change summed over the target and the other functions "
              "the rewrite changes, shown when there are any; ranked by net change):")
            for e in better[: self.args.top]:
                show(e)
        else:
            p("no rewrite lowered the score.")
        if trade:
            p("better for %s but worse for other functions (a callee and the functions that inline it):" % self.fn)
            for e in trade[: min(4, self.args.top)]:
                show(e)
            p("  -> the callee probably needs another change too: search it with rewrite_search, or apply one of these and search again.")
        if not better and neutral:
            p("other asm with the same score (ideas only):")
            for e in sorted(neutral, key=key)[:5]:
                p("  - [%s] %s" % (e["kinds"][-1], " + ".join(e["desc"])))
        shown = (better + trade[:2])[: self.args.show_diffs]
        if shown:
            p("")
            for e in shown:
                p("#%d source diff:" % e["id"])
                lines.extend("  " + l for l in self.src_diff(e, limit=24))
            p("")
            p("Apply one: tools/rewrite_search.py %s %s --apply <id>, then confirm with func_diff.py." % (self.unit, self.fn))
            p("Every rewrite is a spelling a developer could have written, not proof: check its caveat, read the diff "
              "against Fakematches in CLAUDE.md, prefer high plausibility among equal scores, and record a pattern "
              "that works in docs/matching/ (tools/rewrite_search.py --list names the note behind each kind).")
        p("full report: %s" % os.path.join(OUT_DIR, self.fn + ".md").replace("\\", "/"))
        print("\n".join(lines))

        md = ["# rewrite_search %s %s" % (self.unit, self.fn), "", "```"] + lines + ["```", ""]
        for title, group in (("Better", better), ("Better for the target, worse elsewhere", trade[:10])):
            for e in group:
                md += ["## #%d score %d (regs %d, net %+d), %s" % (e["id"], e["scores"][self.fn][0], e["scores"][self.fn][1],
                                                                    e["total"] - b["total"], title.lower()), ""]
                md += ["- " + d for d in e["desc"]] + ["- check: " + c for c in dict.fromkeys(e["caveats"])]
                md += ["- STYLE RISK: " + STYLE_RISK[k] for k in dict.fromkeys(e["kinds"]) if k in STYLE_RISK]
                if len(e["scores"]) > 1:
                    md.append("- per function: " + ", ".join("%s %d" % (n, v[0]) for n, v in e["scores"].items()))
                if e["same_asm"]:
                    md.append("- %d other rewrite(s) give the same result" % e["same_asm"])
                md += ["", "```diff"] + self.src_diff(e, context=2) + ["```", ""]
        if neutral:
            md += ["## Same score, other asm", ""]
            md += ["- [%s] %s" % (e["kinds"][-1], " + ".join(e["desc"])) for e in sorted(neutral, key=key)[:40]]
            md.append("")
        if self.errors:
            md += ["## Rewrites that did not compile (a bug in the tool if the rewrite looks valid)", ""]
            md += ["- [%s] %s: %s" % (e["kinds"][-1], " + ".join(e["desc"]), e["error"]) for e in self.errors[:30]]
            md.append("")
        with open(os.path.join(OUT_DIR, self.fn + ".md"), "w", encoding="utf-8") as f:
            f.write("\n".join(md) + "\n")
        with open(os.path.join(OUT_DIR, self.fn + ".json"), "w", encoding="utf-8") as f:
            json.dump(dict(unit=self.unit, function=self.fn, source_md5=hashlib.md5(self.src.encode()).hexdigest(),
                           candidates=[dict(id=e["id"], score=e["scores"][self.fn][0], desc=e["desc"], texts=e["all_texts"])
                                       for e in better + trade[:10]]), f)


def apply(args):
    path = os.path.join(OUT_DIR, args.function + ".json")
    if not os.path.exists(path):
        sys.exit("no search results for %s; run the search first" % args.function)
    data = json.load(open(path, encoding="utf-8"))
    s = Search.__new__(Search)
    s.unit, s.fn = args.unit, args.function
    s.path = os.path.join("src", s.unit + ".c")
    raw = open(s.path, newline="").read()
    s.nl = "\r\n" if "\r\n" in raw else "\n"
    s.src = raw.replace("\r\n", "\n")
    if hashlib.md5(s.src.encode()).hexdigest() != data["source_md5"]:
        sys.exit("src/%s.c changed since the search; run it again" % s.unit)
    s.fns = find_functions(s.src)
    cand = next((c for c in data["candidates"] if c["id"] == args.apply), None)
    if not cand:
        sys.exit("no candidate #%d" % args.apply)
    with open(s.path, "w", newline="") as f:
        f.write(s.unit_text(cand["texts"]))
    print("applied #%d (%s) to %s" % (cand["id"], " + ".join(cand["desc"]), s.path))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("unit", nargs="?")
    ap.add_argument("function", nargs="?")
    ap.add_argument("-j", "--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    ap.add_argument("--rounds", type=int, default=4,
                    help="rounds; each searches again on top of the best result so far, while it improves (default 4)")
    ap.add_argument("--top", type=int, default=8, help="candidates listed on stdout")
    ap.add_argument("--show-diffs", type=int, default=3, help="source diffs shown on stdout")
    ap.add_argument("--pair-pool", type=int, default=10, help="best single rewrites combined in pairs")
    ap.add_argument("--max-perm", type=int, default=5, help="try every declaration order up to this many")
    ap.add_argument("--max", type=int, default=2000, help="most single rewrites per round")
    ap.add_argument("--only", help="comma-separated kinds to try (see --list)")
    ap.add_argument("--apply", type=int, metavar="ID")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    if args.list:
        for k, (what, note) in KINDS.items():
            print("%-18s %s\n%18s (%s; plausibility %s)" % (k, what, "", note, PLAUSIBILITY[k]))
            if k in STYLE_RISK:
                print("%18s STYLE RISK: %s" % ("", STYLE_RISK[k]))
        return
    if not args.unit or not args.function:
        ap.error("unit and function are required")
    if args.apply:
        apply(args)
        return
    Search(args).run()


if __name__ == "__main__":
    main()
