#!/usr/bin/env python3
"""Explain sweep: runs mwcc_explain.py's register searches on every queued function and tabulates what they found.

usage:
  explain_sweep.py [--queue | UNIT:FUNCTION ...] [-j N] [--anneal N] [--seeds 1,2,3] [--edits K,...]
                   [--status S,...] [--resume]

For each function it runs `mwcc_explain.py <unit> <function> --ir 0` with every graph edit kind, keeps the summary in
build/explain_sweep/<unit>.<function>.txt, and reads from it, for each register class that has wrong registers:

- decl:        a declaration order of the named locals gives every register (a source change: compile to check),
- decl-blocks: an order does, but only with a local declared in another block,
- force:       EXACT, only the colouring order is wrong (look for a renumbering),
- move:        one value created at another time gives every register (creation order search),
- swap:        two values with their numbers exchanged do,
- edit:        one graph edit alone does (drop, degree+, degree-, neighbours, unlink, link),
- anneal:      a few renumberings and edits together do (the smallest, with its size),
- none:        nothing found; the best annealing result is given as `best k/n`.

When seed 1's annealing finds nothing, the other --seeds are tried too.
These are hypotheses about the compiler's graph, not about the source (see mwcc_explain.py): a hit is a lead for
an agent, who must find a spelling a person would write that makes it, under the fakematch rules of CLAUDE.md.

Results: build/explain_sweep/summary.md (one row per function, then the functions grouped by finding, which is
what a cause group should be formed from) and summary.json. The functions with a finding are listed at the end of
summary.md as `decomp_queue.py reopen` commands with a draft lead: review them before running any.

--queue (the default) takes every function of decompilation_queue.md; --status limits it (e.g. stuck).
Functions of one unit run one after the other (mwcc_explain writes per-unit objects); units run in parallel (-j),
each with the CPUs divided by -j for its searches' worker processes (MWCC_COLOURING_JOBS).
Run from wrbs-decomp, after a build, with ../venv/Scripts/python.exe.
"""
import argparse
import collections
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from near_misses import ROOT  # noqa: E402
import decomp_queue  # noqa: E402

OUT = os.path.join(ROOT, "build", "explain_sweep")
PY = sys.executable
ALL_EDITS = "drop,degree,unlink,neighbours,link"
WORKERS = 4      # each mwcc_explain run's search processes, set from -j in main()
STRENGTH = ["decl", "move", "swap", "force", "edit", "decl-blocks", "anneal", "none"]


def run_explain(unit, fn, edits, anneal, seed):
    cmd = [PY, os.path.join(ROOT, "tools", "mwcc_explain.py"), unit, fn, "--ir", "0", "--edits", edits,
           "--anneal", str(anneal), "--seed", str(seed)]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=dict(os.environ, MWCC_COLOURING_JOBS=str(WORKERS)))
    return r.stdout + (("\n[stderr]\n" + r.stderr) if r.returncode else "")


def class_blocks(text):
    """{'r': block text, 'f': ...} for the GPR and FPR sections of the summary."""
    out = {}
    cur, buf = None, []
    for line in text.splitlines():
        if line.startswith(("GPR:", "FPR:")):
            if cur:
                out[cur] = "\n".join(buf)
            cur, buf = "r" if line.startswith("GPR") else "f", []
            continue
        if cur and line and not line[0].isspace():
            out[cur] = "\n".join(buf)
            cur, buf = None, []
            continue
        if cur:
            buf.append(line)
    if cur:
        out[cur] = "\n".join(buf)
    return out


def after(lines, i, n=1):
    return " ".join(l.strip() for l in lines[i + 1:i + 1 + n])


def parse_class(block):
    """The findings of one register class: [(kind, detail)], best first, and the count of wrong registers."""
    lines = block.splitlines()
    wrong = sum(1 for l in lines if re.match(r"  [rf]\d+ \[", l))
    found = []
    for i, l in enumerate(lines):
        s = l.strip()
        m = re.match(r"(\d+) orders give every register; the closest to the current one moves (.*):$", s)
        if m:
            found.append(("decl", "moves %s: %s" % (m.group(2), after(lines, i))))
        m = re.match(r"across blocks, (\d+) orders would give every register, e\.g\. \(moves (.*)\):$", s)
        if m:
            found.append(("decl-blocks", "moves %s: %s" % (m.group(2), after(lines, i))))
        if s.startswith("EXACT:"):
            found.append(("force", "only the colouring order of the callee-saved claims is wrong"))
        m = re.match(r"(\d+) values? could (?:each )?fix every register", s)
        if m:
            found.append(("move", "%s: %s %s" % (m.group(1), after(lines, i), after(lines, i + 1))))
        if "exchanging the numbers of two values does" in s:
            found.append(("swap", "%s <-> %s" % (after(lines, i), after(lines, i + 1))))
        m = re.match(r"(\d+) give every register on their own:$", s)
        if m:
            edits = []
            for l2 in lines[i + 1:]:
                mm = re.match(r"    ((?:drop|degree|neighbours|unlink|link) [^:]*): every register$", l2)
                if mm:
                    edits.append(mm.group(1))
                elif l2.startswith("    a hypothesis"):
                    break
            kinds = sorted({e.split()[0] + ("+" if e.startswith("degree") and not e.split()[-1].startswith("-")
                                             else "-" if e.startswith("degree") else "") for e in edits})
            found.append(("edit", "%s (%s): %s" % (m.group(1), "/".join(kinds), "; ".join(edits[:3]))))
        m = re.match(r"(\d+) give every register; the smallest change first:$", s)
        if m:
            size = after(lines, i)
            rep = next((l2.strip() for l2 in lines[i + 1:] if l2.strip().startswith("--replay")), "")
            found.append(("anneal", "%s solutions; smallest: %s %s" % (m.group(1), size, rep)))
        m = re.match(r"none gives every register: the best leaves (\d+) of the (\d+) wrong", s)
        if m:
            found.append(("none", "best %s/%s" % (m.group(1), m.group(2))))
    found.sort(key=lambda kd: STRENGTH.index(kd[0]))
    return wrong, found


def analyse(unit, fn, args):
    path = os.path.join(OUT, "%s.%s.txt" % (unit.replace("/", "_"), fn))
    seeds = [int(s) for s in args.seeds.split(",")]
    texts = []
    res = {"unit": unit, "function": fn, "classes": {}}
    for seed in seeds:
        text = run_explain(unit, fn, args.edits, args.anneal, seed)
        texts.append("### seed %d\n%s" % (seed, text))
        m = re.search(r"structure: (\d+) lines differ", text)
        res["structure"] = int(m.group(1)) if m else None
        if "[stderr]" in text or not m:
            res["error"] = (text.strip().splitlines() or ["no output"])[-1][:200]
            break
        skipped = re.search(r"\((the final listing has .*register mapping skipped)\)", text)
        if skipped:
            res["error"] = "mwcc_explain: " + skipped.group(1)
            break
        for cls, block in class_blocks(text).items():
            wrong, found = parse_class(block)
            prev = res["classes"].get(cls)
            if prev is None:
                res["classes"][cls] = {"wrong": wrong, "found": found}
            else:   # a later seed only adds annealing results
                have = {k for k, _ in prev["found"]}
                for k, d in found:
                    if k == "anneal" and "anneal" not in have:
                        prev["found"] = [x for x in prev["found"] if x[0] != "none"] + [(k, d + " (seed %d)" % seed)]
                prev["found"].sort(key=lambda kd: STRENGTH.index(kd[0]))
        if all(any(k != "none" for k, _ in c["found"]) or not c["found"] for c in res["classes"].values()):
            break
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(texts))
    best = []
    for cls, c in res["classes"].items():
        if c["found"]:
            best.append((STRENGTH.index(c["found"][0][0]), cls, c["found"][0]))
    best.sort()
    res["verdict"] = ("error" if "error" in res else best[0][2][0] if best
                      else "none" if res["classes"] else "no-register-diff")
    return res


def describe(r):
    if "error" in r:
        return "error: " + r["error"]
    parts = []
    for cls in ("r", "f"):
        c = r["classes"].get(cls)
        if not c:
            continue
        top = c["found"][0] if c["found"] else ("?", "no search output")
        parts.append("%s %d wrong: **%s** %s" % ("GPR" if cls == "r" else "FPR", c["wrong"], top[0], top[1]))
    return "; ".join(parts) or "no register differs"


def lead_for(r):
    """A draft lead for a function with a finding in every class that has wrong registers, else None."""
    if "error" in r or not r["classes"]:
        return None
    tops = {cls: c["found"][0] for cls, c in r["classes"].items() if c["found"]}
    if not tops or len(tops) < len(r["classes"]) or any(k == "none" for k, _ in tops.values()):
        return None
    bits = []
    for cls, (k, d) in sorted(tops.items()):
        d = re.sub(r"\s+", " ", d)
        if len(d) > 140:
            d = d[:137] + "..."
        bits.append("%s %s: %s" % ("GPR" if cls == "r" else "FPR", k, d))
    return "explain sweep: " + "; ".join(bits) + " (a graph hypothesis: find a spelling that does it)"


def write_summary(results, queue):
    rows = sorted(results, key=lambda r: (STRENGTH.index(r["verdict"]) if r["verdict"] in STRENGTH else 99,
                                          r["unit"], r["function"]))
    out = ["# Explain sweep", "",
           "What mwcc_explain.py's register searches found for each queued function (see tools/explain_sweep.py).",
           "A finding is a hypothesis about the compiler's interference graph, not a source change.", "",
           "| unit | function | status | structure | verdict | findings |", "|---|---|---|---|---|---|"]
    for r in rows:
        q = queue.get((r["unit"], r["function"]), {})
        out.append("| %s | %s | %s | %s | %s | %s |" % (r["unit"], r["function"], q.get("status", ""),
                                                      r.get("structure", ""), r["verdict"],
                                                      describe(r).replace("|", "/")))
    groups = collections.defaultdict(list)
    for r in results:
        for cls, c in r["classes"].items():
            for k, d in c["found"]:
                key = k
                if k == "edit":
                    m = re.search(r"\(([^)]*)\)", d)
                    key = "edit " + (m.group(1) if m else "?")
                if k == "anneal":
                    m = re.search(r"smallest: (\d+) values? numbered elsewhere, (\d+) graph edits?", d)
                    key = "anneal %s moves + %s edits" % (m.group(1), m.group(2)) if m else "anneal"
                groups[("GPR" if cls == "r" else "FPR") + " " + key].append(
                    "%s:%s" % (r["unit"], r["function"]))
    out += ["", "## By finding", "",
            "A function appears once for each finding in each class; the same finding is not yet the same cause."]
    for key in sorted(groups, key=lambda k: (-len(groups[k]), k)):
        out.append("- **%s** (%d): %s" % (key, len(set(groups[key])), ", ".join(sorted(set(groups[key])))))
    out += ["", "## Draft leads", "", "Review each before running it.", "", "```sh"]
    for r in rows:
        lead = lead_for(r)
        if lead:
            out.append("../venv/Scripts/python.exe tools/decomp_queue.py reopen %s:%s --lead \"%s\""
                       % (r["unit"], r["function"], lead.replace('"', "'")))
    out.append("```")
    with open(os.path.join(OUT, "summary.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    with open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=1)


def main():
    ap = argparse.ArgumentParser(usage=__doc__.split("\n\n")[1])
    ap.add_argument("functions", nargs="*")
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--status", help="with --queue, only these statuses (comma-separated)")
    ap.add_argument("-j", "--jobs", type=int, default=6)
    ap.add_argument("--anneal", type=int, default=50000)
    ap.add_argument("--seeds", default="1,2,3")
    ap.add_argument("--edits", default=ALL_EDITS)
    ap.add_argument("--resume", action="store_true", help="reuse the summaries of an earlier run")
    args = ap.parse_args()
    global WORKERS
    WORKERS = max(1, (os.cpu_count() or 8) // args.jobs)   # mwcc_explain's searches start their own pools
    os.chdir(ROOT)
    os.makedirs(OUT, exist_ok=True)
    queue = decomp_queue.load()
    if args.functions:
        todo = []
        for name in args.functions:
            if ":" not in name:
                sys.exit("give UNIT:FUNCTION, not %s" % name)
            todo.append(tuple(name.split(":", 1)))
    else:
        want = set(args.status.split(",")) if args.status else None
        todo = [k for k, e in sorted(queue.items()) if not want or e["status"] in want]
    by_unit = collections.defaultdict(list)
    for unit, fn in todo:
        by_unit[unit].append(fn)
    old = {}
    jpath = os.path.join(OUT, "summary.json")
    if os.path.exists(jpath):
        old = {(r["unit"], r["function"]): r for r in json.load(open(jpath, encoding="utf-8"))}
    # the summary keeps the earlier results of functions not run now, as long as they are still queued
    results = [r for k, r in old.items() if k in queue and k not in set(todo)]

    def do_unit(unit):
        out = []
        for fn in by_unit[unit]:
            if args.resume and (unit, fn) in old and old[(unit, fn)]["verdict"] != "error":
                out.append(old[(unit, fn)])
                continue
            r = analyse(unit, fn, args)
            print("%-20s %-44s %-12s %s" % (unit, fn, r["verdict"], describe(r)[:160]), flush=True)
            out.append(r)
        return out

    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        for part in ex.map(do_unit, sorted(by_unit)):
            results += part
    write_summary(results, queue)
    counts = collections.Counter(r["verdict"] for r in results)
    print("%d functions: %s" % (len(results), ", ".join("%d %s" % (n, k) for k, n in counts.most_common())))
    print("summary: %s" % os.path.relpath(os.path.join(OUT, "summary.md")))


if __name__ == "__main__":
    main()
