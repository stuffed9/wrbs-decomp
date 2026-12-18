#!/usr/bin/env python3
"""Keeps the persistent queue of nonmatching functions, in every version of the game, in decompilation_queue.md.

usage:
  decomp_queue.py refresh [--version V]
  decomp_queue.py pick [N] [--version V]
  decomp_queue.py record STATUS FUNCTION [FUNCTION...] [--note TEXT] [--lead TEXT] [--group NAME]
                         [--no-attempt | --attempts N]
  decomp_queue.py reopen FUNCTION [FUNCTION...] --lead TEXT
  decomp_queue.py show [--version V] [--unit UNIT] [--status STATUS]

Each row is one function in one version (GWRE01, GWRJ01, WR0925KUS, GWRP01: configure.py's VERSIONS). In GWRE01
the queue takes the units marked NonMatching or Equivalent; in the other versions, every unit that the version
doesn't link from source (not listed for it with MatchingFor()), SDK and libraries included. A unit whose functions
all match there but that isn't linked yet gets one row with function `(unit)`, kind `data`: its data or section
sizes may differ, or it was never checked (see "Matching status" in docs/versions.md); kind `nocompile` when its
source doesn't compile for that version.

Stuck functions are parked: pick never returns them. One goes back to open only with a lead, a one-line reason
to try it again that its last attempt didn't have (a new rule, tool or sweep hit, another function's fix, a
change of its count). Retrying a stuck function with nothing new is the round robin that stopped paying off.

refresh  scans the queued units of every version (or only --version V) with near_misses.py's scan, updates the
         wrong-line counts, adds the nonmatching functions that aren't queued yet, and drops the ones that match.
         build.ninja holds one version at a time, so it runs configure.py for each version and restores the
         configuration at the end.
         A new GWRE01 function with a TODO comment right above its definition starts at 1 attempt (earlier work).
         A stuck or data-blocked function whose count changed goes back to open, with the change as its lead.
         For the functions whose instructions match with registers or r1 offsets masked (kind regs, regs+fr or
         frame), it also runs asm_equiv.py and writes its verdict in the proof column: equiv (proven to compute
         the same as the original: only the register numbering is left), differs (not proven: some value comes
         from another instruction, so the source's shape differs, or it is a logic bug), unsupported.
pick     prints the next N picks (default 5) of the open and improved functions: open before improved, then
         the proven ones (proof equiv) last, then the fewest lines left to fix (for struct, the lines still wrong
         with registers and r1 offsets masked), then fewest attempts, then size. stuck and data-blocked functions
         are never picked. A group comes out whole and counts as one pick; it is picked when any of its members
         is open or improved. A function queued in several versions comes out with all of them, as one pick: one
         source serves every version. When fewer than N are pickable, it says so: run fewer agents, don't fill the
         session with parked functions. A proven function's pick says to run mwcc_explain.py --bands first: with
         no exact band order, hand tweaks to its registers were noise every time (Kero), so record it stuck.
record   rebuilds the functions' units and records an attempt: attempts + 1, today's date, the new counts and
         STATUS (open, improved, stuck, data-blocked, or keep for the current one). A function that matches now
         is removed, whatever STATUS. An attempt uses up the lead (the column is cleared).
         open needs --lead: say what is new. --note replaces the one-line note (the details belong in the TODO
         above the function, not here); --lead sets the lead; --group puts the functions in one group (a family
         with one shared cause), --group "" takes them out; --no-attempt changes status, note, lead or group
         without counting an attempt; --attempts N sets the count and leaves the date (to seed work done before
         the queue existed).
reopen   sets the functions open with the lead, without a rebuild and without counting an attempt.
show     prints the queue in pick order, the parked functions last.

FUNCTION is a function name, UNIT:FUNCTION when the name is in several units, and either one prefixed with
VERSION: to take only that version's row (GWRP01:wrMain:main); without a version it takes the function's rows in
every version. A unit's (unit) row is UNIT:(unit).
Run from wrbs-decomp, with ../venv/Scripts/python.exe.
"""
import argparse
import datetime
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from near_misses import (ROOT, US, configure, configured_args, configured_version, scan,  # noqa: E402
                         unlinked_units, versions)

QUEUE = os.path.join(ROOT, "decompilation_queue.md")
STATUSES = ("open", "improved", "stuck", "data-blocked")
STATUS_RANK = {"open": 0, "improved": 1, "stuck": 2, "data-blocked": 3}
COLUMNS = ("version", "unit", "function", "wrong", "kind", "left", "proof", "size", "attempts", "last", "status",
           "group", "lead", "note")
PROVABLE = ("regs", "regs+fr", "frame")  # kinds whose instruction streams can be the same
PROOF = {"EQUIVALENT": "equiv", "IDENTICAL": "equiv", "NOT PROVEN": "differs", "UNSUPPORTED": "unsupported"}
UNIT_ROW = "(unit)"  # the row of a unit whose functions all match but which isn't linked
UNIT_NOTES = {"data": "every function matches: check its data and section sizes, then link it (docs/versions.md)",
              "nocompile": "the source doesn't compile for this version"}

HEADER = """# Decompilation queue

The nonmatching functions of every version of the game, with how often each was attempted, so that a session works on the functions with something new to try.
It is written by `tools/decomp_queue.py` (see its docstring and the `decomp-queue` skill): don't edit the table by hand, use `record` and `reopen`.
`version`: the build that the function is compared with; in `GWRE01` the queue takes the units marked NonMatching or Equivalent, in the other versions every unit that the version doesn't link from source yet (see `docs/versions.md`).
A function queued in several versions is one source: a pick takes all of its rows.
`function` `(unit)`: every function of the unit matches in that version but the unit isn't linked (kind `data`: check its data and section sizes, then link it), or its source doesn't compile there (kind `nocompile`).
`wrong` is the count of wrong asm lines with symbol names masked, `kind` and `left` are those of `tools/near_misses.py` (`left`: for `struct`, the lines still wrong with registers and `r1` offsets masked); `missing` is a function of the original that our object doesn't have.
`proof`: for the functions whose instructions match with registers or `r1` offsets masked, the verdict of `tools/asm_equiv.py`: `equiv` (proven to compute the same as the original, only the register numbering is left; picked last, and worth an attempt only when `mwcc_explain.py --bands` finds an exact order), `differs` (some value comes from another instruction: the source's shape differs, or it is a logic bug), `unsupported`.
`status`: `open` (not tried, or reopened with a lead), `improved` (the last attempt lowered the count), `stuck` (no new idea left: parked, never picked), `data-blocked` (only data differs, such as pool offsets or labels, until the unit's data is split).
`lead`: why an open function is worth another try (a new rule, tool or sweep hit, another function's fix); the next attempt clears it.
The reasons a function doesn't match go in the `TODO` above it in the source, not in `note`.
"""
PICKABLE = ("open", "improved")


def today():
    return datetime.date.today().isoformat()


def version_rank(v):
    vs = versions()
    return vs.index(v) if v in vs else len(vs)


def load_all():
    """Every row, keyed by (version, unit, function)."""
    entries = {}
    if not os.path.exists(QUEUE):
        return entries
    for line in open(QUEUE, encoding="utf-8"):
        if not line.startswith("| ") or line.startswith("| version ") or line.startswith("| unit ") \
                or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) == len(COLUMNS) - 1:  # written before the version column
            cells.insert(0, US)
        if len(cells) != len(COLUMNS):
            continue
        e = dict(zip(COLUMNS, cells))
        for k in ("wrong", "left", "attempts"):
            e[k] = int(e[k] or 0)
        e["size"] = int(e["size"], 16) if e["size"] else 0
        entries[(e["version"], e["unit"], e["function"])] = e
    return entries


def load(version=US):
    """One version's rows, keyed by (unit, function), for the tools that compare with that version only
    (explain_sweep.py and permuter_sweep.py compare with GWRE01)."""
    return {(u, f): e for (v, u, f), e in load_all().items() if v == version}


def effort(e):
    if e["kind"] == "missing":
        return e["size"] // 4
    return e["left"] if e["kind"] == "struct" else e["wrong"]


def pick_key(e):
    return (STATUS_RANK[e["status"]], e["proof"] == "equiv", effort(e), e["attempts"], e["size"], e["unit"],
            e["function"], version_rank(e["version"]))


def save(entries):
    rows = sorted(entries.values(), key=pick_key)
    counts = {s: sum(1 for e in rows if e["status"] == s) for s in STATUSES}
    per_version = ", ".join("%s %d" % (v, sum(1 for e in rows if e["version"] == v)) for v in versions())
    out = [HEADER, "%d rows: %s (%s)." % (len(rows), ", ".join("%d %s" % (counts[s], s) for s in STATUSES),
                                         per_version), "",
           "| " + " | ".join(COLUMNS) + " |", "|" + "|".join("---" for _ in COLUMNS) + "|"]
    for e in rows:
        cells = [e["version"], e["unit"], e["function"], str(e["wrong"]), e["kind"],
                 str(e["left"]) if e["left"] else "", e["proof"], "0x%X" % e["size"], str(e["attempts"]), e["last"],
                 e["status"], e["group"], e["lead"].replace("|", "/"), e["note"].replace("|", "/")]
        out.append("| " + " | ".join(cells) + " |")
    open(QUEUE, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


def source_of(unit):
    for ext in (".c", ".cpp", ".cp", ".s"):
        path = os.path.join(ROOT, "src", unit + ext)
        if os.path.exists(path):
            return path
    return None


def has_todo_above(unit, fn):
    """Whether the comment block right above the definition of fn in src/<unit>.c has a TODO."""
    path = source_of(unit)
    if not path:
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


def proof_of(version, unit, fn, kind):
    """asm_equiv.py's verdict on our built object against the original, for the kinds where it can hold."""
    if kind not in PROVABLE:
        return ""
    import asm_equiv
    build = os.path.join(ROOT, "build", version)
    pa, pb = os.path.join(build, "obj", unit + ".o"), os.path.join(build, "src", unit + ".o")
    try:
        if not os.path.exists(pb):
            return ""
        asm_equiv.BUILD = build
        asm_equiv.set_preferred_source(source_of(unit))
        status, _ = asm_equiv.verdict(pa, pb, fn)
    except (Exception, SystemExit) as ex:  # a decoding problem must not stop the queue
        print("asm_equiv failed on %s %s:%s: %s" % (version, unit, fn, ex))
        return ""
    return PROOF.get(status, "")


def update_counts(e, n, kind, left, size):
    e["wrong"], e["kind"], e["left"], e["size"] = n, kind, left if kind == "struct" else 0, size
    e["proof"] = proof_of(e["version"], e["unit"], e["function"], kind)


def queued_units(version):
    """The units that the version's queue covers: in GWRE01 the NonMatching and Equivalent ones, elsewhere every
    unit not linked from source there. scan_version() skips those without a split in that version."""
    return unlinked_units(version)


def scan_version(version, units):
    """{(unit, function): (wrong, kind, left, size)} of the rows to queue in these units, with a (unit) row for a
    unit that has nothing else to queue. Configures for the version first if needed (the caller restores)."""
    if configured_version() != version:
        configure(version)
    split(version)
    # a unit of another version's SDK (OSMemory.c, GXPerf.c in PAL) has no split here
    units = [u for u in units if os.path.exists(os.path.join(ROOT, "build", version, "asm", u + ".s"))]
    failed = set()
    rows = {}
    scanned = set()
    for unit, fn, n, kind, left, size in scan(units, version=version, failed=failed):
        scanned.add(unit)
        if kind != "missing" and n == 0:
            continue
        rows[(unit, fn)] = (n, kind, left, size)
    queued = {u for u, _ in rows}
    for unit in units:
        if unit in failed:
            rows[(unit, UNIT_ROW)] = (0, "nocompile", 0, 0)
        elif unit in scanned and unit not in queued and version != US:
            rows[(unit, UNIT_ROW)] = (0, "data", 0, 0)
    return rows


def split(version):
    ninja = os.path.join(os.path.dirname(sys.executable), "ninja.exe")
    r = subprocess.run([ninja if os.path.exists(ninja) else "ninja", "build/%s/config.json" % version],
                       capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        sys.exit((r.stdout + r.stderr)[-3000:])


def restore(was, args):
    if configured_version() != was:
        configure(was, args)


def cmd_refresh(entries, only):
    was, was_args = configured_version(), configured_args()
    vs = [only] if only else versions()
    added, reopened, gone = [], [], []
    try:
        for version in vs:
            print("%s: scanning" % version, flush=True)
            if configured_version() != version:
                configure(version)
            rows = scan_version(version, queued_units(version))
            for (unit, fn), (n, kind, left, size) in rows.items():
                key = (version, unit, fn)
                e = entries.get(key)
                if e is None:
                    todo = version == US and has_todo_above(unit, fn)
                    note = UNIT_NOTES.get(kind, "") if fn == UNIT_ROW else ("TODO in the source" if todo else "")
                    e = {"version": version, "unit": unit, "function": fn, "attempts": 1 if todo else 0, "last": "",
                         "status": "open", "group": "", "lead": "new in the queue", "note": note}
                    entries[key] = e
                    added.append(key)
                elif e["status"] in ("stuck", "data-blocked") and (n, kind) != (e["wrong"], e["kind"]):
                    reopened.append("%s:%s:%s (%s, %d to %d)" % (version, unit, fn, e["status"], e["wrong"], n))
                    e["lead"] = "count changed from %d to %d outside an attempt (%s)" % (e["wrong"], n, today())
                    e["status"] = "open"
                if fn == UNIT_ROW:
                    e["note"] = UNIT_NOTES.get(kind, e["note"])
                update_counts(e, n, kind, left, size)
            for k in [k for k in entries if k[0] == version and k[1:] not in rows]:
                del entries[k]
                gone.append(k)
            save(entries)
    finally:
        restore(was, was_args)
    print("%d queued; %d added, %d removed (matching, renamed, or in a unit now linked)"
          % (len(entries), len(added), len(gone)))
    for v in vs:
        print("  %s: %d rows" % (v, sum(1 for k in entries if k[0] == v)))
    if gone and len(gone) <= 60:
        print("removed:", ", ".join("%s:%s:%s" % k for k in sorted(gone)))
    if reopened:
        print("back to open:", ", ".join(reopened))


def picks(entries, n, version=None):
    out, taken = [], set()
    pool = [e for e in entries.values() if not version or e["version"] == version]
    for e in sorted(pool, key=pick_key):
        if len(out) >= n:
            break
        if e["status"] not in PICKABLE:
            continue
        if e["group"]:
            tag = ("group", e["group"])
            members = [x for x in pool if x["group"] == e["group"]]
        else:
            tag = ("fn", e["unit"], e["function"])
            members = [x for x in pool if (x["unit"], x["function"]) == (e["unit"], e["function"]) and not x["group"]]
        if tag in taken:
            continue
        taken.add(tag)
        out.append(sorted(members, key=pick_key))
    return out


def name_of(e):
    return "%s:%s:%s" % (e["version"], e["unit"], e["function"])


def fmt(e):
    left = " (%d left)" % e["left"] if e["kind"] == "struct" else ""
    if e["proof"] == "equiv":
        left += " (proven equivalent: run mwcc_explain.py --bands first; no exact order, record stuck)"
    elif e["proof"]:
        left += " (asm_equiv: %s)" % e["proof"]
    tried = "%d attempt%s%s" % (e["attempts"], "" if e["attempts"] == 1 else "s",
                                ", last " + e["last"] if e["last"] else "")
    note = "  - " + e["note"] if e["note"] else ""
    lead = "  - lead: " + e["lead"] if e["lead"] else ""
    return "%-9s %-26s %-40s %4d %-9s%s  0x%X  %s  %s%s%s" % (e["version"], e["unit"], e["function"], e["wrong"],
                                                            e["kind"], left, e["size"], tried, e["status"], lead,
                                                            note)


def cmd_pick(entries, n, version):
    out = picks(entries, n, version)
    for i, group in enumerate(out, 1):
        if len(group) > 1:
            label = ("group " + group[0]["group"]) if group[0]["group"] else \
                "%s:%s in %d versions" % (group[0]["unit"], group[0]["function"], len(group))
            print("%d. %s:" % (i, label))
            for e in group:
                print("     " + fmt(e))
        else:
            print("%d. %s" % (i, fmt(group[0])))
    if len(out) < n:
        parked = sum(1 for e in entries.values() if e["status"] == "stuck" and (not version or e["version"] == version))
        print("%s: only %d pick%s of the %d asked for. %d stuck rows are parked; reopen one only with a lead "
              "(decomp_queue.py reopen FUNCTION --lead TEXT). Don't fill the session with them."
              % ("nothing to pick" if not out else "short", len(out), "" if len(out) == 1 else "s", n, parked))


def resolve(entries, name):
    """The rows that a [VERSION:][UNIT:]FUNCTION names."""
    parts = name.split(":")
    version = None
    if len(parts) > 1 and parts[0].upper() in versions():
        version = parts[0].upper()
        parts = parts[1:]
    if len(parts) == 2:
        unit, fn = parts
    elif len(parts) == 1:
        unit, fn = None, parts[0]
    else:
        sys.exit("can't read %s: give [VERSION:][UNIT:]FUNCTION" % name)
    found = [e for (v, u, f), e in entries.items()
             if f == fn and (unit is None or u == unit) and (version is None or v == version)]
    if not found:
        sys.exit("not in the queue: %s (run refresh, or it matches already)" % name)
    units = sorted({e["unit"] for e in found})
    if len(units) > 1:
        sys.exit("%s is in several units: %s; use UNIT:FUNCTION" % (name, ", ".join(units)))
    return found


def rescan(targets):
    """{(version, unit, function): (wrong, kind, left, size)} for the targets' units, built for each version."""
    was, was_args = configured_version(), configured_args()
    fresh = {}
    try:
        for version in sorted({e["version"] for e in targets}, key=version_rank):
            queued = set(queued_units(version))  # a unit linked since is gone from the queue
            units = sorted({e["unit"] for e in targets if e["version"] == version} & queued)
            for (u, f), r in scan_version(version, units).items():
                fresh[(version, u, f)] = r
    finally:
        restore(was, was_args)
    return fresh


def cmd_record(entries, args):
    if args.status not in STATUSES + ("keep",):
        sys.exit("STATUS must be one of: " + ", ".join(STATUSES + ("keep",)))
    if args.status == "open" and not args.lead:
        sys.exit("record open needs --lead TEXT: what is new to try. For a match, any STATUS removes the function "
                 "(use keep); with no new idea, record stuck.")
    targets = []
    for name in args.functions:
        for e in resolve(entries, name):
            if e not in targets:
                targets.append(e)
    fresh = rescan(targets)
    for e in targets:
        key = (e["version"], e["unit"], e["function"])
        if key not in fresh:
            del entries[key]
            print("%s: matches, removed from the queue" % name_of(e))
            continue
        n, kind, left, size = fresh[key]
        before = e["wrong"]
        update_counts(e, n, kind, left, size)
        if args.attempts is not None:
            e["attempts"] = args.attempts
        elif not args.no_attempt:
            e["attempts"] += 1
            e["last"] = today()
            e["lead"] = ""
        if args.status != "keep":
            e["status"] = args.status
        if args.note is not None:
            e["note"] = args.note
        if args.lead is not None:
            e["lead"] = args.lead
        if args.group is not None:
            e["group"] = args.group
        print("%s: %d to %d wrong lines, %s, %d attempts" % (name_of(e), before, n, e["status"], e["attempts"]))
    save(entries)


def cmd_reopen(entries, args):
    for name in args.functions:
        for e in resolve(entries, name):
            was = e["status"]
            e["status"], e["lead"] = "open", args.lead
            print("%s: %s to open, lead: %s" % (name_of(e), was, args.lead))
    save(entries)


def cmd_show(entries, args):
    rows = [e for e in sorted(entries.values(), key=pick_key)
            if (not args.unit or e["unit"] == args.unit) and (not args.status or e["status"] == args.status)
            and (not args.version or e["version"] == args.version)]
    for e in rows:
        print(fmt(e))
    print("%d shown of %d queued" % (len(rows), len(entries)))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("refresh")
    f.add_argument("--version", type=str.upper)
    p = sub.add_parser("pick")
    p.add_argument("n", nargs="?", type=int, default=5)
    p.add_argument("--version", type=str.upper)
    r = sub.add_parser("record")
    r.add_argument("status")
    r.add_argument("functions", nargs="+")
    r.add_argument("--note")
    r.add_argument("--lead")
    r.add_argument("--group")
    r.add_argument("--no-attempt", action="store_true")
    r.add_argument("--attempts", type=int)
    o = sub.add_parser("reopen")
    o.add_argument("functions", nargs="+")
    o.add_argument("--lead", required=True)
    s = sub.add_parser("show")
    s.add_argument("--version", type=str.upper)
    s.add_argument("--unit")
    s.add_argument("--status")
    args = ap.parse_args()
    os.chdir(ROOT)
    if getattr(args, "version", None) and args.version not in versions():
        sys.exit("--version must be one of: " + ", ".join(versions()))
    entries = load_all()
    if args.cmd == "refresh":
        cmd_refresh(entries, args.version)
    elif not entries:
        sys.exit("the queue is empty: run refresh first")
    elif args.cmd == "pick":
        cmd_pick(entries, args.n, args.version)
    elif args.cmd == "record":
        cmd_record(entries, args)
    elif args.cmd == "reopen":
        cmd_reopen(entries, args)
    else:
        cmd_show(entries, args)


if __name__ == "__main__":
    main()
