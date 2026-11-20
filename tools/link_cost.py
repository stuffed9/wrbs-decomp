#!/usr/bin/env python3
"""Rank the game TUs by cost to link: what is left until every function is at 100%.

Run `ninja progress` first, it writes build/GWRE01/report.json.
Writes the full table to build/GWRE01/link_cost.md and prints the first N rows.
Usage: python tools/link_cost.py [--md] [--top N]
"""
import json
import re
import sys

SKIP = ("dolphin", "MetroTRK", "TRK", "MSL", "musyx", "Runtime", "auto_")
DATA_SECTIONS = [".rodata", ".data", ".bss", ".sdata", ".sbss", ".sdata2"]


def read_splits():
    splits = {}
    cur = None
    for line in open("config/GWRE01/splits.txt", encoding="utf-8"):
        m = re.match(r"^(\S+\.(?:c|cpp|s)):", line)
        if m:
            cur = splits.setdefault(m.group(1), set())
        elif cur is not None and line.startswith("\t"):
            cur.add(line.split()[0])
    return splits


def main():
    top = 40
    if "--top" in sys.argv:
        top = int(sys.argv[sys.argv.index("--top") + 1])
    md = "--md" in sys.argv
    report = json.load(open("build/GWRE01/report.json"))
    splits = read_splits()
    rows = []
    for u in report["units"]:
        name = u["name"].split("/", 1)[1]
        if any(k in name for k in SKIP):
            continue
        funcs = u.get("functions", [])
        if not funcs:
            continue
        bad = [f for f in funcs if float(f.get("fuzzy_match_percent", 0)) < 99.999]
        if not bad:
            continue
        size = sum(int(f["size"]) for f in funcs)
        wrong = sum(int(f["size"]) * (1 - float(f.get("fuzzy_match_percent", 0)) / 100) for f in bad)
        unwritten = sum(1 for f in bad if float(f.get("fuzzy_match_percent", 0)) == 0)
        near = sum(1 for f in bad if float(f.get("fuzzy_match_percent", 0)) >= 99)
        have = splits.get(name + ".c", set())
        missing_data = [s for s in DATA_SECTIONS if s not in have]
        rows.append((wrong, name, len(funcs), len(bad), unwritten, near, size, missing_data))
    rows.sort()

    header = [
        "| # | TU | Not 100% | Of those unwritten / 99%+ | Wrong bytes (est.) | TU size | Data splits |",
        "|---|---|---|---|---|---|---|",
    ]
    table = []
    text = []
    for i, (wrong, name, nf, nb, unw, near, size, md_) in enumerate(rows, 1):
        data = "all" if len(md_) == 0 else ("none" if len(md_) == len(DATA_SECTIONS) else "no " + " ".join(md_))
        table.append(f"| {i} | {name} | {nb} of {nf} | {unw} / {near} | {wrong:.0f} | {size} | {data} |")
        text.append(f"{i:3} {name:24} {nb:2}/{nf:2} bad, {unw} unwritten, {near} at 99%+, wrong~{wrong:7.0f} of {size:6}, data: {data}")
    with open("build/GWRE01/link_cost.md", "w", encoding="utf-8") as f:
        f.write("\n".join(header + table) + "\n")
    print("\n".join(header + table[:top] if md else text[:top]))
    print(f"full table: build/GWRE01/link_cost.md ({len(rows)} TUs)", file=sys.stderr)


main()
