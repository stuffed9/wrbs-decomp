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

usage: mwcc_whatif.py <unit> <function> [options]
  --list          only list the decisions, with the compiler's choice
  --kinds K,...   reverse only these kinds (cse, copyprop, exprprop, vn, coalesce, sched)
  --alts          try every alternative of a scheduler pick (default: only the runner-up)
  --with F,...    reverse these in every run, e.g. --with cse#9: to look for the next decision after a first
  --greedy        repeat: keep the best reversal and search again, until the function matches or nothing helps
  --show F,...    compile with these reversals and print the diff against the original, like func_diff.py
  --top N         how many reversals to list (default 15)
  -j N            parallel compiles (default: the number of CPUs)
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
KINDS = ("cse", "copyprop", "exprprop", "vn", "bcopy", "hoist", "coalesce", "sched")


class Unit:
    def __init__(self, unit, fn):
        self.unit, self.fn = unit, fn
        self.rule, self.src, self.cflags = mx.ninja_statement(unit)
        self.orig = read_function(os.path.join(BUILD, "asm", unit + ".s"), fn)
        if not self.orig:
            sys.exit(f"{fn} not found in the original asm of {unit}")
        self.orig_sym = mask_symbols(self.orig)
        self.orig_regs = [mx.mask(l) for l in self.orig]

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
        s = os.path.join(d, "ours.s")
        r = subprocess.run([os.path.abspath(os.path.join("build", "tools", "dtk.exe")), "elf", "disasm", obj, s],
                           capture_output=True, text=True)
        if r.returncode:
            return None, [], f"dtk failed: {r.stdout}{r.stderr}"
        asm = read_function(s, self.fn)
        decisions = []
        if log and os.path.exists(log_path):
            for line in open(log_path, encoding="latin-1"):
                m = DECISION.match(line.rstrip("\r\n"))
                if m:
                    decisions.append((m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5)))
        return asm, decisions, ""

    def score(self, asm):
        """(wrong lines with symbols masked, wrong lines with registers masked too)."""
        return (wrong_lines(self.orig_sym, mask_symbols(asm)),
                wrong_lines(self.orig_regs, [mx.mask(l) for l in asm]))


def parse_flips(text):
    return [f for f in (text or "").split(",") if f]


def search(u, base, kinds, alts, jobs, top, quiet=False):
    """Tries every decision reversed on top of BASE; returns the results sorted best first."""
    t0 = time.time()
    asm, decisions, err = u.compile("base", base)
    if asm is None:
        sys.exit(f"compile failed: {err}")
    if not decisions and not os.path.exists(os.path.join(OUT, "base", "decisions.txt")):
        sys.exit(f"{mx.EXE} logged no decisions: it has no what-if support (rebuild it with mwcc_explain.py --build)")
    base_score = u.score(asm)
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
            mark = "  MATCH" if w == 0 else ""
            alt = f" (alternative {k})" if k > 1 else ""
            print(f"  {w:4d} {s:4d}  {flip}{alt}{mark}\n            {text}")
        if failed:
            for (flip, *_), _, err in [r for r in results if r[1] is None][:3]:
                print(f"  failed: {flip}: {err.splitlines()[-1] if err else '?'}")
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
    argv = sys.argv[1:]
    opts = {}
    for name in ("--kinds", "--with", "--show", "--top", "-j"):
        if name in argv:
            i = argv.index(name)
            opts[name] = argv[i + 1]
            del argv[i:i + 2]
    flags = {a for a in argv if a.startswith("--")}
    argv = [a for a in argv if not a.startswith("--")]
    if len(argv) != 2 or not flags <= {"--list", "--alts", "--greedy"}:
        sys.exit(__doc__)
    if not os.path.exists(mx.EXE):
        sys.exit(f"{mx.EXE} not found: run `mwcc_explain.py --build` once in this tree")
    u = Unit(*argv)
    base = parse_flips(opts.get("--with"))
    kinds = set(parse_flips(opts.get("--kinds")) or KINDS)
    if kinds - set(KINDS):
        sys.exit(f"unknown kinds: {', '.join(kinds - set(KINDS))}")
    jobs = int(opts.get("-j", os.cpu_count() or 4))
    top = int(opts.get("--top", 15))

    if "--show" in opts:
        show(u, base + parse_flips(opts["--show"]))
        return 0
    if "--list" in flags:
        asm, decisions, err = u.compile("base", base)
        if asm is None:
            sys.exit(f"compile failed: {err}")
        for kind, n, choice, count, text in decisions:
            if kind in kinds:
                print(f"{kind}#{n}" + (f" [reversed: {choice}]" if choice else "") + f" ({count} alt): {text}")
        w, s = u.score(asm)
        print(f"{u.fn}: {w} wrong lines, {s} with registers masked", file=sys.stderr)
        return 0
    if "--greedy" not in flags:
        search(u, base, kinds, "--alts" in flags, jobs, top)
        return 0

    # Greedy: keep the best reversal, then search again on top of it.
    for round_ in range(1, 9):
        print(f"\n--- round {round_}" + (f", with {','.join(base)}" if base else ""))
        base_score, ok = search(u, base, kinds, "--alts" in flags, jobs, 5)
        if not ok or ok[0][1][0] >= base_score[0]:
            print("no reversal brings us closer")
            break
        base.append(ok[0][0][0])
        if ok[0][1][0] == 0:
            break
    print(f"\nkept: {','.join(base) or 'nothing'}")
    return 0


if __name__ == "__main__":
    try:
        code = main()
    finally:
        shutil.rmtree(OUT, ignore_errors=True)
    sys.exit(code)
