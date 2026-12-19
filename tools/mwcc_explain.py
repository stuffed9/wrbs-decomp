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
- then force: whether reordering the nodes that claim callee-saved registers gives the original's (EXACT: only the
  colouring order is wrong, look for a renumbering), and the graph edits that give fewer wrong registers on their
  own: a merged copy's value dropped, a degree one higher or lower, an edge removed; and the annealing search, which
  renumbers the values that matter together with those edits and gives the smallest changes that give every register,
  each with its --replay (from mwcc-tools' trace.force and trace.search, see mwcc_colouring.py),
- with several colouring rounds (the compiler spilled), all of this for the last round, whose replay is exact too:
  the searches keep a candidate only if every earlier round, renumbered or edited the same way, spills the same
  values (mwcc_colouring.spill_change), and say how many they left out; a spill temporary's wrong register is
  labelled with the value it stands for,
- the register copies (mr/fmr) that the compiler kept, and why it couldn't merge them,
- the frame: our size against the original's, and each stack slot with its owner and offset.

An unnamed object (@1334) is labelled with what made it: an inlined function's parameter, local or result, a later web
of a variable, an IR common subexpression or lowering temp, a loop unrolling or strength reduction temp, or a spill
slot (the report's OBJECT ORIGINS section lists them; the frame lines carry the label too).

The full report (statement trees before and after the IR optimizer, the IR optimizer's messages, the instruction
listing after every pass, the interference graphs) is written next to it; --section prints one part of it.

With --diff it prints instead the asm diff against the original, each of our instructions labelled with the source line
of the statement that generated it, for structural differences: which statement to rewrite.

usage: mwcc_explain.py <unit> <function> [--ir N] [--section NAME | --sections | --blocks | --count A B]
                       [--no-solve] [--exhaustive]
                       [--edits K,...] [--anneal N] [--seed S] [--replay EDITS | --degree-search | --bands [N]]
       mwcc_explain.py <unit> <function> --diff [N] [--frame]
       mwcc_explain.py <unit> <function> --against-version V --src FILE [any of the options above]
       mwcc_explain.py --build | --verify
  --version V   explain the unit as built for V (GWRJ01, GWRP01, WR0925KUS) against that build's asm; configure.py
                --version V first, as for func_diff.py
  --diff [N]    the annotated diff, with N lines of context (default 2), registers, symbols and r1 offsets masked;
                then the differing instructions counted by source line. A bare address in the original pairs with our
                symbol at that address, and branches compare by where they go, not by label number
  --frame       with --diff, keep the r1 offsets (a wrong stack local passed to a call hides behind them)
  --against-version V  compare with the function's copy in another build (GWRJ01, GWRP01, WR0925KUS) instead of
                the US asm, compiling --src FILE: the function as that build had it, spliced into src/<unit>.c as
                version_diff.py --against does (a file with an #include is a whole unit). Both sides are then
                objdump text with version_diff.py's masks (offsets, branch targets, the sda21 base register), so
                --diff loses symbols and offsets, and the frame is compared from the stwu words
  --ir N        0: no IR; 1 (default): IR optimizer messages and statement trees; 2: also the IR after every pass
  --section S   print the report sections whose title contains S (e.g. "REGISTER COLORING", "STATEMENTS", "FRAME")
  --sections    list the report's sections
  --blocks      the basic blocks: why code generation started each one (a call, a branch, a label, a statement once
                a block holds over 100 instructions), and why the merge passes joined or kept apart each pair of
                neighbours; then the source lines where our code differs. The scheduler, the value numbering and the
                register allocator work block by block, so a block boundary in another place changes their choices
  --count A B   the instructions generated (before any removal) from line A to before line B, how many of them the
                final code keeps, and the blocks that start in between. A and B are line numbers or a text on a line
                of the function (B is looked for after A). Code generation starts a block at a statement once the
                current one holds over 100 generated instructions, so this tells where a long block is cut
  --no-solve    skip the declaration order, force, creation order, graph edit and annealing searches
  --exhaustive  try every order up to 10! (default 9!, about 13 s); above that the search moves one declaration at
                a time from the current order (a beam search), which can miss an answer
  --edits K,... the graph edit kinds tried (default drop,degree,unlink; also neighbours, link)
  --anneal N    the annealing search's iterations (default 20000, 0 skips it; up to about 15 s on a large function)
  --seed S      its random seed (default 1): another seed can find other solutions
  --replay E    instead of the searches, replay the colouring with these graph edits and print the registers they
                change: "move r97 after r33; order r40 r35 r36; drop r245; degree r35 1; neighbours r35 1;
                unlink r40 r41; link r40 r41" (numbers as the summary gives them)
  --bands [N]   instead of the searches, the band search (mwcc_colouring.band_search): renumberings that keep each
                value in its band (parameters, named locals, @ objects, codegen temps), up to N replays per stage
                (default 20000)
  --degree-search  instead of the searches, look for values that leave the simplifier in another scan: adds, one
                at a time and greedily (pairs when no single one helps), the degree edits that put a node in the first
                simplify scan (fewer neighbours: a shorter live range, so coloured later) or keep it to a later one
                (many more: coloured early, a weaker hint, like a renumbering), and prints the best set with its --replay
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

# MWCC_EXPLAIN_DIR: another build of the compiler to run (one of the fork under development), used as it is.
EXE_DIR = os.environ.get("MWCC_EXPLAIN_DIR") or os.path.join("build", "tools", "mwcc_explain")
EXE = os.path.join(EXE_DIR, "mwcceppc.exe")
STOCK = os.path.join("build", "compilers", "GC", "1.2.5")
FORK = os.path.join("..", "refs", "mwcc-stuffed9")
OUT = os.path.join(BUILD, "explain")
REG = re.compile(r"(?<![\w.])([rf])(\d{1,3})\b")
SYMBOL = re.compile(r'("[^"]*"|\.\.\.[\w.]+|[\w.$]+)@(ha|l|sda21)')


def wsl_path(path):
    path = os.path.abspath(path).replace("\\", "/")
    return f"/mnt/{path[0].lower()}{path[2:]}"


def ensure_compiler():
    """In a worktree, take the main tree's compiler when ours is missing or differs (a newer build); exit if none."""
    main_exe = os.path.join("..", "wrbs-decomp", EXE)
    if (not os.environ.get("MWCC_EXPLAIN_DIR") and os.path.exists(main_exe) and not os.path.samefile(".", os.path.join("..", "wrbs-decomp"))
            and not (os.path.exists(EXE) and filecmp.cmp(EXE, main_exe, shallow=False))):
        shutil.copytree(os.path.dirname(main_exe), EXE_DIR, dirs_exist_ok=True)
        print(f"(copied the explain compiler from {os.path.dirname(main_exe)})")
    if not os.path.exists(EXE):
        sys.exit(f"{EXE} not found: run `mwcc_explain.py --build` once in this tree")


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
    target = os.path.join(BUILD, "src", unit + ".o").replace("/", "\\")
    for block in re.split(r"\n(?=build )", text):
        m = re.match(r"build (\S+\.o):\s+(mwcc\w*)\s+(\S+)", block)
        if m and m.group(1).replace("/", "\\") == target:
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


def object_origins(sections):
    """{@name: what made it} from the OBJECT ORIGINS section: an inlined function's variable, an optimizer temp."""
    origins = {}
    for title, body in sections:
        if title == "OBJECT ORIGINS":
            for line in body.splitlines():
                name, _, what = line.strip().partition(" ")
                if name.startswith("@") and what:
                    origins[name] = what
    return origins


def labelled(name, origins):
    return f"{name} = {origins[name]}" if name in origins else name


def listing(body):
    """Instructions of a PCODE section: (id, mnemonic, operand text)."""
    out = []
    for line in body.splitlines():
        m = re.match(r"    ([0-9A-F]{8})  (\S+)\s*(.*)$", line)
        if m:
            out.append((m.group(1), m.group(2), m.group(3).split(";")[0].strip()))
    return out


def emitted(body):
    """listing() of the final PCODE section without the branches (B, BT, BF) to a block that the code falls through
    to anyway, the next one or one after only empty blocks, which the object writer leaves out."""
    out = []
    layout = []   # block numbers in layout order
    for line in body.splitlines():
        b = re.match(r"B(\d+): ", line)
        if b:
            layout.append(int(b.group(1)))
            continue
        m = re.match(r"    ([0-9A-F]{8})  (\S+)\s*(.*)$", line)
        if m and layout:
            out.append((m.group(1), m.group(2), m.group(3).split(";")[0].strip(), len(layout) - 1))
    filled = {pos for _, _, _, pos in out}
    # A block that is only `B Bx`: a branch to it goes to Bx (the writer follows the chain).
    by_pos = collections.defaultdict(list)
    for iid, mnem, ops, pos in out:
        by_pos[pos].append((mnem, ops))
    jump = {layout[p]: int(ins[0][1][1:]) for p, ins in by_pos.items()
            if len(ins) == 1 and ins[0][0] == "B" and re.fullmatch(r"B\d+", ins[0][1])}
    keep = []
    for i, (iid, mnem, ops, pos) in enumerate(out):
        t = re.search(r"(?:^|,)B(\d+)$", ops)
        if mnem in ("B", "BT", "BF") and t and (i + 1 == len(out) or out[i + 1][3] != pos):
            fall = []   # the blocks that the end of this one falls through to
            for p in range(pos + 1, len(layout)):
                fall.append(layout[p])
                if p in filled:
                    break
            target, seen = int(t.group(1)), set()
            while target not in fall and target in jump and target not in seen:
                seen.add(target)
                target = jump[target]
            if target in fall:
                continue
        keep.append((iid, mnem, ops))
    return keep


def regs(text):
    return [(m.group(1), int(m.group(2))) for m in REG.finditer(text)]


def mask(line):
    return REG.sub(lambda m: m.group(1), SYMBOL.sub(r"S@\2", line))


def mask_frame(line):
    """mask() with the offsets from r1 and the frame size in the epilogue hidden too: frame differences."""
    line = re.sub(r"^addi r1, r1, (?:0x[0-9a-fA-F]+|\d+)$", "addi r1, r1, N", line)
    return mask(re.sub(r"-?(?:0x[0-9a-fA-F]+|\d+)\(r1\)", "N(r1)", line))


def disasm(obj, fn):
    s = obj + ".s"   # per unit: runs on other units in parallel (explain_sweep.py) must not share it
    r = subprocess.run([os.path.abspath(os.path.join("build", "tools", "dtk.exe")), "elf", "disasm", obj, s],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"dtk failed: {r.stdout}{r.stderr}")
    return read_function(s, fn)


def against_source(unit, fn, src, cflags, path, version):
    """(source path, cflags) for --against-version: FILE's function spliced into the unit, written under OUT
    with the unit's file name (so the object keeps its name), and the unit's directories put first in the
    include path, where -cwd source would look."""
    import version_diff as vd
    with open(src, encoding="utf-8") as f:
        unit_text = f.read()
    with open(path, encoding="utf-8") as f:
        text = vd.splice(unit_text, f.read(), fn)
    out = os.path.join(OUT, "against", version, os.path.basename(src))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return out, f"-i {os.path.dirname(src) or '.'} -i src " + vd.version_cflags(cflags, version, unit)


def orig_and_ours(unit, fn, ours_obj, version):
    """The original's lines of fn and ours, and (with a version) the two frame sizes from the stwu words.
    Against another build both sides are version_diff.py's word_lines, so that they pair on the same text."""
    if not version:
        return read_function(os.path.join(BUILD, "asm", unit + ".s"), fn), disasm(ours_obj, fn), None
    import version_diff as vd
    words = vd.copy_of(fn, version)[1]
    mine = vd.elf_function(ours_obj, fn) or []
    return vd.word_lines(words), vd.word_lines(mine), tuple(int(s, 0) if s != "none" else 0 for s in (vd.stwu(words), vd.stwu(mine)))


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


def last_round_registers(sections, pre, replays):
    """pre ({instruction: [(class, register)]} before colouring) with the registers of each class that spilled
    numbered as its last round has them (from its INTERFERENCE INPUT section): the spill code put a spill temporary
    in place of a spilled value in the instructions that use it, and added loads and stores that pre lacks.
    Returns (the new map, {spill load or store: (class, its registers of that class)}, {(class, spill temporary):
    the spilled value it stands for})."""
    out = {i: list(r) for i, r in pre.items()}
    added = {}
    temp_of = {}
    for cls, gs in replays.items():
        if len(gs) < 2:
            continue
        body = [b for t, b in sections if t.startswith(f"INTERFERENCE INPUT {cls}:")][-1]
        for m in re.finditer(r"^  ([0-9A-F]{8}) m\d s-?\d+ ops:([^x\n]*)", body, re.M):
            nums = [int(x.split(":")[0]) for x in m.group(2).split()]
            old = out.get(m.group(1))
            if old is None:
                added[m.group(1)] = (cls, nums)
                continue
            mine = [k for k, (c, _) in enumerate(old) if c == cls]
            if len(mine) != len(nums):
                continue
            for k, n in zip(mine, nums):
                if old[k][1] != n and n >= gs[0].count:
                    temp_of[(cls, n)] = old[k][1]
                old[k] = (cls, n)
    return out, added, temp_of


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


def source_blocks(unit, fn, named, path=None):
    """Group the named locals (vreg, name), highest number first, by the block that declares them in src/<unit>.c.
    Returns a list of groups (lists of vregs) or None when the declarations can't be matched to the locals."""
    path = path or os.path.join("src", unit + ".c")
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


def spill_filter(graphs, cands, change, what, cap=20000):
    """The candidates that keep every earlier colouring round's spill set (all of them when the class didn't spill);
    says how many were left out and why the first one was. change(candidate): spill_change's ren or edits."""
    if len(graphs) < 2:
        return list(cands)
    kept, why = [], None
    for c in cands[:cap]:
        w = mwcc_colouring.spill_change(graphs, **change(c))
        if w is None:
            kept.append(c)
        elif why is None:
            why = w
    if why and what:
        n = min(len(cands), cap) - len(kept)
        print(f"    left out: {n} {what} in round {len(graphs)}, which the earlier rounds don't allow (the first:"
              f" {why})")
    return kept


def solve_declarations(cls_name, cls, graphs, named, target, structure, exhaustive, groups=None):
    """Search the declaration orders of the named locals of one class with the colouring replay (mwcc_colouring).
    With several colouring rounds it searches the last, and keeps the orders that leave the earlier rounds' spill
    sets as they are."""
    print(f"\n  declaration order search ({cls_name}):")
    if not graphs:
        print("    skipped: the report has no spill costs: the explain compiler predates the search, run"
              " `mwcc_explain.py --build`")
        return None
    g = graphs[-1]
    bad = mwcc_colouring.check_rounds(graphs)
    if bad:
        print(f"    skipped: {bad}")
        return None
    if len(graphs) > 1:
        print(f"    the compiler spilled: the replay reproduces all {len(graphs)} colouring rounds; this searches the"
              " last, and keeps an order only if every earlier round spills the same values with it")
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
    numbers = sorted(res["current_order"], reverse=True)

    def renamed(o):
        return {"ren": mwcc_colouring.renaming(numbers, o)}

    m = spill_filter(graphs, res["matches"], renamed, "orders that give every register")
    if m:
        print(f"    {len(m)} orders give every register; the closest to the current one moves {moved(m[0])}:")
        print(f"      {show(m[0])}")
        cons = mwcc_colouring.common_constraints(m)
        if cons and len(m) > 1 and res["exhaustive"]:
            text = ", ".join(f"{names[a]} before {names[b]}" for a, b in cons[:16])
            more = f" (+{len(cons) - 16})" if len(cons) > 16 else ""
            print(f"    every one of them declares {text}{more}")
        print("    compile it to check: the prediction assumes nothing before colouring depends on the order")
        return "fixed"
    if not res["best"]:     # every order that gives every register changes a spill set
        print("    so no order that keeps the spill sets is known to give every register")
        return "none"
    best = res["best"][0]
    assign, _, _ = mwcc_colouring.simulate(g, mwcc_colouring.renaming(numbers, best))
    left = [v for v, r in target.items() if assign.get(v) != r]
    print(f"    no order gives every register: the best get {res['best_score']} of {res['total']}, e.g. (moves"
          f" {moved(best)}):")
    print(f"      {show(best)}")
    why = mwcc_colouring.spill_change(graphs, renamed(best)["ren"])
    if why:
        print(f"    (but {why})")
    lst = ", ".join(f"{cls_name}{v} [{cls['graph'].get(v, ('?',))[0]}] {cls_name}{assign.get(v)}->"
                    f"{cls_name}{target[v]}" for v in left[:8])
    print(f"    still wrong with it: {lst}{' ...' if len(left) > 8 else ''}")
    if blocks > 1:
        free = mwcc_colouring.solve(g, named, target, max_exhaustive=limit)
        fm = spill_filter(graphs, free["matches"], renamed, None)
        if fm:
            o = fm[0]
            print(f"    across blocks, {len(fm)} orders would give every register, e.g. (moves {moved(o)}):")
            print(f"      {show(o)}")
            print("    a local would need a number among another block's: declared in that block, if its uses allow,"
                  " or a variable the compiler numbers there")
            return "none"
    print("    so the declaration order alone doesn't explain these registers: look at what is live beside them")
    return "none"


def describe(cls_name, g, x, defs, def_lines):
    """A vreg with its object, the instruction that first sets it and that instruction's line."""
    if x in g.nodes:
        name = g.nodes[x][0]
    elif x in g.phys:
        name = f"coalesced into {cls_name}{g.phys[x]}"
    else:
        name = "?"
    what = defs.get((cls_name, x))
    at = f" line {def_lines[(cls_name, x)]}" if (cls_name, x) in def_lines else ""
    return f"{cls_name}{x} [{name}]" + (f" `{what}`{at}" if what else "")


def solve_force(cls_name, g, target):
    """mwcc-tools' trace.force: whether reordering the nodes that claim callee-saved registers gives the target."""
    target = {v: r for v, r in target.items() if v in g.nodes}
    if not any(r >= mwcc_colouring.FLOOR for r in target.values()):
        return None
    exact, wrong, _ = mwcc_colouring.force(g, target)
    print(f"\n  force ({cls_name}): the nodes that hold callee-saved registers in the original put in the colouring"
          " order by those registers, highest first:")
    if exact:
        print("    EXACT: the graph can give every register, only the colouring order is wrong: look for a"
              " renumbering (a declaration or creation order) or a degree that changes a node's simplify pass")
    else:
        saved = [v for v in wrong if target[v] >= mwcc_colouring.FLOOR]
        lst = ", ".join(f"{cls_name}{v}" for v in wrong[:8]) + (" ..." if len(wrong) > 8 else "")
        now = len(mwcc_colouring.wrong_with(g, target) or ())
        print(f"    not exact: {len(wrong)} of the {now} wrong now stay wrong ({lst}; {len(saved)} of them callee-saved"
              " in the original):"
              " neither forced order gives the registers. A renumbering still can, as force reorders only the"
              " callee-saved nodes: on renumbered copies of the compiler's own colours, it missed three in four."
              " Else the graph itself differs (a value that lives longer or shorter, or is or isn't a value of its"
              " own)")
        if not saved:
            print("    every callee-saved register comes right: only volatile ones are left, which the claims don't"
                  " decide")
    return exact


EDIT_HINTS = {
    "drop": "the original has no such value: the copy the compiler merged it through isn't there (an expression"
            " written where it is used, or `x ? 1 : 0` where we compute `x != 0`)",
    "degree+": "one more neighbour: another value live beside it (a value of its own, or a use later)",
    "degree-": "one neighbour fewer: a value beside it gone, or set after it ends (a definition split or later)",
    "neighbours": "it lives longer: its last use later (a statement after it moved before it)",
    "unlink": "these two not live at the same time: one's last use before the other is set (statement order, or a"
              " value read again instead of kept)",
    "link": "these two live at the same time: one used later, or the other set earlier",
}


def solve_graph_edits(cls_name, graphs, target, defs, def_lines, kinds):
    """mwcc-tools' single graph edits (trace.search's first step): each one tried alone on the replay."""
    g = graphs[-1]
    target = {v: r for v, r in target.items() if v in g.nodes}
    base = mwcc_colouring.wrong_with(g, target)
    if not base:
        return
    found = mwcc_colouring.edit_search(g, target, kinds)
    tried = len(mwcc_colouring.candidate_edits(g, target, kinds))
    print(f"\n  graph edits ({cls_name}, {', '.join(kinds)}): {tried} tried alone, {len(found)} leave fewer than the"
          f" {len(base)} wrong now")
    if not found:
        more = [k for k in mwcc_colouring.KINDS if k not in kinds]
        if more:
            print(f"    --edits {','.join(mwcc_colouring.KINDS)} also tries {', '.join(more)}")
        return
    found = spill_filter(graphs, found, lambda ew: {"edits": [ew[0]]}, "of these edits")
    if not found:
        return
    exact = [ew for ew in found if not ew[1]]
    shown = exact[:6] if exact else found[:6]
    if exact:
        print(f"    {len(exact)} give every register on their own:")
    for e, w in shown:
        key = e[0] + ("+" if e[0] == "degree" and e[2] > 0 else "-" if e[0] == "degree" else "")
        left = "every register" if not w else f"{len(w)} wrong"
        print(f"    {mwcc_colouring.show_edit(e, cls_name)}: {left}")
        for x in e[1:]:
            if isinstance(x, int) and x >= 32:
                print(f"      {describe(cls_name, g, x, defs, def_lines)}")
        print(f"      {EDIT_HINTS[key]}")
    print("    a hypothesis about the graph, not about the source: check it with --replay, then find a rewrite that"
          " does it and compile it")


def solve_degrees(cls_name, graphs, target, defs, def_lines):
    """Which values the original's simplifier removes in another scan (found on LoadMenuSprite, where four values
    needed the first scan together): greedy degree edits, several nodes at once, on the last colouring round."""
    g = graphs[-1]
    target = {v: r for v, r in target.items() if v in g.nodes}
    base = mwcc_colouring.wrong_with(g, target)
    if not base:
        return
    K = g.colours
    _, _, how = mwcc_colouring.simulate(g, explain=True)
    cands = []
    for v, (name, d, cost, nb) in g.nodes.items():
        if v < 32:
            continue
        if d >= K:
            cands.append(("degree", v, -(d - K + 1)))   # leaves in the first scan
        cands.append(("degree", v, K + 8))               # kept to a later scan: coloured early

    def wrong(edits):
        try:
            w = mwcc_colouring.wrong_with(g, target, edits)
        except (ValueError, IndexError, KeyError):
            return None
        if w is None or mwcc_colouring.spill_change(graphs, edits=edits):
            return None
        return len(w)

    chosen = []
    cur = len(base)
    print(f"\n  degree search ({cls_name}): {len(base)} wrong, {K} colours, {len(cands)} candidate edits")
    while cur:
        used = {c[1] for c in chosen}
        best = None
        for e in cands:
            if e[1] in used:
                continue
            w = wrong(chosen + [e])
            if w is not None and w < cur and (best is None or w < best[0]):
                best = (w, e)
        if best is None:
            # no single edit helps: pairs of first-scan edits (LoadMenuSprite needed several together)
            drops = [e for e in cands if e[2] < 0 and e[1] not in used]
            for i in range(len(drops)):
                for j in range(i + 1, len(drops)):
                    w = wrong(chosen + [drops[i], drops[j]])
                    if w is not None and w < cur and (best is None or w < best[0]):
                        best = (w, drops[i], drops[j])
        if best is None:
            break
        cur = best[0]
        for e in best[1:]:
            chosen.append(e)
            what = "first scan" if e[2] < 0 else "coloured early"
            print(f"    {mwcc_colouring.show_edit(e, cls_name)} ({what}, degree {g.nodes[e[1]][1]},"
                  f" {how.get(e[1], '?')})")
            print(f"      {describe(cls_name, g, e[1], defs, def_lines)}")
        print(f"      -> {cur} wrong")
    if not chosen:
        print("    no degree edit leaves fewer registers wrong")
        return
    print(f"    {len(base)} -> {cur} wrong; --replay \"{'; '.join(mwcc_colouring.show_edit(e, cls_name) for e in chosen)}\"")
    print("    a hypothesis about the graph: a first-scan edit says the value is live beside fewer values in the"
          " original; find a rewrite that does it and compile it")


def solve_anneal(cls_name, graphs, target, numbers, defs, def_lines, kinds, iterations, seed):
    """mwcc-tools' trace.search: a renumbering and graph edits together, by simulated annealing. The parameters keep
    their numbers: the source can't create them at another time; nor can the spill temporaries of a class that
    spilled."""
    import time
    g = graphs[-1]
    target = {v: r for v, r in target.items() if v in g.nodes}
    params = {v for kind, c, v, n in numbers if kind == "param" and c == cls_name}
    if len(graphs) > 1:
        params |= set(range(graphs[0].count, g.count))
    t0 = time.time()
    try:
        res = mwcc_colouring.anneal_search(g, target, kinds, iterations=iterations, seed=seed, fixed=params)
    except ValueError as e:
        print(f"\n  annealing search ({cls_name}): skipped, {e}")
        return
    if not res["base"]:
        return
    names = {v: g.nodes[v][0] for v in g.nodes}

    def short(v):
        return f"{cls_name}{v} [{names.get(v, '?')}]"

    print(f"\n  annealing search ({cls_name}): {len(res['nodes'])} values renumbered together with graph edits"
          f" ({', '.join(kinds)}), {iterations} iterations, seed {seed}, {time.time() - t0:.0f} s:")

    def show(edits):
        moves = [e for e in edits if e[0] == "move"]
        other = [e for e in edits if e[0] != "move"]
        for _, v, side, w in moves:
            print(f"      {describe(cls_name, g, v, defs, def_lines)}")
            print(f"        numbered just {side} {short(w)}")
        for e in other:
            key = e[0] + ("+" if e[0] == "degree" and e[2] > 0 else "-" if e[0] == "degree" else "")
            print(f"      {mwcc_colouring.show_edit(e, cls_name)}: {EDIT_HINTS[key]}")
        print(f"      --replay \"{'; '.join(mwcc_colouring.show_edit(e, cls_name) for e in edits)}\"")

    exact = spill_filter(graphs, res["exact"], lambda ce: {"edits": ce[1]}, "of the solutions")
    if res["exact"] and not exact:
        print("    so none is a prediction here")
    elif exact:
        res["exact"] = exact
        print(f"    {len(res['exact'])} give every register; the smallest change first:")
        for k, (cost, edits) in enumerate(res["exact"][:3], 1):
            moves = sum(1 for e in edits if e[0] == "move")
            print(f"    {k}. {moves} value{'s' if moves != 1 else ''} numbered elsewhere,"
                  f" {len(edits) - moves} graph edit{'s' if len(edits) - moves != 1 else ''}:")
            show(edits)
        print("    a value numbered elsewhere: a named local declared there, or a temp created there (see the"
              " creation order search); a hypothesis about the graph, not a prediction: find the rewrite and compile it")
    else:
        wrong, edits = res["best"]
        print(f"    none gives every register: the best leaves {wrong} of the {res['base']} wrong"
              + (":" if edits else " (no change)"))
        if edits:
            show(edits)
            why = mwcc_colouring.spill_change(graphs, edits=edits)
            if why:
                print(f"      (but {why})")
        print("    try another --seed, more --anneal iterations, or --edits with neighbours,link")


BANDS_DEFAULT = 20000


def solve_bands(cls_name, graphs, target, numbers, defs, def_lines, samples, seed):
    """Renumberings that keep each value in its band (mwcc_colouring.band_search, after Kero's band_search.py)."""
    import time
    g = graphs[-1]
    target = {v: r for v, r in target.items() if v in g.nodes}
    first = graphs[0].count if len(graphs) > 1 else None
    band_list = mwcc_colouring.bands(g, numbers, first)
    t0 = time.time()
    res = mwcc_colouring.band_search(g, target, band_list, samples=samples, seed=seed)
    if res["base"] is None:
        print(f"\n  band search ({cls_name}): skipped, the replay spills without edits")
        return
    if not res["base"]:
        return
    print(f"\n  band search ({cls_name}): bands " + ", ".join(
        f"{kind} {cls_name}{m[0]}-{cls_name}{m[-1]}" for kind, m in band_list) + f"; {time.time() - t0:.0f} s")
    print("    values renumbered: " + ", ".join(
        f"{kind} " + " ".join(f"{cls_name}{v}" for v in movers) for kind, _, movers in res["bands"]))
    for name, tried, space, best in res["stages"]:
        what = "among their own numbers" if name == "own" else "anywhere in their band"
        try:
            size = f"{space:.3g}"
        except OverflowError:  # a space past the float range
            size = f"about 1e{len(str(space)) - 1}"
        how = ("every one" if tried >= space else f"{tried} replays annealed, of {size}" if name == "anneal"
               else f"{tried} sampled of {size}")
        print(f"    {what}: {how}, best {best} of {res['base']} wrong")

    def show(edits):
        for e in edits:
            print(f"      {describe(cls_name, g, e[1], defs, def_lines)}")
            print(f"        numbered just {e[2]} {describe(cls_name, g, e[3], defs, def_lines)}")
        print(f"      --replay \"{'; '.join(mwcc_colouring.show_edit(e, cls_name) for e in edits)}\"")

    exact = spill_filter(graphs, res["exact"], lambda x: {"edits": x[2]}, "of the band orders")
    if exact:
        print(f"    {len(exact)} give every register; the fewest values moved first:")
        for k, (moved, disp, edits) in enumerate(exact[:3], 1):
            print(f"    {k}. {moved} value{'s' if moved != 1 else ''} moved within {'its' if moved == 1 else 'their'}"
                  f" band{'s' if moved != 1 else ''} (displacement {disp}):")
            show(edits)
        print("    a renumbering that keeps each value's kind: a declaration order, a temp created at another time"
              " (an expression or statement moved), or a codegen temp emitted elsewhere; compile it to check")
        return
    if res["exact"]:
        print("    so none is a prediction here")
    elif res["best"]:
        w, edits = res["best"]
        print(f"    none gives every register: the best leaves {w} of {res['base']} wrong" + (":" if edits else ""))
        if edits:
            show(edits)
    links = spill_filter(graphs, res["links"], lambda x: {"edits": x}, "of the link sets")
    if links:
        print("    so values of the same kinds can't do it (up to the sampling); these link sets give every register"
              " (the wrong values each live beside the same values: one of those lives longer, or another value"
              " lives beside them):")
        for edits in links[:3]:
            print(f"      --replay \"{'; '.join(mwcc_colouring.show_edit(e, cls_name) for e in edits)}\"")
    else:
        print(f"    and no link set of up to 3 values fixes it: the graph differs in another way, or a value has"
              " another kind (a named local where the original has an expression, or the reverse)")


def replay_edits(cls_name, graphs, target, edits, defs, def_lines):
    """mwcc-tools' trace.replay: the registers that the edits change, and how many stay wrong. With several colouring
    rounds it replays the last, after checking that the edits leave the earlier rounds' spill sets as they are."""
    g = graphs[-1]
    target = {v: r for v, r in target.items() if v in g.nodes}
    print(f"\n  replay ({cls_name}): {'; '.join(mwcc_colouring.show_edit(e, cls_name) for e in edits)}")
    try:
        before = mwcc_colouring.simulate(g)[0]
        after = mwcc_colouring.simulate(g, edits=edits)[0]
    except (ValueError, IndexError, KeyError) as e:
        print(f"    can't apply: {e}")
        return
    spilled = [v for v, c in after.items() if c is None and v in g.nodes]
    if spilled:
        print(f"    a node spills ({cls_name}{spilled[0]}): the replay can't predict that")
        return
    why = mwcc_colouring.spill_change(graphs, edits=edits)
    if why:
        print(f"    no prediction: {why}")
        return
    if len(graphs) > 1:
        print(f"    (round {len(graphs)} of {len(graphs)}; the earlier rounds spill the same values with these edits)")
    dropped = {e[1] for e in edits if e[0] == "drop"}
    w0 = [v for v, r in target.items() if before.get(v) != r]
    w1 = [v for v, r in target.items() if v not in dropped and after.get(v) != r]
    print(f"    wrong: {len(w0)} -> {len(w1)}" + ("  (every register)" if not w1 else ""))
    for v in sorted(g.nodes, key=lambda v: (before.get(v) is None, before.get(v) or 0)):
        if v >= 32 and before.get(v) != after.get(v):
            want = f", original {cls_name}{target[v]}" if v in target else ""
            mark = "  right" if v in target and after.get(v) == target[v] else \
                "  wrong" if v in target and before.get(v) == target[v] else ""
            print(f"    {describe(cls_name, g, v, defs, def_lines)}: {cls_name}{before.get(v)} -> "
                  f"{cls_name}{after.get(v)}{want}{mark}")


def solve_creation_order(cls_name, cls, graphs, target, numbers, defs, def_lines):
    """When no declaration order works: which single value, numbered elsewhere, gives every register. With several
    colouring rounds, on the last, keeping the places where the earlier rounds spill the same values."""
    g = graphs[-1]
    target = {v: r for v, r in target.items() if v in g.nodes}
    base = mwcc_colouring.simulate(g)[0]
    wrong = [v for v, r in target.items() if base.get(v) != r]
    if not wrong:
        return
    params = {v for kind, c, v, n in numbers if kind == "param" and c == cls_name}
    local_nums = sorted(v for kind, c, v, n in numbers if kind == "local" and c == cls_name)
    last_local = local_nums[-1] if local_nums else max(params | {31})
    temps = set(range(graphs[0].count, g.count)) if len(graphs) > 1 else set()   # numbered by the spill code
    print(f"\n  creation order search ({cls_name}): one value numbered elsewhere, as if the original created it at"
          " another time:")
    # Bound the run time on long functions: the values coloured first matter most, and they are tried first.
    order = {v: i for i, v in enumerate(mwcc_colouring.simulate(g)[1])}
    wrong = sorted((v for v in wrong if v not in params | temps), key=lambda v: order.get(v, 1 << 30))
    if not wrong and temps and len(g.nodes) > 120:
        print("    skipped: every wrong value is a parameter or a spill temporary, which the source can't create at"
              " another time (the annealing search moves the values around them)")
        return
    if len(wrong) * len(g.nodes) > 6000:
        keep = max(1, 6000 // max(1, len(g.nodes)))
        print(f"    ({len(wrong)} values are wrong: trying the {keep} coloured first)")
        wrong = wrong[:keep]
    res = mwcc_colouring.creation_search(g, target, wrong)
    if not any(valid for valid, _, _ in res.values()) and len(g.nodes) <= 120:
        rest = [v for v in g.nodes if v >= 32 and v not in params | temps and v not in res]
        res.update(mwcc_colouring.creation_search(g, target, rest))
    if temps:
        lost = 0
        why = None
        for v, (valid, best, best_k) in res.items():
            kept = []
            for k in valid:
                w = mwcc_colouring.spill_change(graphs, mwcc_colouring.move_renaming(g.count, v, k))
                if w is None:
                    kept.append(k)
                else:
                    why = why or w
            lost += bool(valid) and not kept
            res[v] = (kept, best, best_k)
        if lost:
            print(f"    left out: {lost} value{'s' if lost > 1 else ''} that would give every register in round"
                  f" {len(graphs)} only where the earlier rounds don't allow it (the first: {why})")

    def name(x):
        return g.nodes[x][0] if x in g.nodes else "?"

    def desc(x):
        return describe(cls_name, g, x, defs, def_lines)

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
        pairs = sorted({tuple(sorted((a, b))) for a, bs in swaps.items() for b in bs if b not in params | temps},
                       key=lambda ab: sum(1 for x in range(ab[0], ab[1]) if x in g.nodes))
        pairs = spill_filter(graphs, pairs, lambda ab: {"ren": {ab[0]: ab[1], ab[1]: ab[0]}}, "exchanges")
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


_ADDRESSES = None


def symbol_address(name):
    global _ADDRESSES
    if _ADDRESSES is None:
        _ADDRESSES = {}
        path = os.path.join("config", os.path.basename(BUILD), "symbols.txt")
        if os.path.exists(path):
            for m in re.finditer(r"^(\S+) = \.\w+:0x([0-9A-Fa-f]+);", open(path, encoding="utf-8").read(), re.M):
                _ADDRESSES[m.group(1)] = int(m.group(2), 16)
    return _ADDRESSES.get(name)


WILD = object()


def operands_value(line, resolve):
    """(mnemonic, operands) with registers masked and numbers as ints; with resolve, Sym@ha and Sym@l become the
    numbers of the symbol's address, and a local symbol (a string, a jump table, `...data.0`) the wildcard WILD.
    subi becomes addi. None when a global symbol isn't in symbols.txt."""
    mnem, _, ops = line.partition(" ")
    out = []
    for op in [o.strip() for o in ops.split(",")] if ops else []:
        m = re.fullmatch(r'("[^"]*"|[\w.$]+)@(ha|l|sda21)(\(\w+\))?', op)
        if m and resolve:
            if m.group(2) == "sda21":
                return None
            addr = symbol_address(m.group(1))
            if addr is None and re.match(r'"?@|\.\.\.', m.group(1)):
                out.append((WILD, REG.sub(lambda r: r.group(1), m.group(3) or "")))
                continue
            if addr is None:
                return None
            value = (addr + 0x8000) >> 16 if m.group(2) == "ha" else (addr & 0xFFFF) - ((addr & 0x8000) << 1)
            op = str(value) + (m.group(3) or "")
        m = re.fullmatch(r"(-?)(0x[0-9a-fA-F]+|\d+)(\(\w+\))?", op)
        if m:
            value = int(m.group(2), 0) * (-1 if m.group(1) else 1)
            if mnem == "lis":
                value &= 0xFFFF
            out.append((value, REG.sub(lambda r: r.group(1), m.group(3) or "")))
        else:
            out.append(REG.sub(lambda r: r.group(1), op))
    if mnem == "subi" and len(out) == 3 and isinstance(out[2], tuple) and out[2][0] is not WILD:
        mnem, out[2] = "addi", (-out[2][0], out[2][1])
    return mnem, out


def same_address(orig, ours):
    """The original's instruction has a bare number where ours has a symbol at that address (dtk found no
    relocation there in the original)."""
    if "@" not in ours:
        return False
    a, b = operands_value(orig, False), operands_value(ours, True)
    if a is None or b is None or a[0] != b[0] or len(a[1]) != len(b[1]):
        return False
    return all(x == y or (isinstance(x, tuple) and isinstance(y, tuple) and y[0] is WILD and x[1] == y[1])
               for x, y in zip(a[1], b[1]))


def label_targets(lines):
    """{label: index of the instruction after it} for a function's lines (read_function's, labels included)."""
    out = {}
    n = 0
    for line in lines:
        m = re.fullmatch(r"(L\d+):", line)
        if m:
            out[m.group(1)] = n
        else:
            n += 1
    return out


LABEL = re.compile(r"\bL\d+\b")


def pair(orig_i, ours_i, key=None, targets=None):
    """SequenceMatcher opcodes on the text with registers and symbols masked, with the lines of a one-for-one
    replacement that only differ by a symbol against its bare address counted as equal. With targets (the
    label_targets of the original's and our lines), label names are masked too, so that one extra label doesn't
    make every later branch differ, and a paired branch differs when it goes somewhere else than the original's."""
    key = key or mask
    if targets:
        base = key
        key = lambda l: LABEL.sub("L", base(l))  # noqa: E731
    sm = difflib.SequenceMatcher(None, [key(l) for l in orig_i], [key(l) for l in ours_i], autojunk=False)
    out = []

    def add(tag, a, b, c, d):
        if out and out[-1][0] == tag:
            out[-1] = (tag, out[-1][1], b, out[-1][3], d)
        else:
            out.append((tag, a, b, c, d))

    first = []
    for tag, a, b, c, d in sm.get_opcodes():
        if tag == "replace" and b - a == d - c:
            for k in range(b - a):
                first.append(("equal" if same_address(orig_i[a + k], ours_i[c + k]) else "replace", a + k, a + k + 1,
                              c + k, c + k + 1))
        else:
            first.append((tag, a, b, c, d))
    paired = {a + k: c + k for tag, a, b, c, d in first if tag == "equal" for k in range(b - a)}
    for tag, a, b, c, d in first:
        if tag != "equal" or not targets:
            add(tag, a, b, c, d)
            continue
        for k in range(b - a):
            lo, lu = LABEL.search(orig_i[a + k]), LABEL.search(ours_i[c + k])
            wrong = False
            if lo and lu:
                to, tu = targets[0].get(lo.group(0)), targets[1].get(lu.group(0))
                wrong = to in paired and paired[to] != tu
            add("replace" if wrong else "equal", a + k, a + k + 1, c + k, c + k + 1)
    return out


def grouped(opcodes, n):
    """difflib's get_grouped_opcodes for a list of opcodes."""
    codes = list(opcodes) or [("equal", 0, 1, 0, 1)]
    if codes[0][0] == "equal":
        tag, a, b, c, d = codes[0]
        codes[0] = tag, max(a, b - n), b, max(c, d - n), d
    if codes[-1][0] == "equal":
        tag, a, b, c, d = codes[-1]
        codes[-1] = tag, a, min(b, a + n), c, min(d, c + n)
    group = []
    for tag, a, b, c, d in codes:
        if tag == "equal" and b - a > n * 2:
            group.append((tag, a, min(b, a + n), c, min(d, c + n)))
            yield group
            group = []
            a, c = max(a, b - n), max(c, d - n)
        group.append((tag, a, b, c, d))
    if group and not (len(group) == 1 and group[0][0] == "equal"):
        yield group


def line_tags(sections):
    """The source line of every listed instruction: {id: (line, inherited)}.

    The compiler tags the instructions that a statement generated with its line (`;@N`). An instruction that a later
    pass made (spill code, a peephole rewrite, a copy) has no tag; it gets the line of its neighbour in the listing of
    the pass that made it, when it still sits where the pass put it: a store to the stack after the instruction that
    computed the value, anything else before the instruction that uses it. The entry code and the prologue and
    epilogue keep no line."""
    tags = {}
    for title, body in sections:
        if not title.startswith("PCODE"):
            continue
        blocks = []
        for line in body.splitlines():
            if re.match(r"B\d+: ", line):
                blocks.append([])
                continue
            m = re.match(r"    ([0-9A-F]{8})  (\S+)\s*(.*)$", line)
            if m and blocks:
                tag = re.search(r";@(\d+)$", line)
                blocks[-1].append((m.group(1), m.group(2), m.group(3).split(";")[0].strip(),
                                   int(tag.group(1)) if tag else None))
        new = []
        for block in blocks:
            for iid, mnem, ops, tag in block:
                if iid in tags:
                    continue
                if tag is not None:
                    tags[iid] = (tag, False)
                elif title == "PCODE INITIAL CODE" or "PROLOGUE" in title:
                    tags[iid] = (None, False)
                else:
                    new.append(iid)
        if not new:
            continue
        new = set(new)
        for block in blocks:
            for k, (iid, mnem, ops, _) in enumerate(block):
                if iid not in new:
                    continue
                before = [tags[b[0]][0] for b in reversed(block[:k]) if tags.get(b[0], (None,))[0] is not None]
                after = [tags[b[0]][0] for b in block[k + 1:] if tags.get(b[0], (None,))[0] is not None]
                store = mnem.startswith("ST") and "(r1)" in ops
                pick = (before + after) if store else (after + before)
                tags[iid] = (pick[0] if pick else None, True)
    return tags


def function_ranges(text):
    """(first line, last line, name) of every function definition in a C file."""
    clean = re.sub(r"/\*.*?\*/|//[^\n]*|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'",
                   lambda x: re.sub(r"[^\n]", " ", x.group(0)), text, flags=re.S)
    out = []
    for m in re.finditer(r"^[A-Za-z_][\w \t*]*\b(\w+)\s*\([^;{]*?\)\s*\{", clean, re.M):
        depth = 0
        for i in range(m.end() - 1, len(clean)):
            if clean[i] == "{":
                depth += 1
            elif clean[i] == "}":
                depth -= 1
                if depth == 0:
                    break
        out.append((clean.count("\n", 0, m.start()) + 1, clean.count("\n", 0, i) + 1, m.group(1)))
    return out


def find_line(text, fn, spec, after=0):
    """The line number (from 1) that spec names in fn: a number, or the first line of fn after line `after` that
    contains the text spec."""
    if spec.isdigit():
        return int(spec)
    for first, last, name in function_ranges(text):
        if name == fn:
            break
    else:
        sys.exit(f"{fn} is not defined in the source")
    lines = text.split("\n")
    for n in range(max(first, after + 1), last + 1):
        if spec in lines[n - 1]:
            return n
    sys.exit(f"{spec!r} is on no line of {fn}" + (f" after line {after}" if after else ""))


def kept_between(sections, first, last):
    """How many instructions of the final listing come from the statements on lines first to before last (see
    line_tags): what generated_between counts, less what the later passes removed."""
    tags = line_tags(sections)
    pcode = [b for t, b in sections if t.startswith("PCODE")]
    return sum(1 for iid, _, _ in listing(pcode[-1]) if first <= (tags.get(iid, (None,))[0] or 0) < last)


def generated_between(sections, first, last):
    """How many instructions code generation emitted, before any optimization, from the first one of a statement
    on line `first` or later up to the first one after it of a statement on line `last` or later: (count, cuts), cuts
    being the blocks that start in between as (block, the count before it). None if no instruction has a line in
    between.
    The compiler cuts a block at a statement start once it holds over 100 instructions (CodeGen.c), so this is
    what decides where a long straight-line block ends; the later passes remove copies, duplicate loads and
    address adds, so the final code doesn't show it."""
    body = next((b for t, b in sections if t == "PCODE INITIAL CODE"), "")
    count, started, cuts = 0, False, []
    for line in body.splitlines():
        if re.match(r"B\d+: ", line):
            if started:
                cuts.append((line.split(":")[0], count))
            continue
        if not re.match(r"    [0-9A-F]{8}  \S+", line):
            continue
        tag = re.search(r";@(\d+)$", line)
        n = int(tag.group(1)) if tag else None
        if not started:
            if n is None or not first <= n < last:
                continue
            started = True
        elif n is not None and n >= last:
            return count, cuts
        count += 1
    return (count, cuts) if started else (None, [])


def place(prev, nxt):
    if prev is None and nxt is None:
        return "no line"
    if prev is None or nxt is None or prev == nxt:
        return f"{'after' if nxt is None else 'before' if prev is None else 'at'} line {prev or nxt}"
    return f"between lines {prev} and {nxt}"


def differing_lines(report, fn, ours, orig):
    """The source lines of our instructions that differ from the original's (registers, symbols and r1 offsets
    masked), with the lines around the original's instructions that we lack; None if the report's final listing
    doesn't map onto our object. REPORT is the explain report of the compile that made OURS."""
    sections = read_report(report, fn)
    pcode = [(t, b) for t, b in sections if t.startswith("PCODE")]
    ours_i = [l for l in ours if not re.match(r"L\d+:", l)]
    orig_i = [l for l in orig if not re.match(r"L\d+:", l)]
    final = emitted(pcode[-1][1]) if pcode else []
    if not final or len(final) != len(ours_i):
        return None
    tags = line_tags(sections)
    lines = [tags.get(iid, (None, False))[0] for iid, _, _ in final]
    out = set()
    for tag, a, b, c, d in pair(orig_i, ours_i, mask_frame, (label_targets(orig), label_targets(ours))):
        if tag == "equal":
            continue
        out.update(lines[k] for k in range(c, d) if lines[k] is not None)
        if b - a > d - c:
            out.update(x for x in (next((lines[k] for k in range(c - 1, -1, -1) if lines[k] is not None), None),
                                   next((lines[k] for k in range(d, len(lines)) if lines[k] is not None), None))
                       if x is not None)
    return out


def annotated_diff(src, fn, orig_i, ours_i, final, tags, context, frame=False, targets=None):
    """The asm diff (on text with registers and symbols masked) with the source line of each of our instructions,
    the source text of the lines in each hunk, and the wrong instructions counted by line."""
    text = open(src, encoding="utf-8", errors="replace").read()
    source = text.splitlines()
    ranges = function_ranges(text)
    own = next(((a, b) for a, b, name in ranges if name == fn), None)

    def where(line):
        if own and not own[0] <= line <= own[1]:
            inner = next((name for a, b, name in ranges if a <= line <= b), None)
            return f" [in {inner}]" if inner else " [outside the function]"
        return ""

    def text_of(line):
        return (source[line - 1].strip() if 0 < line <= len(source) else "?") + where(line)

    lines = [tags.get(iid, (None, False)) for iid, _, _ in final] if final else [(None, False)] * len(ours_i)

    def label(k):
        line, inherited = lines[k]
        return "" if line is None else f"{'~' if inherited else ''}{line}"

    def near(c, d):
        """The lines of our paired instructions just before and after position c..d."""
        prev = next((lines[k][0] for k in range(c - 1, -1, -1) if lines[k][0] is not None), None)
        nxt = next((lines[k][0] for k in range(d, len(lines)) if lines[k][0] is not None), None)
        return prev, nxt

    key = mask if frame else mask_frame
    opcodes = pair(orig_i, ours_i, key, targets)
    wrong = collections.Counter()      # our instructions in a hunk, by line
    missing = collections.Counter()    # the original's instructions with no counterpart, by the lines around them
    moved = collections.Counter()      # our instructions that the original has elsewhere in the hunk, by line
    width = max((len(l) for l in orig_i + ours_i), default=20)
    if not final:
        print("(no source lines: the final listing doesn't map onto the object)")
    for group in grouped(opcodes, context):
        hunk_lines = set()
        for tag, a, b, c, d in group:
            if tag == "equal":
                continue
            hunk_lines.update(lines[k][0] for k in range(c, d) if lines[k][0] is not None)
            if b - a > d - c:
                prev, nxt = near(c, d)
                hunk_lines.update(x for x in (prev, nxt) if x is not None)
        a0, c0 = group[0][1], group[0][3]
        a1, c1 = group[-1][2], group[-1][4]
        print(f"\n@@ original {a0 + 1}-{a1}, ours {c0 + 1}-{c1} @@")
        for line in sorted(hunk_lines):
            print(f"  {line:>5} | {text_of(line)}")
        # An instruction on both sides of the hunk, in another place: the same instruction, moved.
        moved_o, moved_u = {}, {}
        spare = collections.defaultdict(list)
        for tag, a, b, c, d in group:
            if tag != "equal":
                for k in range(c, d):
                    if not LABEL.search(ours_i[k]):   # branches: label names don't say where they go
                        spare[key(ours_i[k])].append(k)
        for tag, a, b, c, d in group:
            if tag != "equal":
                for k in range(a, b):
                    if spare.get(key(orig_i[k])):
                        u = spare[key(orig_i[k])].pop(0)
                        moved_o[k], moved_u[u] = u, k
        for tag, a, b, c, d in group:
            if tag == "equal":
                for k in range(d - c):
                    print(f"    {label(c + k):>6}  {ours_i[c + k]}")
                continue
            elsewhere = set()   # the same branch on both sides, going to another instruction
            if b - a == d - c:
                elsewhere = {k for k in range(b - a) if LABEL.search(orig_i[a + k])
                             and LABEL.sub("L", key(orig_i[a + k])) == LABEL.sub("L", key(ours_i[c + k]))}
            for k in range(a, b):
                note = ""
                if k in moved_o:
                    u, here = moved_o[k], c + k - a
                    at = f", line {lines[u][0]}" if lines[u][0] is not None else ""
                    note = f"(moved: ours has it {abs(u - here)} {'later' if u > here else 'earlier'}{at})"
                elif k - a in elsewhere:
                    note = "(the same branch, to another instruction than ours)"
                elif d == c:
                    note = f"({place(*near(c, d))})"
                print(f"  - {'':>6}  {orig_i[k]}" + (f"{'':{width - len(orig_i[k])}}   {note}" if note else ""))
            for k in range(c, d):
                note = "(moved)" if k in moved_u else "(goes elsewhere)" if k - c in elsewhere else ""
                note = f"{'':{width - len(ours_i[k])}}   {note}" if note else ""
                print(f"  + {label(k):>6}  {ours_i[k]}{note}")
                (moved if k in moved_u else wrong)[lines[k][0]] += 1
            extra = sum(k not in moved_o for k in range(a, b)) - sum(k not in moved_u for k in range(c, d))
            if extra > 0:
                missing[near(c, d)] += extra

    if not wrong and not missing and not moved:
        print("\nno differences with registers and symbols masked")
        return
    print("\n(~N in the listing: no tag, the line of the instruction next to it, for code that a later pass made;"
          " the scheduler mixes statements, so a line can show up in several hunks)")
    if wrong:
        print("our instructions that differ, by source line:")
    for line, n in sorted(wrong.items(), key=lambda kv: (-kv[1], kv[0] or 0)):
        if line is None:
            print(f"  {n:>4}  (no line: the entry code, the prologue or the epilogue)")
        else:
            print(f"  {n:>4}  line {line:<5} {text_of(line)}")
    if moved:
        print("instructions that the original has in another place (the order of loads and stores, or the scheduler):")
        for line, n in sorted(moved.items(), key=lambda kv: (-kv[1], kv[0] or 0)):
            print(f"  {n:>4}  " + ("(no line)" if line is None else f"line {line:<5} {text_of(line)}"))
    if missing:
        print("instructions only in the original, by the lines of the paired instructions around them:")
        for (prev, nxt), n in missing.most_common():
            print(f"  {n:>4}  {place(prev, nxt)}")


def take_version(argv):
    """Remove `--version V` from argv and point BUILD and OUT at build/V (build.ninja must be configured for V).
    Returns the build directory, BUILD unchanged without the option."""
    global BUILD, OUT
    if "--version" in argv:
        i = argv.index("--version")
        version = argv[i + 1].upper()
        del argv[i:i + 2]
        m = re.search(r"^configure_args = .*--version (\w+)", open("build.ninja").read(), re.M)
        if (m.group(1).upper() if m else "GWRE01") != version:
            sys.exit(f"build.ninja isn't configured for {version}: run configure.py --version {version} first")
        BUILD = os.path.join("build", version)
        OUT = os.path.join(BUILD, "explain")
    return BUILD


def main():
    argv = sys.argv[1:]
    take_version(argv)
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
    for name in ("--ir", "--section", "--edits", "--replay", "--anneal", "--seed", "--against-version", "--src"):
        if name in argv:
            i = argv.index(name)
            opts[name] = argv[i + 1]
            del argv[i:i + 2]
    if "--diff" in argv:   # an optional count of context lines follows
        i = argv.index("--diff")
        n = argv[i + 1] if i + 1 < len(argv) and argv[i + 1].isdigit() else None
        opts["--diff"] = int(n) if n else 2
        del argv[i:i + (2 if n else 1)]
    if "--count" in argv:
        i = argv.index("--count")
        opts["--count"] = argv[i + 1:i + 3]
        del argv[i:i + 3]
    if "--bands" in argv:  # an optional count of replays per stage follows
        i = argv.index("--bands")
        n = argv[i + 1] if i + 1 < len(argv) and argv[i + 1].isdigit() else None
        opts["--bands"] = n or str(BANDS_DEFAULT)
        del argv[i:i + (2 if n else 1)]
    flags = {a for a in argv if a in ("--sections", "--no-solve", "--exhaustive", "--frame", "--blocks",
                                      "--degree-search")}
    list_sections = "--sections" in flags
    argv = [a for a in argv if a not in flags]
    if len(argv) != 2:
        sys.exit(__doc__)
    unit, fn = argv
    kinds = tuple(k for k in opts.get("--edits", ",".join(mwcc_colouring.DEFAULT_KINDS)).split(",") if k)
    if set(kinds) - set(mwcc_colouring.KINDS):
        sys.exit(f"--edits: unknown kinds {', '.join(set(kinds) - set(mwcc_colouring.KINDS))}"
                 f" (the kinds: {', '.join(mwcc_colouring.KINDS)})")
    try:
        anneal = int(opts.get("--anneal", 20000))
        seed = int(opts.get("--seed", 1))
        bands = int(opts["--bands"]) if "--bands" in opts else None
    except ValueError:
        sys.exit("--anneal, --seed and --bands take a number")
    replay = None
    if "--replay" in opts:
        try:
            replay = mwcc_colouring.parse_edits(opts["--replay"])
        except ValueError as e:
            sys.exit(f"--replay: {e}")
    version = opts.get("--against-version")
    if bool(version) != ("--src" in opts):
        sys.exit("--against-version and --src go together")
    ensure_compiler()

    rule, src, cflags = ninja_statement(unit)
    if version:
        src, cflags = against_source(unit, fn, src, cflags, opts["--src"], version)
    report = os.path.abspath(os.path.join(OUT, f"{unit}.{fn}" + (f".{version}" if version else "") + ".txt"))
    os.makedirs(os.path.dirname(report), exist_ok=True)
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
    if "--count" in opts:
        text = open(src, encoding="utf-8").read().replace("\r\n", "\n")
        a = find_line(text, fn, opts["--count"][0])
        b = find_line(text, fn, opts["--count"][1], a)
        n, cuts = generated_between(sections, a, b)
        if n is None:
            sys.exit(f"no instruction comes from line {a}")
        print(f"{n} instructions generated from line {a} to before line {b}, {kept_between(sections, a, b)} of them"
              f" kept in the final code" + "".join(f"; {blk} starts after {k}" for blk, k in cuts))
        return 0
    if "--blocks" in flags:
        for title, body in sections:
            if title.startswith(("BLOCKS", "BLOCK MERGES")):
                print(f"=== {title} ===\n{body.rstrip()}\n")
        orig, ours, _ = orig_and_ours(unit, fn, ours_obj, version)
        lines = differing_lines(report, fn, ours, orig) if orig else None
        if lines:
            print("source lines where our code differs from the original's: "
                  + ", ".join(str(n) for n in sorted(lines)))
        elif lines is not None:
            print("our code matches the original's (registers, symbols and r1 offsets masked)")
        return 0

    print(f"{fn} ({unit}): full report {os.path.relpath(report)}")
    orig, ours, frames = orig_and_ours(unit, fn, ours_obj, version)
    if version:
        print(f"(against the {version} copy, both sides as objdump text with version_diff.py's masks)")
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
    if "--diff" in opts:
        annotated_diff(src, fn, orig_i, ours_i, final, line_tags(sections), opts["--diff"], "--frame" in flags,
                       (label_targets(orig), label_targets(ours)))
        return 0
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
    pre, added, temp_of = last_round_registers(sections, pre, replays)
    for (c, t), v in temp_of.items():
        defs.setdefault((c, t), f"(spill code for {c}{v})")
    structure = 0
    for tag, a, b, c, d in pair(orig_i, ours_i, targets=(label_targets(orig), label_targets(ours))):
        if tag != "equal":
            structure += max(b - a, d - c)
            continue
        for k in range(b - a):
            o_regs, u_regs = regs(orig_i[a + k]), regs(ours_i[c + k])
            if len(o_regs) != len(u_regs) or not final:
                continue
            pid = final[c + k][0]
            p_regs = pre.get(pid)
            if p_regs is None and pid in added:     # a spill load or store: one class's registers are known
                ac, nums = added[pid]
                if sum(1 for uc, _ in u_regs if uc == ac) == len(nums):
                    it = iter(nums)
                    p_regs = [(uc, next(it)) if uc == ac else (uc, un) for uc, un in u_regs]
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
        if not mwcc_colouring.check_rounds(gs):
            hows[cls_name] = mwcc_colouring.simulate(gs[-1], explain=True)[2]

    origins = object_origins(sections)
    print(f"structure: {structure} lines differ with registers and symbols masked (--diff shows their source lines)")
    for cls_name, label in (("r", "GPR"), ("f", "FPR")):
        rows = [(v, c) for (pc, v), c in mism.items() if pc == cls_name]
        if not rows:
            continue
        cls = info[cls_name]
        print(f"\n{label}: virtual registers in other registers than the original's")
        print(f"  {cls['window'].split(': ', 1)[1]}" if ": " in cls["window"] else "")
        gs = replays.get(cls_name, [])
        spilled = {v for g in gs[:-1] for v, c in g.actual.items() if c is None and v in g.nodes}
        if cls["rounds"] > 1:
            print(f"  ({cls['rounds']} colouring rounds: the compiler spilled {len(spilled)} values; the colouring"
                  " order and the registers below are the last round's" +
                  (f", which has {gs[-1].colours} colours)" if gs else ")"))
        order = {v: i + 1 for i, v in enumerate(cls["order"])}
        how = hows.get(cls_name, {})
        for v, c in sorted(rows, key=lambda r: order.get(r[0], 9999)):
            name, degree, _ = cls["graph"].get(v, ("?", 0, 0))
            pairs = ", ".join(f"{cls_name}{u}->{cls_name}{o} x{n}" for (u, o), n in c.most_common())
            why = f" ({how[v]})" if v in how else ""
            print(f"  {cls_name}{v} [{labelled(name, origins)}] ours->orig {pairs}; coloured #{order.get(v, '?')} of {len(order)}{why},"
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
                if rv in spilled:
                    ours = "spill"
                orig = f"{cls_name}{target[rv]}" if rv in target else "?"
                where = f"#{order[rv]}" if rv in order else "-"
                mark = "" if ours == orig or orig == "?" else "   <- differs"
                print(f"    {cls_name}{v:<4} {n:<20} coloured {where:<5} {how.get(rv, ''):<40} ours {ours:<4}"
                      f" original {orig}{mark}")
        if replay and replay[0] == cls_name:
            bad = mwcc_colouring.check_rounds(gs) if gs else "an old explain compiler"
            if bad:
                print(f"\n  replay ({cls_name}): skipped, the replay doesn't reproduce this colouring ({bad})")
            else:
                replay_edits(cls_name, gs, target, replay[1], defs, def_lines)
            replay = None
            continue
        if "--degree-search" in flags:
            bad = mwcc_colouring.check_rounds(gs) if gs else "an old explain compiler"
            if bad:
                print(f"\n  degree search ({cls_name}): skipped, the replay doesn't reproduce this colouring ({bad})")
            else:
                solve_degrees(cls_name, gs, target, defs, def_lines)
            continue
        if bands is not None:
            bad = mwcc_colouring.check_rounds(gs) if gs else "an old explain compiler"
            if bad:
                print(f"\n  band search ({cls_name}): skipped, the replay doesn't reproduce this colouring ({bad})")
            else:
                solve_bands(cls_name, gs, target, numbers, defs, def_lines, bands, seed)
            continue
        if "--no-solve" not in flags:
            verdict = solve_declarations(cls_name, cls, gs, named, target, structure,
                                         "--exhaustive" in flags, source_blocks(unit, fn, named, src))
            if verdict == "none":
                solve_force(cls_name, gs[-1], target)
                solve_creation_order(cls_name, cls, gs, target, numbers, defs, def_lines)
                solve_graph_edits(cls_name, gs, target, defs, def_lines, kinds)
                if anneal:
                    solve_anneal(cls_name, gs, target, numbers, defs, def_lines, kinds, anneal, seed)
    if replay:
        print(f"\nreplay: no {replay[0]} register differs from the original's in this function")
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
                print(f"  {l}   [{' <- '.join(labelled(n, origins) for n in names)}]")

    frame = [b for t, b in sections if t == "FRAME"]
    if frame:
        size_o, size_u = frames or (frame_size(orig_i), frame_size(ours_i))
        print(f"\nframe: ours 0x{size_u:X}, original 0x{size_o:X}" + ("" if size_o == size_u else
                                                                      f" ({size_u - size_o:+d})"))
        print("\n".join(frame[-1].strip("\n").splitlines()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
