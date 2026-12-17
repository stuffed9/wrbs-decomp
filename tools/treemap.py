#!/usr/bin/env python3
"""Writes an interactive HTML treemap of decomp progress from objdiff's report.json.

Each TU is a rectangle sized by its code bytes.
Click a TU to zoom into a treemap of its functions; the bar at the top goes back.
With --category all (the default), the TUs are grouped into their progress categories.

Colors, for TUs and functions alike:
  green        linked (the TU is marked complete)
  light green  fully matched, not linked
  black..blue  0% to 100%: matched code for a TU, fuzzy match for a function
               (a function is either matched or not)

Run from wrbs-decomp.

  usage: treemap.py [--build] [--category game|sdk|all] [--report REPORT.json] [-o OUT.html]
                    [--all-versions]

Without --report, it writes build/<version>/treemap.html for every version in config/
that has a build/<version>/report.json.
With --report, it writes only that one, plus every other version's with --all-versions
(ninja runs it that way).
A version's report is only as new as its last build (configure.py --version <version>, then ninja),
so each page's title has its version and the date of its report.
When configure.py, config/<version>/, src/ or include/ changed after a report (other than the
one passed with --report, which ninja rebuilds), it warns and marks that page's title as stale.

--build regenerates the configured version's report.json with ninja first.
"""
import argparse
import html
import subprocess
import sys
from datetime import datetime
from pathlib import Path
import json

import plotly.graph_objects as go

NINJA = "../venv/Scripts/ninja.exe"
CONFIG = Path("config")
BUILD = Path("build")

LINKED = "#2e9e44"
MATCHED = "#a8e6a3"
FUZZY_LOW = (0, 0, 0)
FUZZY_HIGH = (0, 80, 255)
CATEGORY_COLOR = "#555555"
OTHER_CATEGORY = ("other", "Other")
ROOT_ID = "root"
ROOT_LABEL = "Wave Race: Blue Storm"
# Light, because the pathbar draws its labels in a fixed dark blue on the node colour.
ROOT_COLOR = "#d9d9d9"


def format_percent(value):
    """Like tools/project.py: a partial match never rounds to 0.00% or 100.00%."""
    if 0.0 < value < 100.0:
        value = max(0.01, min(value, 99.99))
    return f"{value:.2f}%"


def percent_color(percent):
    t = max(0.0, min(percent, 100.0)) / 100.0
    r, g, b = (round(lo + (hi - lo) * t) for lo, hi in zip(FUZZY_LOW, FUZZY_HIGH))
    return f"#{r:02x}{g:02x}{b:02x}"


def node_color(percent, matched, linked):
    """Returns (fill, text color). percent picks the shade of an unmatched node."""
    if matched and linked:
        return LINKED, "black"
    if matched:
        return MATCHED, "black"
    return percent_color(percent), "white"


class Nodes:
    """Parallel lists for go.Treemap."""

    def __init__(self):
        self.ids, self.labels, self.parents, self.values = [], [], [], []
        self.colors, self.text_colors, self.texts, self.hovers = [], [], [], []

    def add(self, id, label, parent, value, color, text_color, text, hover):
        self.ids.append(id)
        self.labels.append(label)
        self.parents.append(parent)
        self.values.append(value)
        self.colors.append(color)
        self.text_colors.append(text_color)
        self.texts.append(text)
        self.hovers.append(hover)


def unit_category(unit, categories):
    """Returns (id, name) of the unit's first progress category, or the "Other" category."""
    for cat_id in unit.get("metadata", {}).get("progress_categories", []):
        if cat_id in categories:
            return cat_id, categories[cat_id]
    return OTHER_CATEGORY


def add_category(nodes, cat_id, cat_name, units):
    """Adds the category node, its TUs and their functions. Skips a category with no code."""
    total = sum(int(u["measures"].get("total_code", 0)) for u in units)
    if total == 0:
        return
    matched = sum(int(u["measures"].get("matched_code", 0)) for u in units)
    fuzzy = sum(float(u["measures"].get("fuzzy_match_percent", 0.0)) * int(u["measures"].get("total_code", 0))
                for u in units) / total
    linked_units = sum(1 for u in units if u.get("metadata", {}).get("complete", False))
    cat_node = f"cat:{cat_id}"
    hover = (f"<b>{html.escape(cat_name)}</b><br>{total:,} code bytes<br>"
             f"matched {format_percent(100.0 * matched / total)}, fuzzy {format_percent(fuzzy)}<br>"
             f"{linked_units}/{len(units)} TUs linked")
    nodes.add(cat_node, cat_name, ROOT_ID, total, CATEGORY_COLOR, "white",
              format_percent(100.0 * matched / total), hover)

    for unit in units:
        measures = unit["measures"]
        code = int(measures.get("total_code", 0))
        name = unit["name"].split("/", 1)[-1]
        unit_fuzzy = float(measures.get("fuzzy_match_percent", 0.0))
        unit_matched = float(measures.get("matched_code_percent", 0.0))
        linked = bool(unit.get("metadata", {}).get("complete", False))
        functions = [f for f in unit.get("functions", []) if int(f.get("size", 0)) > 0]
        # branchvalues="total" needs a parent to be at least the sum of its children.
        value = max(code, sum(int(f["size"]) for f in functions))
        color, text_color = node_color(unit_matched, unit_matched >= 100.0, linked)
        unit_node = f"tu:{unit['name']}"
        source = unit.get("metadata", {}).get("source_path", "")
        hover = (f"<b>{html.escape(name)}</b><br>{code:,} code bytes<br>"
                 f"matched {format_percent(unit_matched)}, fuzzy {format_percent(unit_fuzzy)}<br>"
                 f"functions {measures.get('matched_functions', 0)}/{measures.get('total_functions', 0)} matched<br>"
                 f"{'linked' if linked else 'not linked'}"
                 + (f"<br>{html.escape(source)}" if source else ""))
        text = "linked" if linked else ("matched" if unit_matched >= 100.0 else f"matched {format_percent(unit_matched)}")
        nodes.add(unit_node, name, cat_node, value, color, text_color, text, hover)

        for func in functions:
            size = int(func["size"])
            func_fuzzy = float(func.get("fuzzy_match_percent", 0.0))
            func_matched = func_fuzzy >= 100.0
            color, text_color = node_color(func_fuzzy, func_matched, linked)
            fname = func["name"]
            demangled = func.get("metadata", {}).get("demangled_name", fname)
            hover = (f"<b>{html.escape(demangled)}</b><br>{size:,} bytes<br>"
                     f"fuzzy {format_percent(func_fuzzy)}<br>in {html.escape(name)}")
            text = "matched" if func_matched else f"fuzzy {format_percent(func_fuzzy)}"
            # Address keeps ids unique when two static functions share a name.
            nodes.add(f"fn:{unit['name']}:{func.get('address', '')}:{fname}", fname, unit_node, size,
                      color, text_color, text, hover)


def add_root(nodes, units):
    """Adds the root node. Without it the pathbar starts with an empty rectangle."""
    total = sum(int(u["measures"].get("total_code", 0)) for u in units)
    if total == 0:
        return
    matched = sum(int(u["measures"].get("matched_code", 0)) for u in units)
    fuzzy = sum(float(u["measures"].get("fuzzy_match_percent", 0.0)) * int(u["measures"].get("total_code", 0))
                for u in units) / total
    linked_units = sum(1 for u in units if u.get("metadata", {}).get("complete", False))
    hover = (f"<b>{ROOT_LABEL}</b><br>{total:,} code bytes<br>"
             f"matched {format_percent(100.0 * matched / total)}, fuzzy {format_percent(fuzzy)}<br>"
             f"{linked_units}/{len(units)} TUs linked")
    nodes.add(ROOT_ID, ROOT_LABEL, "", total, ROOT_COLOR, "black",
              format_percent(100.0 * matched / total), hover)


def build_nodes(report, category):
    categories = {c["id"]: c["name"] for c in report.get("categories", [])}
    grouped = {}
    for unit in report["units"]:
        if int(unit.get("measures", {}).get("total_code", 0)) == 0:
            continue  # data-only TU
        key = unit_category(unit, categories)
        if category != "all" and key[0] != category:
            continue
        grouped.setdefault(key, []).append(unit)

    nodes = Nodes()
    order = list(categories.items()) + [OTHER_CATEGORY]
    for cat_id, cat_name in order:
        units = grouped.get((cat_id, cat_name), [])
        units.sort(key=lambda u: int(u["measures"].get("total_code", 0)), reverse=True)
        add_category(nodes, cat_id, cat_name, units)
    add_root(nodes, [u for units in grouped.values() for u in units])
    return nodes


def summary(report, category):
    if category == "all":
        measures, label = report["measures"], "all code"
    else:
        match = [c for c in report.get("categories", []) if c["id"] == category]
        if not match:
            return category
        measures, label = match[0]["measures"], match[0]["name"]
    total = int(measures.get("total_code", 0))
    return (f"{label}: {total:,} bytes, "
            f"matched {format_percent(float(measures.get('matched_code_percent', 0.0)))}, "
            f"linked {format_percent(float(measures.get('complete_code_percent', 0.0)))}, "
            f"fuzzy {format_percent(float(measures.get('fuzzy_match_percent', 0.0)))}, "
            f"{measures.get('complete_units', 0)}/{measures.get('total_units', 0)} TUs linked")


def make_figure(nodes):
    fig = go.Figure(go.Treemap(
        ids=nodes.ids,
        labels=nodes.labels,
        parents=nodes.parents,
        values=nodes.values,
        text=nodes.texts,
        hovertext=nodes.hovers,
        branchvalues="total",
        sort=False,
        # The root, its categories and their TUs; inside a category, its TUs and their functions.
        maxdepth=3,
        marker=dict(colors=nodes.colors, line=dict(width=1, color="#222222")),
        insidetextfont=dict(color=nodes.text_colors),
        textinfo="label+text",
        hovertemplate="%{hovertext}<extra></extra>",
        pathbar=dict(visible=True),
        tiling=dict(packing="squarify", pad=1),
    ))
    fig.update_layout(margin=dict(t=30, l=5, r=5, b=5), autosize=True)
    return fig


def swatch(color, label):
    return (f'<span class="key"><span class="swatch" style="background:{color}"></span>'
            f'{html.escape(label)}</span>')


def write_html(fig, title, subtitle, out):
    plot = fig.to_html(full_html=False, include_plotlyjs=True, default_width="100%",
                       default_height="100%", config={"responsive": True, "displaylogo": False,
                               "showSendToCloud": False})
    gradient = f"linear-gradient(to right, {percent_color(0)}, {percent_color(100)})"
    legend = (swatch(LINKED, "linked") + swatch(MATCHED, "fully matched, not linked")
              + f'<span class="key">0%<span class="swatch wide" style="background:{gradient}"></span>100% matched (TU) or fuzzy (function)</span>')
    page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>
html, body {{ margin: 0; height: 100%; font-family: sans-serif; }}
body {{ display: flex; flex-direction: column; }}
header {{ padding: 6px 10px; border-bottom: 1px solid #ccc; }}
h1 {{ font-size: 16px; margin: 0 0 4px 0; }}
.sub {{ font-size: 13px; color: #444; }}
.key {{ margin-right: 18px; font-size: 13px; white-space: nowrap; }}
.swatch {{ display: inline-block; width: 14px; height: 14px; vertical-align: middle; margin: 0 4px; border: 1px solid #222; }}
.swatch.wide {{ width: 90px; }}
#plot {{ flex: 1; min-height: 0; }}
</style>
</head>
<body>
<header>
<h1>{html.escape(title)}</h1>
<div class="sub">{html.escape(subtitle)}</div>
<div class="sub">{legend} Click a TU to see its functions; click the bar at the top to go back.</div>
</header>
<div id="plot">{plot}</div>
</body>
</html>
"""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")


def version_reports():
    """(report, treemap) paths of every configured version that has a report."""
    versions = sorted(d.name for d in CONFIG.iterdir() if (d / "config.yml").exists())
    return [(BUILD / v / "report.json", BUILD / v / "treemap.html")
            for v in versions if (BUILD / v / "report.json").exists()]


def newer_inputs(report_path):
    """Inputs of a version's build that changed after its report: configure.py (which units are
    linked), the version's config, and the source. Empty when the report is up to date."""
    version = report_path.parent.name
    built = report_path.stat().st_mtime
    inputs = [Path("configure.py"), *(CONFIG / version).rglob("*")]
    for top in (Path("src"), Path("include")):
        inputs += top.rglob("*")
    return [p for p in inputs if p.is_file() and p.stat().st_mtime > built]


def write_treemap(report_path, out, category, check_stale=True):
    report = json.loads(report_path.read_text(encoding="utf-8"))
    nodes = build_nodes(report, category)
    if not nodes.ids:
        sys.exit(f"no TUs with code in category {category!r}")
    # The report's own date: another version's report is as old as that version's last build.
    date = datetime.fromtimestamp(report_path.stat().st_mtime)
    version = report_path.parent.name
    title = f"WRBS decomp progress, {version} ({date:%Y-%m-%d %H:%M})"
    newer = newer_inputs(report_path) if check_stale else []
    if newer:
        names = ", ".join(str(p) for p in newer[:3]) + (f" and {len(newer) - 3} more" if len(newer) > 3 else "")
        print(f"warning: {report_path} is stale: {names} changed after it. "
              f"Rebuild it with configure.py --version {version}, then ninja.", file=sys.stderr)
        title += f" STALE: {len(newer)} input{'s' if len(newer) > 1 else ''} changed since"
    write_html(make_figure(nodes), title, summary(report, category), out)
    print(f"wrote {out}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--build", action="store_true",
                        help="regenerate the configured version's report.json with ninja first")
    parser.add_argument("--category", default="all", help="progress category id (game, sdk) or all")
    parser.add_argument("--report", type=Path,
                        help="objdiff report (default: build/<version>/report.json of every version)")
    parser.add_argument("-o", "--output", type=Path,
                        help="output HTML for --report (default: treemap.html next to it)")
    parser.add_argument("--all-versions", action="store_true",
                        help="with --report, also write every other version's treemap")
    args = parser.parse_args()

    if args.build:
        subprocess.run([NINJA, "progress"], check=True)

    jobs = []
    if args.report:
        if not args.report.exists():
            sys.exit(f"{args.report} not found: build first, or pass --build")
        jobs.append((args.report, args.output or args.report.with_name("treemap.html")))
    if not args.report or args.all_versions:
        done = {p.resolve() for p, _ in jobs}
        jobs += [(p, o) for p, o in version_reports() if p.resolve() not in done]
    if not jobs:
        sys.exit("no build/<version>/report.json found: build first, or pass --build")

    for report_path, out in jobs:
        # ninja rebuilds the --report it passes; only the other versions' reports can be stale.
        write_treemap(report_path, out, args.category, check_stale=report_path != args.report)


if __name__ == "__main__":
    main()
