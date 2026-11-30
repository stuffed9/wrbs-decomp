"""Replays MWCC's register colouring from an mwcc_explain report, and searches declaration orders of the named locals.

Used by mwcc_explain.py; not a command of its own.

Why this works: the compiler numbers parameters first, then the named locals in reverse declaration order, then
its temporaries. Reordering the declarations of a function's register locals only renumbers those locals among
the numbers they already hold: the interference graph, the spill costs and the temporaries stay the same. And the
colouring depends on the numbers only through Coloring_SimplifyGraph's scan order and its spill-candidate tie-break.
So replaying Coloring_SimplifyGraph and Coloring_SelectColors (refs/mwcc-stuffed9/src/backend/Coloring.c) on the
dumped graph with the locals renumbered predicts the registers of any declaration order, without compiling.

The prediction holds when the class needs one colouring round (no spill code was inserted), and as long as
nothing before colouring depends on the order of the locals (check the result by compiling it).

The graph edits (a value dropped, a degree or an edge changed, values renumbered), force and the single edit search
are ported from mwcc-tools' trace.replay, trace.force and the first step of trace.search (refs/mwcc-tools,
crates/mwcc-trace/src/colouring.rs and colouring/search.rs), whose oracle has no GC/1.2.5. Unlike a declaration
order, an edit is a hypothesis about the graph, not a prediction about a source.
"""
import itertools
import math
import os
import re
from concurrent.futures import ProcessPoolExecutor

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

def _increasing_kept(order):
    """The values of order that stay when it is renumbered: a longest run whose numbers increase."""
    best = []
    for k, v in enumerate(order):
        run = max((best[j] for j in range(k) if order[j] < v), key=len, default=[])
        best.append(run + [k])
    return {order[k] for k in max(best, key=len, default=[])}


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
    jobs = jobs or min(24, os.cpu_count() or 4)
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
    jobs = jobs or min(24, os.cpu_count() or 4)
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
    """Colour in the replayed colouring order, with the claimers (the first node in that order to hold each
    callee-saved register of the target) put in their places ordered by that register, highest first: select
    claims from r31 down in colouring order. Returns (exact, [vregs still wrong], {vreg: register}). Exact: the graph
    can give the target, only the colouring order is wrong, so a renumbering (or a degree, which decides the
    passes) is what to look for; otherwise the graph itself probably differs.

    mwcc-tools' force reorders every node with a callee-saved target; that also moves the later nodes that only take
    an already claimed register as the lowest free one, which then lose it: on the compiler's own colours it was not
    exact in 16 of 209 colourings (six units), and with only the claimers moved it is in all."""
    n, back, deg, nbrs, cost, active, phys = _state(g)
    _, order, _ = simulate(g)
    first = {}
    for v in order:
        if target.get(v, -1) >= FLOOR:
            first.setdefault(target[v], v)
    claimers = set(first.values())
    ranked = iter(sorted(claimers, key=lambda v: -target[v]))
    forced = [next(ranked) if v in claimers else v for v in order]
    assign = _select(g, n, nbrs, phys, forced)
    wrong = [v for v, want in target.items() if v in g.nodes and assign.get(v) != want]
    spilled = any(c is None for c in assign.values())
    return not wrong and not spilled, wrong, assign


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
    jobs = jobs or min(24, os.cpu_count() or 4)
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


def _score_swaps(v):
    g, target = _W["g"], _W["target"]
    total = len(target)
    return v, [b for b in g.nodes if b >= 32 and b != v and score(g, {v: b, b: v}, target) == total]


def swap_search(g, target, candidates, jobs=None):
    """For each candidate value: the values whose number it can exchange with to give every target register."""
    jobs = jobs or min(24, os.cpu_count() or 4)
    if len(candidates) * len(g.nodes) < 3000:
        _init_moves(g, target)
        return dict(_score_swaps(v) for v in candidates)
    with ProcessPoolExecutor(jobs, initializer=_init_moves, initargs=(g, target)) as pool:
        return dict(pool.map(_score_swaps, candidates))
