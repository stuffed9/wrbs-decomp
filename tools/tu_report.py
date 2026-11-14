#!/usr/bin/env python3
"""Writes a markdown report of per-TU progress from objdiff's report.json.

The report has three tables of the TUs in a progress category (game code by default):
one sorted by the TU's share of the category's code, largest first,
one sorted by % of code matched, highest first,
and one of the TUs that aren't fully matched, sorted by fuzzy %, highest first.
Run from wrbs-decomp.

  usage: tu_report.py [--build] [--category game|sdk|all] [-o OUT.md]

--build regenerates build/GWRE01/report.json with ninja first.
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

NINJA = "../venv/Scripts/ninja.exe"
REPORT = Path("build/GWRE01/report.json")


def format_percent(value):
    """Like tools/project.py: a partial match never rounds to 0.00% or 100.00%."""
    if 0.0 < value < 100.0:
        value = max(0.01, min(value, 99.99))
    return f"{value:.2f}%"


def load_units(report, category):
    """Returns (units, category_total_code). Each unit is a dict of the table's values."""
    units = []
    for unit in report["units"]:
        categories = unit.get("metadata", {}).get("progress_categories", [])
        if category != "all" and category not in categories:
            continue
        measures = unit.get("measures", {})
        code = int(measures.get("total_code", 0))
        if code == 0:
            continue  # data-only TU
        units.append({
            "name": unit["name"].split("/", 1)[-1],
            "code": code,
            "matched": float(measures.get("matched_code_percent", 0.0)),
            "fuzzy": float(measures.get("fuzzy_match_percent", 0.0)),
            "functions": int(measures.get("total_functions", 0)),
            "matched_functions": int(measures.get("matched_functions", 0)),
            "linked": bool(unit.get("metadata", {}).get("complete", False)),
        })
    total = sum(u["code"] for u in units)
    for u in units:
        u["share"] = 100.0 * u["code"] / total if total else 0.0
    return units, total


def table(units, category_label):
    lines = [
        f"| TU | Code bytes | % of {category_label} | % matched | % fuzzy | Functions matched | Linked |",
        "|---|---:|---:|---:|---:|---:|:---:|",
    ]
    for u in units:
        lines.append(
            f"| {u['name']} | {u['code']} | {format_percent(u['share'])} "
            f"| {format_percent(u['matched'])} | {format_percent(u['fuzzy'])} "
            f"| {u['matched_functions']} / {u['functions']} | {'✓' if u['linked'] else ''} |"
        )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--build", action="store_true", help="regenerate report.json with ninja first")
    parser.add_argument("--category", default="game", choices=["game", "sdk", "all"],
                        help="progress category of the TUs to list (default: game)")
    parser.add_argument("--report", type=Path, default=REPORT, help=f"objdiff report (default: {REPORT})")
    parser.add_argument("-o", "--output", type=Path, help="output .md file (default: print to stdout)")
    args = parser.parse_args()

    if args.build:
        r = subprocess.run([NINJA, str(args.report)])
        if r.returncode:
            sys.exit(f"ninja failed with status {r.returncode}")
    if not args.report.is_file():
        sys.exit(f"{args.report} doesn't exist: build first, or pass --build")

    report = json.loads(args.report.read_text(encoding="utf-8"))
    units, total = load_units(report, args.category)
    if not units:
        sys.exit(f"no TUs with code in category {args.category!r}")

    label = {"game": "game code", "sdk": "SDK code", "all": "all code"}[args.category]
    matched_bytes = sum(u["code"] * u["matched"] / 100.0 for u in units)
    mtime = datetime.fromtimestamp(args.report.stat().st_mtime).strftime("%Y-%m-%d %H:%M")

    by_share = sorted(units, key=lambda u: (-u["code"], u["name"]))
    by_matched = sorted(units, key=lambda u: (-u["matched"], -u["code"], u["name"]))
    by_fuzzy = sorted((u for u in units if u["matched"] < 100.0),
                      key=lambda u: (-u["fuzzy"], -u["code"], u["name"]))
    linked = sum(u["linked"] for u in units)

    out = "\n".join([
        f"# TU progress: {label}",
        "",
        f"From `{args.report.as_posix()}`, generated {mtime}.",
        f"{len(units)} TUs, {total} code bytes, {format_percent(100.0 * matched_bytes / total)} matched, {linked} TUs linked.",
        "",
        f"## By % of {label}",
        "",
        table(by_share, label),
        "",
        "## By % matched",
        "",
        table(by_matched, label),
        "",
        "## Not fully matched, by % fuzzy",
        "",
        table(by_fuzzy, label),
        "",
    ])

    if args.output:
        args.output.write_text(out, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
