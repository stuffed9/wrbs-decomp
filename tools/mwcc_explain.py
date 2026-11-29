#!/usr/bin/env python3
"""Explain why MWCC generated a function's code: registers, copies and the stack frame, next to the original asm.

Compiles the unit with our instrumented GC/1.2.5 (../refs/mwcc-stuffed9, branch explain), whose objects are
byte-identical to the real compiler's, and summarises its report for one function:

- every virtual register whose physical register differs from the original's, with the local it belongs to,
  where it came in the colouring order and why (which simplify pass removed it, or that it was a spill candidate),
  and which registers its neighbours had taken when it was coloured,
- the named locals in declaration order, with their colouring place, our register and the original's,
- a search of the declaration orders: it replays the colouring for every order of the named locals (each moving
  only among the declarations of its own block) and prints the orders that give the original's registers, the
  one closest to the source, and what every one of them has in common; or, if none does, that the declaration order
  alone can't explain the registers (see mwcc_colouring.py for why the replay predicts the compiler),
- when no declaration order works, a creation order search: the single value that, numbered elsewhere (as if the
  original created it at another time), gives every register, with the values it must come after and before and
  the source line of each; else the two values whose numbers exchanged would. This is a hypothesis about the source
  (computed earlier or later, kept in a named local or not), not a prediction: the source change that creates the
  values in that order can also change the code,
- the register copies (mr/fmr) that the compiler kept, and why it couldn't merge them,
- the frame: our size against the original's, and each stack slot with its owner and offset.

The full report (statement trees before and after the IR optimizer, the IR optimizer's messages, the instruction
listing after every pass, the interference graphs) is written next to it; --section prints one part of it.

usage: mwcc_explain.py <unit> <function> [--ir N] [--section NAME | --sections] [--no-solve] [--exhaustive]
       mwcc_explain.py --build | --verify
  --ir N        0: no IR; 1 (default): IR optimizer messages and statement trees; 2: also the IR after every pass
  --section S   print the report sections whose title contains S (e.g. "REGISTER COLORING", "STATEMENTS", "FRAME")
  --sections    list the report's sections
  --no-solve    skip the declaration order and creation order searches
  --exhaustive  try every order up to 10! (default 9!, about 13 s); above that the search moves one declaration at
                a time from the current order (a beam search), which can miss an answer
  --build       build the explain compiler in WSL (../refs/mwcc-stuffed9/tools/wsl_build.sh) and copy it here
  --verify      compile every GC/1.2.5 unit with it and with the real compiler, reporting every function, and
                check that the objects are identical (about 10 s): run it after every change to the fork
Run from wrbs-decomp. The compiler lives in build/tools/mwcc_explain/ (per tree: run --build once in a new worktree).

Reading the summary: registers 32 and up are virtual. Callee-saved registers (r14-r31, f14-f31) are claimed from
the top down, in colouring order, once no volatile register is free; the colouring order is the reverse of the
order in which the simplifier removed the nodes, and in one simplify pass it removes them by ascending number.
"""
import collections
import difflib
import filecmp
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mwcc_colouring  # noqa: E402
from func_diff import BUILD, read_function  # noqa: E402

EXE_DIR = os.path.join("build", "tools", "mwcc_explain")
EXE = os.path.join(EXE_DIR, "mwcceppc.exe")
STOCK = os.path.join("build", "compilers", "GC", "1.2.5")
FORK = os.path.join("..", "refs", "mwcc-stuffed9")
OUT = os.path.join(BUILD, "explain")
REG = re.compile(r"(?<![\w.])([rf])(\d{1,3})\b")
SYMBOL = re.compile(r'("[^"]*"|\.\.\.[\w.]+|[\w.$]+)@(ha|l|sda21)')


def wsl_path(path):
    path = os.path.abspath(path).replace("\\", "/")
    return f"/mnt/{path[0].lower()}{path[2:]}"


def build_compiler():
    script = os.path.join(FORK, "tools", "wsl_build.sh")
    if not os.path.exists(script):
        sys.exit(f"{script} not found")
    os.makedirs(EXE_DIR, exist_ok=True)
    r = subprocess.run(["wsl", "-d", "Ubuntu", "--", "bash", wsl_path(script), wsl_path(EXE_DIR)])
    if not os.path.exists(EXE):
        sys.exit("the build did not produce the compiler")
    shutil.copy(os.path.join(STOCK, "lmgr326b.dll"), EXE_DIR)
    print(f"compiler in {EXE_DIR}")
    return r.returncode


def ninja_statement(unit):
    text = open("build.ninja", encoding="utf-8").read().replace("$\n", "")
    target = os.path.join(BUILD, "src", unit + ".o")
    for block in re.split(r"\n(?=build )", text):
        m = re.match(r"build (\S+\.o):\s+(mwcc\w*)\s+(\S+)", block)
        if m and m.group(1) == target:
            v = dict(re.findall(r"^  (\w+) = (.*)$", block, re.M))
            if v.get("mw_version") != "GC\\1.2.5":
                sys.exit(f"{unit} uses {v.get('mw_version')}; the explain compiler is GC/1.2.5")
            return m.group(2), m.group(3), re.sub(r" +", " ", v["cflags"])
    sys.exit(f"no build statement for {target} in build.ninja (run configure.py?)")


def compile_unit(exe, rule, src, cflags, outdir, env):
    os.makedirs(outdir, exist_ok=True)
    cmd = f'"{os.path.abspath(exe)}" {cflags} -c {src} -o "{outdir}"'
    if rule.startswith("mwcc_sjis"):
        cmd = os.path.join("build", "tools", "sjiswrap.exe") + " " + cmd
    r = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"compile failed:\n{r.stdout}{r.stderr}")
    return os.path.join(outdir, os.path.splitext(os.path.basename(src))[0] + ".o")


def verify(jobs=16):
    """Compile every GC/1.2.5 unit with both compilers, reporting every function, and compare the objects."""
    from concurrent.futures import ThreadPoolExecutor

    text = open("build.ninja", encoding="utf-8").read().replace("$\n", "")
    items = []
    for block in re.split(r"\n(?=build )", text):
        m = re.match(r"build (\S+\.o):\s+(mwcc\w*)\s+(\S+)", block)
        v = dict(re.findall(r"^  (\w+) = (.*)$", block, re.M))
        if m and v.get("mw_version") == "GC\\1.2.5":
            items.append((m.group(2), m.group(3), re.sub(r" +", " ", v["cflags"])))
    tmp = os.path.abspath(os.path.join(OUT, "verify"))
    shutil.rmtree(tmp, ignore_errors=True)

    def check(i):
        rule, src, cflags = items[i]
        d = os.path.join(tmp, str(i))
        try:
            a = compile_unit(os.path.join(STOCK, "mwcceppc.exe"), rule, src, cflags, os.path.join(d, "stock"),
                             dict(os.environ))
            env = dict(os.environ, MWCC_EXPLAIN="*", MWCC_EXPLAIN_OUT=os.path.join(d, "report.txt"),
                       MWCC_EXPLAIN_IR="2")
            b = compile_unit(EXE, rule, src, cflags, os.path.join(d, "explain"), env)
        except SystemExit as e:
            return src, f"FAILED {str(e)[-300:]}"
        same = filecmp.cmp(a, b, shallow=False)
        shutil.rmtree(d, ignore_errors=True)
        return src, "IDENTICAL" if same else "DIFFER"

    bad = 0
    with ThreadPoolExecutor(jobs) as pool:
        for src, result in pool.map(check, range(len(items))):
            if result != "IDENTICAL":
                bad += 1
                print(f"{src}: {result}")
    print(f"{len(items)} units, {len(items) - bad} identical with every function reported")
    return 1 if bad else 0


def read_report(path, fn):
    text = open(path, encoding="latin-1").read().replace("\r", "")
    marker = f"##### FUNCTION {fn}\n"
    if marker not in text:
        sys.exit(f"{fn} is not in the report: is it in this unit, and not only inlined?")
    body = text.split(marker, 1)[1].split("\n##### END", 1)[0]
    parts = re.split(r"\n=== (.*?) ===\n", "\n" + body)
    return [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]


def listing(body):
    """Instructions of a PCODE section: (id, mnemonic, operand text)."""
    out = []
    for line in body.splitlines():
        m = re.match(r"    ([0-9A-F]{8})  (\S+)\s*(.*)$", line)
        if m:
            out.append((m.group(1), m.group(2), m.group(3).split(";")[0].strip()))
    return out


def emitted(body):
    """listing() of the final PCODE section without the branches to the next block that has instructions,
    which the object writer leaves out (they fall through)."""
    out = []
    block = None
    for line in body.splitlines():
        b = re.match(r"B(\d+): ", line)
        if b:
            block = int(b.group(1))
            continue
        m = re.match(r"    ([0-9A-F]{8})  (\S+)\s*(.*)$", line)
        if m:
            out.append((m.group(1), m.group(2), m.group(3).split(";")[0].strip(), block))
    keep = []
    for i, (iid, mnem, ops, blk) in enumerate(out):
        t = re.fullmatch(r"B(\d+)", ops)
        if mnem == "B" and t and i + 1 < len(out) and out[i + 1][3] == int(t.group(1)):
            continue
        keep.append((iid, mnem, ops))
    return keep


def regs(text):
    return [(m.group(1), int(m.group(2))) for m in REG.finditer(text)]


def mask(line):
    return REG.sub(lambda m: m.group(1), SYMBOL.sub(r"S@\2", line))


def disasm(obj, fn):
    s = os.path.join(OUT, "explain.s")
    r = subprocess.run([os.path.abspath(os.path.join("build", "tools", "dtk.exe")), "elf", "disasm", obj, s],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"dtk failed: {r.stdout}{r.stderr}")
    return read_function(s, fn)


def frame_size(asm):
    for line in asm:
        m = re.match(r"stwu r1, -(0x[0-9a-f]+|\d+)\(r1\)", line)
        if m:
            return int(m.group(1), 0)
    return 0


def colouring(sections):
    """Per class: order position, pick line, graph line, coalesced map, kept copies."""
    info = {}
    for title, body in sections:
        m = re.match(r"(COALESCE|INTERFERENCE) ([rf])", title)
        if not m:
            continue
        cls = info.setdefault(m.group(2), {"pick": {}, "graph": {}, "into": {}, "order": [], "copies": [],
                                           "window": title, "rounds": 0})
        if m.group(1) == "COALESCE":
            cls["copies"] = [l.strip() for l in body.splitlines() if l.strip().startswith("copy ")]
            cls["window"] = title
            continue
        cls["rounds"] += 1
        for line in body.splitlines():
            line = line.strip()
            g = re.match(r"[rf](\d+) coalesced into [rf](\d+)$", line)
            if g:
                cls["into"][int(g.group(1))] = int(g.group(2))
                continue
            g = re.match(r"[rf](\d+) \[(.*?)\] degree (\d+)(?: cost \d+)?(?: phys -?\d+)?:(.*)$", line)
            if g:
                cls["graph"][int(g.group(1))] = (g.group(2), int(g.group(3)), len(g.group(4).split()))
                continue
            g = re.match(r"colouring order \(first coloured first\): (.*)$", line)
            if g:
                cls["order"] = [int(x) for x in g.group(1).split()]
                continue
            g = re.match(r"[rf](\d+) \[(.*?)\]: taken(.*)$", line)
            if g:
                cls["pick"][int(g.group(1))] = line
    return info


def root(cls, v):
    seen = set()
    while v in cls["into"] and v not in seen:
        seen.add(v)
        v = cls["into"][v]
    return v


KEYWORDS = {"return", "goto", "case", "else", "do", "sizeof", "break", "continue", "default", "if", "while", "for",
            "switch"}
DECL = re.compile(r"(?:(?:const|volatile|static|register|unsigned|signed|struct|union|enum)\s+)*([A-Za-z_]\w*)"
                  r"((?:\s*\*+\s*|\s+|\s*(?=\(\s*\*))\**\s*(?:\(\s*\*+\s*[A-Za-z_]\w*\s*\)|[A-Za-z_]\w*)"
                  r"\s*(?:\[[^\]]*\])*\s*(?:=[^;]*?)?"
                  r"(?:,\s*\**\s*[A-Za-z_]\w*\s*(?:\[[^\]]*\])*\s*(?:=[^;,]*)?)*)\s*;")


def declarator_names(text):
    """The declared names of 'a, *b = f(x, y), c[2]': split at the commas outside brackets."""
    parts, depth, cur = [], 0, ""
    for ch in text:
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
    names = []
    for p in parts:
        m = re.match(r"[\s*(]*([A-Za-z_]\w*)", p)
        if m:
            names.append(m.group(1))
    return names


def source_blocks(unit, fn, named):
    """Group the named locals (vreg, name), highest number first, by the block that declares them in src/<unit>.c.
    Returns a list of groups (lists of vregs) or None when the declarations can't be matched to the locals."""
    path = os.path.join("src", unit + ".c")
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    # The definition starts at column 0 with its return type; a call inside another function is indented.
    m = re.search(r"^[A-Za-z_][\w \t*]*\b" + re.escape(fn) + r"\s*\([^;{]*?\)\s*\{", text, re.M)
    if not m:
        return None
    # Blank out comments and string/char literals, keeping offsets.
    body = text[m.end() - 1:]
    body = re.sub(r"/\*.*?\*/|//[^\n]*|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'",
                  lambda x: " " * len(x.group(0)), body, flags=re.S)
    stack, blocks, depth_end = [], [], None
    decls = []      # (position, block id, name)
    i = 0
    block_id = -1
    statement_start = True
    while i < len(body):
        ch = body[i]
        if ch == "{":
            block_id = len(blocks)
            blocks.append(block_id)
            stack.append(block_id)
            statement_start = True
            i += 1
            continue
        if ch == "}":
            stack.pop()
            if not stack:
                depth_end = i
                break
            statement_start = True
            i += 1
            continue
        if ch in ";":
            statement_start = True
            i += 1
            continue
        if ch.isspace():
            i += 1
            continue
        if statement_start:
            d = DECL.match(body, i)
            if d and d.group(1) not in KEYWORDS:
                for n in declarator_names(d.group(2)):
                    decls.append((i, stack[-1], n))
                i = d.end()
                continue
            statement_start = False
        i += 1
    if depth_end is None:
        return None
    # Match the declarations of register locals to the numbers: the i-th declaration of a name is its i-th local.
    # A name with no declaration in the text is declared by a macro, in the macro's own block: it stays in place.
    wanted = collections.Counter(n for _, n in named)
    seen = collections.Counter()
    order = []
    for pos, blk, n in decls:
        if n in wanted:
            seen[n] += 1
            order.append((n, seen[n], blk))
    if any(seen[n] not in (0, c) for n, c in wanted.items()):
        return None
    by_name = collections.defaultdict(list)
    for v, n in named:          # highest number first = declaration order
        by_name[n].append(v)
    vregs = [by_name[n][k - 1] for n, k, _ in order]
    if vregs != [v for v, n in named if seen[n]]:
        return None             # the text order doesn't give the numbers: don't trust the match
    groups = collections.OrderedDict()
    for (n, k, blk), v in zip(order, vregs):
        groups.setdefault(blk, []).append(v)
    return list(groups.values()) + [[v] for v, n in named if not seen[n]]


def solve_declarations(cls_name, cls, graphs, named, target, structure, exhaustive, groups=None):
    """Search the declaration orders of the named locals of one class with the colouring replay (mwcc_colouring)."""
    print(f"\n  declaration order search ({cls_name}):")
    if not graphs:
        print("    skipped: the report has no spill costs: the explain compiler predates the search, run"
              " `mwcc_explain.py --build`")
        return None
    if len(graphs) != 1:
        print(f"    skipped: {len(graphs)} colouring rounds (the compiler spilled), which the replay can't predict")
        return None
    g = graphs[0]
    bad = mwcc_colouring.check_replay(g)
    if bad:
        print(f"    skipped: {bad}")
        return None
    if len(named) < 2:
        print("    skipped: fewer than two named locals in registers")
        return "none"
    target = {v: r for v, r in target.items() if v in g.nodes}
    names = dict(named)
    limit = 10 if exhaustive else 9

    def show(order):
        return ", ".join(names[v] for v in order)

    def moved(order):
        return ", ".join(names[v] for v in mwcc_colouring.moves([v for v, _ in named], order)) or "nothing"

    blocks = len(groups) if groups else 1
    if groups is None:
        print("    (couldn't match the declarations in the source to the locals: every local may move anywhere)")
    res = mwcc_colouring.solve(g, named, target, max_exhaustive=limit, groups=groups)
    print(f"    {len(named)} named locals in {blocks} block{'s' if blocks > 1 else ''}; the current order gets"
          f" {res['current']} of the {res['total']} registers that pair with the original")
    if structure:
        print(f"    (the code still differs in {structure} lines: only the registers of the paired instructions count)")
    if res["current"] == res["total"]:
        print("    the current order already gives every paired register")
        return "right"
    if res["space"] < 2:
        print("    nothing to reorder: no block declares two of these locals")
        return "none"
    how = ("all of them" if res["exhaustive"] else
           f"a beam search over moved declarations, of {res['space']}; --exhaustive tries all up to 10! orders")
    print(f"    tried {res['tried']} orders, each local moving only among its block's declarations ({how});"
          " predicted by replaying the colouring, not by compiling")
    if res["matches"]:
        m = res["matches"]
        print(f"    {len(m)} orders give every register; the closest to the current one moves {moved(m[0])}:")
        print(f"      {show(m[0])}")
        cons = mwcc_colouring.common_constraints(m)
        if cons and len(m) > 1 and res["exhaustive"]:
            text = ", ".join(f"{names[a]} before {names[b]}" for a, b in cons[:16])
            more = f" (+{len(cons) - 16})" if len(cons) > 16 else ""
            print(f"    every one of them declares {text}{more}")
        print("    compile it to check: the prediction assumes nothing before colouring depends on the order")
        return "fixed"
    best = res["best"][0]
    assign, _, _ = mwcc_colouring.simulate(g, mwcc_colouring.renaming(sorted(res["current_order"], reverse=True), best))
    left = [v for v, r in target.items() if assign.get(v) != r]
    print(f"    no order gives every register: the best get {res['best_score']} of {res['total']}, e.g. (moves"
          f" {moved(best)}):")
    print(f"      {show(best)}")
    lst = ", ".join(f"{cls_name}{v} [{cls['graph'].get(v, ('?',))[0]}] {cls_name}{assign.get(v)}->"
                    f"{cls_name}{target[v]}" for v in left[:8])
    print(f"    still wrong with it: {lst}{' ...' if len(left) > 8 else ''}")
    if blocks > 1:
        free = mwcc_colouring.solve(g, named, target, max_exhaustive=limit)
        if free["matches"]:
            o = free["matches"][0]
            print(f"    across blocks, {len(free['matches'])} orders would give every register, e.g. (moves {moved(o)}):")
            print(f"      {show(o)}")
            print("    a local would need a number among another block's: declared in that block, if its uses allow,"
                  " or a variable the compiler numbers there")
            return "none"
    print("    so the declaration order alone doesn't explain these registers: look at what is live beside them")
    return "none"


def solve_creation_order(cls_name, cls, g, target, numbers, defs, def_lines):
    """When no declaration order works: which single value, numbered elsewhere, gives every register."""
    target = {v: r for v, r in target.items() if v in g.nodes}
    base = mwcc_colouring.simulate(g)[0]
    wrong = [v for v, r in target.items() if base.get(v) != r]
    if not wrong:
        return
    params = {v for kind, c, v, n in numbers if kind == "param" and c == cls_name}
    local_nums = sorted(v for kind, c, v, n in numbers if kind == "local" and c == cls_name)
    last_local = local_nums[-1] if local_nums else max(params | {31})
    print(f"\n  creation order search ({cls_name}): one value numbered elsewhere, as if the original created it at"
          " another time:")
    # Bound the run time on long functions: the values coloured first matter most, and they are tried first.
    order = {v: i for i, v in enumerate(mwcc_colouring.simulate(g)[1])}
    wrong = sorted((v for v in wrong if v not in params), key=lambda v: order.get(v, 1 << 30))
    if len(wrong) * len(g.nodes) > 6000:
        keep = max(1, 6000 // max(1, len(g.nodes)))
        print(f"    ({len(wrong)} values are wrong: trying the {keep} coloured first)")
        wrong = wrong[:keep]
    res = mwcc_colouring.creation_search(g, target, wrong)
    if not any(valid for valid, _, _ in res.values()) and len(g.nodes) <= 120:
        rest = [v for v in g.nodes if v >= 32 and v not in params and v not in res]
        res.update(mwcc_colouring.creation_search(g, target, rest))

    def name(x):
        return g.nodes[x][0] if x in g.nodes else "?"

    def desc(x):
        what = defs.get((cls_name, x))
        at = f" line {def_lines[(cls_name, x)]}" if (cls_name, x) in def_lines else ""
        return f"{cls_name}{x} [{name(x)}]" + (f" `{what}`{at}" if what else "")

    def bound(others, i, step):
        """The nearest value with a description from others[i] going in step's direction."""
        while 0 <= i < len(others):
            if others[i] in g.nodes:
                return others[i]
            i += step
        return None

    options = []
    for v, (valid, best, best_k) in res.items():
        k0 = v - 32
        iv = mwcc_colouring.interval_near(valid, k0)
        if iv is None:
            continue
        others = [x for x in range(32, g.count) if x != v]
        lo = bound(others, iv[0] - 1, -1) if iv[0] > 0 else None
        hi = bound(others, iv[1], 1) if iv[1] < len(others) else None
        dist = sum(1 for x in others[min(k0, iv[0]):max(k0, iv[1] + 1)] if x in g.nodes) if not iv[0] <= k0 <= iv[1] else 0
        options.append((dist, v, iv, lo, hi, iv[0] > k0))
    options.sort()
    if not options:
        swaps = mwcc_colouring.swap_search(g, target, [v for v in wrong if v not in params])
        pairs = sorted({tuple(sorted((a, b))) for a, bs in swaps.items() for b in bs if b not in params},
                       key=lambda ab: sum(1 for x in range(ab[0], ab[1]) if x in g.nodes))
        if pairs:
            print(f"    no single value moved does, but exchanging the numbers of two values does ({len(pairs)} pairs),"
                  " the closest first:")
            for a, b in pairs[:3]:
                print(f"    {desc(a)}\n      <-> {desc(b)}")
                kinds = [("named local" if x in local_nums else "temp") for x in (a, b)]
                if kinds[0] != kinds[1]:
                    print("      a named local and a temp in each other's places: the local's value was an expression"
                          " (or a CSE) in the original, and the temp's a named local")
                else:
                    print(f"      two {kinds[0]}s created in the other order: statement or operand order")
        else:
            v, (_, best, best_k) = max(res.items(), key=lambda kv: kv[1][1]) if res else (None, (0, 0, 0))
            print(f"    no single value moved, and no exchange of two, does: the best move gets {best} of {len(target)}"
                  " registers" + (f" ({desc(v)})" if v else "") + ", so more than one value is out of order")
        print("    a hypothesis about how the values were created, not a prediction: the source change that creates"
              " them in that order can also change the code")
        return
    n = len(options)
    print(f"    {n} value{'s' if n > 1 else ''} could {'each ' if n > 1 else ''}fix every register on"
          f" {'their' if n > 1 else 'its'} own" + ("; the smallest moves first:" if n > 1 else ":"))
    for dist, v, iv, lo, hi, later in options[:3]:
        where = []
        if lo is not None:
            where.append(f"after {desc(lo)}")
        if hi is not None:
            where.append(f"before {desc(hi)}")
        print(f"    {desc(v)}")
        print(f"      created {' and '.join(where) or 'anywhere else'} ({'later' if later else 'earlier'} than now,"
              f" past {dist} values)")
        is_local = v in local_nums
        lands_in_temps = lo is not None and lo > last_local
        lands_in_locals = hi is not None and hi <= last_local and not is_local
        if is_local and lands_in_temps:
            hint = ("the original had no named local here: the expression written where it is used, a CSE, or a"
                    " reused variable (its later webs are numbered with the temps)")
        elif is_local:
            hint = "a named local declared elsewhere (another block, or another order)"
        elif lands_in_locals:
            hint = "the original kept this value in a named local declared there"
        elif later:
            hint = "computed later in the original: statement or operand order"
        else:
            hint = "computed earlier in the original: statement or operand order, or kept in a local from earlier"
        if name(v).startswith("@") and not is_local:
            hint += "; an @ object is a CSE temp, an inline's parameter or local, or a later web of a reused variable"
        print(f"      {hint}")
    print("    a hypothesis about how the values were created, not a prediction: the source change that creates"
          " them in that order can also change the code")


def main():
    argv = sys.argv[1:]
    if "--build" in argv:
        build_compiler()
        argv.remove("--build")
        if not argv:
            return 0
    if "--verify" in argv:
        if not os.path.exists(EXE):
            sys.exit(f"{EXE} not found: run `mwcc_explain.py --build` first")
        return verify()
    opts = {}
    for name in ("--ir", "--section"):
        if name in argv:
            i = argv.index(name)
            opts[name] = argv[i + 1]
            del argv[i:i + 2]
    flags = {a for a in argv if a in ("--sections", "--no-solve", "--exhaustive")}
    list_sections = "--sections" in flags
    argv = [a for a in argv if a not in flags]
    if len(argv) != 2:
        sys.exit(__doc__)
    unit, fn = argv
    main_exe = os.path.join("..", "wrbs-decomp", EXE)
    if not os.path.exists(EXE) and os.path.exists(main_exe) and not os.path.samefile(".", os.path.join("..", "wrbs-decomp")):
        shutil.copytree(os.path.dirname(main_exe), EXE_DIR, dirs_exist_ok=True)
        print(f"(copied the explain compiler from {os.path.dirname(main_exe)})")
    if not os.path.exists(EXE):
        sys.exit(f"{EXE} not found: run `mwcc_explain.py --build` once in this tree")

    rule, src, cflags = ninja_statement(unit)
    report = os.path.abspath(os.path.join(OUT, f"{unit}.{fn}.txt"))
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(report):
        os.remove(report)
    env = dict(os.environ, MWCC_EXPLAIN=fn, MWCC_EXPLAIN_OUT=report, MWCC_EXPLAIN_IR=opts.get("--ir", "1"))
    ours_obj = compile_unit(EXE, rule, src, cflags, os.path.abspath(os.path.join(OUT, "explain")), env)
    stock_obj = compile_unit(os.path.join(STOCK, "mwcceppc.exe"), rule, src, cflags,
                             os.path.abspath(os.path.join(OUT, "stock")), dict(os.environ))
    if not filecmp.cmp(ours_obj, stock_obj, shallow=False):
        print("WARNING: the explain compiler's object differs from the real compiler's: don't trust this report")
    sections = read_report(report, fn)

    if list_sections:
        for title, body in sections:
            print(f"{title} ({body.count(chr(10))} lines)")
        return 0
    if "--section" in opts:
        want = opts["--section"].lower()
        exact = [s for s in sections if s[0].lower() == want]
        for title, body in exact or [s for s in sections if want in s[0].lower()]:
            print(f"=== {title} ===\n{body}")
        return 0

    print(f"{fn} ({unit}): full report {os.path.relpath(report)}")
    ours = disasm(ours_obj, fn)
    orig = read_function(os.path.join(BUILD, "asm", unit + ".s"), fn)
    if not orig:
        sys.exit(f"{fn} not found in the original asm")
    ours_i = [l for l in ours if not re.match(r"L\d+:", l)]
    orig_i = [l for l in orig if not re.match(r"L\d+:", l)]

    # Map each emitted instruction to its instruction in the last listing before register colouring.
    pcode = [(t, b) for t, b in sections if t.startswith("PCODE")]
    final = emitted(pcode[-1][1])
    first_colour = next(i for i, (t, _) in enumerate(sections) if t.startswith(("COALESCE", "INTERFERENCE")))
    before = [b for t, b in sections[:first_colour] if t.startswith("PCODE")]
    pre = {i: regs(ops) for i, _, ops in listing(before[-1])} if before else {}
    if len(final) != len(ours_i):
        print(f"(the final listing has {len(final)} instructions and the object {len(ours_i)}: "
              "register mapping skipped)")
        final = []
    info = colouring(sections)
    # The first instruction that writes each virtual register (after coalescing), to place unnamed temporaries.
    defs = {}
    def_lines = {}  # the source line of the statement that generated that instruction, when the compiler knows it
    for line in (before[-1] if before else "").splitlines():
        m = re.match(r"    [0-9A-F]{8}  (\S+)\s*(.*)$", line)
        if not m:
            continue
        mnem, ops = m.group(1), m.group(2).split(";")[0].strip()
        r = regs(ops)
        if r and r[0][1] >= 32 and r[0][0] in info and not mnem.startswith(("ST", "CMP", "B", "MT", "FCMP")):
            key = (r[0][0], root(info[r[0][0]], r[0][1]))
            if key not in defs:
                defs[key] = f"{mnem.lower()} {ops}"
                src_line = re.search(r";@(\d+)$", line)
                if src_line:
                    def_lines[key] = int(src_line.group(1))

    # Pair our instructions with the original's on the masked text, then compare registers operand by operand.
    mism = collections.defaultdict(collections.Counter)
    fixed = collections.Counter()
    votes = collections.defaultdict(collections.Counter)  # (class, virtual register) -> the original's registers
    replays = mwcc_colouring.rounds(sections)
    coloured = {c: gs[-1].actual for c, gs in replays.items()}   # the compiler's colour of each virtual register
    sm = difflib.SequenceMatcher(None, [mask(l) for l in orig_i], [mask(l) for l in ours_i], autojunk=False)
    structure = 0
    for tag, a, b, c, d in sm.get_opcodes():
        if tag != "equal":
            structure += max(b - a, d - c)
            continue
        for k in range(b - a):
            o_regs, u_regs = regs(orig_i[a + k]), regs(ours_i[c + k])
            if len(o_regs) != len(u_regs) or not final:
                continue
            pid = final[c + k][0]
            p_regs = pre.get(pid)
            if p_regs is None or len(p_regs) != len(u_regs):
                continue
            for (oc, on), (uc, un), (pc, pn) in zip(o_regs, u_regs, p_regs):
                if pn >= 32 and pc in info:
                    # Only where the operand still holds the register's colour: instructions changed after
                    # colouring (copy forwarding, the peephole) can put another register in this slot.
                    rv = root(info[pc], pn)
                    if coloured.get(pc, {}).get(rv, un) == un:
                        votes[(pc, rv)][on] += 1
                if on == un:
                    continue
                if pn >= 32 and pc in info:
                    mism[(pc, root(info[pc], pn))][(un, on)] += 1
                else:
                    fixed[(uc, un, on)] += 1
    numbers = mwcc_colouring.register_numbers(sections)
    hows = {}
    for cls_name, gs in replays.items():
        if len(gs) == 1 and not mwcc_colouring.check_replay(gs[0]):
            hows[cls_name] = mwcc_colouring.simulate(gs[0], explain=True)[2]

    print(f"structure: {structure} lines differ with registers and symbols masked (see func_diff.py / func_shape.py)")
    for cls_name, label in (("r", "GPR"), ("f", "FPR")):
        rows = [(v, c) for (pc, v), c in mism.items() if pc == cls_name]
        if not rows:
            continue
        cls = info[cls_name]
        print(f"\n{label}: virtual registers in other registers than the original's")
        print(f"  {cls['window'].split(': ', 1)[1]}" if ": " in cls["window"] else "")
        if cls["rounds"] > 1:
            print(f"  ({cls['rounds']} colouring rounds: the compiler spilled)")
        order = {v: i + 1 for i, v in enumerate(cls["order"])}
        how = hows.get(cls_name, {})
        for v, c in sorted(rows, key=lambda r: order.get(r[0], 9999)):
            name, degree, _ = cls["graph"].get(v, ("?", 0, 0))
            pairs = ", ".join(f"{cls_name}{u}->{cls_name}{o} x{n}" for (u, o), n in c.most_common())
            why = f" ({how[v]})" if v in how else ""
            print(f"  {cls_name}{v} [{name}] ours->orig {pairs}; coloured #{order.get(v, '?')} of {len(order)}{why},"
                  f" degree {degree}")
            if (cls_name, v) in defs:
                at = f" (line {def_lines[(cls_name, v)]})" if (cls_name, v) in def_lines else ""
                print(f"      first set by: {defs[(cls_name, v)]}{at}")
            pick = cls["pick"].get(v)
            if pick:
                taken = pick.split(": taken", 1)[1]
                print(f"      when coloured, taken:{taken}")
        target = {v: cnt.most_common(1)[0][0] for (pc, v), cnt in votes.items() if pc == cls_name}
        named = [(v, n) for kind, pc, v, n in numbers if kind == "local" and pc == cls_name]
        named.sort(key=lambda vn: -vn[0])   # declaration order: the first declared has the highest number
        if named:
            print("  named locals, in declaration order (the first declared gets the highest number):")
            for v, n in named:
                rv = root(cls, v)
                ours = cls["pick"].get(rv, "").rsplit("-> ", 1)[-1].split(" ")[0] if rv in cls["pick"] else "-"
                orig = f"{cls_name}{target[rv]}" if rv in target else "?"
                where = f"#{order[rv]}" if rv in order else "-"
                mark = "" if ours == orig or orig == "?" else "   <- differs"
                print(f"    {cls_name}{v:<4} {n:<20} coloured {where:<5} {how.get(rv, ''):<40} ours {ours:<4}"
                      f" original {orig}{mark}")
        if "--no-solve" not in flags:
            verdict = solve_declarations(cls_name, cls, replays.get(cls_name, []), named, target, structure,
                                         "--exhaustive" in flags, source_blocks(unit, fn, named))
            if verdict == "none":
                solve_creation_order(cls_name, cls, replays[cls_name][0], target, numbers, defs, def_lines)
    if fixed:
        print("\nregisters that differ on fixed (non-virtual) registers or instructions made after colouring:")
        print("  " + ", ".join(f"{c}{u}->{c}{o} x{n}" for (c, u, o), n in fixed.most_common(12)))

    for cls_name in ("r", "f"):
        cls = info.get(cls_name)
        if not cls:
            continue
        kept = [l for l in cls["copies"] if "kept" in l and not re.search(r"<- [rf]\d+ \(roots [rf]([0-9]|[12]\d|3[01]),", l)
                and not re.search(r"copy \S+  [rf]([0-9]|[12]\d|3[01]) <-", l)]
        if kept:
            print(f"\ncopies between virtual {cls_name} registers that stay as {'mr' if cls_name == 'r' else 'fmr'}:")
            for l in kept:
                v = [int(x) for x in re.findall(r"[rf](\d+)", l.split("(roots")[0])]
                names = [cls["graph"].get(root(cls, x), ("?",))[0] for x in v]
                print(f"  {l}   [{' <- '.join(names)}]")

    frame = [b for t, b in sections if t == "FRAME"]
    if frame:
        size_o = frame_size(orig_i)
        size_u = frame_size(ours_i)
        print(f"\nframe: ours 0x{size_u:X}, original 0x{size_o:X}" + ("" if size_o == size_u else
                                                                      f" ({size_u - size_o:+d})"))
        print("\n".join(frame[-1].strip("\n").splitlines()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
