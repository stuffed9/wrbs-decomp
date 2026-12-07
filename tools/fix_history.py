#!/usr/bin/env python3
"""Mines the git history for fixes: the source changes that brought a function closer to the original, and the
compiler decisions that each one changed. Then, for a stuck function, finds the past fixes that changed the same kind
of decision that mwcc_whatif.py says the original makes differently.

A commit that improved a function is a solved case of "the compiler decided X, and spelling Y fixed it". Each one is
recorded with the decisions (cse, copyprop, exprprop, vn, bcopy, hoist, coalesce, sched, as mwcc_whatif.py logs them)
that the old source made and the new one doesn't (removed), and the reverse (added), and the source diff.

scan:  for every commit that changes a src/*.c file, compiles the file before and after (each with the include/ of its
       own commit, and the current build/GWRE01/include), scores every function of it against the original asm, and
       for each function that got better, compiles both sides again with the decision log of mwcc_explain's compiler.
       Whole files are scored, so a function that improved through a change to an inline helper is found too.
       Results are cached per commit in build/fix_history/commits/, so a second scan only does the new commits.
       Old sources that no longer compile with the current generated headers, and functions renamed since, are
       skipped (and counted).
query: runs mwcc_whatif.py on the function and matches each reversal that helps ("the original doesn't do this") with
       the recorded fixes that removed a decision of the same kind, best text match first; with --kind, it lists the
       fixes of a kind without running whatif.

usage:
  fix_history.py scan [--rev REV] [--limit N] [--since DATE] [-j N]
  fix_history.py query <unit> <function> [--top N] [--per N] [--kinds K,...]
  fix_history.py query --kind K [--grep TEXT] [--per N]
  fix_history.py show <commit> <function>
  fix_history.py stats
Run from wrbs-decomp. The decisions use mwcc_explain's compiler (build/tools/mwcc_explain, see mwcc_explain.py).
"""
import argparse
import difflib
import glob
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mwcc_explain as mx  # noqa: E402
from func_diff import BUILD, mask as mask_symbols, read_function, wrong_lines  # noqa: E402

OUT = os.path.join("build", "fix_history")
CACHE = os.path.join(OUT, "commits")
VERSION = 2  # bump to rescan cached commits after a change to what a record holds
DECISION = re.compile(r"^(\w+)#(\d+) (\d+)/(\d+): (.*)$")
DTK = os.path.join("build", "tools", "dtk.exe")
DEFAULT_UNIT = "wrJetSkiCpu"   # flags for a file that is no longer in build.ninja (the game units share them)


def git(*args, binary=False):
    r = subprocess.run(["git", *args], capture_output=True)
    if r.returncode:
        return None
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


# ---------------------------------------------------------------------------------------------------- compiling

_orig_index = None


def orig_index():
    """{function: path of the original asm file that has it}."""
    global _orig_index
    if _orig_index is None:
        _orig_index = {}
        for path in glob.glob(os.path.join(BUILD, "asm", "**", "*.s"), recursive=True):
            for line in open(path, encoding="utf-8", errors="replace"):
                m = re.match(r"\.fn (\w+),", line)
                if m:
                    _orig_index.setdefault(m.group(1), path)
    return _orig_index


_orig_cache = {}


def orig_function(fn):
    if fn not in _orig_cache:
        path = orig_index().get(fn)
        _orig_cache[fn] = read_function(path, fn) if path else None
    return _orig_cache[fn]


_flags = {}


def flags_for(path):
    """(rule, cflags) of the source file PATH (src/...), or of DEFAULT_UNIT when build.ninja doesn't have it."""
    unit = os.path.splitext(os.path.relpath(path, "src"))[0]
    if unit not in _flags:
        target = os.path.join(BUILD, "src", unit + ".o")
        text = open("build.ninja", encoding="utf-8").read().replace("$\n", "")
        found = None
        for block in re.split(r"\n(?=build )", text):
            m = re.match(r"build (\S+\.o):\s+(mwcc\w*)\s+(\S+)", block)
            if m and m.group(1) == target:
                v = dict(re.findall(r"^  (\w+) = (.*)$", block, re.M))
                if v.get("mw_version") == "GC\\1.2.5":
                    found = m.group(2), re.sub(r" +", " ", v["cflags"])
                break
        _flags[unit] = found
    return _flags[unit] or flags_for(os.path.join("src", DEFAULT_UNIT + ".c"))


_inc_lock = threading.Lock()


def include_snapshot(commit):
    """A copy of the commit's include/ (shared by the commits with the same tree), relative to wrbs-decomp."""
    tree = (git("rev-parse", f"{commit}:include") or "").strip()
    if not tree:
        return "include"
    d = os.path.join(OUT, "inc", tree[:12])
    with _inc_lock:
        if not os.path.exists(os.path.join(d, ".done")):
            shutil.rmtree(d, ignore_errors=True)
            data = git("archive", "--format=tar", tree, binary=True)
            os.makedirs(d, exist_ok=True)
            with tarfile.open(fileobj=io.BytesIO(data)) as t:
                t.extractall(os.path.join(d, "include"), filter="fully_trusted")
            open(os.path.join(d, ".done"), "w").close()
    return os.path.join(d, "include").replace("\\", "/")


def compile_file(work, path, text, commit, fn=None):
    """Compiles TEXT as the source file PATH with the include/ of COMMIT, in the directory WORK.
    With FN, logs the compiler's decisions in FN. Returns (path of the disassembly or None, decisions, error)."""
    shutil.rmtree(work, ignore_errors=True)
    src = os.path.join(work, path)
    os.makedirs(os.path.dirname(src), exist_ok=True)
    with open(src, "wb") as f:
        f.write(text)
    rule, cflags = flags_for(path)
    inc = include_snapshot(commit)
    cflags = re.sub(r"(?<![\w/])-i include(\S*)", lambda m: f"-i {inc}{m.group(1)}", cflags)
    cflags += " -i " + os.path.dirname(path).replace("\\", "/")   # local includes like wrjetskidraw.fn
    env = dict(os.environ)
    log = os.path.join(work, "decisions.txt")
    if fn:
        env.update(MWCC_EXPLAIN=fn, MWCC_EXPLAIN_OUT=os.path.join(work, "report.txt"), MWCC_EXPLAIN_IR="0",
                   MWCC_WHATIF_FLIP="", MWCC_WHATIF_OUT=log)
    cmd = f'"{os.path.abspath(mx.EXE)}" {cflags} -c {src} -o {work}'
    if rule.startswith("mwcc_sjis"):
        cmd = os.path.join("build", "tools", "sjiswrap.exe") + " " + cmd
    try:
        r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=180)
    except subprocess.TimeoutExpired:
        return None, [], "timeout"
    obj = os.path.join(work, os.path.splitext(os.path.basename(path))[0] + ".o")
    if r.returncode or not os.path.exists(obj):
        return None, [], (r.stdout + r.stderr).strip()[-300:]
    s = os.path.join(work, "ours.s")
    r = subprocess.run([DTK, "elf", "disasm", obj, s], capture_output=True, text=True)
    if r.returncode:
        return None, [], "dtk failed"
    decisions = []
    if fn and os.path.exists(log):
        for line in open(log, encoding="latin-1"):
            m = DECISION.match(line.rstrip("\r\n"))
            if m:
                decisions.append((m.group(1), m.group(5)))
    return s, decisions, ""


def functions_in(asm_path):
    names = []
    for line in open(asm_path, encoding="utf-8", errors="replace"):
        m = re.match(r"\.fn (\w+),", line)
        if m:
            names.append(m.group(1))
    return names


def scores(asm, orig):
    return (wrong_lines(mask_symbols(orig), mask_symbols(asm)),
            wrong_lines([mx.mask(l) for l in orig], [mx.mask(l) for l in asm]))


def normalize(kind, text):
    """A decision's text without line numbers, registers and cycles, to compare the two sides and across functions."""
    text = re.sub(r"\bline \d+", "line _", text)
    text = re.sub(r"\bcycle \d+", "cycle _", text)
    text = re.sub(r"(?<![\w.])([rf])\d+\b", r"\1_", text)   # real and virtual registers (f1009)
    text = re.sub(r"@\d+\b", "@_", text)
    return re.sub(r"\b[0-9A-F]{8}\b", "_", text)


def function_text(text, fn):
    for first, last, name in mx.function_ranges(text):
        if name == fn:
            return "\n".join(text.splitlines()[first - 1:last])
    return None


def source_diff(before, after, fn, limit=160):
    """The diff of FN's body, then of the other functions and lines that changed (inline helpers, macros)."""
    b, a = before.decode("latin-1"), after.decode("latin-1")
    out = []
    fb, fa = function_text(b, fn), function_text(a, fn)
    if fb is not None and fa is not None and fb != fa:
        out += list(difflib.unified_diff(fb.splitlines(), fa.splitlines(), fn, fn, n=2, lineterm=""))[2:]
    if fb is not None and fa is not None:   # the rest of the file, with FN's body (shown above) left out
        b, a = b.replace(fb, f"<{fn}>"), a.replace(fa, f"<{fn}>")
    rest = list(difflib.unified_diff(b.splitlines(), a.splitlines(), n=1, lineterm=""))[2:]
    if rest:
        out += ["(elsewhere in the file)"] + rest
    if len(out) > limit:
        out = out[:limit] + [f"... ({len(out) - limit} more lines)"]
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------------- scan

def commits(rev, since, limit):
    args = ["log", "--no-merges", "--format=%H", rev]
    if since:
        args.append(f"--since={since}")
    if limit:
        args.append(f"-{limit}")
    return [c for c in git(*args, "--", "src").split() if c]


def scan_commit(commit):
    path_cache = os.path.join(CACHE, commit + ".json")
    if os.path.exists(path_cache):
        data = json.load(open(path_cache, encoding="utf-8"))
        if data.get("version") == VERSION:
            return data
    subject = git("log", "-1", "--format=%s", commit).strip()
    body = git("log", "-1", "--format=%b", commit).strip()
    date = git("log", "-1", "--format=%as", commit).strip()
    files = [f for f in git("diff-tree", "--no-commit-id", "-r", "--name-only", "--diff-filter=M", commit).split()
             if f.startswith("src/") and f.endswith(".c")]
    data = {"version": VERSION, "commit": commit, "subject": subject, "body": body[:800], "date": date,
            "records": [], "skipped": []}
    work = os.path.join(OUT, "work", commit[:12])
    for path in files:
        before = git("show", f"{commit}^:{path}", binary=True)
        after = git("show", f"{commit}:{path}", binary=True)
        if before is None or after is None:
            continue
        sb, _, eb = compile_file(os.path.join(work, "b"), path, before, commit + "^")
        sa, _, ea = compile_file(os.path.join(work, "a"), path, after, commit)
        if not sb or not sa:
            data["skipped"].append({"file": path, "why": "compile: " + (eb or ea)[:200]})
            continue
        for fn in functions_in(sa):
            orig = orig_function(fn)
            if not orig:
                continue
            asm_b, asm_a = read_function(sb, fn), read_function(sa, fn)
            if not asm_b or asm_b == asm_a:
                continue
            wb, rb = scores(asm_b, orig)
            wa, ra = scores(asm_a, orig)
            if not (wa < wb or (wa == wb and ra < rb)):
                continue
            _, db, _ = compile_file(os.path.join(work, "db"), path, before, commit + "^", fn)
            _, da, _ = compile_file(os.path.join(work, "da"), path, after, commit, fn)
            # Scheduler picks change all over the function when anything moves: only their count is kept.
            cb = Counter((k, normalize(k, t)) for k, t in db if k != "sched")
            ca = Counter((k, normalize(k, t)) for k, t in da if k != "sched")
            data["records"].append({
                "file": path, "fn": fn, "before": [wb, rb], "after": [wa, ra],
                "sched": [sum(k == "sched" for k, _ in db), sum(k == "sched" for k, _ in da)],
                "removed": sorted((cb - ca).elements()), "added": sorted((ca - cb).elements()),
                "diff": source_diff(before, after, fn)})
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(CACHE, exist_ok=True)
    json.dump(data, open(path_cache, "w", encoding="utf-8"), indent=1)
    return data


def cmd_scan(args):
    mx.ensure_compiler()
    todo = commits(args.rev, args.since, args.limit)
    print(f"{len(todo)} commits change src/; scanning with {args.jobs} jobs")
    orig_index()
    n = recs = skipped = 0
    with ThreadPoolExecutor(args.jobs) as ex:
        for data in ex.map(scan_commit, todo):
            n += 1
            recs += len(data["records"])
            skipped += len(data["skipped"])
            for r in data["records"]:
                print(f"  {data['commit'][:8]} {r['fn']}: {r['before'][0]}/{r['before'][1]} -> "
                      f"{r['after'][0]}/{r['after'][1]}  -{len(r['removed'])} +{len(r['added'])} decisions")
            if n % 50 == 0:
                print(f"({n}/{len(todo)} commits, {recs} fixes, {skipped} files skipped)", flush=True)
    print(f"{n} commits, {recs} fixes recorded, {skipped} files that didn't compile with today's headers")


def load_records():
    out = []
    for path in glob.glob(os.path.join(CACHE, "*.json")):
        data = json.load(open(path, encoding="utf-8"))
        for r in data["records"]:
            out.append(dict(r, commit=data["commit"], subject=data["subject"], date=data["date"]))
    return out


# ---------------------------------------------------------------------------------------------------- query

def print_record(r, why=None, diff_lines=24):
    print(f"  {r['commit'][:8]} {r['date']} {r['fn']} ({r['file']}): {r['before'][0]}/{r['before'][1]} -> "
          f"{r['after'][0]}/{r['after'][1]}")
    print(f"      {r['subject']}")
    if why:
        print(f"      removed: {why}")
    lines = r["diff"].splitlines()
    for line in lines[:diff_lines]:
        print("      | " + line)
    if len(lines) > diff_lines:
        print(f"      | ... (fix_history.py show {r['commit'][:8]} {r['fn']})")


def similarity(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def shape(kind, text):
    """The part of a decision's text that says what kind of thing it is, without the expressions."""
    if kind == "coalesce":
        return "merged" if text.endswith(": merged") else "kept"
    if kind == "sched":
        m = re.match(r"(\w+)", text)
        return m.group(1) if m else ""
    return re.sub(r"[\w.\[\]>-]+", "x", text)


def cmd_query(args):
    recs = load_records()
    if not recs:
        sys.exit("no records: run `fix_history.py scan` first")
    if args.kind:
        hits = [r for r in recs if any(k == args.kind for k, _ in r["removed"] + r["added"])
                and (not args.grep or args.grep in r["diff"] or any(args.grep in t for _, t in r["removed"]))]
        hits.sort(key=lambda r: -(r["before"][0] - r["after"][0]))
        print(f"{len(hits)} fixes changed a {args.kind} decision")
        for r in hits[:args.per]:
            why = "; ".join(t for k, t in r["removed"] if k == args.kind)[:300]
            print_record(r, why)
        return
    cmd = [sys.executable, os.path.join("tools", "mwcc_whatif.py"), args.unit, args.function, "--top", str(args.top)]
    if args.kinds:
        cmd += ["--kinds", args.kinds]
    print("running " + " ".join(cmd[1:]), flush=True)
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    reversals, cur = [], None
    base = None
    for line in out.splitlines():
        m = re.match(rf"{re.escape(args.function)}: (\d+) wrong lines", line)
        if m and base is None:
            base = int(m.group(1))
        m = re.match(r"\s+(\d+)\s+(\d+)\s+(\w+)#(\d+)", line)
        if m:
            cur = [m.group(3), int(m.group(1)), int(m.group(2)), f"{m.group(3)}#{m.group(4)}", ""]
            reversals.append(cur)
        elif cur and line.strip().startswith("ours:"):
            cur[4] = line.split("ours:", 1)[1].strip()
    print(out.strip().splitlines()[-1] if out.strip() else "")
    # Reversals that bring the function closer: the original doesn't make that decision.
    reversals = [r for r in reversals if base is None or r[1] < base]
    if not reversals:
        # No reversal helps: the near misses are values that ours computes again and the original may reuse,
        # so look for past fixes that added a decision of that kind.
        near = []
        on = False
        for line in out.splitlines():
            if line.startswith("near misses"):
                on = True
                continue
            m = re.match(r"\s+(\*?)\s*(\w+)\s+(.*)$", line) if on else None
            if m and not line.startswith("summary"):
                near.append((m.group(2), m.group(3), m.group(1) == "*"))
            elif on and not line.strip():
                on = False
        if not near:
            sys.exit("no reversal helps and there are no near misses: nothing to match")
        print("no reversal helps; matching the near misses with past fixes that added a decision of their kind")
        for kind, text, marked in sorted(near, key=lambda n: not n[2])[:args.top]:
            norm = normalize(kind, text)
            cands = []
            for r in recs:
                best = max((similarity(norm, t) for k, t in r["added"] if k == kind), default=0)
                if best:
                    cands.append((best + min(r["before"][0] - r["after"][0], 40) / 200, r))
            cands.sort(key=lambda x: -x[0])
            print(f"\n== near miss{' (on a line where our code differs)' if marked else ''}: {kind} {text}")
            print(f"   {len(cands)} past fixes added a {kind} decision; the closest:")
            for score, r in cands[:args.per]:
                why = max((t for k, t in r["added"] if k == kind), key=lambda t: similarity(norm, t))
                print_record(r, None)
                print(f"      added: {why}")
        return
    for kind, w, s, flip, text in reversals:
        norm = normalize(kind, text)
        sh = shape(kind, norm)
        cands = []
        for r in recs:
            best = 0
            for k, t in r["removed"]:
                if k != kind:
                    continue
                score = similarity(norm, t) + (0.5 if shape(k, t) == sh else 0)
                best = max(best, score)
            if best:
                gain = r["before"][0] - r["after"][0]
                cands.append((best + min(gain, 40) / 200 + (0.2 if r["after"][0] == 0 else 0), r))
        cands.sort(key=lambda x: -x[0])
        print(f"\n== {flip} ({w} wrong, {s} with registers masked, when reversed)")
        print(f"   ours: {text}")
        print(f"   {len(cands)} past fixes removed a {kind} decision; the closest:")
        for score, r in cands[:args.per]:
            why = max((t for k, t in r["removed"] if k == kind), key=lambda t: similarity(norm, t))
            print_record(r, why)


def cmd_show(args):
    for r in load_records():
        if r["commit"].startswith(args.commit) and r["fn"] == args.function:
            print_record(r, diff_lines=10 ** 6)
            for side in ("removed", "added"):
                print(f"  {side}:")
                for k, t in r[side]:
                    print(f"    {k:9s} {t}")
            return
    sys.exit("no such record")


def cmd_stats(args):
    recs = load_records()
    files = glob.glob(os.path.join(CACHE, "*.json"))
    skipped = sum(len(json.load(open(p, encoding="utf-8"))["skipped"]) for p in files)
    print(f"{len(files)} commits scanned, {len(recs)} fixes, {skipped} files skipped, "
          f"{sum(1 for r in recs if r['after'][0] == 0)} fixes that matched")
    kinds = Counter(k for r in recs for k, _ in r["removed"])
    print("decisions removed by fixes, by kind: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()))
    none = sum(1 for r in recs if not r["removed"] and not r["added"])
    print(f"{none} fixes changed no logged decision (control flow, instruction selection, the frame, or colouring)")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("--rev", default="HEAD")
    s.add_argument("--since")
    s.add_argument("--limit", type=int)
    s.add_argument("-j", "--jobs", type=int, default=os.cpu_count())
    q = sub.add_parser("query")
    q.add_argument("unit", nargs="?")
    q.add_argument("function", nargs="?")
    q.add_argument("--top", type=int, default=8)
    q.add_argument("--per", type=int, default=3)
    q.add_argument("--kinds")
    q.add_argument("--kind")
    q.add_argument("--grep")
    w = sub.add_parser("show")
    w.add_argument("commit")
    w.add_argument("function")
    sub.add_parser("stats")
    args = p.parse_args()
    if args.cmd == "query" and not args.kind and not args.function:
        p.error("query needs <unit> <function>, or --kind")
    {"scan": cmd_scan, "query": cmd_query, "show": cmd_show, "stats": cmd_stats}[args.cmd](args)


if __name__ == "__main__":
    main()
