"""Replays MWCC's register colouring from an mwcc_explain report, and searches declaration orders of the named locals.

Used by mwcc_explain.py; not a command of its own.

Why this works: the compiler numbers parameters first, then the named locals in reverse declaration order, then
its temporaries. Reordering the declarations of a function's register locals only renumbers those locals among
the numbers they already hold: the interference graph, the spill costs and the temporaries stay the same. And the
colouring depends on the numbers only through Coloring_SimplifyGraph's scan order and its spill-candidate tie-break.
So replaying Coloring_SimplifyGraph and Coloring_SelectColors (refs/mwcc-stuffed9/src/backend/Coloring.c) on the
dumped graph with the locals renumbered predicts the registers of any declaration order, without compiling.

The prediction holds as long as nothing before colouring depends on the order of the locals (check the result by
compiling it).

When a round spills, the compiler inserts the spill code and colours the class again (Coloring.c), until a round
needs none. The replay reproduces every round: in a later round Registers_AvailableGPRs still counts every
callee-saved register as taken (the earlier round claimed them all before it spilled), so the simplifier has 11 GPR
colours (14 FPR) while SelectColors can still claim r14 to r31. The searches run on the last round, whose graph is
the first round's plus the spill temporaries, numbered after every earlier value in instruction order (so a
renumbering of the locals leaves them alone). A renumbering or an edit predicts the last round only when every
earlier round, renumbered or edited the same way, spills the same values (spill_change): other spilled values mean
other spill code and another last-round graph. Compiled to check: five declaration orders that keep the spill sets
(WavePatch_ComputeWaterReflectionTexCoords' FPRs, DrawChampionshipDayWeatherTableFadeIn's GPRs) got every register
of both rounds as predicted; two that change round 1's got its spills as predicted and 38 and 39 registers of round
2 otherwise.

The graph edits (a value dropped, a degree or an edge changed, values renumbered), force, the single edit search and
the annealing search are ported from mwcc-tools' trace.replay, trace.force and trace.search (refs/mwcc-tools,
crates/mwcc-trace/src/colouring.rs and colouring/search.rs), whose oracle has no GC/1.2.5. Unlike a declaration
order, an edit is a hypothesis about the graph, not a prediction about a source.
"""
import itertools
import math
import os
import random
import re
from concurrent.futures import ProcessPoolExecutor


def default_jobs():
    """Worker processes for a search: $MWCC_COLOURING_JOBS if set (explain_sweep.py runs several mwcc_explain at
    once and splits the CPUs between them), else every CPU up to 24."""
    env = os.environ.get("MWCC_COLOURING_JOBS")
    if env and env.isdigit() and int(env) > 0:
        return int(env)
    return min(24, os.cpu_count() or 4)

FLT_MAX = 3.40282347e38


class Graph:
    """One colouring round of one register class, as dumped by the explain compiler."""

    def __init__(self, cls):
        self.cls = cls          # "r" or "f"
        self.count = 0          # node count (32 physical + virtual)
        self.colours = 0        # registers available to the simplifier
        self.spill_limit = None
        self.nodes = {}         # vreg -> (name, degree, cost, neighbours)
        self.phys = {}          # vreg -> physical_register before colouring (coalesced: the root)
        self.mask = 0           # colours available to SelectColors at the start, as a bit mask
        self.claims = []        # callee-saved registers claimed in this order once none is free
        self.actual = {}        # vreg -> register the compiler gave it


def parse_round(cls, title, body):
    m = re.match(r"INTERFERENCE [rf]: (\d+) virtual registers, (\d+) colours", title)
    if not m:
        return None
    g = Graph(cls)
    g.count = int(m.group(1)) + 32
    g.colours = int(m.group(2))
    for line in body.splitlines():
        line = line.strip()
        r = re.match(r"spill limit [rf](\d+)$", line)
        if r:
            g.spill_limit = int(r.group(1))
            continue
        r = re.match(r"[rf](\d+) coalesced into [rf](\d+)$", line)
        if r:
            g.phys[int(r.group(1))] = int(r.group(2))
            continue
        r = re.match(r"[rf](\d+) \[(.*?)\] degree (\d+) cost (\d+)(?: phys (-?\d+))?:(.*)$", line)
        if r:
            v = int(r.group(1))
            nb = tuple(int(x[1:]) for x in r.group(6).split())
            g.nodes[v] = (r.group(2), int(r.group(3)), int(r.group(4)), nb)
            if r.group(5) is not None:
                g.phys[v] = int(r.group(5))
            continue
        r = re.match(r"colours, lowest first:(.*)$", line)
        if r:
            g.mask = sum(1 << int(x[1:]) for x in r.group(1).split())
            continue
        r = re.match(r"claim order:(.*)$", line)
        if r:
            g.claims = [int(x[1:]) for x in r.group(1).split()]
            continue
        r = re.match(r"[rf](\d+) \[.*?\]: taken.* -> (?:[rf](\d+)|SPILL)", line)
        if r:
            g.actual[int(r.group(1))] = int(r.group(2)) if r.group(2) else None
    if g.spill_limit is None:
        return None     # a report from an older explain compiler
    return g


def rounds(sections):
    """{class: [Graph per colouring round]}"""
    out = {}
    for title, body in sections:
        m = re.match(r"INTERFERENCE ([rf]):", title)
        if m:
            g = parse_round(m.group(1), title, body)
            if g:
                out.setdefault(m.group(1), []).append(g)
    return out


def register_numbers(sections):
    """[(kind, class, vreg, name)] from the REGISTER NUMBERS section, in the compiler's list order."""
    for title, body in sections:
        if title == "REGISTER NUMBERS":
            return [(m.group(1), m.group(2), int(m.group(3)), m.group(4))
                    for m in re.finditer(r"^  (param|local) ([rfv])(\d+) (\S+)$", body, re.M)]
    return []


FLOOR = 14     # the lowest callee-saved register (r14, f14): select claims them from r31 down


# --- graph edits -----------------------------------------------------------------------------------------------
# A hypothesis about the source, as a change of the graph (after mwcc-tools' trace.replay, refs/mwcc-tools,
# crates/mwcc-trace/src/colouring.rs). Each is a tuple, the vregs by their current numbers:
#   ("move", v, "before"|"after", w)  v numbered just before or after w, the values between shifting by one
#   ("order", [v, ...])               these values numbered in this order: the fewest move, each just after the one
#                                     before it in the list, as their declarations would
#   ("drop", v)                       v gone: removed from its neighbours' lists, each one's degree one lower
#   ("degree", v, d)                  v's degree changed by d (decides the simplify pass, not the colours taken)
#   ("neighbours", v, d)              the degree of each of v's virtual neighbours changed by d: v lives longer
#   ("unlink", a, b), ("link", a, b)  the edge between a and b removed or added, both degrees changed by one
# The degree edits change the degree even where the edge is absent or already there, as mwcc-tools does.

def _increasing_kept(order, must=()):
    """The values of order that stay when it is renumbered: a longest run whose numbers increase, through every value
    of must (None if no run goes through them all: they are out of order)."""
    best = []           # best[k]: a longest run ending at k that holds every must value before k, or None
    last = -1           # the index of the last must value before k
    for k, v in enumerate(order):
        runs = [best[j] for j in range(max(last, 0), k) if best[j] is not None and order[j] < v]
        if runs:
            best.append(max(runs, key=len) + [k])
        else:
            best.append([k] if last < 0 else None)
        if v in must:
            last = k
    full = [r for r in best[max(last, 0):] if r is not None]
    if not full:
        return None if last >= 0 else set()
    return {order[k] for k in max(full, key=len)}


def edits_renaming(g, edits):
    """The renumbering (old -> new) that the move and order edits make, over the numbers 32..count-1."""
    if not any(e[0] in ("move", "order") for e in edits):
        return None
    slots = list(range(32, g.count))
    seq = list(slots)
    for e in edits:
        if e[0] == "move":
            _, v, side, w = e
            if v == w:
                raise ValueError("a value can't move relative to itself")
            seq.remove(v)
            seq.insert(seq.index(w) + (side == "after"), v)
        elif e[0] == "order":
            order = list(e[1])
            if len(set(order)) != len(order):
                raise ValueError("a value twice in an order")
            stay = _increasing_kept(order)
            anchor0 = next(v for v in order if v in stay)
            for k, v in enumerate(order):
                if v in stay:
                    continue
                seq.remove(v)
                seq.insert(seq.index(order[k - 1]) + 1 if k else seq.index(anchor0), v)
    return {old: new for old, new in zip(seq, slots) if old != new}


def parse_edits(text):
    """'move r97 after r33; degree r35 1; drop r245' -> (class, [edits])."""
    edits, classes = [], set()
    for part in filter(None, (p.strip() for p in text.split(";"))):
        words = part.replace(",", " ").split()
        kind, args = words[0], words[1:]

        def vreg(w):
            m = re.fullmatch(r"([rf])?(\d+)", w)
            if not m:
                raise ValueError(f"not a register: {w}")
            if m.group(1):
                classes.add(m.group(1))
            return int(m.group(2))
        if kind == "move" and len(args) == 3 and args[1] in ("before", "after"):
            edits.append(("move", vreg(args[0]), args[1], vreg(args[2])))
        elif kind == "order" and args:
            edits.append(("order", [vreg(a) for a in args]))
        elif kind == "drop" and len(args) == 1:
            edits.append(("drop", vreg(args[0])))
        elif kind in ("degree", "neighbours") and len(args) == 2:
            edits.append((kind, vreg(args[0]), int(args[1])))
        elif kind in ("unlink", "link") and len(args) == 2:
            edits.append((kind, vreg(args[0]), vreg(args[1])))
        else:
            raise ValueError(f"can't read the edit `{part}`: move V before|after W, order V W ..., drop V,"
                             " degree V D, neighbours V D, unlink A B, link A B")
    if len(classes) > 1:
        raise ValueError("the edits name registers of two classes")
    return (classes.pop() if classes else "r"), edits


def show_edit(e, cls="r"):
    if e[0] == "move":
        return f"move {cls}{e[1]} {e[2]} {cls}{e[3]}"
    if e[0] == "order":
        return "order " + " ".join(f"{cls}{v}" for v in e[1])
    if e[0] == "drop":
        return f"drop {cls}{e[1]}"
    if e[0] in ("degree", "neighbours"):
        return f"{e[0]} {cls}{e[1]} {e[2]:+d}"
    return f"{e[0]} {cls}{e[1]} {cls}{e[2]}"


def _state(g, ren=None, edits=None):
    """The graph as arrays in the numbering of ren (old -> new), with the structural edits applied."""
    n = g.count
    back = list(range(n))
    if ren:
        for old, new in ren.items():
            back[new] = old

    def rn(v):
        return ren.get(v, v) if ren and v >= 32 else v

    deg = [0] * n
    nbrs = [()] * n
    cost = [0] * n
    active = [False] * n
    phys = list(range(32)) + [-1] * (n - 32)
    for v, p in g.phys.items():
        phys[rn(v)] = p if p < 32 else 32  # a root that is virtual never blocks a colour
    for v, (_, d, c, nb) in g.nodes.items():
        x = rn(v)
        deg[x] = d
        cost[x] = c
        nbrs[x] = tuple(rn(y) for y in nb)
        active[x] = True
    for v in g.phys:
        if v not in g.nodes:
            active[rn(v)] = False   # coalesced: never simplified or coloured
    for e in edits or ():
        kind = e[0]
        if kind == "drop":
            if e[1] not in g.nodes and e[1] not in g.phys:
                raise ValueError(f"drop: no node {e[1]}")
            x = rn(e[1])
            active[x] = False
            for y in range(n):
                if x in nbrs[y]:
                    nbrs[y] = tuple(z for z in nbrs[y] if z != x)
                    deg[y] -= 1
        elif kind == "degree":
            deg[rn(e[1])] += e[2]
        elif kind == "neighbours":
            for y in nbrs[rn(e[1])]:
                if y >= 32 and active[y]:
                    deg[y] += e[2]
        elif kind in ("unlink", "link"):
            a, b = rn(e[1]), rn(e[2])
            for x, y in ((a, b), (b, a)):
                if kind == "unlink":
                    nbrs[x] = tuple(z for z in nbrs[x] if z != y)
                    deg[x] -= 1
                else:
                    if y not in nbrs[x]:
                        nbrs[x] += (y,)
                    deg[x] += 1
    return n, back, deg, nbrs, cost, active, phys


def _select(g, n, nbrs, phys, order):
    """SelectColors over order (new numbers, first coloured first): {new vreg: register or None}."""
    phys = list(phys)
    colours = g.mask
    claims = iter(g.claims)
    assign = {}
    for v in order:
        avail = colours
        for x in nbrs[v]:
            p = phys[x]
            if 0 <= p < 32:
                avail &= ~(1 << p)
        if avail:
            c = (avail & -avail).bit_length() - 1
        else:
            c = next(claims, None)
            if c is not None:
                colours |= 1 << c
        if c is not None:
            phys[v] = c
        assign[v] = c
    return assign


def simulate(g, ren=None, explain=False, edits=None):
    """Colour g with the virtual registers renamed by ren (old -> new), or by the graph edits (above). Returns
    ({old vreg: register or None (spilled)}, [old vregs in colouring order], {old vreg: how it got its place} if
    explain)."""
    if edits:
        moved = edits_renaming(g, edits)
        if moved is not None:
            if ren:
                raise ValueError("both a renaming and move or order edits")
            ren = moved
    n, back, deg, nbrs, cost, active, phys = _state(g, ren, [e for e in edits or () if e[0] not in ("move", "order")])
    K = g.colours
    limit = g.spill_limit
    gone = [False] * n
    stack = []
    how = {}

    def sweep(label):
        removed = False
        remaining = []
        for v in range(32, n):
            if active[v] and not gone[v]:
                if deg[v] < K:
                    for x in nbrs[v]:
                        deg[x] -= 1
                    gone[v] = True
                    stack.append(v)
                    if explain:
                        how[v] = label
                    removed = True
                else:
                    remaining.append(v)
        return removed, remaining

    passes = 1
    removed, remaining = sweep("simplify pass 1")
    while removed:
        passes += 1
        removed, remaining = sweep(f"simplify pass {passes}")
    picks = 0
    while remaining:
        best = None
        best_cost = 0.0
        for v in reversed(remaining):   # the compiler's list is built by prepending: highest number first
            c = FLT_MAX if v >= limit else cost[v] / deg[v]
            if best is None or c < best_cost:
                best, best_cost = v, c
        picks += 1
        for x in nbrs[best]:
            deg[x] -= 1
        gone[best] = True
        stack.append(best)
        if explain:
            how[best] = (f"spill candidate {picks}: lowest cost/degree left, {cost[best]}/{deg[best]}"
                         f" = {best_cost:.2f}")
        p = 1
        changed, remaining = sweep(f"after spill candidate {picks}, pass 1")
        while changed:
            p += 1
            changed, remaining = sweep(f"after spill candidate {picks}, pass {p}")

    picked = _select(g, n, nbrs, phys, list(reversed(stack)))
    assign = {back[v]: c for v, c in picked.items()}
    order = [back[v] for v in reversed(stack)]
    if explain:
        return assign, order, {back[v]: h for v, h in how.items()}
    return assign, order, None


def check_replay(g):
    """None if the replay reproduces the compiler's registers, else a short reason."""
    assign, _, _ = simulate(g)
    bad = [v for v, c in g.actual.items() if v in g.nodes and assign.get(v) != c]
    if bad:
        return f"the replay differs from the compiler on {len(bad)} registers (e.g. {g.cls}{bad[0]})"
    return None


# --- several colouring rounds -----------------------------------------------------------------------------------
# When a round spills, the compiler inserts the spill code and colours the class again, until no node spills; every
# round is dumped, and the replay reproduces each one. The searches run on the last round. Its graph is the first
# round's plus the spill temporaries, numbered after every earlier value (in instruction order, so a renumbering of
# the locals leaves them alone): a renumbering or an edit of the last round predicts its registers only when it leaves
# each earlier round's spill set as it is, since another value spilled means other spill code.

def check_rounds(graphs):
    """None if the replay reproduces every colouring round of a class, else a short reason."""
    for k, g in enumerate(graphs, 1):
        bad = check_replay(g)
        if bad:
            return bad if len(graphs) == 1 else f"round {k} of {len(graphs)}: {bad}"
    return None


def spill_change(graphs, ren=None, edits=None):
    """For a renumbering (old -> new) or graph edits of the last of graphs (the rounds of one class, in order): None
    when each earlier round, renumbered or edited the same way, spills the same values, else why not (the last
    round's prediction is then unknown)."""
    if len(graphs) < 2:
        return None
    edits = list(edits or ())
    moved = edits_renaming(graphs[-1], edits) if edits else None
    if moved is not None:
        ren = moved
    other = [e for e in edits if e[0] not in ("move", "order")]
    for k, g in enumerate(graphs[:-1], 1):
        if any(max(o, n) >= g.count for o, n in (ren or {}).items()):
            return f"it renumbers a spill temporary of round {k + 1}, which no source change can"
        # an edit that names a later round's spill temporary is about that round's spill code: not made here
        mine = [e for e in other if all(x < g.count for x in e[1:] if isinstance(x, int))]
        try:
            assign, _, _ = simulate(g, ren or None, edits=mine)
        except (ValueError, IndexError, KeyError) as e:
            return f"it can't be made in round {k}: {e}"
        now = {v for v, c in assign.items() if c is None and v in g.nodes}
        was = {v for v, c in g.actual.items() if c is None and v in g.nodes}
        if now != was:
            return (f"it changes the values that round {k} spills ({len(now ^ was)} of {len(was | now)} differ):"
                    f" the spill code would differ, so round {len(graphs)}'s registers are unknown")
    return None


# --- search -------------------------------------------------------------------------------------------------

def score(g, ren, target):
    assign, _, _ = simulate(g, ren)
    return sum(1 for v, want in target.items() if assign.get(v) == want)


def renaming(numbers, order):
    """numbers: the locals' numbers, highest first (the first declared gets the highest); order: locals (by their
    current number) in a new declaration order."""
    return {old: new for old, new in zip(order, numbers) if old != new}


_W = {}


def _init(g, numbers, target):
    _W["g"], _W["numbers"], _W["target"] = g, numbers, target


def _score_chunk(orders):
    g, numbers, target = _W["g"], _W["numbers"], _W["target"]
    return [(score(g, renaming(numbers, o), target), o) for o in orders]


def kendall(a, b):
    pos = {v: i for i, v in enumerate(b)}
    seq = [pos[v] for v in a]
    return sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])


def _orders_within(current, groups):
    """Every order that permutes each group's locals among the group's own places."""
    slots = [[current.index(v) for v in gr] for gr in groups]
    for combo in itertools.product(*[itertools.permutations(gr) for gr in groups]):
        o = list(current)
        for sl, perm in zip(slots, combo):
            for s, v in zip(sl, perm):
                o[s] = v
        yield tuple(o)


def _moves_within(o, groups):
    """Orders one moved declaration away from o, moving only inside its group's places."""
    out = set()
    for gr in groups:
        sl = sorted(o.index(v) for v in gr)
        vals = [o[s] for s in sl]
        for i in range(len(vals)):
            rest = vals[:i] + vals[i + 1:]
            for j in range(len(vals)):
                if j == i:
                    continue
                new = rest[:j] + [vals[i]] + rest[j:]
                c = list(o)
                for s, v in zip(sl, new):
                    c[s] = v
                out.add(tuple(c))
    return out


def solve(g, locals_, target, max_exhaustive=9, groups=None, jobs=None, beam=24, depth=4):
    """locals_: [(vreg, name)] of this class in declaration order. target: {vreg: original register}.
    groups: lists of vregs that may only move among themselves (the locals of one block); None: one group.
    Returns a dict with the search results."""
    current = [v for v, _ in locals_]
    numbers = sorted(current, reverse=True)
    groups = [gr for gr in (groups or [current]) if gr]
    total = len(target)
    base = score(g, None, target)
    space = 1
    for gr in groups:
        space *= math.factorial(len(gr))
    result = {"total": total, "current": base, "current_order": current, "matches": [], "best": [],
              "exhaustive": space <= math.factorial(max_exhaustive), "tried": 0, "space": space}
    if base == total or space < 2:
        return result
    jobs = jobs or default_jobs()
    scored = []
    if result["exhaustive"]:
        perms = list(_orders_within(current, groups))
        size = max(1, math.ceil(len(perms) / (jobs * 4)))
        chunks = [perms[i:i + size] for i in range(0, len(perms), size)]
        if len(perms) < 2000:
            _init(g, numbers, target)
            for ch in chunks:
                scored += _score_chunk(ch)
        else:
            with ProcessPoolExecutor(jobs, initializer=_init, initargs=(g, numbers, target)) as pool:
                for part in pool.map(_score_chunk, chunks):
                    scored += part
    else:
        # Beam search over "move one declaration elsewhere in its block", from the current order.
        seen = {tuple(current): base}
        frontier = [tuple(current)]
        with ProcessPoolExecutor(jobs, initializer=_init, initargs=(g, numbers, target)) as pool:
            for _ in range(depth):
                cands = set()
                for o in frontier:
                    cands |= {c for c in _moves_within(o, groups) if c not in seen}
                cands = list(cands)
                if not cands:
                    break
                size = max(1, math.ceil(len(cands) / (jobs * 4)))
                new = []
                for part in pool.map(_score_chunk, [cands[i:i + size] for i in range(0, len(cands), size)]):
                    new += part
                for s, o in new:
                    seen[o] = s
                new.sort(key=lambda so: (-so[0], len(moves(current, so[1])), kendall(so[1], current)))
                frontier = [o for _, o in new[:beam]]
                if any(s == total for s, _ in new):
                    break
        scored = [(s, o) for o, s in seen.items()]
    result["tried"] = len(scored)
    scored = [(s, list(o)) for s, o in scored]
    full = [o for s, o in scored if s == total]

    def closeness(o):
        return len(moves(current, o)), kendall(o, current)

    result["matches"] = sorted(full, key=closeness)
    if not full:
        top = max(s for s, _ in scored)
        result["best"] = sorted([o for s, o in scored if s == top], key=closeness)
        result["best_score"] = top
    return result


def common_constraints(orders):
    """Pairs (a, b) with a declared before b in every one of the orders."""
    if not orders:
        return []
    first = orders[0]
    pairs = []
    for i, a in enumerate(first):
        for b in first[i + 1:]:
            if all(o.index(a) < o.index(b) for o in orders):
                pairs.append((a, b))
    # Drop the pairs implied by two others (a < c and c < b).
    keep = []
    s = set(pairs)
    for a, b in pairs:
        if not any((a, c) in s and (c, b) in s for c in first if c not in (a, b)):
            keep.append((a, b))
    return keep


def moves(current, order):
    """The declarations to move to get from current to order: those outside a longest common subsequence."""
    pos = {v: i for i, v in enumerate(current)}
    seq = [pos[v] for v in order]
    # Longest increasing subsequence of seq = the declarations that stay.
    tails, prev, idx = [], [None] * len(seq), []
    for i, x in enumerate(seq):
        lo, hi = 0, len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if seq[tails[mid]] < x:
                lo = mid + 1
            else:
                hi = mid
        if lo > 0:
            prev[i] = tails[lo - 1]
        if lo == len(tails):
            tails.append(i)
        else:
            tails[lo] = i
    stay = set()
    k = tails[-1] if tails else None
    while k is not None:
        stay.add(order[k])
        k = prev[k]
    return [v for v in order if v not in stay]


# --- creation order --------------------------------------------------------------------------------------------
# Temporaries are numbered in the order the compiler creates them. When no declaration order gives the original's
# registers, this asks which single value, numbered elsewhere (as if created at another time), would: a hypothesis
# about the source (that value was computed earlier or later, or was or wasn't a named local), not a prediction.

def move_renaming(count, v, k):
    """Renumber so that v sits at insertion point k among the other numbers 32..count-1, which keep their order."""
    others = [x for x in range(32, count) if x != v]
    order = others[:k] + [v] + others[k:]
    return {old: 32 + i for i, old in enumerate(order) if old != 32 + i}


def _init_moves(g, target):
    _W["g"], _W["target"] = g, target


def _score_moves(v):
    g, target = _W["g"], _W["target"]
    out = []
    for k in range(g.count - 32):
        out.append((k, score(g, move_renaming(g.count, v, k), target)))
    return v, out


def creation_search(g, target, candidates, jobs=None):
    """For each candidate value: the insertion points that give every target register, and the best score.
    Returns {v: (valid insertion points, best score, best point)}."""
    jobs = jobs or default_jobs()
    results = {}
    if len(candidates) * (g.count - 32) < 3000:
        _init_moves(g, target)
        parts = [_score_moves(v) for v in candidates]
    else:
        with ProcessPoolExecutor(jobs, initializer=_init_moves, initargs=(g, target)) as pool:
            parts = list(pool.map(_score_moves, candidates))
    total = len(target)
    for v, scored in parts:
        valid = [k for k, s in scored if s == total]
        bk, bs = max(scored, key=lambda ks: (ks[1], -abs(ks[0] - (v - 32))))
        results[v] = (valid, bs, bk)
    return results


def interval_near(valid, k0):
    """The run of consecutive insertion points in valid that is closest to k0, as (first, last)."""
    if not valid:
        return None
    runs = []
    start = prev = valid[0]
    for k in valid[1:]:
        if k != prev + 1:
            runs.append((start, prev))
            start = k
        prev = k
    runs.append((start, prev))
    return min(runs, key=lambda r: 0 if r[0] <= k0 <= r[1] else min(abs(r[0] - k0), abs(r[1] - k0)))


# --- force and graph edits (after mwcc-tools' trace.force and trace.search, crates/mwcc-trace/src/colouring) -------

def wrong_with(g, target, edits=None):
    """The target vregs coloured otherwise with the edits (a dropped vreg doesn't count), or None if a node spills."""
    assign, _, _ = simulate(g, edits=edits)
    if any(c is None for v, c in assign.items() if v in g.nodes):
        return None
    dropped = {e[1] for e in edits or () if e[0] == "drop"}
    return [v for v, want in target.items() if v not in dropped and assign.get(v) != want]


def force(g, target):
    """Colour in the replayed colouring order with the claims reordered by their target registers, highest first:
    select claims from r31 down in colouring order. The claimer of a register is the first node in that order whose
    target it is; the other nodes with that target, its sharers, take it once claimed, as the lowest free register.
    Two orders, as each gives the target where the other doesn't; the one with fewer registers wrong is kept, the
    first on a tie:

    1. Every node with a callee-saved target, in their places, ordered by target. Each sharer comes before the next
       claim, so it can't take a lower callee-saved register that no neighbour holds yet; but moved earlier, with
       fewer neighbours coloured, a sharer can take a volatile register instead.
    2. Only the claimers, ordered by target. The sharers stay in place, except one that its claimer moved past, which
       goes to just after the claimer. On an order that already gives the target, nothing moves.

    Returns (exact, [vregs still wrong], {vreg: register}). Exact: the graph can give the target, only the colouring
    order is wrong, so a renumbering (or a degree, which decides the passes) is what to look for. Not exact: neither
    order gives it, but the numbering can still be all that is wrong, as these reorder only the nodes with
    callee-saved targets.

    This is mwcc-tools' trace.force. On six of our units, with the compiler's own colours as the target, order 1 alone
    was exact on 279 of 312 colourings, and order 2 alone and both on all of them. On one random renumbering of each
    (a wrong order, whose target the original numbering reaches), order 1 alone was exact on 262 of 1071, order 2
    alone on 230, and both on 271: force misses most of the wrong orders that a renumbering would fix."""
    n, back, deg, nbrs, cost, active, phys = _state(g)
    _, order, _ = simulate(g)
    sharing = [v for v in order if target.get(v, -1) >= FLOOR]

    def placed(moving, ranked):
        ranked = iter(ranked)
        return [next(ranked) if v in moving else v for v in order]

    def by_target():
        ranked = sorted(sharing, key=lambda v: -target[v])
        return placed(set(ranked), ranked)

    def by_claimer():
        first = {}
        for v in sharing:
            first.setdefault(target[v], v)
        claimers = set(first.values())
        forced = placed(claimers, sorted(claimers, key=lambda v: -target[v]))
        claimed, passed = set(), set()
        for v in forced:
            if v in claimers:
                claimed.add(target[v])
            elif target.get(v, -1) >= FLOOR and target[v] not in claimed:
                passed.add(v)
        out = []
        for v in forced:
            if v in passed:
                continue
            out.append(v)
            if v in claimers:
                out += [s for s in forced if s in passed and target[s] == target[v]]
        return out

    best = None
    for make in (by_target, by_claimer):
        assign = _select(g, n, nbrs, phys, make())
        wrong = [v for v, want in target.items() if v in g.nodes and assign.get(v) != want]
        spilled = sum(c is None for c in assign.values())
        if best is None or len(wrong) + spilled < len(best[1]) + best[3]:
            best = (not wrong and not spilled, wrong, assign, spilled)
        if best[0]:
            break
    return best[:3]


KINDS = ("drop", "degree", "unlink", "neighbours", "link")
DEFAULT_KINDS = ("drop", "degree", "unlink")


def candidate_edits(g, target, kinds=DEFAULT_KINDS):
    """mwcc-tools' single graph edits: a coalesced node next to a wrong one dropped; a degree one higher or lower, or
    (neighbours) a longer live range, for a node that is wrong or holds or should hold a callee-saved register; an
    edge between a wrong node and such a node removed, or (link) added."""
    base, _, _ = simulate(g)
    wrong = [v for v, want in target.items() if v in g.nodes and base.get(v) != want]
    movers = sorted(v for v in g.nodes if v >= 32 and (v in wrong or (base.get(v) or -1) >= FLOOR
                                                      or target.get(v, -1) >= FLOOR))
    mover_set = set(movers)
    coalesced = {v for v in g.phys if v not in g.nodes}
    edits = []
    if "drop" in kinds:
        near = sorted({n for v in wrong for n in g.nodes[v][3] if n in coalesced})
        edits += [("drop", n) for n in near]
    if "degree" in kinds:
        for v in movers:
            edits += [("degree", v, 1), ("degree", v, -1)]
    if "neighbours" in kinds:
        edits += [("neighbours", v, 1) for v in movers]
    if "unlink" in kinds:
        edits += [("unlink", min(v, n), max(v, n)) for v in wrong for n in g.nodes[v][3] if n in mover_set]
    if "link" in kinds:
        edits += [("link", min(v, n), max(v, n)) for v in wrong for n in movers
                  if n != v and n not in g.nodes[v][3]]
    return list(dict.fromkeys(edits))


def _score_edits(edits):
    g, target = _W["g"], _W["target"]
    return [(e, wrong_with(g, target, [e])) for e in edits]


def edit_search(g, target, kinds=DEFAULT_KINDS, jobs=None):
    """Each candidate edit alone: [(edit, [vregs still wrong])] for those that leave fewer wrong, best first."""
    base = wrong_with(g, target)
    edits = candidate_edits(g, target, kinds)
    jobs = jobs or default_jobs()
    if len(edits) * len(g.nodes) < 20000:
        _init_moves(g, target)
        scored = _score_edits(edits)
    else:
        size = max(1, math.ceil(len(edits) / (jobs * 4)))
        with ProcessPoolExecutor(jobs, initializer=_init_moves, initargs=(g, target)) as pool:
            scored = [r for part in pool.map(_score_edits, [edits[i:i + size] for i in range(0, len(edits), size)])
                      for r in part]
    better = [(e, w) for e, w in scored if w is not None and len(w) < len(base)]
    better.sort(key=lambda ew: (len(ew[1]), KINDS.index(ew[0][0])))
    return better


# --- annealing search (mwcc-tools' trace.search, crates/mwcc-trace/src/colouring/search.rs) --------------------
# A renumbering of the nodes that matter (the claimers, the wrong nodes, the nodes in callee-saved registers that the
# original has no register for), together with a set of graph edits and of the single moves that helped, searched by
# simulated annealing from the best single change. It first lowers the registers wrong, then the claims coloured out
# of order; once every register is right, it lowers the size of the change: each node moved out of order and each
# edit counts 100, then the pairs swapped and the values a move jumps. Each solution is then tightened: moved nodes
# put back, swaps undone and edits removed while every register stays right; on the best two, groups of two or three
# moved nodes are put back together and two moves are replaced by one.

def renumbered(order, fixed=()):
    """The values of order that move when it is renumbered (outside a longest increasing run, which holds every
    fixed value), in order."""
    kept = _increasing_kept(order, fixed)
    return list(order) if kept is None else [v for v in order if v not in kept]


def order_as_moves(order, fixed=()):
    """The order edit as the moves it makes: each moved value just after the one before it in the order, or before
    the first value that stays."""
    kept = _increasing_kept(order, fixed)
    first = next((v for v in order if v in kept), None)
    out = []
    for k, v in enumerate(order):
        if v not in kept:
            out.append(("move", v, "after", order[k - 1]) if k else ("move", v, "before", first))
    return out


def _edit_key(e):
    if e[0] == "move":
        return (e[0], e[1], e[2] != "after", e[3])
    return (e[0],) + tuple(e[1:])


def _vregs(e):
    if e[0] == "move":
        return (e[1], e[3])
    if e[0] in ("degree", "neighbours"):
        return (e[1],)
    return tuple(e[1:])


def compatible(others, e):
    """Whether edit e can join the set others: not twice, one move per node, nothing about a dropped node."""
    if e in others or (e[0] == "move" and any(x[0] == "move" and x[1] == e[1] for x in others)):
        return False
    dropped = {x[1] for x in others if x[0] == "drop"}
    if any(v in dropped for v in _vregs(e)):
        return False
    return not (e[0] == "drop" and any(e[1] in _vregs(x) for x in others))


def claimers(g, target, order):
    """The first node in colouring order to hold each callee-saved register of the target, highest register first."""
    pos = {v: k for k, v in enumerate(order)}
    nodes = sorted((v for v, c in target.items() if c >= FLOOR and v in pos), key=lambda v: (-target[v], pos[v]))
    seen, out = set(), []
    for v in nodes:
        if target[v] not in seen:
            seen.add(target[v])
            out.append(v)
    return out


def search_nodes(g, target, fixed=()):
    """The nodes to renumber: the claimers, the wrong nodes, the nodes in callee-saved registers with no target; and
    the fixed ones (which keep their numbers, as anchors for the others)."""
    assign, order, _ = simulate(g)
    nodes = set(claimers(g, target, order))
    nodes |= {v for v, want in target.items() if assign.get(v) != want}
    nodes |= {v for v, c in assign.items() if c is not None and c >= FLOOR and v not in target}
    nodes |= set(fixed)
    return sorted(v for v in nodes if v >= 32 and v in g.nodes)


def _inversions(seq):
    return sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])


class _Search:
    def __init__(self, g, target, nodes, fixed=()):
        self.g, self.target, self.nodes = g, target, list(nodes)
        self.fixed = frozenset(fixed)
        self.chain = claimers(g, target, simulate(g)[1])
        self.rank = {v: k for k, v in enumerate(self.nodes)}

    def renumbered(self, order):
        return renumbered(order, self.fixed)

    def edits(self, order, chosen):
        out = [] if list(order) == self.nodes else order_as_moves(order, self.fixed)
        return out + sorted(chosen, key=_edit_key)

    def jumped(self, e):
        if e[0] != "move":
            return 0
        _, v, side, w = e
        lo, hi = min(v, w), max(v, w)
        passed = (side == "after") == (w >= v)
        return sum(1 for x in self.nodes if lo < x < hi) + (1 if passed and w in self.rank else 0)

    def evaluate(self, order, chosen):
        """(wrong, cost), or None when a node spills, the edits don't apply, or the order moves a fixed node."""
        if self.fixed and _increasing_kept(order, self.fixed) is None:
            return None
        if any(e[0] == "move" and e[1] in self.fixed for e in chosen):
            return None
        edits = self.edits(order, chosen)
        try:
            assign, colour_order, _ = simulate(self.g, edits=edits)
        except (ValueError, IndexError):
            return None
        if any(c is None for v, c in assign.items() if v in self.g.nodes):
            return None
        dropped = {e[1] for e in chosen if e[0] == "drop"}
        wrong = sum(1 for v, want in self.target.items() if v not in dropped and assign.get(v) != want)
        if wrong:
            pos = {v: k for k, v in enumerate(colour_order)}
            cost = 1_000_000 + wrong * 1000 + _inversions([pos.get(v, -1) for v in self.chain]) + 50 * len(chosen)
        else:
            rank = self.rank
            cost = (100 * (len(self.renumbered(order)) + len(chosen)) + _inversions([rank[v] for v in order])
                    + sum(self.jumped(e) for e in chosen))
        return wrong, cost

    def _ok(self, order, chosen, limit):
        r = self.evaluate(order, chosen)
        return r is not None and r[0] <= limit

    def put_back(self, order, v):
        moved = set(self.renumbered(order))
        rest = [x for x in order if x != v]
        at = next((k for k, x in enumerate(rest) if x not in moved and self.rank[x] > self.rank[v]), len(rest))
        return rest[:at] + [v] + rest[at:]

    def tighten(self, order, chosen, limit):
        order, chosen = list(order), set(chosen)
        while True:
            improved = False
            for v in self.renumbered(order):
                moved = self.renumbered(order)
                trial = self.put_back(order, v)
                if len(self.renumbered(trial)) < len(moved) and self._ok(trial, chosen, limit):
                    order, improved = trial, True
            for k in range(len(order) - 1):
                if self.rank[order[k]] > self.rank[order[k + 1]]:
                    trial = list(order)
                    trial[k], trial[k + 1] = trial[k + 1], trial[k]
                    if self._ok(trial, chosen, limit):
                        order, improved = trial, True
            for e in list(chosen):
                trial = chosen - {e}
                if self._ok(order, trial, limit):
                    chosen, improved = trial, True
            if not improved:
                return order, chosen

    def merge(self, order, chosen, budget=20000):
        """Put back groups of two or three moved nodes together, or replace two moves by one, while exact."""
        order = list(order)
        while budget > 0:
            moved = self.renumbered(order)
            better = None
            for size in (2, 3):
                for group in itertools.combinations(moved, size):
                    trial = order
                    for v in group:
                        trial = self.put_back(trial, v)
                    budget -= 1
                    if len(self.renumbered(trial)) < len(moved) and self._ok(trial, chosen, 0):
                        better = trial
                        break
                if better:
                    break
            if not better:
                for a, b in itertools.combinations(moved, 2):
                    back = self.put_back(self.put_back(order, a), b)
                    for u in back:
                        rest = [x for x in back if x != u]
                        for at in range(len(back)):
                            trial = rest[:at] + [u] + rest[at:]
                            if len(self.renumbered(trial)) >= len(moved):
                                continue
                            budget -= 1
                            if self._ok(trial, chosen, 0):
                                better = trial
                                break
                        if better or budget <= 0:
                            break
                    if better or budget <= 0:
                        break
            if not better:
                break
            order = better
        return order


def _remember(found, s, order, chosen, cost):
    """Keep a solution once, by its edits: {edits: (order, chosen, cost)}."""
    key = tuple(s.edits(order, chosen))
    if key not in found:
        found[key] = (list(order), frozenset(chosen), cost)


def _anneal(args):
    """One restart: ({edits: (order, chosen, cost)} of the exact states, (wrong, order, chosen) of the best other)."""
    g, target, nodes, fixed, extras, start, iterations, seed = args
    s = _Search(g, target, nodes, fixed)
    rng = random.Random(seed)
    order, chosen = list(start[0]), set(start[1])
    wrong, cost = s.evaluate(order, chosen)
    best = (wrong, list(order), set(chosen))
    exact = {}
    temperature = 200.0
    for _ in range(iterations):
        new_order, new_chosen = list(order), set(chosen)
        roll = rng.random()
        if extras and (roll < 0.2 or len(nodes) < 2):
            e = rng.choice(extras)
            if e in new_chosen:
                new_chosen.remove(e)
            else:
                new_chosen.add(e)
        elif len(nodes) >= 2:
            i, j = rng.sample(range(len(nodes)), 2)
            if roll < 0.6:
                new_order[i], new_order[j] = new_order[j], new_order[i]
            else:
                new_order.insert(j, new_order.pop(i))
        else:
            break
        if not all(compatible(new_chosen - {x}, x) for x in new_chosen):
            continue
        r = s.evaluate(new_order, new_chosen)
        if r is None:
            continue
        new_wrong, new_cost = r
        if new_cost <= cost or rng.random() < math.exp((cost - new_cost) / temperature):
            order, chosen, wrong, cost = new_order, new_chosen, new_wrong, new_cost
            if 0 < wrong < best[0]:
                best = (wrong, list(order), set(chosen))
            if wrong == 0:
                _remember(exact, s, order, chosen, cost)
        temperature = max(temperature * 0.999, 0.5)
    return exact, best


def anneal_search(g, target, kinds=DEFAULT_KINDS, iterations=20000, restarts=10, seed=1, keep=8, nodes=None,
                  fixed=(), jobs=None):
    """mwcc-tools' trace.search. Returns {"nodes", "base" (wrong now), "singles" [(wrong, edit)], "exact"
    [(cost, edits)], "best" (wrong, edits) when none is exact}. The restarts run in parallel, each with its own seed
    (seed, restart), so the results differ from mwcc-tools' for the same seed."""
    target = {v: c for v, c in target.items() if v in g.nodes}
    nodes = list(nodes) if nodes is not None else search_nodes(g, target, fixed)
    s = _Search(g, target, nodes, fixed)
    r = s.evaluate(nodes, set())
    if r is None:
        raise ValueError("the replay spills without edits")
    base = r[0]
    out = {"nodes": nodes, "base": base, "singles": [], "exact": [], "best": None}
    if not base:
        return out
    extras = [e for e in candidate_edits(g, target, kinds)]
    singles, starts = [], []

    def single(e):
        r = s.evaluate(nodes, {e})
        if r is not None and r[0] < base:
            singles.append((r[0], e))
            starts.append((r[0], (nodes, {e})))
            return True
        return False
    for e in list(extras):
        single(e)
    for v in (v for v in nodes if v not in s.fixed):
        moves = [("move", v, "before", nodes[0])] + [("move", v, "after", w) for w in nodes]
        for e in moves:
            if e[1] != e[3] and single(e):
                extras.append(e)
    singles.sort(key=lambda we: (we[0], s.jumped(we[1])))
    starts.sort(key=lambda ws: (ws[0], sum(s.jumped(e) for e in ws[1][1])))
    start = starts[0][1] if starts else (nodes, set())
    wrong = s.evaluate(*start)[0]
    exact = {}
    for w, (order, chosen) in starts:
        if w == 0:
            _remember(exact, s, order, chosen, s.evaluate(order, chosen)[1])
    best = (wrong, list(start[0]), set(start[1]))
    if wrong:
        per = max(1, iterations // restarts)
        args = [(g, target, nodes, s.fixed, extras, start, per, f"{seed}-{k}") for k in range(restarts)]
        if per * restarts * len(g.nodes) < 200000:
            parts = [_anneal(a) for a in args]
        else:
            with ProcessPoolExecutor(min(restarts, jobs or default_jobs())) as pool:
                parts = list(pool.map(_anneal, args))
        for ex, b in parts:
            for key, value in ex.items():
                exact.setdefault(key, value)
            if b[0] < best[0]:
                best = b

    tightened = {}
    for order, chosen, _ in sorted(exact.values(), key=lambda x: x[2])[:3 * keep]:
        order, chosen = s.tighten(order, chosen, 0)
        r = s.evaluate(order, chosen)
        if r and r[0] == 0:
            _remember(tightened, s, order, chosen, r[1])
    for order, chosen, _ in sorted(tightened.values(), key=lambda x: x[2])[:2]:
        if len(s.renumbered(order)) >= 2:
            order = s.merge(order, chosen)
            order, chosen = s.tighten(order, chosen, 0)
            r = s.evaluate(order, chosen)
            if r and r[0] == 0:
                _remember(tightened, s, order, chosen, r[1])
    out["exact"] = sorted(((c, s.edits(o, ch)) for o, ch, c in tightened.values()),
                          key=lambda ce: (ce[0], len(ce[1])))[:keep]
    if not out["exact"]:
        w, order, chosen = best
        order, chosen = s.tighten(order, chosen, w)
        out["best"] = (s.evaluate(order, chosen)[0], s.edits(order, chosen))
    out["singles"] = singles[:keep]
    return out


def _score_swaps(v):
    g, target = _W["g"], _W["target"]
    total = len(target)
    return v, [b for b in g.nodes if b >= 32 and b != v and score(g, {v: b, b: v}, target) == total]


def swap_search(g, target, candidates, jobs=None):
    """For each candidate value: the values whose number it can exchange with to give every target register."""
    jobs = jobs or default_jobs()
    if len(candidates) * len(g.nodes) < 3000:
        _init_moves(g, target)
        return dict(_score_swaps(v) for v in candidates)
    with ProcessPoolExecutor(jobs, initializer=_init_moves, initargs=(g, target)) as pool:
        return dict(pool.map(_score_swaps, candidates))


# --- band search (after Kero's tools/oracle/band_search.py, refs/Kero) -------------------------------------------
# allocate_object_registers (refs/mwcc-stuffed9/src/backend/CodeGen.c) numbers the virtual registers in bands: the
# parameters, the named locals (the locals list is built by prepending, so in reverse declaration order), the `@`
# and `$` objects (CSE temps, later webs, inlined parameters and locals: reverse creation order), the globals kept
# in a register; and code generation numbers its temporaries after them all, in emission order. The spill code of a
# later round numbers its temporaries after every earlier value. Every colouring of 243 explain reports (418 graphs)
# was ordered by kind like this, each kind one run. A source change that keeps each value's kind can only renumber
# a value within its band, so a renumbering that moves a value across a band means a value of another kind: a
# named local where the original has an expression, or the other way round (the creation order search's leads).
# The annealing search moves values freely; this one keeps each in its band. It samples orders of the search's
# values, first among their own numbers, then anywhere in their band, and replays each. When none gives every
# register, no reordering of values of the same kinds does (up to the sampling): another kind or another graph is
# needed. It then tries Kero's fallback, the wrong values each linked to the same few other values (one value live
# longer, or another value live beside them).

BAND_FIXED = ("param", "spill")


def bands(g, numbers, first_count=None):
    """[(kind, [vregs ascending])]: the maximal runs of one kind among the active nodes, in number order. Kinds:
    param, local (from numbers, register_numbers' list), temp (an @ or $ object), object (another named object: a
    global in a register), codegen (no object), spill (numbered from first_count, the first round's count, on)."""
    named = {v: k for k, c, v, _ in numbers if c == g.cls}
    out = []
    for v in sorted(x for x in g.nodes if x >= 32):
        name = g.nodes[v][0]
        if first_count is not None and v >= first_count:
            kind = "spill"
        elif v in named:
            kind = named[v]
        elif name.startswith(("@", "$")):
            kind = "temp"
        elif name == "-":
            kind = "codegen"
        else:
            kind = "object"
        if out and out[-1][0] == kind:
            out[-1][1].append(v)
        else:
            out.append((kind, [v]))
    return out


def band_renaming(members, seq):
    """old -> new for a band whose members (ascending) are put in the order seq."""
    return {old: new for old, new in zip(seq, members) if old != new}


def band_edits(members, seq):
    """The move edits that put a band's members (ascending) in the order seq, each placed next to a value already in
    its final place: those before the last value that stays, right to left, each just before the one after it in
    seq; then those after it, left to right, each just after the one before it."""
    moved = set(moves(members, seq))
    last = max((k for k, v in enumerate(seq) if v not in moved), default=None)
    if last is None:
        return []
    out = [("move", seq[k], "before", seq[k + 1]) for k in range(last - 1, -1, -1) if seq[k] in moved]
    out += [("move", seq[k], "after", seq[k - 1]) for k in range(last + 1, len(seq)) if seq[k] in moved]
    return out


def _seq(members, movers, places):
    """members with movers[i] at index places[i] and the others in their order in the gaps."""
    seq = [None] * len(members)
    for v, p in zip(movers, places):
        seq[p] = v
    rest = iter(v for v in members if v not in set(movers))
    return [x if x is not None else next(rest) for x in seq]


def _band_wrong(g, target, ren):
    """Registers wrong with the renumbering, or None if a value spills."""
    assign, _, _ = simulate(g, ren or None)
    if any(c is None for v, c in assign.items() if v in g.nodes):
        return None
    return sum(1 for v, want in target.items() if assign.get(v) != want)


def _init_band(g, target):
    _W["g"], _W["target"] = g, target


def _score_band_chunk(rens):
    g, target = _W["g"], _W["target"]
    return [_band_wrong(g, target, ren) for ren in rens]


def _score_all(g, target, rens, jobs):
    if len(rens) * len(g.nodes) < 200000:
        return [_band_wrong(g, target, r) for r in rens]
    size = max(1, math.ceil(len(rens) / (jobs * 4)))
    with ProcessPoolExecutor(jobs, initializer=_init_band, initargs=(g, target)) as pool:
        return [w for part in pool.map(_score_band_chunk, [rens[i:i + size] for i in range(0, len(rens), size)])
                for w in part]


def _band_realized(movable, seqs):
    """(renaming, [(members, seq)]) for per-band orders."""
    ren, out = {}, []
    for (_, members, _), seq in zip(movable, seqs):
        ren.update(band_renaming(members, seq))
        out.append((members, seq))
    return ren, out


def _band_ren(movable, seqs):
    return _band_realized(movable, seqs)[0]


def _band_put_back(members, seq, v):
    """seq with v back among the values that didn't move, before the first one after it in members."""
    moved = set(moves(members, seq))
    pos = {x: k for k, x in enumerate(members)}
    rest = [x for x in seq if x != v]
    at = next((k for k, x in enumerate(rest) if x not in moved and pos[x] > pos[v]), len(rest))
    return rest[:at] + [v] + rest[at:]


def _band_tighten(g, target, movable, seqs):
    """Put moved values back, one at a time, while every register stays right."""
    seqs = [list(s) for s in seqs]
    improved = True
    while improved:
        improved = False
        for b, ((_, members, _), seq) in enumerate(zip(movable, seqs)):
            for v in moves(members, seq):
                trial = list(seqs)
                trial[b] = _band_put_back(members, seq, v)
                if len(moves(members, trial[b])) < len(moves(members, seq)) and \
                        _band_wrong(g, target, _band_ren(movable, trial)) == 0:
                    seqs, improved = trial, True
                    break
            if improved:
                break
    return seqs


def _band_anneal(args):
    """One restart of the band annealing: each step moves one search value to another place in its band. Returns
    ({exact states as tuples of per-band tuples}, (best wrong, best state))."""
    g, target, movable, iterations, seed = args
    rng = random.Random(seed)
    seqs = [list(members) for _, members, _ in movable]
    weights = [len(m) for _, _, m in movable]

    def cost_of(seqs):
        w = _band_wrong(g, target, _band_ren(movable, seqs))
        if w is None:
            return None, None
        moved = sum(len(moves(members, s)) for (_, members, _), s in zip(movable, seqs))
        return w, w * 100 + moved

    wrong, cost = cost_of(seqs)
    best = (wrong, tuple(map(tuple, seqs)))
    exact = set()
    temperature = 60.0
    for _ in range(iterations):
        b = rng.choices(range(len(movable)), weights)[0]
        v = rng.choice(movable[b][2])
        seq = [x for x in seqs[b] if x != v]
        if rng.random() < 0.5:
            at = rng.randrange(len(seq) + 1)
        else:
            at = max(0, min(len(seq), seqs[b].index(v) + rng.randint(-4, 4)))
        seq.insert(at, v)
        trial = list(seqs)
        trial[b] = seq
        w, c = cost_of(trial)
        if w is None:
            continue
        if c <= cost or rng.random() < math.exp((cost - c) / temperature):
            seqs, wrong, cost = trial, w, c
            if w < best[0]:
                best = (w, tuple(map(tuple, seqs)))
            if w == 0 and len(exact) < 200:
                exact.add(tuple(map(tuple, seqs)))
        temperature = max(temperature * 0.999, 0.5)
    return exact, best


def band_search(g, target, band_list, nodes=None, samples=20000, seed=1, keep=5, link_max=3, link_cap=20000,
                jobs=None):
    """Renumberings of the search's values (search_nodes) that keep each in its band; the parameters and the spill
    temporaries keep their numbers. Two stages: "own", the values of each band permuted among their own numbers
    (Kero's search; every permutation when there are at most samples, else that many sampled), then, if none is
    exact, each value anywhere in its band: "band", every placement when there are at most samples, else "anneal",
    an annealing of the places (samples replays over parallel restarts; its solutions are tightened, moved values
    put back while every register stays right). Then, if none is exact, the link sets. Returns {"nodes", "base"
    (wrong now), "bands" [(kind, members, movers)], "stages" [(name, tried, space, best)], "exact" [(moved,
    displacement, edits)], "best" (wrong, edits) when none is exact, "links" [edits] that fix it}."""
    target = {v: c for v, c in target.items() if v in g.nodes}
    jobs = jobs or default_jobs()
    rng = random.Random(seed)
    fixed = {v for kind, members in band_list if kind in BAND_FIXED for v in members}
    nodes = [v for v in (nodes if nodes is not None else search_nodes(g, target)) if v not in fixed]
    base = _band_wrong(g, target, None)
    out = {"nodes": nodes, "base": base, "bands": [], "stages": [], "exact": [], "best": None, "links": []}
    if not base:
        return out
    node_set = set(nodes)
    movable = [(kind, members, [v for v in members if v in node_set]) for kind, members in band_list
               if kind not in BAND_FIXED]
    movable = [b for b in movable if b[2]]
    out["bands"] = movable

    def realize(choice):
        """choice: per band, the movers' places in it -> (renaming, [(members, seq)])"""
        ren, seqs = {}, []
        for (_, members, movers), places in zip(movable, choice):
            seq = _seq(members, movers, places)
            ren.update(band_renaming(members, seq))
            seqs.append((members, seq))
        return ren, seqs

    def stage(name, place_sets, space):
        """place_sets: per band, a function giving every choice of places (exhaustive) or one random choice."""
        if space <= samples:
            choices = list(itertools.product(*[list(p(None)) for p in place_sets]))
        else:
            seen = set()
            for _ in range(samples * 3):
                seen.add(tuple(tuple(p(rng)) for p in place_sets))
                if len(seen) >= samples:
                    break
            choices = list(seen)
        realized = [realize(c) for c in choices]
        scores = _score_all(g, target, [r for r, _ in realized], jobs)
        valid = [(w, r) for w, r in zip(scores, realized) if w is not None]
        best = min((w for w, _ in valid), default=None)
        out["stages"].append((name, len(choices), space, best))
        return valid

    def own(movers, members):
        idx = [members.index(v) for v in movers]
        return lambda r: (itertools.permutations(idx) if r is None else r.sample(idx, len(idx)))

    def anywhere(movers, members):
        return lambda r: (itertools.permutations(range(len(members)), len(movers)) if r is None
                          else r.sample(range(len(members)), len(movers)))

    space_own = math.prod(math.factorial(len(m)) for _, _, m in movable)
    space_band = math.prod(math.perm(len(b), len(m)) for _, b, m in movable)
    found = stage("own", [own(m, b) for _, b, m in movable], space_own)
    exact = [r for w, r in found if w == 0]
    if not exact and space_band <= samples:
        found += stage("band", [anywhere(m, b) for _, b, m in movable], space_band)
        exact = [r for w, r in found if w == 0]
    elif not exact:
        # Too many places to sample well: anneal each value's place in its band instead.
        restarts = max(1, min(jobs, 8))
        per = max(1, samples // restarts)
        args = [(g, target, movable, per, f"{seed}-{k}") for k in range(restarts)]
        if restarts == 1 or per * len(g.nodes) < 20000:
            parts = [_band_anneal(a) for a in args]
        else:
            with ProcessPoolExecutor(restarts) as pool:
                parts = list(pool.map(_band_anneal, args))
        best = None
        states = {}
        for ex, b in parts:
            for st in ex:
                states.setdefault(st, 0)
            if b[0] is not None and (best is None or b[0] < best[0]):
                best = b
        for st in states:
            seqs = [list(s) for s in st]
            seqs = _band_tighten(g, target, movable, seqs)
            exact.append(_band_realized(movable, seqs))
        if best is not None and not exact:
            found.append((best[0], _band_realized(movable, [list(s) for s in best[1]])))
        out["stages"].append(("anneal", per * restarts, space_band, 0 if exact else (best[0] if best else None)))

    def size(seqs):
        moved = sum(len(moves(members, seq)) for members, seq in seqs)
        return moved, sum(kendall(seq, members) for members, seq in seqs)

    def edits_of(seqs):
        return [e for members, seq in seqs for e in band_edits(members, seq)]

    if exact:
        unique = {tuple(sorted(ren.items())): seqs for ren, seqs in exact}
        ranked = sorted(((*size(seqs), edits_of(seqs)) for seqs in unique.values()), key=lambda x: (x[0], x[1]))
        out["exact"] = ranked[:keep]
        return out
    if found:
        w, (ren, seqs) = min(found, key=lambda wr: (wr[0], size(wr[1][1])))
        out["best"] = (w, edits_of(seqs))

    base_assign, _, _ = simulate(g)
    wrong = [v for v, want in target.items() if base_assign.get(v) != want]
    partners = [v for v in nodes if v not in wrong]
    cands = []
    for k in range(1, min(link_max, len(partners)) + 1):
        for sub in itertools.combinations(partners, k):
            cands.append([("link", w, o) for w in wrong for o in sub])
            if len(cands) >= link_cap:
                break
    if len(cands) * len(g.nodes) < 200000:
        results = [wrong_with(g, target, c) for c in cands]
    else:
        size = max(1, math.ceil(len(cands) / (jobs * 4)))
        with ProcessPoolExecutor(jobs, initializer=_init_band, initargs=(g, target)) as pool:
            results = [w for part in pool.map(_score_link_chunk, [cands[i:i + size]
                                                                   for i in range(0, len(cands), size)])
                       for w in part]
    out["links"] = sorted((c for c, r in zip(cands, results) if r is not None and not r), key=len)[:keep]
    return out


def _score_link_chunk(cands):
    g, target = _W["g"], _W["target"]
    return [wrong_with(g, target, c) for c in cands]
