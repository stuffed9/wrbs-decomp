#!/usr/bin/env python3
"""Find the compiler decision where our code and the original's part ways, by reversing decisions one at a time.

Compiles the unit with our instrumented GC/1.2.5 (../refs/mwcc-stuffed9, see mwcc_explain.py), which logs every
decision it makes in the function: a common subexpression reused (cse), a variable replaced by the value assigned to
it (copyprop, exprprop), a recomputed value removed in the backend (vn), a register copy merged or kept (coalesce),
the instruction the scheduler issues first among the ready ones (sched). Then it compiles once per decision with that
decision reversed, diffs each result against the original asm, and lists the reversals that bring us closer.

Every reversal keeps the program correct, so a reversal that matches says what the original compiler did
differently: "with cse#9 (line 825: WaveBGStateFlags & 65280 reuses the value computed at line 816) not done, the
function matches" means the original computed it again. It doesn't give the source: find a spelling that makes the
compiler decide that way by itself (for a CSE: a cast, another type, a store in between; read the deciding code in
refs/mwcc). The reason given for a scheduler pick is select_ready_coloring_node's test that decided it.

Each reversal is printed with its lines: "ours:" is the decision as our compile made it, "why:" the conditions that
made the compiler decide so (for cse, copyprop, exprprop and vn: what is available, what nothing in between writes,
how often a variable is read), and "original:" what the compiler does instead with it reversed (for a scheduler pick,
the instruction it issues first). A reason names what the source would need for the original's choice: a write in
between, a second read, another type.

Then the near misses: the values that a pass found again but did not reuse, with what stopped it (an IR CSE or a load
killed by a store, a call or another path; a propagation blocked by a second read, a type or a loop). They answer the
other direction: when the original reuses a value that ours computes again, look for its line here. They are not
decisions and can't be reversed.

The output ends with a summary (the totals and the best reversal, or with --greedy the kept ones), so that `| tail`
keeps it.

usage: mwcc_whatif.py <unit> <function> [options]
  --list          only list the decisions, with the compiler's choice and reason, and the near misses
  --near          list every near miss (default: the first 20 by line)
  --kinds K,...   reverse only these kinds (cse, copyprop, exprprop, vn, bcopy, hoist, coalesce, sched)
  --alts          try every alternative of a scheduler pick (default: only the runner-up)
  --with F,...    reverse these in every run, e.g. --with cse#9: to look for the next decision after a first
  --greedy        repeat: keep the best reversal and search again, until the function matches or nothing helps
  --show F,...    compile with these reversals and print the diff against the original, like func_diff.py
  --top N         how many reversals to list (default 15)
  -j N            parallel compiles (default: the number of CPUs)
  --against-version V --src FILE
                  against the function's copy in another build, compiling FILE (see mwcc_explain.py)
  --version V     the unit as built for V, against that build's asm (configure.py --version V first)
Run from wrbs-decomp. Numbers are per kind, in the order the compiler decides; a reversal can renumber the decisions
after it, so with --with, take the numbers from that run's own list (--list --with ...).
"""
import difflib
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mwcc_explain as mx  # noqa: E402
from func_diff import BUILD, mask as mask_symbols, read_function, wrong_lines  # noqa: E402

# One directory per run, so that two runs in one tree don't clash; removed at the end.
OUT = os.path.abspath(os.path.join(BUILD, "whatif", str(os.getpid())))
DECISION = re.compile(r"^(\w+)#(\d+) (\d+)/(\d+): (.*)$")
NEAR = re.compile(r"^near (\w+) @(\w+): (.*)$")
DONE = re.compile(r"^done @(\w+)$")
KINDS = ("cse", "copyprop", "exprprop", "vn", "bcopy", "hoist", "coalesce", "sched")


def line_of(text):
    m = re.search(r"\bline (\d+)", text)
    return int(m.group(1)) if m else 0


class Unit:
    def __init__(self, unit, fn, version=None, src=None):
        self.unit, self.fn, self.version = unit, fn, version
        self.rule, self.src, self.cflags = mx.ninja_statement(unit)
        if version:
            import version_diff as vd
            self.src, self.cflags = mx.against_source(unit, fn, self.src, self.cflags, src, version)
            self.orig = vd.word_lines(vd.copy_of(fn, version)[1])
        else:
            self.orig = read_function(os.path.join(BUILD, "asm", unit + ".s"), fn)
        if not self.orig:
            sys.exit(f"{fn} not found in the original asm of {unit}")
        self.orig_sym = mask_symbols(self.orig)
        self.orig_regs = [mx.mask(l) for l in self.orig]
        self.notes = {}

    def compile(self, tag, flips, log=True):
        """Compiles with the reversals FLIPS; returns (asm lines or None, decisions, error text)."""
        d = os.path.join(OUT, tag)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        log_path = os.path.join(d, "decisions.txt")
        env = dict(os.environ, MWCC_EXPLAIN=self.fn, MWCC_EXPLAIN_OUT=os.path.join(d, "report.txt"),
                   MWCC_EXPLAIN_IR="0", MWCC_WHATIF_FLIP=",".join(flips))
        env["MWCC_WHATIF_OUT"] = log_path if log else ""
        cmd = f'"{os.path.abspath(mx.EXE)}" {self.cflags} -c {self.src} -o "{d}"'
        if self.rule.startswith("mwcc_sjis"):
            cmd = os.path.join("build", "tools", "sjiswrap.exe") + " " + cmd
        try:
            r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            return None, [], "compiler timed out"
        obj = os.path.join(d, os.path.splitext(os.path.basename(self.src))[0] + ".o")
        if r.returncode or not os.path.exists(obj):
            return None, [], (r.stdout + r.stderr).strip()[-400:] or f"compiler exit code {r.returncode}"
        if self.version:
            import version_diff as vd
            words = vd.elf_function(obj, self.fn)
            asm = vd.word_lines(words) if words else []
        else:
            asm = self.dtk_function(d, obj)
            if isinstance(asm, str):
                return None, [], asm
        return self.read_log(tag, log, log_path, asm)

    def dtk_function(self, d, obj):
        """Our lines of the function, or an error text."""
        s = os.path.join(d, "ours.s")
        r = subprocess.run([os.path.abspath(os.path.join("build", "tools", "dtk.exe")), "elf", "disasm", obj, s],
                           capture_output=True, text=True)
        if r.returncode:
            return f"dtk failed: {r.stdout}{r.stderr}"
        return read_function(s, self.fn)

    def read_log(self, tag, log, log_path, asm):
        """(asm, decisions, ""), keeping the compile's notes (why each decision went its way, near misses)."""
        decisions = []
        why, near = {}, {}
        if log and os.path.exists(log_path):
            for line in open(log_path, encoding="latin-1"):
                line = line.rstrip("\r\n")
                m = DECISION.match(line)
                if m:
                    decisions.append((m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5)))
                elif line.startswith("why: ") and decisions:
                    why[decisions[-1][:2]] = line[5:]
                elif (m := NEAR.match(line)):
                    if not m.group(3).startswith("line 0:"):   # compiler temporaries, with no source line
                        near[m.group(2)] = (m.group(1), m.group(3))
                elif (m := DONE.match(line)):
                    near.pop(m.group(1), None)   # a later run of the pass did it after all
        # Per tag, so that parallel compiles don't mix: why each decision went its way, and the near misses.
        self.notes[tag] = (why, sorted(near.values(), key=lambda kt: (line_of(kt[1]), kt[0])))
        return asm, decisions, ""

    def differing_lines(self, tag, asm):
        """The source lines where our code (of the compile TAG) differs from the original's, or None."""
        try:
            return mx.differing_lines(os.path.join(OUT, tag, "report.txt"), self.fn, asm, self.orig)
        except (SystemExit, OSError, StopIteration):
            return None

    def score(self, asm):
        """(wrong lines with symbols masked, wrong lines with registers masked too)."""
        return (wrong_lines(self.orig_sym, mask_symbols(asm)),
                wrong_lines(self.orig_regs, [mx.mask(l) for l in asm]))


def parse_flips(text):
    return [f for f in (text or "").split(",") if f]


def original_side(kind, text, k=1):
    """What the compiler does with the decision reversed (alternative K of a scheduler pick), from our side's TEXT."""
    m = re.match(r"line (\d+): (.*) reuses the value computed at line \d+$", text)
    if kind == "cse" and m:
        return f"computes {m.group(2)} again at line {m.group(1)}"
    m = re.match(r"line (\d+): (.*) replaced by .*, from the assignment at line \d+$", text)
    if kind in ("copyprop", "exprprop") and m:
        return f"reads {m.group(2)} at line {m.group(1)}"
    m = re.match(r"(.*) removed: the value is already in \S+$", text)
    if kind == "vn" and m:
        return f"keeps {m.group(1)} (computes the value again)"
    m = re.match(r"(.*): its uses read the source instead", text)
    if kind == "bcopy" and m:
        return f"keeps the copy {m.group(1)}"
    m = re.match(r"(.*): loop-invariant, moved before the loop$", text)
    if kind == "hoist" and m:
        return f"leaves {m.group(1)} in the loop"
    if kind == "coalesce":
        return "keeps the copy" if text.endswith(": merged") else "merges the copy"
    m = re.match(r"(.*?), cycle (\d+): .* first, before (.*); because .*$", text)
    if kind == "sched" and m:
        alts = m.group(3).split(" | ")
        return f"{m.group(1)}, cycle {m.group(2)}: {alts[min(k, len(alts)) - 1]} first"
    return "the other way"


def print_reversal(flip, kind, k, text, w, s, why=None):
    mark = "  MATCH" if w == 0 else ""
    alt = f" (alternative {k})" if k > 1 else ""
    print(f"  {w:4d} {s:4d}  {flip}{alt}{mark}")
    print(f"            ours:     {text}")
    if why:
        print(f"            why:      {why}")
    print(f"            original: {original_side(kind, text, k)}")


def print_near(near, limit, differing=None):
    """The near misses: what a pass found again but didn't reuse, and what stopped it. Those on the source lines
    DIFFERING (where our code differs from the original's) come first, marked with *."""
    near = list(dict.fromkeys(near))   # the same text from two IR nodes of one expression
    if not near:
        return
    differing = differing or set()
    near.sort(key=lambda kt: line_of(kt[1]) not in differing)   # stable: by line within each group
    on = sum(1 for _, text in near if line_of(text) in differing)
    print(f"\nnear misses ({len(near)}, {on} on lines where our code differs, marked *): values computed or loaded "
          "again, not reused, and why" + (f"; the first {limit} (--near lists all)" if len(near) > limit else ""))
    for kind, text in near[:limit]:
        print(f"  {'*' if line_of(text) in differing else ' '} {kind:8s} {text}")


def search(u, base, kinds, alts, jobs, top, quiet=False, summary_last=True, near_limit=20):
    """Tries every decision reversed on top of BASE; returns the results sorted best first."""
    t0 = time.time()
    asm, decisions, err = u.compile("base", base)
    if asm is None:
        sys.exit(f"compile failed: {err}")
    if not decisions and not os.path.exists(os.path.join(OUT, "base", "decisions.txt")):
        sys.exit(f"{mx.EXE} logged no decisions: it has no what-if support (rebuild it with mwcc_explain.py --build)")
    base_score = u.score(asm)
    why, near = u.notes["base"]
    differing = u.differing_lines("base", asm) if not quiet else None
    tries = []
    for kind, n, choice, count, text in decisions:
        if kind not in kinds or choice != 0:
            continue
        for k in range(1, (count if alts else 1) + 1):
            flip = f"{kind}#{n}" + (f":{k}" if k > 1 else "")
            tries.append((flip, kind, n, k, text))
    if not quiet:
        counts = {k: sum(1 for d in decisions if d[0] == k) for k in KINDS}
        print(f"{u.fn}: {base_score[0]} wrong lines, {base_score[1]} with registers masked"
              + (f" (with {','.join(base)})" if base else ""))
        print("decisions: " + ", ".join(f"{k} {c}" for k, c in counts.items() if c)
              + f"; compiling {len(tries)} reversals with {jobs} jobs")

    def run(i):
        flip = tries[i][0]
        asm, decs, err = u.compile(f"t{i}", base + [flip], log=True)
        shutil.rmtree(os.path.join(OUT, f"t{i}"), ignore_errors=True)
        u.notes.pop(f"t{i}", None)
        if asm is None:
            return i, None, err, None
        # The reversed decision as this run logged it, to catch a renumbering.
        kind, n = flip.split(":")[0].split("#")
        seen = next((d[4] for d in decs if d[0] == kind and d[1] == int(n)), None)
        return i, u.score(asm), "", seen

    results = []
    with ThreadPoolExecutor(jobs) as pool:
        for i, score, err, seen in pool.map(run, range(len(tries))):
            results.append((tries[i], score, err))
    ok = [r for r in results if r[1] is not None]
    ok.sort(key=lambda r: (r[1][0], r[1][1]))
    if not quiet:
        better = [r for r in ok if r[1][0] < base_score[0]]
        worse = sum(1 for r in ok if r[1][0] > base_score[0])
        same = len(ok) - len(better) - worse
        failed = len(results) - len(ok)
        print(f"{time.time() - t0:.0f} s: {len(better)} closer, {same} no change, {worse} further"
              + (f", {failed} failed to compile" if failed else ""))
        if better:
            print(f"\nreversals that bring us closer (wrong lines, with registers masked; now {base_score[0]}, "
                  f"{base_score[1]}):")
        for (flip, kind, n, k, text), (w, s), _ in better[:top]:
            print_reversal(flip, kind, k, text, w, s, why.get((kind, n)))
        if failed:
            for (flip, *_), _, err in [r for r in results if r[1] is None][:3]:
                print(f"  failed: {flip}: {err.splitlines()[-1] if err else '?'}")
        if not summary_last:
            return base_score, ok
        print_near(near, near_limit, differing)
        # Last, so that `| tail` keeps it: the totals and the best reversal.
        print(f"\nsummary: {u.fn} {base_score[0]} wrong lines, {base_score[1]} with registers masked; "
              f"{len(better)} reversals closer" + (f" ({len(better) - top} not shown, --top)" if len(better) > top
                                                   else ""))
        if better:
            (flip, *_), (w, s), _ = better[0]
            print(f"  best: {flip} gives {w} wrong lines, {s} with registers masked" + ("  MATCH" if w == 0 else ""))
            late = sum(1 for (_, kind, *_), *_ in better if kind in ("sched", "hoist"))
            if len(better) > top and late * 2 > len(better) and len(kinds - {"sched", "hoist"}) > 0 \
                    and kinds & {"sched", "hoist"}:
                print("  most are sched and hoist picks: --kinds " + ",".join(k for k in KINDS if k in kinds and
                                                                            k not in ("sched", "hoist"))
                      + " lists the others")
    return base_score, ok


def show(u, flips):
    asm, decisions, err = u.compile("show", flips)
    if asm is None:
        sys.exit(f"compile failed: {err}")
    for kind, n, choice, count, text in decisions:
        if choice:
            print(f"reversed {kind}#{n}" + (f":{choice}" if choice > 1 else "") + f": {text}")
    for line in difflib.unified_diff(u.orig_sym, mask_symbols(asm), "orig", "ours", n=3, lineterm=""):
        print(line)
    w, s = u.score(asm)
    print(f"{u.fn}: {w} wrong lines, {s} with registers masked", file=sys.stderr)


def main():
    global BUILD, OUT
    argv = sys.argv[1:]
    BUILD = mx.take_version(argv)
    OUT = os.path.abspath(os.path.join(BUILD, "whatif", str(os.getpid())))
    opts = {}
    for name in ("--kinds", "--with", "--show", "--top", "-j", "--against-version", "--src"):
        if name in argv:
            i = argv.index(name)
            opts[name] = argv[i + 1]
            del argv[i:i + 2]
    flags = {a for a in argv if a.startswith("--")}
    argv = [a for a in argv if not a.startswith("--")]
    if len(argv) != 2 or not flags <= {"--list", "--alts", "--greedy", "--near"}:
        sys.exit(__doc__)
    mx.ensure_compiler()
    if bool(opts.get("--against-version")) != ("--src" in opts):
        sys.exit("--against-version and --src go together")
    u = Unit(*argv, opts.get("--against-version"), opts.get("--src"))
    base = parse_flips(opts.get("--with"))
    kinds = set(parse_flips(opts.get("--kinds")) or KINDS)
    if kinds - set(KINDS):
        sys.exit(f"unknown kinds: {', '.join(kinds - set(KINDS))}")
    jobs = int(opts.get("-j", os.cpu_count() or 4))
    top = int(opts.get("--top", 15))
    near_limit = 10 ** 6 if "--near" in flags else 20

    if "--show" in opts:
        show(u, base + parse_flips(opts["--show"]))
        return 0
    if "--list" in flags:
        asm, decisions, err = u.compile("base", base)
        if asm is None:
            sys.exit(f"compile failed: {err}")
        why, near = u.notes["base"]
        for kind, n, choice, count, text in decisions:
            if kind in kinds:
                print(f"{kind}#{n}" + (f" [reversed: {choice}]" if choice else "") + f" ({count} alt): {text}")
                if (kind, n) in why:
                    print(f"    why: {why[(kind, n)]}")
        print_near([kt for kt in near if kt[0] in kinds], near_limit, u.differing_lines("base", asm))
        w, s = u.score(asm)
        print(f"{u.fn}: {w} wrong lines, {s} with registers masked", file=sys.stderr)
        return 0
    if "--greedy" not in flags:
        search(u, base, kinds, "--alts" in flags, jobs, top, near_limit=near_limit)
        return 0

    # Greedy: keep the best reversal, then search again on top of it.
    start = None
    kept = []   # (flip, kind, k, text, why) of each kept reversal, for the summary
    final = None
    near = None
    for round_ in range(1, 9):
        print(f"\n--- round {round_}" + (f", with {','.join(base)}" if base else ""))
        base_score, ok = search(u, base, kinds, "--alts" in flags, jobs, 5, summary_last=False)
        start = start or base_score
        final = base_score
        why, round_near = u.notes["base"]
        if near is None:
            near = round_near
            differing = u.differing_lines("base", u.compile("base", base)[0])
        if not ok or ok[0][1][0] >= base_score[0]:
            print("no reversal brings us closer")
            break
        (flip, kind, n, k, text), score, _ = ok[0]
        base.append(flip)
        kept.append((flip, kind, k, text, why.get((kind, n))))
        final = score
        if score[0] == 0:
            break
    print_near(near or [], near_limit, differing)
    # Last, so that `| tail` keeps it.
    print(f"\nsummary: {start[0]} wrong lines, {start[1]} with registers masked; with the kept reversals "
          f"{final[0]}, {final[1]}" + ("  MATCH" if final[0] == 0 else ""))
    for flip, kind, k, text, why in kept:
        print(f"  {flip}" + (f" (alternative {k})" if k > 1 else ""))
        print(f"      ours:     {text}" + (f"\n      why:      {why}" if why else "")
              + f"\n      original: {original_side(kind, text, k)}")
    if final[0] and not final[1]:
        print("  only registers differ after them: mwcc_explain.py says why each register got its colour")
    print(f"kept: {','.join(base) or 'nothing'}")
    return 0


if __name__ == "__main__":
    try:
        code = main()
    finally:
        shutil.rmtree(OUT, ignore_errors=True)
    sys.exit(code)
