#!/usr/bin/env python3
"""Builds every version of the game and checks that each gives its original DOL.

usage: check_versions.py [VERSION...]

build.ninja holds one version at a time, so this runs configure.py for each version (all of configure.py's
VERSIONS by default), builds build/<version>/ok, and restores the configuration it found.
A change to shared source made for one version can break another: run this before committing such a change.
Run from wrbs-decomp, with ../venv/Scripts/python.exe.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from near_misses import ROOT, configure, configured_args, configured_version, versions  # noqa: E402


def main():
    want = [v.upper() for v in sys.argv[1:]] or versions()
    bad = [v for v in want if v not in versions()]
    if bad:
        sys.exit("unknown version %s; the versions are %s" % (", ".join(bad), ", ".join(versions())))
    ninja = os.path.join(os.path.dirname(sys.executable), "ninja.exe")
    ninja = ninja if os.path.exists(ninja) else "ninja"
    was, was_args = configured_version(), configured_args()
    failed = []
    try:
        for v in want:
            configure(v)
            r = subprocess.run([ninja, "build/%s/ok" % v], capture_output=True, text=True, cwd=ROOT)
            if r.returncode:
                failed.append(v)
                print("%s: FAILED" % v)
                print((r.stdout + r.stderr)[-2000:])
            else:
                print("%s: OK" % v)
    finally:
        configure(was, was_args)
    if failed:
        sys.exit("failed: " + ", ".join(failed))


if __name__ == "__main__":
    main()
