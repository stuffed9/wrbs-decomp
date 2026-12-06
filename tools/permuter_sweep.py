#!/usr/bin/env python3
"""Permuter sweep: runs decomp-permuter on every queued function for a fixed time and collects the best results.

usage:
  permuter_sweep.py [--queue | UNIT:FUNCTION ...] [--minutes M] [-j N] [--status S,...] [--resume]
                    [--all-passes]

For each function, one after the other: tools/permuter_setup.py (the WRBS weight profile, unless --all-passes),
then the permuter with all -j threads for --minutes (default 10), --best-only and --stop-on-zero; then it is stopped
and its best output is copied to build/permuter_sweep/<unit>.<function>.diff. The log of each run is
build/permuter_sweep/<unit>.<function>.log, and build/permuter_sweep/summary.md lists every function with the
permuter's base and best scores (its own score, not func_diff's line count: 0 is a match) and the changed lines of
the best diff, best improvement first.

It needs no agent and no Claude quota, only CPU: start it before a night. It takes about --minutes per function.
What the permuter finds is a hint, not source (docs/matching/permuter.md): most of it is noise that matches by
accident, and wrapper inlines (`inline_fn`) and temporaries are the usual suspects. A hit is a lead for an agent,
who must find a spelling a person would write that does the same, under the fakematch rules of CLAUDE.md.

--queue (the default) takes every function of decompilation_queue.md in its pick order; --status limits it.
--resume skips the functions that already have a result in build/permuter_sweep/.
Run from wrbs-decomp, after a build (permuter_setup reads build/GWRE01/asm), with ../venv/Scripts/python.exe.
Don't run ninja in this tree while it runs: the permuter compiles against build/.
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from near_misses import ROOT  # noqa: E402
import decomp_queue  # noqa: E402

OUT = os.path.join(ROOT, "build", "permuter_sweep")
PERMUTER = os.path.join(ROOT, "..", "tools", "decomp-permuter", "permuter.py")
PY = sys.executable


def kill_tree(proc):
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)
    else:
        proc.kill()
    try:
        proc.wait(timeout=30)
    except subprocess.TimeoutExpired:
        pass


def changed_lines(diff, limit=14):
    out = [l for l in diff.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    out = [l.rstrip() for l in out if l[1:].strip()]
    return out[:limit], len(out)


def run_one(unit, fn, args):
    key = "%s.%s" % (unit.replace("/", "_"), fn)
    pdir = os.path.join(ROOT, "build", "permuter", fn)
    for d in glob.glob(os.path.join(pdir, "output-*")):
        shutil.rmtree(d, ignore_errors=True)
    setup = [PY, os.path.join(ROOT, "tools", "permuter_setup.py"), unit, fn] + (["--all-passes"] if args.all_passes
                                                                                else [])
    r = subprocess.run(setup, cwd=ROOT, capture_output=True, text=True)
    res = {"unit": unit, "function": fn}
    if r.returncode:
        res["error"] = "setup failed: " + (r.stderr or r.stdout).strip().splitlines()[-1][:200]
        return res
    tmp = os.path.join(ROOT, "build", "permuter", "tmp")
    os.makedirs(tmp, exist_ok=True)
    env = dict(os.environ, TMPDIR=tmp, TMP=tmp, TEMP=tmp)
    env["PATH"] = os.path.join(ROOT, "build", "binutils") + os.pathsep + env.get("PATH", "")
    log = os.path.join(OUT, key + ".log")
    t0 = time.time()
    with open(log, "w", encoding="utf-8", errors="replace") as lf:
        proc = subprocess.Popen([PY, "-u", PERMUTER, pdir, "-j%d" % args.jobs, "--best-only", "--stop-on-zero",
                                 "--quiet"], cwd=ROOT, env=env, stdout=lf, stderr=subprocess.STDOUT)
        try:
            proc.wait(timeout=args.minutes * 60)
        except subprocess.TimeoutExpired:
            pass
        kill_tree(proc)
    res["seconds"] = round(time.time() - t0)
    text = open(log, encoding="utf-8", errors="replace").read()
    m = re.search(r"base score = (\d+)", text)
    if not m:
        res["error"] = "permuter didn't start: " + (text.strip().splitlines() or ["no output"])[-1][:200]
        return res
    res["base"] = int(m.group(1))
    outs = []
    for d in glob.glob(os.path.join(pdir, "output-*")):
        mm = re.match(r"output-(\d+)-(\d+)$", os.path.basename(d))
        if mm and os.path.exists(os.path.join(d, "diff.txt")):
            outs.append((int(mm.group(1)), int(mm.group(2)), d))
    outs.sort()
    res["outputs"] = len(outs)
    if outs and outs[0][0] <= res["base"]:
        score, _, d = outs[0]
        res["best"] = score
        diff = open(os.path.join(d, "diff.txt"), encoding="utf-8", errors="replace").read()
        with open(os.path.join(OUT, key + ".diff"), "w", encoding="utf-8") as f:
            f.write(diff)
        res["changes"], res["changed"] = changed_lines(diff)
        res["inline_fn"] = "inline_fn" in diff
    return res


def write_summary(results):
    def gain(r):
        if "best" not in r:
            return 0
        return (r["base"] - r["best"]) / max(r["base"], 1)

    rows = sorted(results, key=lambda r: (0 if r.get("best") == 0 else 1, -gain(r), r["unit"], r["function"]))
    out = ["# Permuter sweep", "",
           "The permuter's own scores (0 is a match). Its output is a hint, not source: see tools/permuter_sweep.py "
           "and docs/matching/permuter.md.", "",
           "| unit | function | base | best | gain | minutes | note |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        if "error" in r:
            out.append("| %s | %s | | | | | %s |" % (r["unit"], r["function"], r["error"].replace("|", "/")))
            continue
        best = r.get("best")
        note = []
        if best == 0:
            note.append("**match**")
        if r.get("inline_fn"):
            note.append("wrapper inline")
        if best is not None:
            note.append("%d changed lines" % r["changed"])
        out.append("| %s | %s | %d | %s | %s | %.0f | %s |" % (
            r["unit"], r["function"], r["base"], "-" if best is None else best,
            "" if best is None else "%.0f%%" % (100 * gain(r)), r["seconds"] / 60, ", ".join(note)))
    out += ["", "## Best diffs", ""]
    for r in rows:
        if r.get("best") is not None and r["best"] < r["base"]:
            out.append("### %s:%s (%d to %d)" % (r["unit"], r["function"], r["base"], r["best"]))
            out.append("")
            out.append("```diff")
            out += r["changes"]
            if r["changed"] > len(r["changes"]):
                out.append("... %d more in build/permuter_sweep/%s.%s.diff" % (
                    r["changed"] - len(r["changes"]), r["unit"].replace("/", "_"), r["function"]))
            out.append("```")
            out.append("")
    with open(os.path.join(OUT, "summary.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    with open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1)


def main():
    ap = argparse.ArgumentParser(usage=__doc__.split("\n\n")[1])
    ap.add_argument("functions", nargs="*")
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--status", help="only these statuses (comma-separated)")
    ap.add_argument("--minutes", type=float, default=10)
    ap.add_argument("-j", "--jobs", type=int, default=max(1, (os.cpu_count() or 8) - 4))
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--all-passes", action="store_true")
    args = ap.parse_args()
    os.chdir(ROOT)
    os.makedirs(OUT, exist_ok=True)
    if args.functions:
        todo = [tuple(n.split(":", 1)) for n in args.functions]
        if any(len(t) != 2 for t in todo):
            sys.exit("give UNIT:FUNCTION")
    else:
        queue = decomp_queue.load()
        want = set(args.status.split(",")) if args.status else None
        todo = [(e["unit"], e["function"]) for e in sorted(queue.values(), key=decomp_queue.pick_key)
                if not want or e["status"] in want]
    jpath = os.path.join(OUT, "summary.json")
    old = {}
    if os.path.exists(jpath):
        old = {(r["unit"], r["function"]): r for r in json.load(open(jpath, encoding="utf-8"))}
    results = {k: v for k, v in old.items()}
    print("%d functions, %.0f minutes each, -j%d: about %.1f hours" % (
        len(todo), args.minutes, args.jobs, len(todo) * args.minutes / 60), flush=True)
    for n, (unit, fn) in enumerate(todo, 1):
        if args.resume and (unit, fn) in old and "error" not in old[(unit, fn)]:
            continue
        r = run_one(unit, fn, args)
        results[(unit, fn)] = r
        print("[%d/%d] %-20s %-44s %s" % (n, len(todo), unit, fn, r.get("error") or "base %d, best %s" % (
            r["base"], r.get("best", "-"))), flush=True)
        write_summary(list(results.values()))
    write_summary(list(results.values()))
    print("summary: %s" % os.path.relpath(os.path.join(OUT, "summary.md")))


if __name__ == "__main__":
    main()
