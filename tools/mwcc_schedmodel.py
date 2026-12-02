#!/usr/bin/env python3
"""A replay of MWCC GC/1.2.5's instruction scheduler (Scheduler.c and MachineSimulation603.c in refs/mwcc), on the
scheduling log of the explain compiler (the SCHEDULE sections of its report, see Scheduler.c in refs/mwcc-stuffed9).

The log gives, for each block that the scheduler orders, its instructions in the order the scheduler gets them, with
their operands, flags and machine model entries, the dependence graph that the compiler built, and the order it issued
them in. This module rebuilds the graph from the operands (build_graph, a port of build_sched_dependencies) and
replays the scheduler on it (schedule, a port of schedule_block and select_ready_coloring_node with the 603 model,
which -proc gekko selects), for any input order of the instructions: what the scheduler would do if the source
generated them in another order. check() compares both with the log, so that a tool trusts the replay only where it
reproduces the compiler.

No command line: mwcc_sched.py uses it.
"""
import re

# PCodeInstruction flags (PCode.h)
F_BRANCH = 0x4
F_READ = 0x8
F_WRITE = 0x10
F_PTROP = 0x40
F_SIDE = 0x420          # fSideEffects | 0x20: the scheduler keeps everything on its side
F_VOLATILE = 0x20000
PC_FDIV, PC_FDIVS = 168, 169

HEAD = re.compile(r"SCHEDULE (before|after) colouring B(\d+)$")
NODE = re.compile(r"N (\d+) ([0-9A-F]{8}) op=(\d+) lat=(\d+) unit=(\d+) st=(-?\d+),(-?\d+),(-?\d+),(-?\d+) rank=(\d+) "
                  r"fl=([0-9A-F]+) late=(\d+) h=(\d+) lc=(\d+) ln=(-?\d+) ops=(\S+) succ=(\S+)$")


class Node:
    __slots__ = ("i", "ptr", "op", "lat", "unit", "st", "rank", "fl", "late", "h", "lc", "line", "ops", "succ",
                 "text")

    def __repr__(self):
        return f"N{self.i}<{self.text}>"


class Block:
    """One SCHEDULE section: the pass ('before' or 'after' colouring), the block number, the machine, the nodes in
    input order and the picks [(node, cycle)] in issue order."""

    def __init__(self, title, body):
        m = HEAD.match(title)
        self.pass_, self.index = m.group(1), int(m.group(2))
        self.virtual = self.pass_ == "before"
        self.nodes, self.picks = [], []
        self.machine, self.count, self.maxheight = None, 2, 0
        for line in body.splitlines():
            if line.startswith("machine "):
                f = line.split()
                self.machine, self.count, self.maxheight = f[1], int(f[3]), int(f[7])
            elif line.startswith("N "):
                m = NODE.match(line)
                if not m:
                    raise ValueError(f"bad node line: {line}")
                n = Node()
                n.i, n.ptr, n.op, n.lat, n.unit = int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4)), \
                    int(m.group(5))
                n.st = tuple(int(m.group(k)) for k in range(6, 10))
                n.rank, n.fl, n.late = int(m.group(10)), int(m.group(11), 16), int(m.group(12))
                n.h, n.lc, n.line = int(m.group(13)), int(m.group(14)), int(m.group(15))
                n.ops = parse_ops(m.group(16))
                n.succ = [] if m.group(17) == "-" else [tuple(int(x) for x in s.split(":"))
                                                        for s in m.group(17).split(",")]
                n.text = n.ptr
                self.nodes.append(n)
            elif line.startswith("S "):
                _, i, c = line.split()
                self.picks.append((int(i), int(c)))
        self.by_ptr = {n.ptr: n.i for n in self.nodes}

    @property
    def name(self):
        return f"B{self.index} ({self.pass_} colouring)"


def parse_ops(text):
    """[('r', cls, reg, flags)] for registers, [('m'|'i', object or None, may_alias)] for memory and immediates."""
    out = []
    if text == "-":
        return out
    for tok in text.split(","):
        if tok == "m-":
            out.append(("m", None, False))
        elif tok[0] in "mi":
            obj, a = tok[1:].split(":")
            out.append((tok[0], obj, a == "1"))
        else:
            reg, f = tok[1:].split(":")
            out.append(("r", tok[0], int(reg), int(f)))
    return out


LISTED = re.compile(r"    ([0-9A-F]{8})  (\S+)\s*(.*)$")


def copy_block(block):
    """A copy of BLOCK whose nodes can be changed (their operands) without changing BLOCK's."""
    import copy
    nb = copy.copy(block)
    nb.nodes = []
    for n in block.nodes:
        m = Node()
        for f in Node.__slots__:
            setattr(m, f, getattr(n, f))
        nb.nodes.append(m)
    return nb


def blocks(sections):
    """The SCHEDULE sections of a report, each node's text taken from the PCODE listing before it."""
    out = []
    text = {}
    for title, body in sections:
        if title.startswith("PCODE"):
            text = {}
            for line in body.splitlines():
                m = LISTED.match(line)
                if m:
                    ops = m.group(3).split(";")[0].strip()
                    text[m.group(1)] = f"{m.group(2).lower()} {ops}".strip()
        elif HEAD.match(title):
            b = Block(title, body)
            for n in b.nodes:
                n.text = text.get(n.ptr, n.ptr)
            out.append(b)
    return out


class Graph:
    """The dependence graph of a block for one input order: succ[i] = {j: cycles}, pred count, height, latest."""
    __slots__ = ("order", "succ", "npred", "height", "latest", "maxheight", "why")


def build_graph(block, order=None, why=False):
    """build_sched_dependencies for every node, walking ORDER (node numbers in input order, default the logged one)
    backwards as schedule_block does. With WHY, graph.why[(i, j)] says what made each edge."""
    nodes = block.nodes
    n = len(nodes)
    order = list(range(n)) if order is None else list(order)
    succ = [dict() for _ in range(n)]
    npred = [0] * n
    height = [nodes[i].lat for i in range(n)]
    reasons = {} if why else None
    defs, uses = {}, {}
    reads, writes = [], []      # (node, object or None) in the order added
    entries = []                # side-effect nodes
    branch = None
    maxh = 0
    later = []                  # nodes after the current one in input order (most recent first is not needed)

    def add(owner, dep, latency, reason):
        if owner == dep:
            return
        s = succ[owner]
        v = nodes[owner].lat if latency else 0
        if dep in s:
            if s[dep] == 0 and latency and nodes[owner].lat:
                s[dep] = v
                if height[dep] + v > height[owner]:
                    height[owner] = height[dep] + v
                if why:
                    reasons[(owner, dep)] = reason
            return
        s[dep] = v
        npred[dep] += 1
        if height[dep] + v > height[owner]:
            height[owner] = height[dep] + v
        if why:
            reasons[(owner, dep)] = reason

    for pos in range(n - 1, -1, -1):
        i = order[pos]
        node = nodes[i]
        fl = node.fl
        for op in node.ops:
            if op[0] == "r":
                _, cls, reg, f = op
                if cls == "g" and (reg == 2 or reg == 13 or (reg == 0 and f & 3 == 0)):
                    continue
                key = (cls, reg)
                lat_war = cls in "sc"   # omitRegisterAntiDependencyLatency spares only GPRs, FPRs and VRs
                d = defs.setdefault(key, [])
                if f & 2:
                    u = uses.setdefault(key, [])
                    for e in reversed(u):
                        add(i, e, True, ("reads", key))
                    for e in reversed(d):
                        add(i, e, lat_war, ("writes", key))
                    d.append(i)
                else:
                    for e in reversed(d):
                        add(i, e, lat_war, ("writes", key))
                    uses.setdefault(key, []).append(i)
            else:
                kind, obj, alias = op
                if kind == "i" and obj is None:
                    continue
                if not fl & (F_READ | F_WRITE):
                    continue
                write = fl & F_WRITE
                if fl & F_VOLATILE:
                    for e, eobj, ealias in reversed(reads):
                        if nodes[e].fl & F_VOLATILE or (write and (eobj == obj or (eobj is None and alias))):
                            add(i, e, True, ("memory", obj))
                    for e, eobj, ealias in reversed(writes):
                        if nodes[e].fl & F_VOLATILE or eobj == obj or (eobj is None and alias):
                            add(i, e, True, ("memory", obj))
                else:
                    lists = (reads, writes) if write else (writes,)
                    for lst in lists:
                        for e, eobj, ealias in reversed(lst):
                            if eobj == obj or (eobj is None and alias):
                                add(i, e, True, ("memory", obj))
                (writes if write else reads).append((i, obj, alias))
        if fl & F_PTROP:
            write = fl & F_WRITE
            lists = (reads, writes) if write else (writes,)
            for lst in lists:
                for e, eobj, ealias in reversed(lst):
                    if eobj is None or ealias:
                        add(i, e, True, ("pointer", None))
            (writes if write else reads).append((i, None, False))
        if fl & F_SIDE or node.late:
            for p in later:
                add(i, p, False, ("barrier", None))
            entries.append(i)
        for e in reversed(entries):
            if e != i:
                add(i, e, False, ("barrier", None))
        if not succ[i] and branch is not None:
            add(i, branch, False, ("branch", None))
        if fl & F_BRANCH:
            branch = i
        if height[i] > maxh:
            maxh = height[i]
        later.append(i)
    g = Graph()
    g.order, g.succ, g.npred, g.height, g.maxheight = order, succ, npred, height, maxh
    g.latest = [maxh - h for h in height]
    g.why = reasons
    return g


class Machine603:
    """MachineSimulation603.c: eight pipeline stages and a five-entry completion queue."""
    __slots__ = ("instr", "rem", "free", "pending", "retire", "entry", "cq", "done")

    def __init__(self):
        self.instr = [None] * 8
        self.rem = [0] * 8
        self.free = 5
        self.pending = 0
        self.retire = 0
        self.entry = 0
        self.cq = [None] * 5
        self.done = [0] * 5

    def check(self, node):
        if self.free == 0:
            return False
        if self.instr[node.unit] is not None:
            return False
        if node.fl & F_WRITE:
            p = self.instr[3]
            if p is not None and p.fl & F_WRITE:
                return False
        return True

    def issue(self, node):
        self.pending += 1
        self.free -= 1
        self.cq[self.entry] = node
        self.done[self.entry] = 0
        self.entry = (self.entry + 1) % 5
        self.instr[node.unit] = node
        self.rem[node.unit] = node.st[0]

    def _complete(self, node):
        for k in range(5):
            if self.cq[k] is node:
                self.done[k] = 1
                return
        raise RuntimeError("completion of an instruction not in the queue")   # the C writes past the array

    def advance(self):
        instr, rem = self.instr, self.rem
        for k in range(8):
            if instr[k] is not None and rem[k] != 0:
                rem[k] -= 1
        for _ in range(2):
            if self.pending and self.done[self.retire]:
                self.cq[self.retire] = None
                self.pending -= 1
                self.free += 1
                self.retire = (self.retire + 1) % 5
            else:
                break
        for k in (1, 3, 6, 7, 0):
            if instr[k] is not None and rem[k] == 0:
                self._complete(instr[k])
                instr[k] = None
        o = instr[4]
        if o is not None and rem[4] == 0 and o.op in (PC_FDIV, PC_FDIVS):
            self._complete(o)
            instr[4] = None
        for src, dst, stage in ((5, 6, 2), (4, 5, 1), (2, 3, 1)):
            o = instr[src]
            if o is not None and rem[src] == 0 and instr[dst] is None:
                instr[dst] = o
                rem[dst] = o.st[stage]
                instr[src] = None


def better(block, g, best, cand, cycle, flag):
    """select_ready_coloring_node's comparison: (True if CAND replaces BEST, the test that decided). FLAG is the count
    of unscheduled predecessors of each node."""
    nodes = block.nodes
    lb, lc = g.latest[best], g.latest[cand]
    if lb > cycle or lc <= cycle:
        if not (lb > cycle and lc <= cycle):
            cb = sum(1 for j in g.succ[best] if flag[j] == 1)
            cc = sum(1 for j in g.succ[cand] if flag[j] == 1)
            if cb > cc:
                return False, "dependents"
            if cb < cc:
                return True, "dependents"
            if g.height[best] > g.height[cand]:
                return False, "height"
            if g.height[best] < g.height[cand]:
                return True, "height"
            if block.virtual:
                rb, rc = nodes[best].rank, nodes[cand].rank
                if rb < rc:
                    return False, "rank"
                if rb > rc:
                    return True, "rank"
            return False, "order"
        return True, "critical"
    return False, "critical"


class Run:
    """A replay of schedule_block. picks = [(node, cycle)]. With TRACE, states[k] is the scheduler's state just before
    pick k: (cycle, flag copy, earliest copy, machine-check results per ready node)."""

    def __init__(self, block, g, force=None, trace=False, stop=None):
        self.block, self.g = block, g
        nodes = block.nodes
        n = len(nodes)
        flag = list(g.npred)
        earliest = [0] * n
        pos = {node_i: k for k, node_i in enumerate(g.order)}
        remaining = sorted(range(n), key=lambda i: pos[i])    # input order
        m = Machine603()
        picks = []
        states = [] if trace else None
        cycle = 0
        succ, latest, height = g.succ, g.latest, g.height
        virtual = block.virtual
        while remaining:
            slot = 0
            while slot < block.count:
                if not remaining:
                    break
                best = None
                for i in remaining:
                    if flag[i] == 0 and earliest[i] <= cycle and m.check(nodes[i]):
                        if best is None:
                            best = i
                            continue
                        lb, lc = latest[best], latest[i]
                        if lb > cycle or lc <= cycle:
                            if not (lb > cycle and lc <= cycle):
                                cb = 0
                                for j in succ[best]:
                                    if flag[j] == 1:
                                        cb += 1
                                cc = 0
                                for j in succ[i]:
                                    if flag[j] == 1:
                                        cc += 1
                                if cb > cc:
                                    continue
                                if cb < cc:
                                    best = i
                                    continue
                                hb, hc = height[best], height[i]
                                if hb > hc:
                                    continue
                                if hb < hc:
                                    best = i
                                    continue
                                if virtual and nodes[best].rank > nodes[i].rank:
                                    best = i
                            else:
                                best = i
                if best is None:
                    break
                if trace:
                    states.append((cycle, list(flag), list(earliest),
                                   {i: m.check(nodes[i]) for i in remaining if flag[i] == 0}))
                if force is not None:
                    f = force(len(picks), best, cycle, flag, earliest, m, remaining)
                    if f is not None:
                        best = f
                if stop is not None and stop(len(picks), best):
                    self.picks, self.states, self.stopped = picks, states, True
                    return
                for j, v in succ[best].items():
                    flag[j] -= 1
                    if earliest[j] < v + cycle:
                        earliest[j] = v + cycle
                picks.append((best, cycle))
                m.issue(nodes[best])
                remaining.remove(best)
                slot += 1
            m.advance()
            cycle += 1
            if cycle > 100000:
                raise RuntimeError("the replay doesn't end")
        self.picks, self.states, self.stopped = picks, states, False


def check(block):
    """Compares the rebuilt graph and the replayed schedule with the log. Returns a list of problems (empty: the model
    reproduces the compiler on this block)."""
    problems = []
    g = build_graph(block)
    for node in block.nodes:
        logged = dict(node.succ)
        if logged != g.succ[node.i]:
            extra = {j: v for j, v in g.succ[node.i].items() if logged.get(j) != v}
            missing = {j: v for j, v in logged.items() if g.succ[node.i].get(j) != v}
            problems.append(f"edges of N{node.i} ({node.text}): model has {extra}, compiler {missing}")
        if g.height[node.i] != node.h:
            problems.append(f"height of N{node.i}: model {g.height[node.i]}, compiler {node.h}")
        if g.latest[node.i] != node.lc:
            problems.append(f"latest cycle of N{node.i}: model {g.latest[node.i]}, compiler {node.lc}")
        if len(problems) > 8:
            return problems
    if block.machine != "603":
        problems.append(f"machine model {block.machine}: the replay knows only the 603's")
        return problems
    if problems:
        return problems
    r = Run(block, g)
    if r.picks != block.picks:
        k = next((k for k, (a, b) in enumerate(zip(r.picks, block.picks)) if a != b), min(len(r.picks),
                                                                                          len(block.picks)))
        problems.append(f"schedule differs at pick {k}: model {r.picks[k:k + 3]}, compiler {block.picks[k:k + 3]}")
    return problems
