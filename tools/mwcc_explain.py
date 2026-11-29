#!/usr/bin/env python3
"""Explain why MWCC generated a function's code: registers, copies and the stack frame, next to the original asm.

Compiles the unit with our instrumented GC/1.2.5 (../refs/mwcc-stuffed9, branch explain), whose objects are
byte-identical to the real compiler's, and summarises its report for one function:

- every virtual register whose physical register differs from the original's, with the local it belongs to,
  where it came in the colouring order, and which registers its neighbours had taken when it was coloured,
- the register copies (mr/fmr) that the compiler kept, and why it couldn't merge them,
- the frame: our size against the original's, and each stack slot with its owner and offset.

The full report (statement trees before and after the IR optimizer, the IR optimizer's messages, the instruction
listing after every pass, the interference graphs) is written next to it; --section prints one part of it.

usage: mwcc_explain.py <unit> <function> [--ir N] [--section NAME | --sections]
       mwcc_explain.py --build | --verify
  --ir N        0: no IR; 1 (default): IR optimizer messages and statement trees; 2: also the IR after every pass
  --section S   print the report sections whose title contains S (e.g. "REGISTER COLORING", "STATEMENTS", "FRAME")
  --sections    list the report's sections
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
            g = re.match(r"[rf](\d+) \[(.*?)\] degree (\d+):(.*)$", line)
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
    list_sections = "--sections" in argv
    argv = [a for a in argv if a != "--sections"]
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
    final = listing(pcode[-1][1])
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
    for _, mnem, ops in listing(before[-1]) if before else []:
        r = regs(ops)
        if r and r[0][1] >= 32 and r[0][0] in info and not mnem.startswith(("ST", "CMP", "B", "MT", "FCMP")):
            defs.setdefault((r[0][0], root(info[r[0][0]], r[0][1])), f"{mnem.lower()} {ops}")

    # Pair our instructions with the original's on the masked text, then compare registers operand by operand.
    mism = collections.defaultdict(collections.Counter)
    fixed = collections.Counter()
    sm = difflib.SequenceMatcher(None, [mask(l) for l in orig_i], [mask(l) for l in ours_i], autojunk=False)
    structure = 0
    for tag, a, b, c, d in sm.get_opcodes():
        if tag != "equal":
            structure += max(b - a, d - c)
            continue
        for k in range(b - a):
            o_regs, u_regs = regs(orig_i[a + k]), regs(ours_i[c + k])
            if o_regs == u_regs or len(o_regs) != len(u_regs) or not final:
                continue
            pid = final[c + k][0]
            p_regs = pre.get(pid)
            if p_regs is None or len(p_regs) != len(u_regs):
                continue
            for (oc, on), (uc, un), (pc, pn) in zip(o_regs, u_regs, p_regs):
                if on == un:
                    continue
                if pn >= 32 and pc in info:
                    mism[(pc, root(info[pc], pn))][(un, on)] += 1
                else:
                    fixed[(uc, un, on)] += 1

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
        for v, c in sorted(rows, key=lambda r: order.get(r[0], 9999)):
            name, degree, _ = cls["graph"].get(v, ("?", 0, 0))
            pairs = ", ".join(f"{cls_name}{u}->{cls_name}{o} x{n}" for (u, o), n in c.most_common())
            print(f"  {cls_name}{v} [{name}] ours->orig {pairs}; coloured #{order.get(v, '?')} of {len(order)},"
                  f" degree {degree}")
            if (cls_name, v) in defs:
                print(f"      first set by: {defs[(cls_name, v)]}")
            pick = cls["pick"].get(v)
            if pick:
                taken = pick.split(": taken", 1)[1]
                print(f"      when coloured, taken:{taken}")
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
