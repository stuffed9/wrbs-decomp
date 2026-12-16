#!/usr/bin/env python3
"""Explain a scheduling difference: why MWCC issued one function's instructions in another order than the original,
and which statement orders of the source would give the original's.

Compiles the unit with the explain compiler (../refs/mwcc-stuffed9, see mwcc_explain.py), whose report logs every
block that the scheduler orders: the instructions in the order the scheduler gets them (the order the statements
generated them in), their operands, the dependence graph and the order it issued them in. mwcc_schedmodel.py rebuilds
the graph and replays the scheduler; first it checks that the replay reproduces the compiler on every block of the
function (it says so and gives no advice for a block where it doesn't).

For every final block whose instructions are the original's in another order (registers, symbols and r1 offsets
masked), the output gives, in this order:

1. The VERDICT, one per block of the first run in it: the answer, from the search below.
   - FIXABLE by a statement order, in the model: the order named gives the original's order (every instruction in its
     place), and with predicted registers the original's registers.
   - PARTLY: the best order takes the block closer, not all the way.
   - NOT FIXABLE by a statement order of this block, in the model: no order tried beats the current one.
   - CAN'T TELL, and why, with no order proposed: the block's statements aren't one straight run of the source in
     its order (code hoisted out of loops, an unrolled loop, statements of different branches or loops, code the IR
     moved), the model can't follow the original's order and no order tried gives it, only the registers differ and
     they can't be predicted, or the block holds one statement.
   "In the model" makes it a candidate: --compile K gives the real counts.
2. The search: it moves whole statements (the instructions of one source line) and keeps every dependence between
   them (a value or memory that one writes and another reads, a value that one computes and others reuse, a load
   and a store through pointers that may alias: the model doesn't see what such a move changes in the IR). For each
   order it replays the first run, renumbers the temporaries as code generation would (ColourEvaluator), rebuilds
   the interference graph (Interference), replays the colouring (mwcc_colouring.simulate) and then the second run on
   the predicted registers, and scores the block's order (wrong lines with registers masked) and registers against
   the original's. The best orders follow, and why the first wins.
3. The detail: the scheduler's picks where ours parts from the original, explaining the verdict.
   - The second run (after colouring), replayed with the original's registers on our first run's order, against the
     original's order; when that gives the original's order, the difference is in the registers.
   - The first run (before colouring), against a PROXY when the block is scheduled again: the original's first-run
     order isn't known, so the target is its final order, one order that the second run would keep. A PRIORITY or
     NOT READY there says only that the first run can't give the proxy, not that no statement order helps.
   Each pick is one of:
   - TIE: the two instructions are equal in everything the scheduler compares (dependents, height, opcode rank), so
     the one generated first wins.
   - PRIORITY: the scheduler prefers ours by a test that the input order doesn't decide: more dependents for which it
     is the last input, a greater height (a longer chain of latencies to the end of the block), the critical path, or
     (before colouring) a lower opcode rank; the explanation gives the two chains.
   - NOT READY: the original's instruction can't issue yet in our graph: it waits for an input (a dependence the
     original doesn't have, with what made it: a register, a memory access that may alias, a barrier), for a
     latency, or for a busy unit.

The scheduler runs twice: before register colouring, on the blocks without the entry or exit code, and after it, on
those again when a later pass changed them (the peephole, spill code) and on the others; the second run starts from
the order of the first, and real registers add dependences (a register written after an earlier read of it).

usage: mwcc_sched.py <unit> <function> [--src FILE] [--block N] [--search N] [--compile K] [--no-search] [--picks N]
                     [--check] [--verify K] [--orig-input]
       mwcc_sched.py <unit> <function> --against-version V --src FILE [any of the options above]
  --src FILE    a copy of the unit's source to read instead (a scratch version; its includes still resolve)
  --against-version V  explain the order against the function's copy in another build (GWRJ01, GWRP01, WR0925KUS)
                instead of the US asm; --src FILE is then the function as that build had it, spliced into
                src/<unit>.c as mwcc_explain.py --against-version does. Both sides are objdump text with
                version_diff.py's masks (offsets, branch targets, the sda21 base register), and --compile scores
                the orders against that copy
  --block N     only block N (as the output numbers them, B<N>), also when its order is already the original's:
                where only registers differ, the search then scores statement orders by the registers they give
  --picks N     explain up to N differing picks per block (default 6)
  --search N    the most statement orders to try per block (default 5000; above it a local search
                from the current order, moving one statement at a time)
  --no-search   explain only
  --compile K   compile the best K statement orders of each block that has some (in build/GWRE01/sched/), with the
                wrong line counts (symbols masked / registers and stack offsets masked too) against the source as it is
  --check       only the fidelity check: replay every scheduled block, rebuild and colour every interference
                graph, and report the ones that disagree (exit 1 if any)
  --verify K    compile K random statement orders of each block searched with registers, with the explain
                compiler, and check that the model predicts the compiler's block (instructions and registers)
  --orig-input  replay the second run on the original's final order as its input, instead of our first run's:
                when the replay then follows the original except where a later instruction must depend on one
                that ours doesn't have in the block, the original cut its blocks elsewhere (see scheduling.md)
  -j N          parallel compiles for --compile (default 8)
Run from wrbs-decomp. It runs the explain compiler of mwcc_explain.py (build/tools/mwcc_explain), which must have the
scheduler log (refs/mwcc-stuffed9 from 96723fc on): if it is older, run `tools/mwcc_explain.py --build`.
"""
import bisect
import collections
import difflib
import itertools
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mwcc_explain as mx  # noqa: E402
import mwcc_schedmodel as sm  # noqa: E402
from func_diff import BUILD, mask as mask_symbols, read_function, wrong_lines  # noqa: E402

OUT = os.path.join(BUILD, "sched")
TESTS = {"critical": "it is on the critical path (its latest start cycle is reached)",
         "dependents": "it is the last input of more dependent instructions",
         "height": "it is higher in the dependence graph (a longer chain of latencies to the block's end)",
         "rank": "its opcode ranks lower (before colouring, a copy before an add before a load...)",
         "order": "TIE: it was generated first"}


# ---------------------------------------------------------------- compiling and reading

def compile_explain(unit, fn, src=None, tag="explain", version=None):
    """Compiles with the explain compiler; returns (report sections, our asm lines, rule, src, cflags).
    With VERSION, SRC is the function as that build had it, spliced into the unit, and our lines are
    version_diff.py's word_lines."""
    rule, src0, cflags = mx.ninja_statement(unit)
    if version:
        src, cflags = mx.against_source(unit, fn, src0, cflags, src, version)
        tag += "." + version
    elif src and os.path.abspath(src) != os.path.abspath(src0):
        cflags += " -i " + (os.path.dirname(src0) or ".")   # the unit's own includes, from a copy
    src = src or src0
    os.makedirs(OUT, exist_ok=True)
    report = os.path.abspath(os.path.join(OUT, f"{unit.replace('/', '_')}.{fn}.{tag}.txt"))
    if os.path.exists(report):
        os.remove(report)
    env = dict(os.environ, MWCC_EXPLAIN=fn, MWCC_EXPLAIN_OUT=report, MWCC_EXPLAIN_IR="0")
    obj = mx.compile_unit(mx.EXE, rule, src, cflags, os.path.abspath(os.path.join(OUT, tag)), env)
    if version:
        import version_diff as vd
        return mx.read_report(report, fn), vd.object_lines(obj, fn), (rule, src, cflags), report
    return mx.read_report(report, fn), mx.disasm(obj, fn), (rule, src, cflags), report


def original_lines(unit, fn, version=None):
    """The original's lines of fn: the US asm, or with VERSION its copy in that build as word_lines."""
    if version:
        import version_diff as vd
        return vd.word_lines(vd.copy_of(fn, version)[1])
    return read_function(os.path.join(BUILD, "asm", unit + ".s"), fn)


def final_blocks(body):
    """[(block number, [instruction ids])] of a PCODE listing, in layout order."""
    out = []
    for line in body.splitlines():
        b = re.match(r"B(\d+): ", line)
        if b:
            out.append((int(b.group(1)), []))
            continue
        m = re.match(r"    ([0-9A-F]{8})  ", line)
        if m and out:
            out[-1][1].append(m.group(1))
    return out


REGTOK = re.compile(r"(?<![\w@\"])(r\d+|f\d+|cr\d)\b")
COMMUTATIVE = {"fadds", "fadd", "fmuls", "fmul", "add", "addc", "adde", "mullw", "mulhw", "mulhwu", "and", "or",
               "xor", "nand", "nor", "eqv"}


def defs_uses(line):
    """(registers written, registers read) of an asm line, for the dataflow pairing."""
    mnem, _, ops = line.partition(" ")
    toks = []
    for m in REGTOK.finditer(ops):
        inside = ops[:m.start()].endswith("(")
        if m.group(1) == "r0" and inside:
            continue   # a literal 0 base
        toks.append(m.group(1))
    if not toks:
        return [], []
    base = mnem.rstrip(".")
    if base.startswith("st"):
        d = [toks[-1]] if base.endswith("u") or base.endswith("ux") else []
        return d, toks
    if base.startswith(("cmp", "fcmp")) or base.startswith("b") or base.startswith("mt"):
        return ([toks[0]] if toks[0].startswith("cr") else []), [t for t in toks if not t.startswith("cr")]
    d = [toks[0]]
    if base.startswith("l") and base.endswith(("u", "ux")):   # update forms write the base too
        d.append(toks[-1])
    if mnem.endswith("."):
        d.append("cr0")
    return d, toks[1:]


def dataflow_labels(lines, rounds=4):
    """A label per instruction that says what it computes: its masked text, refined by the labels of the instructions
    that produce its inputs and of those that read its result (Weisfeiler-Lehman), so that instructions that look
    alike with registers masked (two fmuls, two loads at one offset of different pointers) are told apart by where
    their operands come from and where their results go. Two blocks that compute the same values get the same
    labels whatever the order and the registers."""
    n = len(lines)
    last = {}
    inputs = [[] for _ in range(n)]
    consumers = [[] for _ in range(n)]
    for i, l in enumerate(lines):
        d, u = defs_uses(l)
        for k, r in enumerate(u):
            p = last.get(r)
            inputs[i].append(("in", r[0]) if p is None else p)
            if p is not None:
                consumers[p].append((i, k))
        for r in d:
            last[r] = i
    label = [mx.mask_frame(l) for l in lines]
    comm = [lines[i].split()[0].rstrip(".") in COMMUTATIVE for i in range(n)]
    for _ in range(rounds):
        new = []
        for i in range(n):
            ins = tuple(x if isinstance(x, tuple) else label[x] for x in inputs[i])
            if comm[i]:
                ins = tuple(sorted(ins, key=repr))
            outs = tuple(sorted((label[c], 0 if comm[c] else k) for c, k in consumers[i]))
            new.append(hash((label[i], ins, outs)))
        label = new
    return label, inputs


def operand_swaps(ours, orig, pairs):
    """Our instructions whose two operands come from the original's in the other order (`a * b` where the original
    has `b * a`): a source difference, not a scheduling one. [(our index, original index)]."""
    _, iu = dataflow_labels(ours, 0)
    _, io = dataflow_labels(orig, 0)
    out = []
    for k, j in pairs.items():
        a, b = iu[k], io[j]
        if len(a) == 2 and len(b) == 2 and ours[k].split()[0] in COMMUTATIVE:
            pa = [pairs.get(x) if isinstance(x, int) else x for x in a]
            if pa != b and pa[::-1] == b and pa[0] != pa[1]:
                out.append((k, j))
    return out


def pair_lines(ours, orig):
    """{our index: original index} pairing two blocks' instructions by dataflow_labels, then by masked text, in
    order."""
    lu, lo = dataflow_labels(ours)[0], dataflow_labels(orig)[0]
    out = {}
    for la, lb in ((lu, lo), ([mx.mask_frame(l) for l in ours], [mx.mask_frame(l) for l in orig])):
        slots = collections.defaultdict(collections.deque)
        for k, x in enumerate(lb):
            if k not in out.values():
                slots[x].append(k)
        for k, x in enumerate(la):
            if k not in out and slots[x]:
                out[k] = slots[x].popleft()
    return out


def pair_with_original(ours_i, orig_i, final, layout):
    """Pairs our emitted instructions with the original's, block by block.

    The scheduler never moves an instruction out of its block, so the original's instructions for one of our final
    blocks are a window of the same length; it is found next to where a global alignment puts the block, as the
    window with the most instructions in common (registers, symbols and r1 offsets masked). Returns ({id: original
    index}, [(block number, our first index, our end, status, original start)]), status 'same' (same order),
    'reordered' (same instructions) or 'differs' (other instructions: not only scheduling; paired where they agree)."""
    key = mx.mask_frame
    ko = [key(l) for l in orig_i]
    ku = [key(l) for l in ours_i]
    smr = difflib.SequenceMatcher(None, ko, ku, autojunk=False)
    to_orig = {}
    for tag, a, b, c, d in smr.get_opcodes():
        if tag == "equal":
            for k in range(b - a):
                to_orig[c + k] = a + k
    pos = {iid: k for k, (iid, _, _) in enumerate(final)}
    paired, status = {}, []
    for bn, ids in layout:
        ks = sorted(pos[i] for i in ids if i in pos)
        if not ks:
            continue
        a, b = ks[0], ks[-1] + 1
        n = b - a
        guess = next((to_orig[k] - (k - a) for k in range(a, b) if k in to_orig), None)
        if guess is None:
            prev = [k for k in to_orig if k < a]
            guess = to_orig[max(prev)] + (a - max(prev)) if prev else a
        want = collections.Counter(ku[a:b])
        best = None
        for s in sorted(range(-12, 13), key=abs):
            lo = guess + s
            if lo < 0 or lo + n > len(ko):
                continue
            common = sum((collections.Counter(ko[lo:lo + n]) & want).values())
            if best is None or common > best[0]:
                best = (common, lo)
            if common == n:
                break
        if best is None:
            status.append((bn, a, b, "differs", None))
            continue
        common, lo = best
        for k, j in pair_lines(ours_i[a:b], orig_i[lo:lo + n]).items():
            paired[final[a + k][0]] = lo + j
        if common < n:
            st = "differs"
        elif all(paired.get(final[k][0]) == lo + (k - a) for k in range(a, b)):
            st = "same"
        else:
            st = "reordered"
        status.append((bn, a, b, st, lo))
    return paired, status


def with_original_registers(blk, ours_line, orig_line):
    """A copy of BLK (scheduled after colouring) with each instruction's registers replaced by the original's, for
    the instructions that OURS_LINE and ORIG_LINE ({id: asm line}) give: the registers of each class in operand order
    (an operand that the asm doesn't show, like cr0 of a cmpwi or an implicit one, keeps ours). The second run builds
    its graph from real registers, and an instruction keeps its order relative to every instruction it shares a
    register or memory with, so this graph is the one the original's second run had, whatever its input order."""
    nb = sm.copy_block(blk)
    for n, m in zip(blk.nodes, nb.nodes):
        if n.ptr in ours_line and n.ptr in orig_line:
            tu = [t.group(1) for t in re.finditer(r"(?<![\w@\"])(r\d+|f\d+|cr\d)\b", ours_line[n.ptr].partition(" ")[2])]
            to = [t.group(1) for t in re.finditer(r"(?<![\w@\"])(r\d+|f\d+|cr\d)\b", orig_line[n.ptr].partition(" ")[2])]
            cls_of = lambda t: "c" if t.startswith("cr") else "g" if t[0] == "r" else "f"  # noqa: E731
            by_cls_u, by_cls_o = collections.defaultdict(list), collections.defaultdict(list)
            for t in tu:
                by_cls_u[cls_of(t)].append(int(t[2:] if t.startswith("cr") else t[1:]))
            for t in to:
                by_cls_o[cls_of(t)].append(int(t[2:] if t.startswith("cr") else t[1:]))
            ops = []
            seen = collections.Counter()
            for op in n.ops:
                if op[0] == "r" and op[1] in "gfc":
                    k = seen[op[1]]
                    seen[op[1]] += 1
                    u, o = by_cls_u[op[1]], by_cls_o[op[1]]
                    if len(u) == len(o) and k < len(u) and u[k] == op[2]:
                        op = ("r", op[1], o[k], op[3])
                ops.append(op)
            m.ops = ops
    return nb


def immediates(text):
    """The numbers of an instruction's operands (not of its registers or symbols), as ints."""
    ops = text.partition(" ")[2]
    ops = re.sub(r"(?<![\w@\"])(r\d+|f\d+|cr\d)\b", " ", ops)
    ops = re.sub(r"\"[^\"]*\"|[A-Za-z_@.$][\w@.$]*", " ", ops)
    return [int(x, 0) for x in re.findall(r"-?(?:0x[0-9a-fA-F]+|\d+)", ops)]


def listing_texts(sections, title):
    """[(block number, [successor numbers], [(id, text)])] of the PCODE section TITLE."""
    for t, body in sections:
        if t == title:
            out = []
            for line in body.splitlines():
                b = re.match(r"B(\d+): .*?succ \{([^}]*)\}", line)
                if b:
                    out.append((int(b.group(1)), [int(x) for x in re.findall(r"B(\d+)", b.group(2))], []))
                    continue
                m = re.match(r"    ([0-9A-F]{8})  (\S+)\s*(.*)$", line)
                if m and out:
                    out[-1][2].append((m.group(1), f"{m.group(2).lower()} {m.group(3).split(';')[0].strip()}"))
            return out
    return []


def live_out_sets(listing):
    """{block number: virtual registers live at its end}, by the usual backward dataflow over the listing."""
    use, define, succ = {}, {}, {}
    for bn, ss, instrs in listing:
        u, d = set(), set()
        for _, text in instrs:
            du, uu = defs_uses(text)
            u.update(r for r in uu if r not in d)
            d.update(du)
        use[bn], define[bn], succ[bn] = u, d, ss
    live_in = {bn: set(use[bn]) for bn in use}
    live_out = {bn: set() for bn in use}
    changed = True
    while changed:
        changed = False
        for bn in reversed(list(use)):
            lo = set()
            for s_ in succ[bn]:
                lo |= live_in.get(s_, set())
            if lo != live_out[bn]:
                live_out[bn] = lo
                live_in[bn] = use[bn] | (lo - define[bn])
                changed = True
    return live_out


class Registers:
    """What the original's registers say about the order of a block before colouring.

    The colouring gives two values one register only when their live ranges don't overlap, and the live ranges come
    from the order of the first scheduling run (the code the colouring sees is that order after the forward
    peephole). So where the original keeps two values in one register, its first run's order must have ended the one
    before starting the other: an order that keeps both alive at once can't give the original's registers, and with
    them the second run's order. conflicts(order) lists those pairs for an input order of block B0's instructions.
    """

    def __init__(self, sections, b0, ours_final, orig_final):
        """OURS_FINAL, ORIG_FINAL: {id: asm line} of the emitted instructions (ours, and the original's paired)."""
        self.b0 = b0
        pp = listing_texts(sections, "PCODE AFTER PEEPHOLE FORWARD")
        mine = set(b0.by_ptr)
        self.text = {}
        home = None
        for bn, _, instrs in pp:
            for iid, text in instrs:
                if iid in mine:
                    self.text[iid] = text
                    home = bn
        self.live_out = live_out_sets(pp).get(home, set())
        # each virtual register's register in the original, by operand position (same instruction shape only)
        self.phys = {}
        self.ambiguous = set()
        for iid, text in self.text.items():
            if iid not in ours_final or iid not in orig_final:
                continue
            tv, tu, to = (re.findall(r"(?<![\w@\"])(r\d+|f\d+|cr\d)\b", x.partition(" ")[2])
                          for x in (text, ours_final[iid], orig_final[iid]))
            if not (len(tv) == len(tu) == len(to)) or immediates(text) != immediates(ours_final[iid]):
                continue   # a later pass rewrote it (the peephole folding an addi into a load): no telling
            for v, o in zip(tv, to):
                if v[0] != o[0] or v.startswith("cr") or int(v[1:]) < 32:
                    continue
                if self.phys.setdefault(v, o) != o:
                    self.ambiguous.add(v)

    def segments(self, order):
        """{virtual register: [(start, end)]}: its live segments over the block's instructions in ORDER."""
        segs = collections.defaultdict(list)
        open_ = {}
        pos = 0
        for i in order:
            text = self.text.get(self.b0.nodes[i].ptr)
            if text is None:
                continue
            d, u = defs_uses(text)
            for r in u:
                if r in open_:
                    open_[r][1] = pos
                else:
                    open_[r] = [-1, pos]
            for r in d:
                if r in open_:
                    segs[r].append(tuple(open_[r]))
                open_[r] = [pos, pos]
            pos += 1
        for r, (a, b) in open_.items():
            segs[r].append((a, 10 ** 6 if r in self.live_out else b))
        return segs

    def conflicts(self, order):
        """[(register, value a, value b)]: values that the original keeps in one register, alive at once in ORDER
        (b defined while a is still to be read)."""
        segs = self.segments(order)
        by_reg = collections.defaultdict(list)
        for v, ss in segs.items():
            if v in self.phys and v not in self.ambiguous:
                for s in ss:
                    by_reg[self.phys[v]].append((s, v))
        out = []
        for reg, items in by_reg.items():
            for k in range(len(items)):
                (a0, a1), va = items[k]
                for m in range(len(items)):
                    (b0, b1), vb = items[m]
                    if va != vb and a0 < b0 < a1:
                        out.append((reg, va, vb))
        return out


# ---------------------------------------------------------------- explaining a block

MASKED = {}     # the original's instructions with registers masked, by index: set by main for order_wrong


def order_wrong(seq):
    """How far an order of the original's instructions (SEQ: their indices) is from the original's: the wrong lines
    of a diff with registers masked, as func_diff.py counts them (two instructions alike then count as one), or
    without MASKED, the instructions out of a longest run in order."""
    if MASKED:
        ref = sorted(seq)
        return wrong_lines([MASKED.get(p, p) for p in ref], [MASKED.get(p, p) for p in seq])
    return len(seq) - lis_length(seq)


def lis_length(seq):
    tails = []
    for x in seq:
        k = bisect.bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)


def chain(block, g, i, limit=8):
    """The longest chain of latencies from node I to the block's end, as the replay's heights give it."""
    out = [i]
    while len(out) < limit:
        nxt = [(g.height[j] + v, j) for j, v in g.succ[i].items() if g.height[j] + v == g.height[i]]
        if not nxt:
            break
        i = min(nxt, key=lambda t: block.nodes[t[1]].i)[1]
        out.append(i)
    return out


def describe_edge(g, a, b, block):
    why = g.why.get((a, b)) if g.why else None
    if not why:
        return "a dependence"
    kind, what = why
    if kind == "reads":
        return f"it writes {what[0]}{what[1]}, which the other reads"
    if kind == "writes":
        return f"both write {what[0]}{what[1]}" if True else ""
    if kind == "memory":
        return "a memory access to the same object, or one that may alias it"
    if kind == "pointer":
        return "a load or store through a pointer, which may alias"
    if kind == "barrier":
        return "an instruction with side effects (a barrier)"
    if kind == "branch":
        return "the branch ends the block"
    return kind


class Divergence:
    pass


def replay_against(block, g, target, limit):
    """Replays BLOCK on graph G, forcing the original's order (TARGET: {node: original position} of the nodes that we
    can see in the original) at each pick where ours differs. Returns (list of Divergence, followed to the end)."""
    order = sorted(target, key=target.get)
    picked = set()
    nexts = [0]
    divs = []

    def expected():
        k = nexts[0]
        while k < len(order) and order[k] in picked:
            k += 1
        nexts[0] = k
        return order[k] if k < len(order) else None

    def force(k, best, cycle, flag, earliest, m, remaining):
        x = expected()
        if best not in target or x is None or best == x:
            picked.add(best)
            return None
        d = Divergence()
        d.pick, d.cycle, d.x, d.y = k, cycle, x, best
        d.flag_x = flag[x]
        d.preds = [p for p in remaining if p != x and x in g.succ[p]]
        d.earliest = earliest[x]
        d.ready = flag[x] == 0 and earliest[x] <= cycle
        d.fits = m.check(block.nodes[x])
        d.busy = None
        if d.ready and not d.fits:
            node = block.nodes[x]
            if m.free == 0:
                d.busy = "the completion queue is full"
            elif m.instr[node.unit] is not None:
                d.busy = f"its unit is busy with {m.instr[node.unit].text}"
            else:
                d.busy = "a store can't follow a store still in the second load/store stage"
        if d.ready and d.fits:
            pos = {n: p for p, n in enumerate(g.order)}
            a, b = (x, best) if pos[x] < pos[best] else (best, x)
            replaced, test = sm.better(block, g, a, b, cycle, flag)
            # did X lose (pairwise)?
            x_wins = replaced if a == best else not replaced
            d.test = test
            d.x_first = pos[x] < pos[best]
            d.pairwise_x_wins = x_wins
            d.counts = (sum(1 for j in g.succ[x] if flag[j] == 1), sum(1 for j in g.succ[best] if flag[j] == 1))
            d.lasts = ([j for j in g.succ[x] if flag[j] == 1], [j for j in g.succ[best] if flag[j] == 1])
        divs.append(d)
        if len(divs) >= limit or not (d.ready and d.fits):
            raise StopIteration
        picked.add(x)
        return x

    try:
        sm.Run(block, g, force=force)
    except StopIteration:
        return divs, False
    return divs, True


def node_desc(block, i, src_lines, width=60):
    n = block.nodes[i]
    s = f"{n.text}"
    if n.line > 0:
        s += f"  (line {n.line}"
        if src_lines and 0 < n.line <= len(src_lines):
            t = src_lines[n.line - 1].strip()
            s += f": {t[:width]}{'...' if len(t) > width else ''}"
        s += ")"
    return s


def explain_divergence(block, g, d, src_lines, out, proxy=False, orderable=True):
    """Explains one pick where ours and the original part. PROXY: the target isn't the original's order of this run
    but a stand-in (its final order), so the verdicts' conclusions are about the stand-in. ORDERABLE: the block's
    statements are a run whose order the source can change (block_shape); if not, a tie names no statement order."""
    x, y = d.x, d.y
    arrow = "      -> (against the proxy) " if proxy else "      -> "
    nodes = block.nodes
    run = "before colouring" if block.virtual else "after colouring"
    out(f"    pick {d.pick} (cycle {d.cycle}, {run}): ours issues   {node_desc(block, y, src_lines)}")
    out(f"    {' ' * len(f'pick {d.pick} (cycle {d.cycle}, {run}): ')}the original {node_desc(block, x, src_lines)}")
    if not d.ready:
        if d.flag_x:
            out(f"      NOT READY: in our graph the original's instruction waits for {d.flag_x} unissued input(s):")
            for p in d.preds[:4]:
                out(f"        {node_desc(block, p, src_lines)}: {describe_edge(g, p, x, block)}")
            out(("      (against the proxy) " if proxy else "      ") + "so the original has no such dependence, or issued those earlier: look at the code before, or at"
                " what makes the dependence (a register reused after colouring, a store that may alias)")
        else:
            out(f"      NOT READY: its inputs are issued but it can't start before cycle {d.earliest} (latency); the"
                " original's timing differs: an earlier pick, or a latency")
        d.kind = "notready"
        return
    if not d.fits:
        out(f"      NOT READY: {d.busy} (the 603 model); the original's timing differs before this pick")
        d.kind = "notready"
        return
    if not d.pairwise_x_wins and d.test == "order":
        a, b = nodes[x], nodes[y]
        out(f"      TIE: equal dependents ({d.counts[0]}), height ({g.height[x]})"
            + (f" and rank ({a.rank})" if block.virtual else "") + "; ours was generated first")
        if a.line and b.line and a.line != b.line:
            if orderable:
                out(f"{arrow}the original generated line {a.line}'s instruction before line {b.line}'s: a statement"
                    f" order with line {a.line} before line {b.line} (or that part of it) can fix this pick")
            else:
                out(f"{arrow}the original generated line {a.line}'s instruction before line {b.line}'s: here that"
                    " order comes from the IR, not from a statement order (see the verdict)")
        elif a.line and a.line == b.line:
            out(f"{arrow}both come from line {a.line}: the original generated that statement's operands in the other"
                " order (swap the operands of the + or *, or the order of the reads)")
        else:
            out(f"{arrow}made by a later pass (no line): the order comes from the pass that made them")
        d.kind = "tie"
        return
    if d.pairwise_x_wins:
        out("      (head to head the original's would win: it loses to another ready instruction earlier in the"
            " scan)")
        d.kind = "other"
        return
    d.kind = "priority"
    out(f"      PRIORITY: ours wins because {TESTS[d.test]}")
    if d.test == "dependents":
        out(f"        ours is the last input of {d.counts[1]}: "
            + ", ".join(nodes[j].text for j in d.lasts[1][:4]))
        out(f"        the original's of {d.counts[0]}: " + (", ".join(nodes[j].text for j in d.lasts[0][:4]) or "none"))
        out(f"{arrow}the original's has more instructions waiting only on it, or ours fewer: the dependence graph"
            " differs (an operand shared or computed elsewhere)")
    elif d.test == "height":
        for who, i in (("ours", y), ("original's", x)):
            c = chain(block, g, i)
            out(f"        {who} height {g.height[i]}: " + " -> ".join(
                f"{nodes[j].text.split()[0]}[{nodes[j].lat}]" + (f"@{nodes[j].line}" if nodes[j].line else "")
                for j in c) + (" ..." if len(c) == 8 else ""))
        out(f"{arrow}the original's chain to the end of the block is at least as long: its expression has another"
            " shape (more operations after it, or fewer after ours), or the block ends elsewhere")
    elif d.test == "rank":
        out(f"        ranks: ours {nodes[y].rank} ({nodes[y].text.split()[0]}), the original's {nodes[x].rank}"
            f" ({nodes[x].text.split()[0]})")
    elif d.test == "critical":
        out(f"        latest start cycles: ours {g.latest[y]}, the original's {g.latest[x]} (cycle {d.cycle})")


# ---------------------------------------------------------------- statement orders

MEM = re.compile(r"^(l|st)(bz|bzu|hz|hzu|ha|hau|wz|wzu|fs|fsu|fd|fdu|b|bu|h|hu|w|wu)\b")
SIZE = {"b": 1, "h": 2, "w": 4, "fs": 4, "fd": 8}


def access(text):
    """(base register, offset, size) of a load or store with a displacement, else None."""
    m = re.match(r"^(\w+)\s+[^,]+,(-?\d+)\((r\d+)\)$", text)
    if not m or not MEM.match(m.group(1)):
        return None
    mn = m.group(1)
    sz = 8 if "fd" in mn else 4 if ("fs" in mn or "w" in mn) else 2 if "h" in mn else 1
    return m.group(3), int(m.group(2)), sz


def statement_groups(block):
    """The block's statements: runs of instructions with one source line, in input order; an instruction without a
    line joins the run after it (or before, at the end). Returns [[node...]] and the line of each."""
    groups, lines = [], []
    pending = []
    for n in block.nodes:
        if n.line <= 0:
            pending.append(n.i)
            continue
        if groups and lines[-1] == n.line and not pending:
            groups[-1].append(n.i)
        else:
            groups.append(pending + [n.i])
            lines.append(n.line)
        pending = []
    if pending:
        if groups:
            groups[-1].extend(pending)
        else:
            groups.append(pending)
            lines.append(0)
    return groups, lines


def group_constraints(block, groups, blocks=None):
    """(hard, soft): pairs (a, b) of groups where a must stay before b. Hard: a register, the same memory object, the
    same address through one base register, a barrier or the branch, and with BLOCKS (the report's), a statement
    that the block boundary splits: the first group goes on from the block before (the result of a call), the last
    goes on in the next (an argument of a call), so they stay first and last. Soft: loads and stores through
    different pointers that may alias (allowed, but the order then assumes they don't)."""
    g = sm.build_graph(block, why=True)
    owner = {}
    for k, grp in enumerate(groups):
        for i in grp:
            owner[i] = k
    hard, soft = set(), set()
    if blocks and len(groups) > 1:
        same = [b for b in blocks if b.virtual == block.virtual]
        prev = max((b for b in same if b.index < block.index), key=lambda b: b.index, default=None)
        nxt = min((b for b in same if b.index > block.index), key=lambda b: b.index, default=None)
        first, last = block.nodes[groups[0][0]].line, block.nodes[groups[-1][-1]].line

        def physical(grp, flag):     # writes (2) or reads (0) an argument or result register: a call's
            return any(op[0] == "r" and op[1] in "gf" and 1 <= op[2] <= 13 and op[2] != 2 and (op[3] & 2) == flag
                       for i in grp for op in block.nodes[i].ops)
        if (prev is not None and first > 0 and any(n.line == first for n in prev.nodes)) or physical(groups[0], 0):
            hard.update((0, k) for k in range(1, len(groups)))
        if (nxt is not None and last > 0 and any(n.line == last for n in nxt.nodes)) or physical(groups[-1], 2):
            hard.update((k, len(groups) - 1) for k in range(len(groups) - 1))
    for i in range(len(block.nodes)):
        for j in g.succ[i]:
            a, b = owner[i], owner[j]
            if a == b:
                continue
            kind, what = g.why.get((i, j), ("?", None))
            if kind in ("reads", "writes", "barrier", "branch", "?"):
                hard.add((a, b))
            elif kind == "memory" and what is not None and any(
                    op[0] in "mi" and op[1] == what for op in block.nodes[j].ops):
                hard.add((a, b))
            else:
                x, y = access(block.nodes[i].text), access(block.nodes[j].text)
                if x and y and x[0] == y[0]:
                    if x[1] < y[1] + y[2] and y[1] < x[1] + x[2]:
                        hard.add((a, b))
                else:
                    soft.add((a, b))
    return hard, soft - hard


CONTROL = re.compile(r"^\s*(?:}\s*)?(if|else|for|while|do|switch|case|default|return|break|continue|goto)\b")
CLOSING = re.compile(r"^\s*}")     # a loop's closing line, which carries its test
LOOP = ("for", "while", "do")


def _code(raw, in_comment):
    """A source line without comments and string contents; and whether a /* comment goes on."""
    code = raw
    if in_comment:
        if "*/" not in code:
            return "", True
        code = code.split("*/", 1)[1]
    code = re.sub(r"/\*.*?\*/", "", code)
    more = "/*" in code
    if more:
        code = code.split("/*", 1)[0]
    code = re.sub(r"//.*", "", code)
    return re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '""', code), more


def source_contexts(src_lines):
    """For each 1-based line (index 0 unused), where it is: (the compounds that enclose it, as ids; the header lines of
    the loops that enclose it). A loop header's own line (its init, test and increment) is outside its body, and a
    body without braces (on the line after `if (...)`) is a compound of its own. Approximate: it reads braces and
    keywords, not C."""
    ctx = [((), ())]
    stack = []           # (id, header line, is a loop)
    in_comment = False
    codes = []
    prev = None          # the last line with code: (line, its code)
    for k, raw in enumerate(src_lines, 1):
        code, in_comment_next = _code(raw, in_comment)
        in_comment = in_comment_next
        codes.append(code)
        stripped = code.strip()
        rest = stripped
        inside = stack[:]
        while rest.startswith("}"):      # a closing brace at the start ends the compound before this line
            if stack:
                stack.pop()
            rest = rest[1:].lstrip()
        # but a loop's closing line (`}` alone, or `} while (...);`) carries the loop's test: it belongs to its body
        held = inside if stripped.startswith("}") and (not rest or rest.startswith("while")) else stack
        ids = tuple(s[0] for s in held)
        loops = tuple(s[1] for s in held if s[2])
        if rest and not rest.startswith("{") and prev is not None:
            pm = CONTROL.match(prev[1])
            pc = prev[1].strip()
            if pm and pm.group(1) in ("if", "else", "for", "while", "do") and not pc.endswith((";", "{", "}")):
                ids += (-prev[0],)           # the body of a control statement without braces
                if pm.group(1) in LOOP:
                    loops += (prev[0],)
        ctx.append((ids, loops))
        for ch in rest:
            if ch == "{":
                owner, is_loop = k, False
                j = k
                while j >= 1 and j > k - 6:
                    m = CONTROL.match(codes[j - 1])
                    if m:
                        owner, is_loop = j, m.group(1) in LOOP
                        break
                    if j < k and codes[j - 1].strip().endswith((";", "{", "}")):
                        break
                    j -= 1
                stack.append((k * 100 + len(stack), owner, is_loop))
            elif ch == "}" and stack:
                stack.pop()
        if stripped:
            prev = (k, code)
    return ctx


class Layout:
    """How a block's statements sit in the source, for the search and the rewrite: ATTACH, {line of a statement
    without code of its own: line of the statement that uses it}; BARRIERS, [(first, last) source lines that stay in
    place]; FIXED, the lines of the groups in them."""

    def __init__(self):
        self.attach, self.barriers, self.fixed = {}, [], set()


def block_shape(src_lines, groups, lines, hard, code_lines=None, block_index=None):
    """Whether the statements of a block (its groups, in the order generated) are one straight run of simple
    statements of the source, generated in its order: the only blocks whose statement orders the source can
    express. A control statement's code (an `if`'s test, a `for`'s init or increment) may be first or last, where it
    stays; a statement without code of its own (its value computed where it is used: CODE_LINES, {line: blocks with
    code from it}, doesn't have it) may lie between, and moves with the statement that uses it; a loop unrolled here
    stays in place with the statement after it (which got the iterations' instructions without a line), and the
    others move on either side of it. Returns (None, the extra pins: pairs (a, b) of groups that keep their order, a
    Layout) if so, else (why not, None, None)."""
    seq = [ln for ln in lines if ln > 0]
    k = len(groups)
    layout = Layout()
    if len(set(seq)) < 2 or not src_lines:
        return None, set(), layout
    code_lines = code_lines or {}
    ctx = source_contexts(src_lines)

    def where(ln):
        return ctx[ln] if 0 < ln < len(ctx) else ((), ())
    pos = {}
    for p, ln in enumerate(lines):
        if ln > 0:
            pos.setdefault(ln, []).append(p)
    # code hoisted out of loops: inside a loop that the shallowest of the block's lines isn't in (but a loop's own test
    # or increment, generated after its body, belongs with the body)
    shallow = min(set(seq), key=lambda ln: (len(where(ln)[1]), ln))
    base = set(where(shallow)[1])
    hoisted = collections.defaultdict(list)
    for ln in sorted(set(seq)):
        for h in where(ln)[1]:
            if h in base or (h in pos and min(pos[h]) > max(pos[ln])):
                continue
            hoisted[h].append(ln)
            break
    pins = set()
    for h, v in sorted(hoisted.items()):
        # a loop with no code in another block was unrolled here
        body = [ln for ln in range(h, len(ctx)) if ln == h or h in where(ln)[1]]
        if any(code_lines.get(ln, set()) - {block_index} for ln in body):
            continue
        gs = sorted({p for ln in v + [h] for p in pos.get(ln, ())})
        if gs[-1] + 1 < k:
            gs.append(gs[-1] + 1)
        if gs != list(range(gs[0], gs[-1] + 1)):
            return (f"this block holds the loop at line {h}, unrolled, with other statements among its iterations:"
                    " they don't move as statements"), None, None
        last = max(body)
        if lines[gs[-1]] > last:
            sp = statement_span(src_lines, lines[gs[-1]])
            last = max(last, sp[1] + 1 if sp else lines[gs[-1]])
        layout.barriers.append((h, last))
        layout.fixed.update(lines[p] for p in gs)
        pins.update((a, b) for a, b in zip(gs, gs[1:]))
        pins.update((g, gs[0]) for g in range(gs[0]))
        pins.update((gs[-1], g) for g in range(gs[-1] + 1, k))
        del hoisted[h]
    if hoisted:
        inner = {ln for v in hoisted.values() for ln in v}
        what = "; ".join(f"line{'s' if len(v) > 1 else ''} {', '.join(map(str, v))} from the loop at line {h}"
                         for h, v in sorted(hoisted.items()))
        others = ", ".join(str(ln) for ln in sorted(set(seq) - inner))
        return (f"this block holds code hoisted out of loops ({what}) with line(s) {others}: its order follows the"
                " IR's code motion, not the statement order"), None, None
    control = {ln for ln in set(seq) if CONTROL.match(src_lines[ln - 1]) or CLOSING.match(src_lines[ln - 1])}
    edge = set()
    if lines[0] in control:
        edge.add(lines[0])
        pins.update((0, j) for j in range(1, k))
    if lines[-1] in control:
        edge.add(lines[-1])
        pins.update((j, k - 1) for j in range(k - 1))
    body = [ln for ln in seq if ln not in edge and ln not in layout.fixed]
    if len(set(body)) < 2:
        return None, pins, layout
    comps = collections.OrderedDict()
    for ln in body:
        comps.setdefault(where(ln)[0], []).append(ln)
    if len(comps) > 1:
        parts = [sorted(set(v)) for v in comps.values()]
        return ("this block holds statements from different parts of the source (lines "
                + " / ".join(", ".join(map(str, v)) for v in parts)
                + ": branches or loop bodies that the compiler put in one block): a statement order can't move code"
                " from one into the other"), None, None
    runs = [ln for j, ln in enumerate(body) if j == 0 or body[j - 1] != ln]
    back = next(((a, b) for a, b in zip(runs, runs[1:]) if b <= a), None)
    if back is not None:
        return (f"this block's statements were generated in another order than the source's (line {back[0]}, then"
                f" line {back[1]}): the IR optimizer moved code, so the order of its input isn't a statement"
                " order"), None, None
    bad = next((ln for ln in runs if ln in control), None)
    if bad is not None:
        return (f"its statements aren't one run of simple statements (line {bad}:"
                f" {src_lines[bad - 1].strip()[:50]}): a statement order can't move code across it"), None, None
    spans = []
    for ln in runs:
        sp = statement_span(src_lines, ln)
        if sp is None:
            return f"line {ln} doesn't read as a statement", None, None
        spans.append(sp)
    for (a0, a1), (b0, b1) in zip(spans, spans[1:]):
        j = a1 + 1
        while j < b0:
            text = src_lines[j].strip()
            barrier = next(((lo, hi) for lo, hi in layout.barriers if lo <= j + 1 <= hi), None)
            if barrier is not None:
                j = barrier[1]
                continue
            if not text or text.startswith(("//", "/*", "*")):
                j += 1
                continue
            sp = statement_span(src_lines, j + 1)
            m = re.match(r"([A-Za-z_]\w*)\s*=[^=]", text)
            user = None
            if m and not CONTROL.match(text) and not code_lines.get(j + 1) and sp is not None and sp[1] < b0:
                name = re.compile(r"\b" + m.group(1) + r"\b")
                user = next((ln for ln, (u0, u1) in zip(runs, spans) if ln > j + 1
                             and name.search(" ".join(src_lines[u0:u1 + 1]))), None)
            if user is None:
                return (f"its statements aren't one run in the source: line {j + 1} ({text[:50]}) lies between lines"
                        f" {a0 + 1} and {b0 + 1}, outside this block"), None, None
            layout.attach[j + 1] = user
            j = sp[1] + 1
    return None, pins, layout


def topo_orders(k, before, cap):
    """Every order of groups 0..k-1 with each (a, b) in BEFORE kept; stops after CAP. Returns (orders, complete)."""
    preds = [0] * k
    succs = [[] for _ in range(k)]
    for a, b in before:
        preds[b] += 1
        succs[a].append(b)
    out = []
    cur = []
    sys.setrecursionlimit(10000)

    def rec():
        if len(out) >= cap:
            return
        if len(cur) == k:
            out.append(tuple(cur))
            return
        for v in range(k):
            if preds[v] == 0 and v not in used:
                used.add(v)
                cur.append(v)
                for w in succs[v]:
                    preds[w] -= 1
                rec()
                for w in succs[v]:
                    preds[w] += 1
                cur.pop()
                used.discard(v)

    used = set()
    rec()
    return out, len(out) < cap


class Evaluator:
    """Scores an input order of a block scheduled before colouring by the final order it would give: the replay of
    the first run, then of the second (after colouring) on the result when the block is scheduled again, with our
    registers; against the original's order of the instructions that we can see in it."""

    def __init__(self, b0, b1, target):
        self.b0, self.b1, self.target = b0, b1, target
        if b1 is not None:
            self.slots = [k for k, n in enumerate(b1.nodes) if n.ptr in b0.by_ptr]
            self.fixed = [n.i for n in b1.nodes]

    def final(self, order):
        g0 = sm.build_graph(self.b0, order)
        r0 = sm.Run(self.b0, g0)
        out0 = [self.b0.nodes[i].ptr for i, _ in r0.picks]
        if self.b1 is None:
            return out0
        in1 = list(self.fixed)
        ptrs = [p for p in out0 if p in self.b1.by_ptr]
        for slot, p in zip(self.slots, ptrs):
            in1[slot] = self.b1.by_ptr[p]
        g1 = sm.build_graph(self.b1, in1)
        r1 = sm.Run(self.b1, g1)
        return [self.b1.nodes[i].ptr for i, _ in r1.picks]

    def score(self, order):
        seq = [self.target[p] for p in self.final(order) if p in self.target]
        wrong = order_wrong(seq)
        first = next((k for k in range(1, len(seq)) if seq[k] < seq[k - 1]), len(seq))
        return wrong, -first


class Interference:
    """The interference graph of one register class, rebuilt from what the compiler read (the INTERFERENCE INPUT
    section) as SpillCode_ConstructInterference and SpillCode_CoalesceCopies build it (refs/mwcc, backend/
    InterferenceGraph.c), so that one block's instructions can be put in another order: the edges that the other
    blocks make stay, the block's own are made again, and the copies are coalesced again. ok is False (with why) when
    the rebuild doesn't give back the dumped graph."""

    def __init__(self, sections, cls, template, which=0):
        """which: the colouring round (an index into the class's rounds, -1 for the last)."""
        self.ok, self.why = False, ""
        self.template = template
        body = ([b for t, b in sections if t.startswith(f"INTERFERENCE INPUT {cls}:")] or [None])[which]
        if body is None:
            self.why = "no INTERFERENCE INPUT section (an older explain compiler)"
            return
        self.blocks = []            # [(index, live out, [(ptr, move, src, [(reg, flags)], [(a, b)])])]
        for line in body.splitlines():
            m = re.match(r"B(\d+) out:(.*)$", line)
            if m:
                self.blocks.append((int(m.group(1)), frozenset(int(x) for x in m.group(2).split()), []))
                continue
            m = re.match(r"  ([0-9A-F]{8}) m(\d) s(-?\d+) ops:([^x]*)(?:x:(.*))?$", line)
            if m and self.blocks:
                ops = [tuple(int(y) for y in x.split(":")) for x in m.group(4).split()]
                extra = [tuple(int(y) for y in x.split("-")) for x in (m.group(5) or "").split()]
                self.blocks[-1][2].append((m.group(1), m.group(2) == "1", int(m.group(3)), ops, extra))
        self.home = {ins[0]: k for k, (_, _, instrs) in enumerate(self.blocks) for ins in instrs}
        coal = ([(t, b) for t, b in sections if t.startswith(f"COALESCE {cls}:")] or [None])[which]
        self.window = (0, -1)
        self.copies = []            # [(ptr, dst, src, side effects)]
        if coal:
            w = re.search(r"inside [rf](\d+)\.\.[rf](\d+)", coal[0])
            if w:
                self.window = (int(w.group(1)), int(w.group(2)))
            for line in coal[1].splitlines():
                m = re.match(r"  copy ([0-9A-F]{8})  [rf](\d+) <- [rf](\d+) .*: (.*)$", line)
                if m:
                    self.copies.append((m.group(1), int(m.group(2)), int(m.group(3)), "side effects" in m.group(4)))
        self.edges = collections.Counter()
        self.by_block = []
        for _, out, instrs in self.blocks:
            e = self.block_edges(out, instrs)
            self.by_block.append(e)
            self.edges.update(e)
        g = self.graph(None, None)
        if g is None or not self.same(g, template):
            self.why = "the rebuilt interference graph isn't the dumped one"
            return
        self.ok = True

    @staticmethod
    def block_edges(out, instrs):
        live = set(out)
        edges = set()
        for ptr, move, src, ops, extra in reversed(instrs):
            for reg, fl in ops:
                if fl & 2:
                    live.discard(reg)
                    for j in live:
                        if not (move and src == j):
                            edges.add((reg, j) if reg < j else (j, reg))
            for reg, fl in ops:
                if fl & 1:
                    live.add(reg)
            for a, b in extra:
                if a != b:
                    edges.add((a, b) if a < b else (b, a))
        return edges

    def block_of(self, ptrs):
        """The index (in self.blocks) of the block that holds these instructions, or None."""
        ks = {self.home.get(p) for p in ptrs} - {None}
        return ks.pop() if len(ks) == 1 else None

    def graph(self, k, order):
        """The graph (an mwcc_colouring.Graph) with block K's instructions in ORDER (ptrs; None: as compiled), or
        None when the coalescing then differs from the compiler's (the spill costs would change)."""
        import mwcc_colouring as mc
        n = self.template.count
        adj = [set() for _ in range(n)]
        if k is None:
            edges = self.edges
        else:
            edges = collections.Counter(self.edges)
            edges.subtract(self.by_block[k])
            _, out, instrs = self.blocks[k]
            pos = {p: i for i, p in enumerate(order)}
            if any(ins[0] not in pos for ins in instrs):
                return None
            edges.update(self.block_edges(out, sorted(instrs, key=lambda ins: pos[ins[0]])))
        for (a, b), c in edges.items():
            if c > 0:
                adj[a].add(b)
                adj[b].add(a)
        for a in range(32):
            for b in range(32):
                if a != b:
                    adj[a].add(b)
        parent = list(range(n))

        def find(r):
            while parent[r] != r:
                r = parent[r]
            return r
        copies = self.copies
        if k is not None:
            pos = {p: i for i, p in enumerate(order)}
            mine = iter(sorted((c for c in copies if self.home.get(c[0]) == k), key=lambda c: pos[c[0]]))
            copies = [next(mine) if self.home.get(c[0]) == k else c for c in copies]
        lo, hi = self.window
        for ptr, dst, src, side in copies:
            if side:
                continue
            d, s = find(dst), find(src)
            if d == s or s in adj[d]:
                continue
            if d < 32 or s < 32 or (lo <= d <= hi and lo <= s <= hi):
                low, up = min(d, s), max(d, s)
                parent[up] = low
                for i in list(adj[up]):
                    if i != low:
                        adj[low].add(i)
                        adj[i].add(low)
        t = self.template
        g = mc.Graph(t.cls)
        g.count, g.colours, g.spill_limit, g.mask, g.claims = t.count, t.colours, t.spill_limit, t.mask, t.claims
        for v in range(32, n):
            if parent[v] != v:
                g.phys[v] = find(v)
                continue
            old = t.nodes.get(v)
            if not adj[v] and (old is None or old[0] == "-"):
                continue
            g.nodes[v] = (old[0] if old else "-", len(adj[v]), old[2] if old else 0, tuple(sorted(adj[v])))
        if k is not None and g.phys != {v: r for v, r in t.phys.items() if v not in t.nodes}:
            return None
        return g

    @staticmethod
    def same(g, t):
        if g.phys != {v: r for v, r in t.phys.items() if v not in t.nodes} or set(g.nodes) != set(t.nodes):
            return False
        return all(g.nodes[v][1] == t.nodes[v][1] and set(g.nodes[v][3]) == set(t.nodes[v][3]) for v in g.nodes)


class ColourEvaluator:
    """Like Evaluator, but with the registers that a statement order gives, predicted: the second run's graph is built
    from real registers, and a statement order changes them without changing the first run's order.

    The compiler numbers the temporaries that codegen creates in the order it generates the statements, so moving a
    statement renumbers them: each statement keeps its range of numbers, and the ranges are dealt out in the new
    order (the named locals and the IR's temporaries, numbered before codegen, keep theirs). When the first run issues
    the same instructions in the same order, the interference graph is the same but for those numbers, and the
    colouring depends on the numbers through its scan order and tie-breaks: mwcc_colouring.simulate replays it on the
    dumped graph with the temporaries renumbered. The second run then gets the predicted registers.

    A class that spilled is predicted from its last colouring round, with the operands as that round numbers them
    (spill code included), for the orders that keep the first run's order and every earlier round's spill set
    (mwcc_colouring.spill_change); following a first-run order that changes, through the spill rounds, isn't built.

    ok is False (with why) where that doesn't hold: a colouring that the replay doesn't reproduce, or temporaries
    that aren't numbered in statement order."""

    def __init__(self, sections, blocks, b0, b1, ob1, target):
        import mwcc_colouring as mc
        self.mc = mc
        self.b0, self.b1, self.ob1, self.target = b0, b1, ob1, target
        self.ok, self.why = False, ""
        self.base = Evaluator(b0, b1, target)
        if b1 is None:
            self.why = "the block isn't scheduled again after colouring"
            return
        rounds = mc.rounds(sections)
        self.graphs, self.rounds, self.last_ops = {}, {}, {}
        for cls, key in (("r", "g"), ("f", "f")):
            rs = rounds.get(cls, [])
            if rs:
                bad = mc.check_rounds(rs)
                if bad:
                    self.why = f"{cls} registers: {bad}"
                    return
                self.graphs[key], self.rounds[key] = rs[-1], rs
            if len(rs) > 1:     # the operands of each instruction as the last round numbers them
                body = [b for t, b in sections if t.startswith(f"INTERFERENCE INPUT {cls}:")][-1]
                self.last_ops[key] = {m.group(1): [int(x.split(":")[0]) for x in m.group(2).split()]
                                      for m in re.finditer(r"^  ([0-9A-F]{8}) m\d s-?\d+ ops:([^x\n]*)", body, re.M)}
        named = {("g" if c == "r" else c, v) for _, c, v, _ in mc.register_numbers(sections)}
        # the IR's own temporaries (@n: common subexpressions, fields split into variables), numbered before codegen
        # like the named locals, also when no earlier block brings the floor above them
        irnamed = {(key, v) for key, g in self.graphs.items() for v, node in g.nodes.items()
                   if str(node[0]).startswith("@")}
        floor = {"g": 0, "f": 0}
        for b in blocks:
            if b.virtual and b.index < b0.index:
                for n in b.nodes:
                    for c, v in self._defs(n):
                        floor[c] = max(floor[c], v)
        self.groups, self.lines = statement_groups(b0)
        # each statement's range of temporaries' numbers
        self.ranges = {}
        for cls in "gf":
            firsts = []
            for grp in self.groups:
                nums = [v for i in grp for c, v in self._defs(b0.nodes[i])
                        if c == cls and (c, v) not in named and (c, v) not in irnamed and v > floor[c]]
                firsts.append(min(nums) if nums else None)
            known = [f for f in firsts if f is not None]
            if known != sorted(set(known)):
                self.why = f"the block's {cls} temporaries aren't numbered in statement order"
                return
            top = max([v for n in b0.nodes for c, v in self._defs(n) if c == cls] + [0]) + 1
            self.ranges[cls] = {}
            for gk, f in enumerate(firsts):
                if f is not None:
                    self.ranges[cls][gk] = (f, min([x for x in known if x > f] + [top]))
        # the values that the IR made before codegen and that this block defines first: the locals that it made for
        # a struct's fields (rest.x, rest.y, rest.z) or a value that it keeps for a later statement (dx = @734 =
        # ...; rel.x = prevPelvis.x + @734). The compiler numbers them down in the order the IR made them, so each
        # run of consecutive numbers is numbered again in the new order: a field's local is made where it is first
        # assigned (a statement of its own: @682 = ...), a kept value where it is first reused (another statement)
        earlier = {k for b in blocks if b.virtual and b.index < b0.index for n in b.nodes for k in self._defs(n)}
        top = set()
        ir = next((b for t, b in sections if t == "STATEMENTS AFTER IR OPTIMIZER"), "").splitlines()
        for k in range(len(ir) - 3):
            if ir[k].startswith("EXPRESSION") and ir[k + 1].startswith("\tEASS") and ir[k + 2].startswith("\t\tEINDIRECT"):
                m = re.match(r"\t\t\tEOBJREF\[(@\d+)\]", ir[k + 3])
                if m:
                    top.add(m.group(1))
        names = {(key, v): node[0] for key, g in self.graphs.items() for v, node in g.nodes.items()}
        owner = {i: gk for gk, grp in enumerate(self.groups) for i in grp}
        self.readers = collections.defaultdict(set)
        for n in b0.nodes:
            for op in n.ops:
                if op[0] == "r" and op[1] in "gf" and not op[3] & 2:
                    self.readers[(op[1], op[2])].add(owner[n.i])
        self.irvals = {}
        for cls in "gf":
            seen = []
            for gk, grp in enumerate(self.groups):
                for i in grp:
                    for c, v in self._defs(b0.nodes[i]):
                        if (c == cls and (c, v) not in named and (v <= floor[c] or (c, v) in irnamed)
                                and (c, v) not in earlier
                                and v not in [x for x, _ in seen]):
                            seen.append((v, gk))
            runs = []
            for v in sorted((v for v, _ in seen), reverse=True):
                if runs and runs[-1][-1] == v + 1:
                    runs[-1].append(v)
                else:
                    runs.append([v])
            self.irvals[cls] = []
            for run in runs:
                vals = [(v, gk) for v, gk in seen if v in run]
                kept = not all(names.get((cls, v)) in top for v, _ in vals)
                # a kept value is numbered where it is first reused, so the order of the statements that define
                # them doesn't matter (dx, dy, dz loading position.x, .y, .z that the pelvis reuses)
                if len(vals) > 1 and ([v for v, _ in vals] == run or kept and any((cls, v) in irnamed for v, _ in vals)):
                    if kept:
                        for v, gk in vals:
                            self.readers[(cls, v)].discard(gk)
                    self.irvals[cls].append((kept, vals))
        self.out0 = [b0.nodes[i].ptr for i, _ in b0.picks]
        # a copy or an addi that a pass after colouring folded into its user (lfs f1,0(r249) with addi r249,r5,72
        # becomes lfs f1,72(r5)): the user's register is then the copy's source
        self.alias = {}
        written = collections.Counter()
        for b in blocks:
            if b.virtual:
                for n in b.nodes:
                    for c, v in self._defs(n):
                        written[(c, v)] += 1
                    m = re.match(r"(?:addi|mr) r(\d+),r(\d+)(?!\d)", n.text)
                    if m:
                        self.alias[int(m.group(1))] = int(m.group(2))
        self.alias = {d: v for d, v in self.alias.items() if written[("g", d)] == 1}
        self.rewritten = {n.ptr for n in b1.nodes if n.ptr in b0.by_ptr
                          and immediates(n.text) != immediates(b0.nodes[b0.by_ptr[n.ptr]].text)}
        self.slots = [k for k, n in enumerate(b1.nodes) if n.ptr in b0.by_ptr]
        self.fixed = [n.i for n in b1.nodes]
        # check: with no renumbering, the substitution gives our registers back
        same = self.registers(tuple(range(len(self.groups))))
        nb = self._substitute(same)
        if nb is None or any(m.ops != n.ops for m, n in zip(nb.nodes, b1.nodes)):
            self.why = "the colouring replay doesn't give back this block's registers"
            return
        if self.last_ops:   # a changed first-run order would need the spill rounds rebuilt
            self.ig, self.ig_why, self.graph_cache = None, "a class spilled", {}
            self.ok = True
            return
        # the interference graphs rebuilt, for the orders that change the first run's order (the live ranges)
        self.ig = {}
        self.ig_why = ""
        for cls, key in (("r", "g"), ("f", "f")):
            if key in self.graphs:
                ig = Interference(sections, cls, self.graphs[key])
                k = ig.block_of(self.out0) if ig.ok else None
                if not ig.ok or k is None:
                    self.ig, self.ig_why = None, ig.why or "the block isn't one block at colouring"
                    break
                self.ig[key] = (ig, k)
        self.graph_cache = {}
        self.ok = True

    @staticmethod
    def _defs(n):
        return [(op[1], op[2]) for op in n.ops if op[0] == "r" and op[3] & 2 and op[2] >= 32 and op[1] in "gf"]

    def renaming(self, gorder):
        """{class: {old number: new number}} of the temporaries, for the statement order GORDER (group indices)."""
        ren = {}
        for cls, rng in self.ranges.items():
            start = min((a for a, _ in rng.values()), default=0)
            m = {}
            for gk in gorder:
                if gk in rng:
                    a, b = rng[gk]
                    for v in range(a, b):
                        if v != start + v - a:
                            m[v] = start + v - a
                    start += b - a
            pos = {gk: p for p, gk in enumerate(gorder)}
            for kept, vals in self.irvals.get(cls, []):
                nums = sorted((v for v, _ in vals), reverse=True)
                if kept:
                    key = lambda x: (min((pos[g] for g in self.readers[(cls, x[0])]), default=len(pos)), -x[0])  # noqa: E731
                else:
                    key = lambda x: pos[x[1]]  # noqa: E731
                for (v, _), w in zip(sorted(vals, key=key), nums):
                    if v != w:
                        m[v] = w
            ren[cls] = m
        return ren

    def graphs_for(self, out0):
        """The interference graphs when the first run issues OUT0 (ptrs), or None when they can't be rebuilt."""
        key = tuple(out0)
        if key == tuple(self.out0):
            return self.graphs
        if key not in self.graph_cache:
            gs = None
            if self.ig:
                gs = {}
                for cls, (ig, k) in self.ig.items():
                    g = ig.graph(k, out0)
                    if g is None:
                        gs = None
                        break
                    gs[cls] = g
            self.graph_cache[key] = gs
        return self.graph_cache[key]

    def registers(self, gorder, graphs=None):
        """{(class, virtual register): register} that the colouring gives for the statement order GORDER, or None
        when it changes the values that an earlier colouring round spills (unknown)."""
        ren = self.renaming(gorder)
        out = {}
        for cls, g in (graphs or self.graphs).items():
            if self.mc.spill_change(self.rounds[cls], ren.get(cls) or None):
                return None     # another spill set: the last round's graph would differ
            assign, _, _ = self.mc.simulate(g, ren.get(cls) or None)

            def reg(v, depth=0):
                if v < 32:
                    return v
                if v in g.nodes:
                    return assign.get(v)
                root = g.phys.get(v)
                if root is None:
                    # no neighbours (the dump leaves it out): the lowest colour
                    return (g.mask & -g.mask).bit_length() - 1 if g.mask else None
                if depth > 8:
                    return None
                return reg(root, depth + 1)

            for v in range(32, g.count):
                out[(cls, v)] = reg(v)
        return out

    def _substitute(self, regs):
        """A copy of b1 with the registers REGS, or None when a value has none (spilled)."""
        if regs is None:
            return None
        nb = sm.copy_block(self.b1)
        for m in nb.nodes:
            k = self.b0.by_ptr.get(m.ptr)
            ops0 = self.b0.nodes[k].ops if k is not None else None
            if ops0 is not None and len(ops0) != len(m.ops):
                ops0 = None
            last = {}       # operand slot: its number in the last round of a class that spilled
            for key, table in self.last_ops.items():
                if m.ptr in table:
                    slots = [j for j, o in enumerate(m.ops) if o[0] == "r" and o[1] == key]
                    if len(slots) != len(table[m.ptr]):
                        return None
                    last.update(zip(slots, table[m.ptr]))
            if ops0 is None and not last:
                continue
            new = []
            for j, o1 in enumerate(m.ops):
                o0 = ("r", o1[1], last[j], 0) if j in last else ops0[j] if ops0 is not None else ("-",)
                if o0[0] == "r" and o1[0] == "r" and o0[1] == o1[1] and o0[1] in "gf" and o0[2] >= 32:
                    v = o0[2]
                    if o0[1] == "g" and m.ptr in self.rewritten:
                        while v in self.alias:
                            v = self.alias[v]
                    r = regs.get((o0[1], v)) if v >= 32 else v
                    if r is None:
                        return None
                    o1 = ("r", o1[1], r, o1[3])
                new.append(o1)
            m.ops = new
        return nb

    def final(self, gorder):
        """(final order as ptrs, block with the predicted registers) for the statement order GORDER, or (None, None)
        when the first run issues another order (the colouring can't be predicted then)."""
        order = [i for gk in gorder for i in self.groups[gk]]
        r0 = sm.Run(self.b0, sm.build_graph(self.b0, order))
        out0 = [self.b0.nodes[i].ptr for i, _ in r0.picks]
        graphs = self.graphs_for(out0)
        if graphs is None:
            return None, None
        nb = self._substitute(self.registers(gorder, graphs))
        if nb is None:
            return None, None
        in1 = list(self.fixed)
        for slot, p in zip(self.slots, [p for p in out0 if p in self.b1.by_ptr]):
            in1[slot] = self.b1.by_ptr[p]
        r1 = sm.Run(nb, sm.build_graph(nb, in1))
        return [nb.nodes[i].ptr for i, _ in r1.picks], nb

    def register_diffs(self, gorder, limit=6):
        """[(instruction text, line, ours, the original's)]: the block's instructions whose predicted registers for
        GORDER aren't the original's."""
        fin, nb = self.final(gorder)
        if nb is None or self.ob1 is None:
            return []
        out = []
        for m, o, n in zip(nb.nodes, self.ob1.nodes, self.b1.nodes):
            a = [x[1].replace("g", "r") + str(x[2]) for x in m.ops if x[0] == "r" and x[1] in "gf"]
            b = [x[1].replace("g", "r") + str(x[2]) for x in o.ops if x[0] == "r" and x[1] in "gf"]
            if a != b:
                out.append((n.text, n.line, a, b))
        return out[:limit]

    def register_misses(self, nb):
        """How many of the block's instructions have other registers than the original's."""
        if self.ob1 is None:
            return 0
        return sum(1 for m, o in zip(nb.nodes, self.ob1.nodes)
                   if [x for x in m.ops if x[0] == "r" and x[1] in "gf"] !=
                   [x for x in o.ops if x[0] == "r" and x[1] in "gf"])

    def explain(self, cur, new, src_lines, out, limit=8):
        """Why NEW (a group order) beats CUR: the temporaries it renumbers, the registers that the colouring then
        gives other values, and the second run's result. Returns a summary for the block's verdict."""
        ren = self.renaming(new)
        moved = sum(len(m) for m in ren.values())

        def first_run(gorder):
            order = [i for gk in gorder for i in self.groups[gk]]
            return [self.b0.nodes[i].ptr for i, _ in sm.Run(self.b0, sm.build_graph(self.b0, order)).picks]
        o0, o1 = first_run(cur), first_run(new)
        same = o0 == o1
        r0 = self.registers(cur, self.graphs_for(o0)) or {}
        r1 = self.registers(new, self.graphs_for(o1)) or {}
        where = {}
        for n in self.b0.nodes:
            for c, v in self._defs(n):
                where.setdefault((c, v), n)
        changed = [k for k in r0 if r0[k] != r1.get(k)]
        here = [k for k in changed if k in where]
        first = ("the first run issues the same order (the live ranges are the same), but" if same else
                 f"the first run issues another order ({sum(1 for a, b in zip(o0, o1) if a != b)} instructions"
                 " elsewhere, so the live ranges change), and")
        out(f"    why the first of these wins: {first} the statements' temporaries get other numbers ({moved}"
            f" renumbered), and the colouring, which scans them by number, gives {len(changed)} values other"
            f" registers, {len(here)} of them made in this block:")
        for c, v in sorted(here, key=lambda k: where[k].i)[:limit]:
            n = where[(c, v)]
            pre = "r" if c == "g" else "f"
            out(f"      {n.text:30} (line {n.line}): {pre}{r1[(c, v)]} instead of {pre}{r0[(c, v)]}")
        if len(here) > limit:
            out(f"      ... and {len(here) - limit} more")
        s0, s1 = self.score(cur), self.score(new)
        out(f"    and with those registers the second run's dependences change (a register read and then written"
            f" again orders the two), so its order has {s1[0]} wrong line(s) (registers masked) instead of {s0[0]}, and"
            f" {s1[2]} keep registers other than the original's instead of {s0[2]}")
        if same:
            return (f"the first run's order stays the same: it works through the {moved} temporaries it renumbers, the"
                    " registers that the colouring then gives, and the second run's order on those")
        return "it changes the first run's order, then the registers, then the second run's order"

    def score(self, gorder):
        """(out of place, -first wrong pick, instructions with other registers, predicted?)."""
        fin, nb = self.final(gorder)
        if fin is None:
            s = self.base.score([i for gk in gorder for i in self.groups[gk]])
            return s[0], s[1], 10 ** 6, False
        seq = [self.target[p] for p in fin if p in self.target]
        wrong = order_wrong(seq)
        first = next((k for k in range(1, len(seq)) if seq[k] < seq[k - 1]), len(seq))
        return wrong, -first, self.register_misses(nb), True


def moves_from(cur, new, groups_lines):
    """The groups moved from CUR to NEW (those not in the longest common subsequence), as text."""
    pos = {gk: p for p, gk in enumerate(cur)}
    seq = [pos[gk] for gk in new]
    # LIS indices
    n = len(seq)
    best = [1] * n
    prev = [-1] * n
    for i in range(n):
        for j in range(i):
            if seq[j] < seq[i] and best[j] + 1 > best[i]:
                best[i], prev[i] = best[j] + 1, j
    end = max(range(n), key=lambda i: best[i]) if n else -1
    keep = set()
    while end >= 0:
        keep.add(new[end])
        end = prev[end]
    out = []
    for p, gk in enumerate(new):
        if gk in keep:
            continue
        nxt = next((h for h in new[p + 1:] if h in keep), None)
        out.append((gk, nxt))
    return out


class Search:
    """What search_orders found for a block: the statement groups and their lines, the current order and its score,
    the orders better than it (best first) and how they were scored."""
    kind = "searched"
    better = ()
    perfect = False
    regs = "ours"
    explained = None


def describe_order(cur, o, lines):
    """The moves from CUR to O, as text: `line A before line B` puts the statement of line A right before line B's."""
    return "; ".join(f"line {lines[a]} " + (f"before line {lines[b]}" if b is not None else "at the end")
                     for a, b in moves_from(cur, o, lines)) or "the current order"


def search_orders(b0, b1, target, cap, src_lines, out, show=5, blocks=None, colour=None, pins=(), regs="ours"):
    """Searches the statement orders of B0 (scheduled before colouring). With COLOUR (a ColourEvaluator that is ok),
    each order is scored with the registers predicted for it; else the second run gets the registers of B1 (REGS says
    whose: "ours" or "the original's"). PINS: more pairs of groups that keep their order. Returns a Search."""
    res = Search()
    groups, lines = statement_groups(b0)
    res.groups, res.lines = groups, lines
    k = len(groups)
    if k < 2:
        res.kind = "one"
        return res
    hard, soft = group_constraints(b0, groups, blocks)
    # A load moved across a store through another pointer changes what the IR optimizer may reuse (a common
    # subexpression it keeps or loses), which this model doesn't see: those orders are left out.
    hard = hard | soft | set(pins)
    with_regs = colour is not None and colour.ok
    res.regs = "predicted" if with_regs else regs
    if with_regs:
        def score(o):
            w, f, r, p = colour.score(o)
            return (0 if p else 1, w, r, f)

        def final(o):
            return colour.final(o)[0]
    else:
        ev = Evaluator(b0, b1, target)

        def score(o):
            w, f = ev.score([i for gk in o for i in groups[gk]])
            return (0, w, 0, f)

        def final(o):
            return ev.final([i for gk in o for i in groups[gk]])
    cur = tuple(range(k))
    seen_count = sum(1 for p in final(cur) if p in target)

    def exact(s):
        # every instruction in the original's place: no wrong line counts instructions that are alike with registers
        # and symbols masked (loads of two constants) in another order, but they are still out of place
        return s[0] == 0 and s[1] == 0 and s[3] == -seen_count
    t0 = time.time()
    base = score(cur)
    orders, complete = topo_orders(k, hard, cap)
    scored = []
    if complete:
        for o in orders:
            scored.append((score(o), o))
        how = f"all {len(orders)} orders"
    else:
        # local search: moves of one statement, from the current order, kept while they don't make it worse
        seen = {cur: base}
        frontier = [cur]
        budget = cap
        while frontier and budget > 0:
            nxt = []
            for o in frontier:
                for a in range(k):
                    for b in range(k):
                        if a == b:
                            continue
                        lst = list(o)
                        v = lst.pop(a)
                        lst.insert(b, v)
                        t = tuple(lst)
                        if t in seen:
                            continue
                        pos = {gk: p for p, gk in enumerate(t)}
                        if any(pos[x] > pos[y] for x, y in hard):
                            continue
                        s = score(t)
                        seen[t] = s
                        budget -= 1
                        if s <= seen[o]:
                            nxt.append(t)
            nxt.sort(key=lambda t: seen[t])
            frontier = nxt[:40]
        scored = [(s, o) for o, s in seen.items()]
        how = f"{len(seen)} orders reached by moving one statement at a time (of more than {cap})"
    elapsed = time.time() - t0
    scored.sort(key=lambda t: (t[0], len(moves_from(cur, t[1], lines))))
    unknown = sum(1 for s, _ in scored if s[0])
    res.cur, res.base, res.count, res.how = cur, base, len(scored), how
    res.better = [(s, o) for s, o in scored if s < base and o != cur]
    best = scored[0][0]
    res.perfect = exact(best) and (not with_regs or best[2] == 0) and bool(res.better)
    res.exact = exact
    out(f"    statement orders: {k} statements, {len(hard)} order constraints (a value or memory that one statement"
        " writes and another reads, a value that one computes and others reuse, a load and a store through pointers"
        f" that may alias: the model doesn't see what moving those changes in the IR); {how}, {elapsed:.1f} s;"
        " scored " + ("with the registers each one gives (the colouring replayed with its temporaries renumbered):"
                      if with_regs else f"with {regs} registers"
                      + (f" ({colour.why})" if colour is not None and colour.why else "") + ":"))
    out(f"      the current order: {base[1]} wrong line(s) with registers masked"
        + (f", {base[2]} with other registers than the original's" if with_regs else ""))
    if with_regs and unknown and colour.last_ops:
        out(f"      {unknown} order(s) change the first run's order (which a class that spilled can't follow through"
            " its colouring rounds yet) or the values that an earlier colouring round spills: their registers can't"
            " be predicted (scored with ours below the others; --compile tells)")
    elif with_regs and unknown:
        out(f"      {unknown} order(s) change the first run's order so that the interference graph can't be rebuilt:"
            " their registers can't be predicted (scored with ours below the others; --compile tells)")

    def show_order(s, o):
        regs_txt = ""
        if with_regs:
            regs_txt = (f", {s[2]:2d} with other registers" if not s[0] else ", registers unknown (first run changes)")
        alike = "" if s[1] or exact(s) else " (alike instructions still in another order)"
        out(f"      {s[1]:3d} wrong{regs_txt}{alike}: {describe_order(cur, o, lines)}")

    for s, o in res.better[:show]:
        show_order(s, o)
    if not res.better:
        out("      none is better than the current order")
        if with_regs and base[2]:
            out("    so none of the orders tried gives the original's registers: they come from outside this block's"
                " statement order (the numbers of the locals, values made in other blocks, their live ranges;"
                " mwcc_explain.py), or from an order the model leaves out (see the constraints). The first"
                " instructions whose registers differ (ours, the original's):")
            for text, line, a, b in colour.register_diffs(cur):
                out(f"      {text:30} (line {line}): {','.join(a)} vs {','.join(b)}")
    res.better = res.better[:show]
    if with_regs and res.better and not res.better[0][0][0]:
        res.explained = colour.explain(cur, res.better[0][1], src_lines, out)
    return res


def conclusion(res):
    """The block's verdict from its search, in one sentence."""
    if res.kind == "one":
        return ("CAN'T TELL: the block holds one statement, so no statement order applies; only its operands' order can"
                " change (the picks below say which)")
    regs = {"predicted": "", "ours": " (with our registers: the colouring of other orders can't be predicted here)",
            "the original's": " (with the original's registers in the second run: ours can't be predicted here)"
            }[res.regs]
    if res.better:
        s, o = res.better[0]
        desc = describe_order(res.cur, o, res.lines)
        how = f" ({res.explained})" if res.explained else ""
        if res.perfect:
            return (f"FIXABLE by a statement order, in the model: {desc} gives the original's order"
                    + (" and registers" if res.regs == "predicted" else "") + f"{how}{regs}; prove it with --compile K")
        return (f"PARTLY: the best statement order ({desc}) takes this block from {res.base[1]} to {s[1]} wrong lines with registers masked"
                + (" (alike instructions, like loads of two constants, stay in another order)" if s[1] == 0 and not res.exact(s) else "")
                + (f" and from {res.base[2]} to {s[2]} other registers" if res.regs == "predicted" and not s[0] else "")
                + f"{how}{regs}; no order tried gives the original's: prove it with --compile K")
    return (f"NOT FIXABLE by a statement order of this block, in the model: none of the {res.count} orders tried beats"
            f" the current one ({res.base[1]} wrong lines with registers masked"
            + (f", {res.base[2]} other registers" if res.regs == "predicted" else "") + f"){regs}")


# ---------------------------------------------------------------- source rewriting (--compile)

def statement_span(text_lines, line):
    """(first, last) 0-based line indices of the statement that starts at 1-based LINE: up to its ';' at depth 0."""
    depth = 0
    k = line - 1
    while k < len(text_lines):
        code = re.sub(r"//.*", "", text_lines[k])
        for ch in code:
            if ch in "([{":
                depth += 1
            elif ch in ")]}":
                depth -= 1
            elif ch == ";" and depth == 0:
                return line - 1, k
        k += 1
    return None


def rewrite(src_text, lines_order, all_lines, layout=None):
    """The source with the statements starting at ALL_LINES (1-based) put in the order LINES_ORDER; None when they
    aren't whole statements in one run of simple statements. A control statement's line (first or last, where
    block_shape pins it) and the lines of LAYOUT's barriers stay where they are, and the statements move on either
    side of a barrier; a statement in LAYOUT.attach moves right before the statement that uses it."""
    nl = "\r\n" if "\r\n" in src_text else "\n"
    tl = src_text.split(nl)
    layout = layout or Layout()
    attach = layout.attach

    def movable(ln):
        return not CONTROL.match(tl[ln - 1]) and not CLOSING.match(tl[ln - 1]) and ln not in layout.fixed

    all_lines = [ln for ln in all_lines if movable(ln)]
    lines_order = [ln for ln in lines_order if movable(ln)]
    if not all_lines:
        return None
    spans = {}
    for ln in set(all_lines) | set(attach):
        sp = statement_span(tl, ln)
        if sp is None or not re.match(r"^\s*[\w*(]", tl[ln - 1]):
            return None
        spans[ln] = sp
    ordered = sorted(spans.items(), key=lambda kv: kv[1])
    if any(ordered[i][1][1] >= ordered[i + 1][1][0] for i in range(len(ordered) - 1)):
        return None
    # segments: runs of statements with only blank lines and comments between them; a barrier separates two
    segments = [[ordered[0]]]
    for (ln, (a, b)), (ln2, (c, d)) in zip(ordered, ordered[1:]):
        gap = [k for k in range(b + 1, c) if tl[k].strip() and not tl[k].strip().startswith("//")]
        if not gap:
            segments[-1].append((ln2, (c, d)))
        elif all(any(lo <= k + 1 <= hi for lo, hi in layout.barriers) for k in gap):
            segments.append([(ln2, (c, d))])
        else:
            return None
    seg_of = {ln: s for s, seg in enumerate(segments) for ln, _ in seg}
    seq = [seg_of[ln] for ln in lines_order if ln in seg_of]
    if seq != sorted(seq):
        return None      # a statement across a barrier
    out = tl[:]
    for seg in reversed(segments):
        mine = {ln for ln, _ in seg}
        lo, hi = seg[0][1][0], seg[-1][1][1]
        pieces = []
        seen = set()
        for ln in lines_order:
            if ln in seen or ln not in mine:
                continue
            seen.add(ln)
            for x in sorted(x for x, u in attach.items() if u == ln):
                pieces.extend(tl[spans[x][0]:spans[x][1] + 1])
            a, b = spans[ln]
            pieces.extend(tl[a:b + 1])
        if mine - seen - {x for x, u in attach.items() if u in seen}:
            return None
        out[lo:hi + 1] = pieces
    return nl.join(out)


def compile_variants(unit, fn, texts, jobs, version=None):
    """Compiles each source text with the real compiler; [(symbols masked count, registers masked count) or None]."""
    from concurrent.futures import ThreadPoolExecutor
    rule, src, cflags = mx.ninja_statement(unit)
    orig = original_lines(unit, fn, version)
    om, orr = mask_symbols(orig), [mx.mask_frame(l) for l in orig]

    def one(k):
        d = os.path.abspath(os.path.join(OUT, "variants", str(k)))
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, os.path.basename(src))
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(texts[k])
        try:
            obj = mx.compile_unit(os.path.join(mx.STOCK, "mwcceppc.exe"), rule, os.path.relpath(path), cflags + " -i " +
                                  (os.path.dirname(src) or "."), d, dict(os.environ))
        except SystemExit:
            return None
        if version:
            import version_diff as vd
            asm = vd.object_lines(obj, fn)
            return wrong_lines(om, mask_symbols(asm)), wrong_lines(orr, [mx.mask_frame(l) for l in asm])
        s = os.path.join(d, "v.s")
        r = subprocess.run([os.path.abspath(os.path.join("build", "tools", "dtk.exe")), "elf", "disasm", obj, s],
                           capture_output=True, text=True)
        if r.returncode:
            return None
        asm = read_function(s, fn)
        return wrong_lines(om, mask_symbols(asm)), wrong_lines(orr, [mx.mask_frame(l) for l in asm])

    with ThreadPoolExecutor(jobs) as ex:
        return list(ex.map(one, range(len(texts))))


def verify_orders(unit, fn, src, b0, colour, blocks, k, out, seed=1, layout=None, pins=()):
    """Compiles K random statement orders of block B0 (within the search's constraints) with the explain compiler and
    compares the block that the model predicts for each (instructions in order, with their registers) with the
    compiler's: the check that the model holds for this block."""
    import random
    groups, lines = colour.groups, colour.lines
    hard, soft = group_constraints(b0, groups, blocks)
    hard = hard | soft | set(pins)
    rnd = random.Random(seed)
    orders = []
    for _ in range(50 * k):
        if len(orders) >= k:
            break
        left = set(range(len(groups)))
        o = []
        while left:
            ready = sorted(g for g in left if not any(a in left for a, b in hard if b == g))
            g = rnd.choice(ready)
            o.append(g)
            left.discard(g)
        if tuple(o) not in orders:
            orders.append(tuple(o))
    text = open(src, encoding="utf-8", newline="").read()

    def sig(block, nodes):
        return [(re.sub(r"(?<![\w@])[rf]\d+(?!\w)", "R", block.nodes[i].text),
                 tuple(x[1] + str(x[2]) for x in block.nodes[i].ops if x[0] == "r" and x[1] in "gf")) for i in nodes]

    agree = 0
    tried = 0
    unknown = 0
    for n, o in enumerate(orders):
        if colour.last_ops and colour.final(o)[0] is None:
            unknown += 1    # a class spilled and the model can't follow this order (see ColourEvaluator)
            continue
        t = rewrite(text, [lines[g] for g in o if lines[g] > 0], [ln for ln in lines if ln > 0], layout)
        if t is None:
            out(f"    verify: the block's statements aren't a run of simple statements: can't rewrite them")
            return
        d = os.path.abspath(os.path.join(OUT, "verify", str(n)))
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, os.path.basename(src))
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(t)
        sections, _, _, _ = compile_explain(unit, fn, os.path.relpath(path), f"verify{n}")
        real = next((b for b in sm.blocks(sections) if not b.virtual and b.index == colour.b1.index), None)
        fin, nb = colour.final(o)
        tried += 1
        if real is not None and fin is not None and \
                sig(nb, [nb.by_ptr[p] for p in fin]) == sig(real, [i for i, _ in real.picks]):
            agree += 1
        else:
            out("    verify: the model and the compiler differ for the order of lines "
                + " ".join(str(lines[g]) for g in o))
    out(f"    verify: the model's block is the compiler's for {agree} of {tried} random statement orders"
        + (f" ({unknown} more that it can't predict, not compiled)" if unknown else ""))


# ---------------------------------------------------------------- main

def main():
    argv = sys.argv[1:]
    opts = {}
    for name in ("--block", "--search", "--compile", "--picks", "-j", "--verify"):
        if name in argv:
            i = argv.index(name)
            opts[name] = int(argv[i + 1])
            del argv[i:i + 2]
    for name in ("--src", "--against-version"):
        if name in argv:
            i = argv.index(name)
            opts[name] = argv[i + 1]
            del argv[i:i + 2]
    version = opts.get("--against-version")
    if version and "--src" not in opts:
        sys.exit("--against-version needs --src FILE: the function as that build had it")
    flags = {a for a in argv if a in ("--no-search", "--check", "--orig-input")}
    argv = [a for a in argv if a not in flags]
    if len(argv) != 2:
        sys.exit(__doc__)
    unit, fn = argv
    mx.ensure_compiler()
    t0 = time.time()
    sections, ours, (rule, src, cflags), report = compile_explain(unit, fn, opts.get("--src"), version=version)
    if not any(title.startswith(("SCHEDULE ", "INTERFERENCE INPUT")) for title, _ in sections):
        sys.exit("the explain compiler predates the scheduler log (its report has no SCHEDULE sections): run"
                 " `tools/mwcc_explain.py --build`")
    blocks = sm.blocks(sections)
    out = print

    # 1. fidelity
    bad = {}
    for b in blocks:
        p = sm.check(b)
        if p:
            bad[(b.pass_, b.index)] = p
    out(f"{fn} ({unit}): {len(blocks)} scheduled blocks ({sum(len(b.nodes) for b in blocks)} instructions); "
        + (f"the model reproduces the compiler on all of them" if not bad else
           f"the model DISAGREES with the compiler on {len(bad)}: no advice for those"))
    for (ps, bi), p in sorted(bad.items()):
        out(f"  B{bi} ({ps} colouring): {p[0]}")
    import mwcc_colouring as mc
    colour_bad = 0
    for cls, rs in sorted(mc.rounds(sections).items()):
        why = mc.check_rounds(rs)
        if not why:
            ig = Interference(sections, cls, rs[-1], -1)
            why = None if ig.ok else ig.why
        colour_bad += why is not None
        if len(rs) == 1:
            out(f"  {cls} registers: 1 colouring round(s); " + (
                "the interference graph rebuilt and the colouring replayed as the compiler's" if why is None else
                f"NO register prediction: {why}"))
        else:
            out(f"  {cls} registers: {len(rs)} colouring rounds (spills); " + (
                f"round {len(rs)} replay EXACT (every round replayed as the compiler's, the last one's interference"
                " graph rebuilt): registers predicted for the statement orders that keep the first run's order and"
                " the spill sets" if why is None else f"NO register prediction: {why}"))
    if "--check" in flags:
        return 1 if bad or colour_bad else 0

    orig = original_lines(unit, fn, version)
    if version:
        out(f"(against the {version} copy, both sides as objdump text with version_diff.py's masks)")
    if not orig:
        sys.exit(f"{fn} not found in the original asm of {unit}")
    ours_i = [l for l in ours if not re.match(r"L\d+:", l)]
    orig_i = [l for l in orig if not re.match(r"L\d+:", l)]
    pcode = [(t, b) for t, b in sections if t.startswith("PCODE")]
    final = mx.emitted(pcode[-1][1])
    if len(final) != len(ours_i):
        sys.exit(f"the final listing has {len(final)} instructions and the object {len(ours_i)}: can't map them")
    layout = final_blocks(pcode[-1][1])
    paired, status = pair_with_original(ours_i, orig_i, final, layout)
    MASKED.update((k, mx.mask_frame(l)) for k, l in enumerate(orig_i))
    src_lines = open(src, encoding="utf-8", errors="replace").read().splitlines()
    counts = collections.Counter(s for _, _, _, s, _ in status)
    out(f"our code {len(ours_i)} instructions, the original's {len(orig_i)}; final blocks: {counts['same']} in the"
        f" original's order, {counts['reordered']} with its instructions in another order, {counts['differs']} with"
        " other instructions (not a scheduling difference: mwcc_explain.py --diff)")
    by_ptr0 = {}
    by_ptr1 = {}
    for b in blocks:
        for n in b.nodes:
            (by_ptr0 if b.virtual else by_ptr1)[n.ptr] = b
    want = opts.get("--block")
    todo = [s for s in status if (s[3] == "reordered" or (want is not None and s[3] == "same")) and (want is None or s[0] == want)]
    if want is not None and not todo:
        st = next((s for s in status if s[0] == want), None)
        out(f"B{want}: " + (f"{st[3]}" if st else "no such final block"))
    compile_jobs = []
    code_lines = collections.defaultdict(set)     # line: the first-run blocks with code from it
    for blk in blocks:
        if blk.virtual:
            for n in blk.nodes:
                if n.line > 0:
                    code_lines[n.line].add(blk.index)
    for bn, a, b, st, lo in todo:
        ids = [final[k][0] for k in range(a, b)]
        lines = sorted({n.line for p in ids for bb in (by_ptr0.get(p), by_ptr1.get(p)) if bb
                        for n in [bb.nodes[bb.by_ptr[p]]] if n.line > 0})
        moved = sum(1 for k in range(a, b) if paired.get(final[k][0]) != lo + (k - a))
        out("")
        out(f"== final block B{bn}: {b - a} instructions, {moved} out of place"
            + (f", lines {lines[0]}-{lines[-1]}" if lines else ""))
        target = {p: paired[p] for p in ids if p in paired}
        s1 = next((by_ptr1[p] for p in ids if p in by_ptr1), None)
        s0s = []
        for p in ids:
            bb = by_ptr0.get(p)
            if bb is not None and bb not in s0s:
                s0s.append(bb)
        verdicts, searched, picks = [], [], []
        shapes = {}       # first-run block: (why its statement order can't be changed, or None; pins)
        for blk in s0s:
            groups, glines = statement_groups(blk)
            hard, _ = group_constraints(blk, groups, blocks)
            shapes[blk.index] = block_shape(src_lines, groups, glines, hard, code_lines, blk.index)
        orderable = all(w is None for w, _, _ in shapes.values())
        P = picks.append
        ob1 = None
        regs_only = False
        stuck = None      # the pick where the model can't follow the original's actual order
        if s1 is not None and (s1.pass_, s1.index) not in bad:
            ob1 = with_original_registers(s1, {final[k][0]: ours_i[k] for k in range(a, b)},
                                          {final[k][0]: orig_i[paired[final[k][0]]] for k in range(a, b)
                                           if final[k][0] in paired})
            tgt1 = {s1.by_ptr[p]: pos for p, pos in target.items() if p in s1.by_ptr}
            if "--orig-input" in flags:
                # the original's final order as the input order, the nodes it doesn't have last
                order = sorted(tgt1, key=tgt1.get) + [i for i in range(len(ob1.nodes)) if i not in tgt1]
                go = sm.build_graph(ob1, order=order, why=True)
                P(f"  (--orig-input: the second run's input is the original's final order, {len(tgt1)} of"
                  f" {len(ob1.nodes)} instructions paired)")
            else:
                go = sm.build_graph(ob1, why=True)
            divs, complete = replay_against(ob1, go, tgt1, opts.get("--picks", 6))
            if not divs and "--orig-input" in flags:
                P(f"  {s1.name}, the second run, with the original's registers, keeps the original's final order:"
                  " the block's instructions and their dependences are consistent with the original's")
            elif not divs:
                regs_only = True
                P(f"  {s1.name}, the second run, with the original's registers: it turns our first run's order into"
                  " the original's, so the difference is in the REGISTERS (the colouring), not in the order before it."
                  " With ours, it parts from the original here:")
                g = sm.build_graph(s1, why=True)
                divs, complete = replay_against(s1, g, tgt1, min(2, opts.get("--picks", 6)))
                for d in divs:
                    explain_divergence(s1, g, d, src_lines, P)
            else:
                P(f"  {s1.name}, the second run, with the original's registers, on " + ("the original's final order" if "--orig-input" in flags else "our first run's order") + ", against"
                  " the original's order:")
                for d in divs:
                    explain_divergence(ob1, go, d, src_lines, P, orderable=orderable)
                kinds = [d.kind for d in divs]
                if all(k == "tie" for k in kinds):
                    P("    -> ties: this run keeps the order it gets at a tie, so with these registers the first run's order"
                      " must change")
                if not complete:
                    P(f"    (stopped after {len(divs)} differing pick(s)" + (
                        ": the model can't follow the original's order past the last one)"
                        if kinds[-1] == "notready" else ")"))
                    if kinds[-1] == "notready":
                        stuck = (s1.name, divs[-1].pick)
        elif s1 is not None:
            verdicts.append(f"CAN'T TELL: the model disagrees with the compiler on {s1.name}")
        if not regs_only:
            for blk in s0s:
                if (blk.pass_, blk.index) in bad:
                    continue
                proxy = s1 is not None
                tgt = {blk.by_ptr[p]: pos for p, pos in target.items() if p in blk.by_ptr}
                g = sm.build_graph(blk, why=True)
                divs, complete = replay_against(blk, g, tgt, opts.get("--picks", 6))
                if not divs:
                    P(f"  {blk.name}, the first run: issues these instructions in the original's final order")
                    continue
                if proxy:
                    P(f"  {blk.name}, the first run, against a PROXY: the original's first-run order isn't known, so"
                      " this compares with its final order, one order that the second run would keep. A PRIORITY or"
                      " NOT READY here says only that the first run can't give that proxy, not that no statement"
                      " order helps (the verdict above says that):")
                else:
                    P(f"  {blk.name}, the only run, against the original's order:")
                for d in divs:
                    explain_divergence(blk, g, d, src_lines, P, proxy, shapes[blk.index][0] is None)
                kinds = [d.kind for d in divs]
                if complete and all(k == "tie" for k in kinds):
                    P("    -> only ties: generated in the original's order there, the model reproduces the"
                      " original's order of this block")
                elif not complete:
                    P(f"    (stopped after {len(divs)} differing pick(s)" + (
                        ": the model can't follow " + ("the proxy" if proxy else "the original's order")
                        + " past the last one)" if kinds[-1] == "notready" else ")"))
                    if kinds[-1] == "notready" and not proxy:
                        stuck = (blk.name, divs[-1].pick)
        for blk in s0s:
            if (blk.pass_, blk.index) in bad:
                verdicts.append(f"{blk.name}: CAN'T TELL: the model disagrees with the compiler here")
                continue
            if s1 is not None and ob1 is None:
                continue
            why, pins, layout = shapes[blk.index]
            if why is not None:
                verdicts.append(f"{blk.name}: CAN'T TELL from statement orders: {why}. No statement order is"
                                " proposed; the picks below show where the orders part")
                continue
            colour = None
            if s1 is not None and blk.index == s1.index:
                colour = ColourEvaluator(sections, blocks, blk, s1, ob1, dict(target))
            if regs_only and (colour is None or not colour.ok):
                verdicts.append(f"{blk.name}: CAN'T TELL: only the registers differ, and they can't be predicted"
                                " here" + (f" ({colour.why})" if colour is not None else ""))
                continue
            if "--no-search" in flags:
                verdicts.append(f"{blk.name}: not searched (--no-search)")
                continue
            buf = []
            res = search_orders(blk, ob1 if colour is None or not colour.ok else s1, dict(target),
                                opts.get("--search", 5000), src_lines, buf.append, blocks=blocks, colour=colour,
                                pins=pins, regs="the original's" if ob1 is not None else "ours")
            if stuck is not None and not res.perfect:
                verdicts.append(f"{blk.name}: CAN'T TELL: the model can't follow the original's order past pick"
                                f" {stuck[1]} of {stuck[0]} (NOT READY below: a dependence or a timing that the"
                                " original doesn't have), and no statement order tried lets it; no order is proposed")
                continue
            res.layout = layout
            verdicts.append(f"{blk.name}: " + conclusion(res))
            searched.extend(buf)
            if res.better and opts.get("--compile"):
                compile_jobs.append((bn, blk, res))
            if opts.get("--verify") and colour is not None and colour.ok:
                verify_orders(unit, fn, src, blk, colour, blocks, opts["--verify"], searched.append, layout=layout,
                              pins=pins)
        out("  VERDICT" + ("S" if len(verdicts) > 1 else "") + ":")
        for v in verdicts or ["CAN'T TELL: no block of the first run to search"]:
            out(f"    {v}")
        for line in searched:
            out(line)
        if picks:
            out("  detail, the scheduler's picks where ours parts from the original:")
            for line in picks:
                out(line)

    if compile_jobs:
        text = open(src, encoding="utf-8", newline="").read()
        ours_sym = wrong_lines(mask_symbols(orig), mask_symbols(ours))
        ours_reg = wrong_lines([mx.mask_frame(l) for l in orig], [mx.mask_frame(l) for l in ours])
        out("")
        out(f"== compiling the proposed orders (the source as it is: {ours_sym} wrong lines, {ours_reg} with registers"
            " and stack offsets masked)")
        for bn, blk, res in compile_jobs:
            lines, cur = res.lines, res.cur
            texts, labels = [], []
            for s, o in res.better[:opts["--compile"]]:
                t = rewrite(text, [lines[gk] for gk in o if lines[gk] > 0], [ln for ln in lines if ln > 0],
                            res.layout)
                if t is None:
                    out(f"  {blk.name}: its statements aren't a run of simple statements: can't rewrite them")
                    break
                texts.append(t)
                labels.append("; ".join(f"line {lines[a]} " + (f"before line {lines[b]}" if b is not None else "last")
                                        for a, b in moves_from(cur, o, lines)))
            if texts:
                res = compile_variants(unit, fn, texts, opts.get("-j", 8), version)
                for lab, r in zip(labels, res):
                    out(f"  {blk.name} {lab}: " + (f"{r[0]} wrong lines, {r[1]} with registers and stack offsets masked" if r else
                                                   "compile failed"))
    out("")
    out(f"({time.time() - t0:.1f} s; report {os.path.relpath(report)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
