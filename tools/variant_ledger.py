#!/usr/bin/env python3
"""Keeps the spellings tried on each function, and scores them again on the current source, alone and in pairs.

A change that does nothing on its own can be half of a match that needs two changes. MoveTumblingParticles,
ResetJetSki, DrawChampionshipResultsVariant and SolveKneesMaybe matched with changes that an earlier TODO listed as
"tried, no effect": they had been tried one at a time, or on an older version of the source. The ledger keeps the
tried spellings as text replacements, so that a later session can try them again, in combination, without retyping
them from the TODO.

The ledger is one file per function, variants/<unit>/<function>.py, in try_variants.py's format:
  VARIANTS = {name: [(old, new), ...]}   text replacements (an old text inside the function is replaced there,
                                         otherwise at its first place in the file, but only if the function
                                         didn't have it before: in a pair, a text of the second entry that the
                                         first changed in the function is a collision, not looked for elsewhere)
  TRIED = {name: note}                   when the entry was added, and its score against the source of that day
An entry whose old text is no longer in the source is skipped by replay and listed as stale.

usage:
  variant_ledger.py add <unit> <function> <variants.py> [--only a,b] [--note TEXT] [--fakematch] [-j N]
        scores the file's variants on the current source and adds them to the ledger; an entry with the same
        replacements as one already there only gets its note updated, a name that is taken gets a suffix, and one
        that gives the same source as another entry is left out; --fakematch marks them as fakematches (spellings
        that matched or helped but that CLAUDE.md keeps out), so that replay flags every result that uses them
  variant_ledger.py replay <unit> <function> [--with <variants.py>] [--max-pairs N] [--top N] [-j N]
        scores every ledger entry that still applies, alone and in pairs (every pair, or, when there are more than
        --max-pairs, the pairs among the entries that change the code, best first); with --with, also each of that
        file's variants alone, with each ledger entry, and with each other
  variant_ledger.py show <unit> <function> <name> [<name>...]
        the source diff of entries applied together, in the order given
  variant_ledger.py list [<unit> [<function>]]
        the ledger files with their entry counts, or one function's entries with their notes

replay prints, best first, the singles and the pairs with masked and left as try_variants.py counts them (masked:
wrong lines with symbol names masked; left: with registers and r1 offsets masked too). A pair marked `+` scores
lower than both of its entries alone: the two changes work together. The last lines list the results with fewer wrong
lines than the current source and no more left with registers masked (a lower count bought with more structural
differences is not progress). `[fakematch]` marks a result that uses an entry
whose note says fakematch: it stays out of the source however well it scores. The current source is scored too.
Run from wrbs-decomp after a build. src/ is never written.
"""

import argparse
import datetime
import difflib
import itertools
import os
import pprint
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import try_variants as tv  # noqa: E402

ROOT = tv.ROOT
LEDGER = os.path.join(ROOT, "variants")
HEADER = """\
# Spellings tried on {unit}:{fn}, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.
"""


def ledger_path(unit, fn):
    return os.path.join(LEDGER, unit.replace("/", os.sep), fn + ".py")


def load_ledger(unit, fn):
    path = ledger_path(unit, fn)
    if not os.path.exists(path):
        return {}, {}
    d = runpy.run_path(path)
    return dict(d.get("VARIANTS", {})), dict(d.get("TRIED", {}))


def save_ledger(unit, fn, variants, tried):
    path = ledger_path(unit, fn)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="\n", encoding="utf-8") as f:
        f.write(HEADER.format(unit=unit, fn=fn))
        f.write("\nVARIANTS = ")
        f.write(pprint.pformat({k: [tuple(r) for r in v] for k, v in variants.items()}, width=120, sort_dicts=False))
        f.write("\n\nTRIED = ")
        f.write(pprint.pformat(tried, width=120, sort_dicts=False))
        f.write("\n")


def read_source(unit, ext):
    path = os.path.join(ROOT, "src", unit + ext)
    with open(path, newline="", encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def try_apply(src, replacements, fn, base=None):
    """try_variants.apply without the exit: the new text, or None when an old text can't be placed (see
    try_variants.replace_texts; base is the source before the earlier entries of a chain)."""
    return tv.replace_texts(src, replacements, fn, base)[0]


def apply_chain(base, entries, fn):
    """The entries applied one after the other, or None. An old text that was in fn in base but that an earlier
    entry changed makes the chain fail (a collision), instead of landing at its first place in the file."""
    text = base
    for reps in entries:
        text = try_apply(text, reps, fn, base)
        if text is None:
            return None
    return text


def make_runner(unit, fn, jobs):
    args = argparse.Namespace(unit=unit, function=fn, mw_version=None, version=None, full=False, no_cache=False, jobs=jobs)
    runner = tv.Runner(args)
    return runner


def score_texts(runner, base, texts, jobs):
    """[(score dict or None, lines or None, error)] for the texts; the current source must be checked first."""
    res = runner.run_all(texts)
    scores = tv.score_many(runner.scorer, [lines for lines, _ in res], jobs)
    return [(s, lines, err) for s, (lines, err) in zip(scores, res)]


def fmt(s):
    return "%8s%8s" % (s["masked"], s["left"]) if s else "%8s%8s" % ("-", "-")


def cmd_add(a):
    os.chdir(ROOT)
    runner = make_runner(a.unit, a.function, a.jobs)
    base = read_source(a.unit, runner.compiler.ext)
    new = runpy.run_path(os.path.abspath(a.variants))["VARIANTS"]
    if a.only:
        keep = set(a.only.split(","))
        new = {k: v for k, v in new.items() if k in keep}
    variants, tried = load_ledger(a.unit, a.function)
    known = {}      # text -> name of the ledger entry that gives it
    for k, reps in variants.items():
        t = try_apply(base, reps, a.function)
        if t is not None:
            known.setdefault(t, k)
    texts, names, skipped, noop, dup = [], [], [], [], []
    for name, reps in new.items():
        t = try_apply(base, reps, a.function)
        if t is None:
            skipped.append(name)
        elif t == base:
            noop.append(name)
        elif t in known and [tuple(r) for r in variants.get(known[t], [])] != [tuple(r) for r in reps]:
            dup.append(name)
        else:
            known.setdefault(t, name)
            if name in names:
                continue
            texts.append(t)
            names.append(name)
    runner.check_strip(base)
    out = score_texts(runner, base, [base] + texts, a.jobs)
    cur = out[0][0]
    today = datetime.date.today().isoformat()
    added = updated = 0
    for name, (s, _, err) in zip(names, out[1:]):
        reps = [tuple(r) for r in new[name]]
        note = "%s: %s against the source's %s" % (
            today, "%d/%d" % (s["masked"], s["left"]) if s else "did not compile", "%d/%d" % (cur["masked"], cur["left"]))
        if a.note:
            note += "; " + a.note
        if a.fakematch:
            note += "; fakematch"
        same = next((k for k, v in variants.items() if [tuple(r) for r in v] == reps), None)
        if same is not None:
            tried[same] = note
            updated += 1
            continue
        key, n = name, 2
        while key in variants:
            key = "%s (%d)" % (name, n)
            n += 1
        variants[key] = reps
        tried[key] = note
        added += 1
    save_ledger(a.unit, a.function, variants, tried)
    print("%s: %d added, %d updated, %d entries in %s" % (a.function, added, updated, len(variants),
                                                          os.path.relpath(ledger_path(a.unit, a.function))))
    if skipped:
        print("not added, their old text isn't in the current source: %s" % ", ".join(skipped))
    if noop:
        print("not added, they don't change the source: %s" % ", ".join(noop))
    if dup:
        print("not added, another entry gives the same source: %d (%s)" % (len(dup), ", ".join(dup[:5])))


def cmd_replay(a):
    os.chdir(ROOT)
    variants, tried = load_ledger(a.unit, a.function)
    extra = runpy.run_path(os.path.abspath(a.with_))["VARIANTS"] if a.with_ else {}
    if not variants and not extra:
        sys.exit("no ledger for %s:%s (%s)" % (a.unit, a.function, os.path.relpath(ledger_path(a.unit, a.function))))
    runner = make_runner(a.unit, a.function, a.jobs)
    base = read_source(a.unit, runner.compiler.ext)
    runner.check_strip(base)

    singles, stale = {}, []
    for pool, prefix in ((variants, ""), (extra, "new:")):
        for name, reps in pool.items():
            t = try_apply(base, reps, a.function)
            if t is None:
                stale.append(prefix + name)
            elif t != base:
                singles[prefix + name] = (reps, t)
    out = score_texts(runner, base, [base] + [t for _, t in singles.values()], a.jobs)
    cur, base_lines = out[0][0], out[0][1]
    single_score = {n: r[0] for n, r in zip(singles, out[1:])}
    changes = {n for n, r in zip(singles, out[1:]) if r[1] is not None and r[1] is not base_lines
               and tv.mask(r[1]) != tv.mask(base_lines)}

    # The pairs: every pair, or the pairs among the entries that change the code, best first, up to --max-pairs.
    names = list(singles)
    if extra:
        new = [n for n in names if n.startswith("new:")]
        cand = [(x, y) for x in new for y in names if y != x and not (y.startswith("new:") and y < x)]
    else:
        pool = names
        if len(pool) * (len(pool) - 1) // 2 > a.max_pairs:
            pool = sorted((n for n in names if n in changes and single_score[n]),
                          key=lambda n: (single_score[n]["masked"], single_score[n]["left"]))
            k = len(pool)
            while k * (k - 1) // 2 > a.max_pairs:
                k -= 1
            pool = pool[:k]
            print("%d entries: pairs among the %d best of the %d that change the code (--max-pairs %d)"
                  % (len(names), k, len(changes), a.max_pairs))
        cand = list(itertools.combinations(pool, 2))
    pair_texts, pair_names, seen = [], [], {base} | {t for _, t in singles.values()}
    conflicts = 0
    for x, y in cand:
        t = apply_chain(base, [singles[x][0], singles[y][0]], a.function)
        if t is None:
            t = apply_chain(base, [singles[y][0], singles[x][0]], a.function)
        if t is None:
            conflicts += 1
            continue
        if t in seen:
            continue
        seen.add(t)
        pair_texts.append(t)
        pair_names.append((x, y))
    pout = score_texts(runner, base, pair_texts, a.jobs) if pair_texts else []

    def key(s):
        return (s["masked"], s["left"]) if s else (1 << 30, 1 << 30)
    fake = {n for n, note in tried.items() if "fakematch" in str(note).lower()}

    def flag(*ns):
        return "   [fakematch]" if any(n in fake for n in ns) else ""
    print("%8s%8s" % ("masked", "left"))
    print("%s  (current source)" % fmt(cur))
    ranked = sorted(single_score.items(), key=lambda kv: key(kv[1]))
    print("singles (%d apply, %d stale):" % (len(singles), len(stale)))
    for n, s in ranked[:a.top]:
        print("%s  %s%s%s" % (fmt(s), n, "" if n in changes else "   (same code as the current source)", flag(n)))
    scored_pairs = sorted(((r[0], p) for r, p in zip(pout, pair_names)), key=lambda x: key(x[0]))
    print("pairs (%d scored, %d whose texts collide):" % (len(scored_pairs), conflicts))
    for s, (x, y) in scored_pairs[:a.top]:
        both = s and all(single_score[z] and key(s) < key(single_score[z]) for z in (x, y))
        print("%s %s %s + %s%s" % (fmt(s), "+" if both else " ", x, y, flag(x, y)))
    def gain(s):    # fewer wrong lines, and no more of them left once registers are masked
        return s and s["masked"] < cur["masked"] and s["left"] <= cur["left"]
    better = [p for s, p in scored_pairs if gain(s) and not set(p) & fake]
    better_s = [n for n, s in ranked if gain(s) and n not in fake]
    print("better than the current source (fewer wrong lines, no more left), without fakematches: %d singles, %d pairs"
          % (len(better_s), len(better)))
    for n in better_s[:a.top]:
        print("  single: %s  %s" % (fmt(single_score[n]).strip(), n))
    for s, p in scored_pairs:
        if p in better[:a.top]:
            print("  pair:   %s  %s + %s" % (fmt(s).strip(), p[0], p[1]))
    if stale:
        print("stale (old text not in the source): %s" % ", ".join(stale[:20]) + (" ..." if len(stale) > 20 else ""))
    print("diff of one: variant_ledger.py show %s %s NAME [NAME2]" % (a.unit, a.function))


def cmd_show(a):
    os.chdir(ROOT)
    variants, _ = load_ledger(a.unit, a.function)
    ext = tv.Compiler(a.unit).ext
    base = read_source(a.unit, ext)
    missing = [n for n in a.names if n not in variants]
    if missing:
        sys.exit("not in the ledger: %s" % ", ".join(missing))
    t = apply_chain(base, [variants[n] for n in a.names], a.function)
    if t is None:
        sys.exit("they don't apply to the current source (stale, or their texts collide)")
    sys.stdout.writelines(difflib.unified_diff(base.splitlines(True), t.splitlines(True),
                                               "src/%s%s" % (a.unit, ext), " + ".join(a.names), n=2))


def cmd_list(a):
    if a.function:
        variants, tried = load_ledger(a.unit, a.function)
        for k in variants:
            print("%s: %s" % (k, tried.get(k, "")))
        return
    root = LEDGER if not a.unit else os.path.join(LEDGER, a.unit)
    for d, _, files in sorted(os.walk(root)):
        for f in sorted(files):
            if f.endswith(".py"):
                unit = os.path.relpath(d, LEDGER).replace(os.sep, "/")
                v, _ = load_ledger(unit, f[:-3])
                print("%-20s %-45s %4d" % (unit, f[:-3], len(v)))


def main():
    ap = argparse.ArgumentParser(usage="\n" + __doc__.split("usage:\n", 1)[1].split("\n\n", 1)[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    jobs = max(1, (os.cpu_count() or 4) // 2)
    p = sub.add_parser("add")
    p.add_argument("unit")
    p.add_argument("function")
    p.add_argument("variants")
    p.add_argument("--only")
    p.add_argument("--note")
    p.add_argument("--fakematch", action="store_true")
    p.add_argument("-j", "--jobs", type=int, default=jobs)
    p = sub.add_parser("replay")
    p.add_argument("unit")
    p.add_argument("function")
    p.add_argument("--with", dest="with_")
    p.add_argument("--max-pairs", type=int, default=3000)
    p.add_argument("--top", type=int, default=15)
    p.add_argument("-j", "--jobs", type=int, default=jobs)
    p = sub.add_parser("show")
    p.add_argument("unit")
    p.add_argument("function")
    p.add_argument("names", nargs="+")
    p = sub.add_parser("list")
    p.add_argument("unit", nargs="?")
    p.add_argument("function", nargs="?")
    a = ap.parse_args()
    {"add": cmd_add, "replay": cmd_replay, "show": cmd_show, "list": cmd_list}[a.cmd](a)


if __name__ == "__main__":
    main()
