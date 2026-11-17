#!/usr/bin/env python3
"""Precomputes a brief for one unit, so that a session reads two small files instead of
exploring with Ghidra: a function table with match status, callees, data symbols, todo.md
notes, and m2c drafts of the functions that don't match yet. Run from wrbs-decomp.
  usage: tu_brief.py <unit> [--all]
  writes build/brief/<unit>.md (the table) and build/brief/<unit>.m2c.c (the drafts)
  --all  drafts every function, not only the ones that don't match
  e.g.   tu_brief.py wrSound
"""

import os
import re
import subprocess
import sys

from m2c import m2c_context
from permuter_setup import BUILD, preprocess
from score_unit import build, wrong_lines

HDR = re.compile(r"# \.text:0x[0-9A-Fa-f]+ \| (0x[0-9A-Fa-f]+) \| size: (0x[0-9A-Fa-f]+)")
FN = re.compile(r"\.fn (\S+),")
BL = re.compile(r"\*/\t(?:bl|b)\s+([A-Za-z_]\w*)\s*$")
DATA = re.compile(r"\*/\t\w+\s+[^,]+,\s*([A-Za-z_][\w.]*)@(?:ha|l|sda21)")


def parse_asm(path):
    funcs, cur, addr, size = [], None, None, None
    for line in open(path):
        line = line.rstrip("\n")
        m = HDR.match(line)
        if m:
            addr, size = m.group(1), int(m.group(2), 16)
            continue
        m = FN.match(line)
        if m:
            cur = dict(name=m.group(1), addr=addr, size=size, calls=[], data=[], insns=0)
            continue
        if cur is None:
            continue
        if line.startswith(".endfn"):
            funcs.append(cur)
            cur = None
            continue
        if "*/\t" in line:
            cur["insns"] += 1
            m = BL.search(line)
            if m and m.group(1) != cur["name"] and m.group(1) not in cur["calls"]:
                cur["calls"].append(m.group(1))
            m = DATA.search(line)
            if m and m.group(1) not in cur["data"]:
                cur["data"].append(m.group(1))
    return funcs


def defined_in_src(src_text, name):
    return re.search(rf"^[^\n;{{}}#]*\b{re.escape(name)}\([^;{{}}]*\)\s*\{{", src_text, re.M) is not None


def main():
    args = sys.argv[1:]
    draft_all = "--all" in args
    args = [a for a in args if a != "--all"]
    if len(args) != 1:
        sys.exit(__doc__)
    unit = args[0]
    asm = os.path.join(BUILD, "asm", unit + ".s")
    if not os.path.exists(asm):
        sys.exit(f"no {asm}: build with ninja first, or the unit name is wrong")
    funcs = parse_asm(asm)
    src = f"src/{unit}.c"
    src_text = open(src, encoding="utf-8", errors="replace").read() if os.path.exists(src) else ""
    local = {f["name"] for f in funcs}
    os.makedirs("build/brief", exist_ok=True)

    # Status per function: "no" (not in src), "match", or "N wrong" (asm lines that differ).
    built = False
    if src_text:
        err = build([unit])
        if err:
            print("build failed, match status unknown:\n" + err)
        else:
            built = True
    for f in funcs:
        if not defined_in_src(src_text, f["name"]):
            f["status"] = "no"
        elif not built:
            f["status"] = "?"
        else:
            n = wrong_lines(unit, f["name"])
            f["status"] = "?" if n is None else "match" if n == 0 else f"{n} wrong"
    matched = sum(f["status"] == "match" for f in funcs)

    out = [f"# Brief: {unit}", "",
           f"{len(funcs)} functions, {sum(f['size'] for f in funcs):#x} bytes of code, {matched} match.",
           f"Source: `{src}`" + ("" if src_text else " (does not exist yet)"), ""]
    out += ["## Functions, smallest first", "",
            "Status: `no` = not in src, `match`, or how many asm lines differ.", "",
            "| function | address | size | status | calls | data |", "|---|---|---|---|---|---|"]
    for f in sorted(funcs, key=lambda f: f["size"]):
        calls = ", ".join(c if c not in local else f"**{c}**" for c in f["calls"]) or "-"
        data = ", ".join(f["data"][:6]) + (" ..." if len(f["data"]) > 6 else "")
        out.append(f"| {f['name']} | {f['addr']} | {f['size']:#x} | {f['status']} | {calls} | {data or '-'} |")
    out += ["", "Bold callees are in this unit: do them first (leaves up)."]

    if os.path.exists("todo.md"):
        word = re.compile(rf"\b{re.escape(unit)}\b")
        notes = [l for l in open("todo.md", encoding="utf-8").read().splitlines() if word.search(l)]
        if notes:
            out += ["", "## todo.md mentions", ""]
            out += ["- " + re.sub(r"^\s*[-*]\s+", "", l) for l in notes]

    with open(f"build/brief/{unit}.md", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")

    todo = [f["name"] for f in funcs if draft_all or f["status"] != "match"]
    drafts = f"build/brief/{unit}.m2c.c"
    if not todo:
        with open(drafts, "w", encoding="utf-8") as f:
            f.write("// every function matches; use --all for drafts anyway\n")
    else:
        ctx = f"build/brief/{unit}.ctx.c"
        with open(ctx, "w", encoding="utf-8") as f:
            f.write(m2c_context(src) if src_text else "")
        cmd = [sys.executable, os.path.join("..", "tools", "m2c", "m2c.py"),
               "--target", "ppc-mwcc-c", "--context", ctx]
        if not draft_all:
            for name in todo:
                cmd += ["-f", name]
        r = subprocess.run(cmd + [asm], capture_output=True, text=True, encoding="utf-8", errors="replace")
        with open(drafts, "w", encoding="utf-8") as f:
            f.write(r.stdout)
        if r.returncode:
            print("m2c failed:", r.stderr[-500:])
    print(f"build/brief/{unit}.md ({matched} of {len(funcs)} match)\n"
          f"{drafts} ({len(todo)} drafts)")


if __name__ == "__main__":
    main()
