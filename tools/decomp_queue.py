#!/usr/bin/env python3
"""Keeps the persistent queue of nonmatching game functions in decompilation_queue.md.

usage:
  decomp_queue.py refresh
  decomp_queue.py pick [N]
  decomp_queue.py record STATUS FUNCTION [FUNCTION...] [--note TEXT] [--group NAME] [--no-attempt | --attempts N]
  decomp_queue.py show [--unit UNIT] [--status STATUS]

refresh  scans every game unit marked NonMatching in configure.py (with near_misses.py's scan), updates the
         wrong-line counts, adds the nonmatching functions that aren't queued yet, and drops the ones that match.
         A new function with a TODO comment right above its definition starts at 1 attempt (earlier work).
         A stuck or data-blocked function whose count changed goes back to open: something changed it.
pick     prints the next N picks (default 5): fewest attempts first, then open before improved before stuck,
         then the fewest lines left to fix (for struct, the lines still wrong with registers and r1 offsets
         masked), then size. data-blocked functions are never picked. A group counts as one pick and comes
         out whole.
record   rebuilds the functions' units and records an attempt: attempts + 1, today's date, the new counts and
         STATUS (open, improved, stuck, data-blocked, or keep for the current one). A function that matches now
         is removed, whatever STATUS.
         --note replaces the one-line note (the details belong in the TODO above the function, not here);
         --group puts the functions in one group (a family with one shared cause), --group "" takes them out;
         --no-attempt changes status, note or group without counting an attempt; --attempts N sets the count
         and leaves the date (to seed work done before the queue existed).
show     prints the queue in pick order.

FUNCTION is a function name, or UNIT:FUNCTION when the name is in several units.
Run from wrbs-decomp, with ../venv/Scripts/python.exe.
"""
import argparse
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from near_misses import ROOT, nonmatching_game_units, scan  # noqa: E402

QUEUE = os.path.join(ROOT, "decompilation_queue.md")
STATUSES = ("open", "improved", "stuck", "data-blocked")
STATUS_RANK = {"open": 0, "improved": 1, "stuck": 2, "data-blocked": 3}
COLUMNS = ("unit", "function", "wrong", "kind", "left", "size", "attempts", "last", "status", "group", "note")

HEADER = """# Decompilation queue

The nonmatching game functions, with how often each was attempted, so that a session doesn't start on the same hard functions as the last one.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record`.
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked).
`status`: `open` (not tried, or worth another try), `improved` (the last attempt lowered the count), `stuck` (no new idea left), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.
"""


def today():
    return datetime.date.today().isoformat()


def load():
    entries = {}
    if not os.path.exists(QUEUE):
        return entries
    for line in open(QUEUE, encoding="utf-8"):
        if not line.startswith("| ") or line.startswith("| unit ") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) != len(COLUMNS):
            continue
        e = dict(zip(COLUMNS, cells))
        for k in ("wrong", "left", "attempts"):
            e[k] = int(e[k] or 0)
        e["size"] = int(e["size"], 16) if e["size"] else 0
        entries[(e["unit"], e["function"])] = e
    return entries


def effort(e):
    if e["kind"] == "missing":
        return e["size"] // 4
    return e["left"] if e["kind"] == "struct" else e["wrong"]


def pick_key(e):
    return (e["attempts"], STATUS_RANK[e["status"]], effort(e), e["size"], e["unit"], e["function"])


def save(entries):
    rows = sorted(entries.values(), key=pick_key)
    counts = {s: sum(1 for e in rows if e["status"] == s) for s in STATUSES}
    out = [HEADER, "%d functions: %s." % (len(rows), ", ".join("%d %s" % (counts[s], s) for s in STATUSES)), "",
           "| " + " | ".join(COLUMNS) + " |", "|" + "|".join("---" for _ in COLUMNS) + "|"]
    for e in rows:
        cells = [e["unit"], e["function"], str(e["wrong"]), e["kind"], str(e["left"]) if e["left"] else "",
                 "0x%X" % e["size"], str(e["attempts"]), e["last"], e["status"], e["group"],
                 e["note"].replace("|", "/")]
        out.append("| " + " | ".join(cells) + " |")
    open(QUEUE, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


def has_todo_above(unit, fn):
    """Whether the comment block right above the definition of fn in src/<unit>.c has a TODO."""
    path = os.path.join(ROOT, "src", unit + ".c")
    if not os.path.exists(path):
        return False
    src = open(path, encoding="utf-8", errors="replace").read().replace("\r\n", "\n")
    # a definition starts at column 0; an indented line is a call inside another function
    m = re.search(r"^[A-Za-z_][^\n;{}=]*\b" + re.escape(fn) + r"\s*\([^;{]*\)\s*\{", src, re.M)
    if not m:
        return False
    block = []
    for line in reversed(src[:m.start()].split("\n")[:-1]):
        s = line.strip()
        if not (s.startswith("//") or s.startswith("/*") or s.startswith("*")):
            break
        block.append(s)
    return any("TODO" in s for s in block)


def update_counts(e, n, kind, left, size):
    e["wrong"], e["kind"], e["left"], e["size"] = n, kind, left if kind == "struct" else 0, size


def cmd_refresh(entries):
    units = nonmatching_game_units()
    seen = set()
    added, reopened = [], []
    for unit, fn, n, kind, left, size in scan(units):
        key = (unit, fn)
        if kind != "missing" and n == 0:
            continue
        seen.add(key)
        e = entries.get(key)
        if e is None:
            todo = has_todo_above(unit, fn)
            e = {"unit": unit, "function": fn, "attempts": 1 if todo else 0, "last": "", "status": "open",
                 "group": "", "note": "TODO in the source" if todo else ""}
            entries[key] = e
            added.append(fn)
        elif e["status"] in ("stuck", "data-blocked") and (n, kind) != (e["wrong"], e["kind"]):
            reopened.append("%s (%s, %d to %d)" % (fn, e["status"], e["wrong"], n))
            e["status"] = "open"
        update_counts(e, n, kind, left, size)
    gone = sorted(k for k in entries if k not in seen)
    for k in gone:
        del entries[k]
    save(entries)
    print("%d queued; %d added, %d removed (matching, renamed or moved out of a NonMatching unit)"
          % (len(entries), len(added), len(gone)))
    if gone:
        print("removed:", ", ".join("%s:%s" % k for k in gone))
    if reopened:
        print("back to open:", ", ".join(reopened))


def picks(entries, n):
    out, groups = [], set()
    for e in sorted(entries.values(), key=pick_key):
        if len(out) >= n:
            break
        if e["status"] == "data-blocked":
            continue
        if e["group"]:
            if e["group"] in groups:
                continue
            groups.add(e["group"])
            out.append(sorted((x for x in entries.values() if x["group"] == e["group"]), key=pick_key))
        else:
            out.append([e])
    return out


def fmt(e):
    left = " (%d left)" % e["left"] if e["kind"] == "struct" else ""
    tried = "%d attempt%s%s" % (e["attempts"], "" if e["attempts"] == 1 else "s",
                                ", last " + e["last"] if e["last"] else "")
    note = "  - " + e["note"] if e["note"] else ""
    return "%-20s %-44s %4d %-7s%s  0x%X  %s  %s%s" % (e["unit"], e["function"], e["wrong"], e["kind"], left,
                                                      e["size"], tried, e["status"], note)


def cmd_pick(entries, n):
    for i, group in enumerate(picks(entries, n), 1):
        if len(group) > 1:
            print("%d. group %s:" % (i, group[0]["group"]))
            for e in group:
                print("     " + fmt(e))
        else:
            print("%d. %s" % (i, fmt(group[0])))


def resolve(entries, name):
    if ":" in name:
        unit, fn = name.split(":", 1)
        if (unit, fn) in entries:
            return entries[(unit, fn)]
        sys.exit("not in the queue: %s (run refresh?)" % name)
    found = [e for (u, f), e in entries.items() if f == name]
    if not found:
        sys.exit("not in the queue: %s (run refresh, or it matches already)" % name)
    if len(found) > 1:
        sys.exit("%s is in several units: %s; use UNIT:FUNCTION" % (name, ", ".join(e["unit"] for e in found)))
    return found[0]


def cmd_record(entries, args):
    if args.status not in STATUSES + ("keep",):
        sys.exit("STATUS must be one of: " + ", ".join(STATUSES + ("keep",)))
    targets = [resolve(entries, name) for name in args.functions]
    fresh = {(u, f): (n, k, l, s) for u, f, n, k, l, s in scan(sorted({e["unit"] for e in targets}))}
    for e in targets:
        key = (e["unit"], e["function"])
        n, kind, left, size = fresh.get(key, (0, "match", 0, e["size"]))
        before = e["wrong"]
        if kind != "missing" and n == 0:
            del entries[key]
            print("%s: matches, removed from the queue" % e["function"])
            continue
        update_counts(e, n, kind, left, size)
        if args.attempts is not None:
            e["attempts"] = args.attempts
        elif not args.no_attempt:
            e["attempts"] += 1
            e["last"] = today()
        if args.status != "keep":
            e["status"] = args.status
        if args.note is not None:
            e["note"] = args.note
        if args.group is not None:
            e["group"] = args.group
        print("%s: %d to %d wrong lines, %s, %d attempts" % (e["function"], before, n, e["status"], e["attempts"]))
    save(entries)


def cmd_show(entries, args):
    rows = [e for e in sorted(entries.values(), key=pick_key)
            if (not args.unit or e["unit"] == args.unit) and (not args.status or e["status"] == args.status)]
    for e in rows:
        print(fmt(e))
    print("%d shown of %d queued" % (len(rows), len(entries)))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("refresh")
    p = sub.add_parser("pick")
    p.add_argument("n", nargs="?", type=int, default=5)
    r = sub.add_parser("record")
    r.add_argument("status")
    r.add_argument("functions", nargs="+")
    r.add_argument("--note")
    r.add_argument("--group")
    r.add_argument("--no-attempt", action="store_true")
    r.add_argument("--attempts", type=int)
    s = sub.add_parser("show")
    s.add_argument("--unit")
    s.add_argument("--status")
    args = ap.parse_args()
    os.chdir(ROOT)
    entries = load()
    if args.cmd == "refresh":
        cmd_refresh(entries)
    elif not entries:
        sys.exit("the queue is empty: run refresh first")
    elif args.cmd == "pick":
        cmd_pick(entries, args.n)
    elif args.cmd == "record":
        cmd_record(entries, args)
    else:
        cmd_show(entries, args)


if __name__ == "__main__":
    main()
