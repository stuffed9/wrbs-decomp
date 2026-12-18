#!/usr/bin/env python3
"""Create (or remove) a git worktree of wrbs-decomp, so that several agents can decompile at once.

Each worktree is a sibling of wrbs-decomp, named wrbs-decomp-<name>, on its own branch wt/<name>.
It must be a sibling: the tools and docs reach ../venv, ../tools, ../headers and ../refs by relative path.
It gets its own build/ dir, so ninja runs in different worktrees don't collide.

Setting up copies what git doesn't track but the build needs:
- orig/<version>/sys/main.dol for each version (the only game file the build reads, see config/<version>/config.yml),
- build/compilers, build/binutils and build/tools (so configure doesn't download them again),
- GWRE01.map and .claude/settings.local.json, when they exist.
Then it runs configure.py and a full ninja build, unless --no-build.

Run from wrbs-decomp, with ../venv/Scripts/python.exe:
    python tools/setup_worktree.py wt1 wt2       # create wrbs-decomp-wt1 and wrbs-decomp-wt2
    python tools/setup_worktree.py --remove wt1  # delete the worktree; the branch wt/wt1 is kept

Merge a worktree's work from the main tree with `git merge wt/<name>`.
"""

import argparse
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARENT = os.path.dirname(ROOT)
PYTHON = os.path.join(PARENT, "venv", "Scripts", "python.exe")
NINJA = os.path.join(PARENT, "venv", "Scripts", "ninja.exe")

COPY_FILES = [
    os.path.join("orig", "GWRE01", "sys", "main.dol"),
    os.path.join("orig", "GWRJ01", "sys", "main.dol"),
    os.path.join("orig", "WR0925KUS", "sys", "main.dol"),
    os.path.join("orig", "GWRP01", "sys", "main.dol"),
    "GWRE01.map",
    os.path.join(".claude", "settings.local.json"),
]
REQUIRED_FILES = {COPY_FILES[0]}
COPY_DIRS = [os.path.join("build", d) for d in ("compilers", "binutils", "tools")]


def run(cmd, cwd):
    print("+ " + " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def git(*args, cwd=ROOT, capture=False):
    result = subprocess.run(["git", *args], cwd=cwd, check=not capture, capture_output=capture, text=True)
    return result


def worktree_path(name):
    return os.path.join(PARENT, "wrbs-decomp-" + name)


def create(name, base, build):
    path = worktree_path(name)
    branch = "wt/" + name
    if os.path.exists(path):
        sys.exit("error: %s already exists" % path)

    branch_exists = git("rev-parse", "--verify", "--quiet", "refs/heads/" + branch, capture=True).returncode == 0
    if branch_exists:
        run(["git", "worktree", "add", path, branch], ROOT)
    else:
        run(["git", "worktree", "add", "-b", branch, path, base], ROOT)

    for rel in COPY_FILES:
        src = os.path.join(ROOT, rel)
        if not os.path.exists(src):
            if rel in REQUIRED_FILES:
                sys.exit("error: missing %s" % src)
            continue
        dst = os.path.join(path, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        print("copied " + rel)
    for rel in COPY_DIRS:
        src = os.path.join(ROOT, rel)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(path, rel))
            print("copied " + rel)

    if build:
        run([PYTHON, "configure.py"], path)
        run([NINJA], path)
    print("worktree ready: %s (branch %s)" % (path, branch))


def remove(name):
    path = worktree_path(name)
    listed = git("worktree", "list", "--porcelain", capture=True).stdout
    norm = os.path.normcase(os.path.normpath(path))
    paths = [
        os.path.normcase(os.path.normpath(line[len("worktree ") :]))
        for line in listed.splitlines()
        if line.startswith("worktree ")
    ]
    if norm not in paths:
        sys.exit("error: %s is not a worktree of this repo" % path)
    status = git("status", "--porcelain", cwd=path, capture=True).stdout
    if status.strip():
        sys.exit("error: %s has uncommitted changes:\n%s" % (path, status))
    # --force because build/ and the copied files are untracked.
    run(["git", "worktree", "remove", "--force", path], ROOT)
    print("removed %s; branch wt/%s is kept (delete it with git branch -d wt/%s)" % (path, name, name))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="+", help="worktree names, like wt1")
    parser.add_argument("--base", default="main", help="commit for a new branch (default: main)")
    parser.add_argument("--no-build", action="store_true", help="skip configure.py and ninja")
    parser.add_argument("--remove", action="store_true", help="remove the worktrees instead")
    args = parser.parse_args()
    for name in args.names:
        if args.remove:
            remove(name)
        else:
            create(name, args.base, not args.no_build)


if __name__ == "__main__":
    main()
