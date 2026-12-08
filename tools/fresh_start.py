#!/usr/bin/env python3
"""Prepare a worktree for a fresh decompilation of stuck functions, so that an agent writes them again from the asm.

A function stuck after many attempts may sit in a local minimum built on early decisions.
This removes what would carry those decisions into the next attempt:
- the function's body, replaced by an empty stub with its signature and a one-line TODO;
- its TODO: the comment lines above the definition from the first `// TODO` down (the description lines above
  that stay);
- its variant ledger (variants/<unit>/<function>.py and the version copies variants/<unit>/<function>.*.c);
- with --helper, a static helper that only these functions use, with the whole comment block above it;
- the worktree's tool caches, which hold copies of the old source (briefs, try_variants, sched, explain,
  permuter outputs, scratchpads): everything in build/ except the extracted target, our objects, the compilers,
  binutils and tools.
Then it commits the removal on the worktree's branch, unless --no-commit, and rebuilds unless --no-build.

The agent can still see the old code in git history, in the `note` column of decompilation_queue.md and in the
"Seen here" passages of docs/matching/ that name the function, so its prompt must rule those out.
A removed body can also move another function's .sdata2 constants (a neighbour may stop matching until the
rewrite puts them back): score the unit before and after with tools/score_unit.py.

Run from wrbs-decomp, with ../venv/Scripts/python.exe, on a clean worktree:
    python tools/fresh_start.py wt1 wrReplay:UpdateCameraMode13
    python tools/fresh_start.py wt3 image:LoadMenuSprite --helper image:GetHudDataPalette
    python tools/fresh_start.py wt2 --caches-only
"""

import argparse
import glob
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARENT = os.path.dirname(ROOT)
NINJA = os.path.join(PARENT, "venv", "Scripts", "ninja.exe")
NOTE = b"// TODO: removed for a fresh decompilation from the asm."

KEEP_BUILD = {"GWRE01", "compilers", "binutils", "tools"}
KEEP_GWRE01 = {"asm", "bin", "include", "obj", "src", "config.json", "ldscript.lcf", "main.dol", "main.elf", "ok",
               "report.json", "report.md", "treemap.html"}


def find_definition(lines, name):
    """Index of the line that opens the definition of name (at column 0, ending with `{`)."""
    pat = re.compile(rb"^[A-Za-z_].*\b" + re.escape(name.encode()) + rb"\s*\(.*\)\s*\{\s*$")
    hits = [i for i, l in enumerate(lines) if pat.match(l)]
    if len(hits) != 1:
        sys.exit("%s: %d definitions found" % (name, len(hits)))
    return hits[0]


def closing_brace(lines, start):
    return next(i for i in range(start, len(lines)) if lines[i].rstrip(b"\r\n") == b"}")


def comment_block_start(lines, d):
    """First line of the contiguous // block above line d."""
    a = d
    while a > 0 and lines[a - 1].lstrip().startswith(b"//"):
        a -= 1
    return a


def remove_function(lines, name, eol):
    d = find_definition(lines, name)
    e = closing_brace(lines, d)
    a = comment_block_start(lines, d)
    todo = next((i for i in range(a, d) if lines[i].startswith(b"// TODO")), d)
    sig = lines[d].rstrip(b"\r\n")
    stub = [NOTE + eol, sig + eol, b"}" + eol]
    print("%s: removed %d lines (%d of comments)" % (name, e + 1 - todo, d - todo))
    return lines[:todo] + stub + lines[e + 1:]


def remove_helper(lines, name):
    d = find_definition(lines, name)
    e = closing_brace(lines, d)
    a = comment_block_start(lines, d)
    if e + 1 < len(lines) and lines[e + 1].strip() == b"":
        e += 1
    print("%s: removed helper, %d lines" % (name, e + 1 - a))
    return lines[:a] + lines[e + 1:]


def edit_unit(wt, unit, functions, helpers):
    path = os.path.join(wt, "src", unit + ".c")
    data = open(path, "rb").read()
    eol = b"\r\n" if b"\r\n" in data else b"\n"
    lines = data.splitlines(keepends=True)
    for h in helpers:
        lines = remove_helper(lines, h)
    for f in functions:
        lines = remove_function(lines, f, eol)
    open(path, "wb").write(b"".join(lines))
    for f in functions:
        ledgers = glob.glob(os.path.join(wt, "variants", unit, f + ".py"))
        ledgers += glob.glob(os.path.join(wt, "variants", unit, f + ".*.c"))
        for p in ledgers:
            subprocess.run(["git", "-C", wt, "rm", "-q", os.path.relpath(p, wt)], check=True)
            print("removed", os.path.relpath(p, wt))


def clear_caches(wt):
    build = os.path.join(wt, "build")
    for d, keep in ((build, KEEP_BUILD), (os.path.join(build, "GWRE01"), KEEP_GWRE01)):
        if not os.path.isdir(d):
            continue
        for name in os.listdir(d):
            if name in keep:
                continue
            p = os.path.join(d, name)
            if os.path.isdir(p):
                shutil.rmtree(p)
            else:
                os.remove(p)
    os.makedirs(os.path.join(build, "scratchpad"), exist_ok=True)
    print("cleared the caches in", build)


def by_unit(names):
    units = {}
    for n in names:
        unit, _, f = n.partition(":")
        if not f:
            sys.exit("%s: expected UNIT:FUNCTION" % n)
        units.setdefault(unit, []).append(f)
    return units


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("worktree", help="worktree name, like wt1 (the directory ../wrbs-decomp-<name>)")
    ap.add_argument("functions", nargs="*", help="UNIT:FUNCTION to remove")
    ap.add_argument("--helper", action="append", default=[], help="UNIT:HELPER, a static helper to remove too")
    ap.add_argument("--caches-only", action="store_true", help="only clear the caches")
    ap.add_argument("--no-commit", action="store_true")
    ap.add_argument("--no-build", action="store_true")
    args = ap.parse_args()

    wt = os.path.join(PARENT, "wrbs-decomp-" + args.worktree)
    if not os.path.isdir(wt) or os.path.abspath(wt) == ROOT:
        sys.exit("%s is not a worktree" % wt)
    if not args.caches_only:
        if not args.functions:
            sys.exit("no functions given")
        if subprocess.run(["git", "-C", wt, "status", "--porcelain"], capture_output=True, text=True).stdout.strip():
            sys.exit("%s has uncommitted changes" % wt)
        funcs, helpers = by_unit(args.functions), by_unit(args.helper)
        for unit in sorted(set(funcs) | set(helpers)):
            edit_unit(wt, unit, funcs.get(unit, []), helpers.get(unit, []))
    clear_caches(wt)
    if args.caches_only:
        return
    if not args.no_build:
        r = subprocess.run([NINJA], cwd=wt, capture_output=True, text=True)
        print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "", r.stderr.strip())
        if r.returncode:
            sys.exit("the build failed: fix it before starting an agent")
    if not args.no_commit:
        names = ", ".join(n.partition(":")[2] for n in args.functions)
        msg = ("%s: removed for a fresh decompilation from the asm\n\n"
               "The body, its TODO and its variant ledger are removed (tools/fresh_start.py), so that an agent\n"
               "writes the function again from the asm without the earlier attempts' decisions.\n" % names)
        subprocess.run(["git", "-C", wt, "commit", "-qam", msg], check=True)
        print(subprocess.run(["git", "-C", wt, "log", "--oneline", "-1"], capture_output=True, text=True).stdout.strip())


if __name__ == "__main__":
    main()
