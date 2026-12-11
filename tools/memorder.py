#!/usr/bin/env python3
"""tree_diff.py with memory order: checks that a function whose instructions are reordered, or whose loads are CSEd
differently, still reads the same memory as the original, for an Equivalent unit (see "An `Equivalent` TU" in
docs/matching/linking-a-tu.md).

tree_diff.py names a load by its address only, so a load moved past a store that it could read, or a value reused
where the original reloads it after such a store, gives the same tree in both listings. Here each path also carries a
memory state: a load's tree includes the stores before it that may alias it, back to the last call (which may write
anything), and a store's tree includes the earlier stores that it may overwrite. A call's tree includes the stores
done since the previous call (on any path), which the callee may read. Two addresses may alias unless they are two
different globals, or the same base and symbol at offsets that don't overlap: two pointers, or a pointer and a
global, may (conservative, so a reported difference can be a false one: read the listings). A difference in the
memory order is reported as `differs` like any other. Stores to the stack don't count, and loop back edges are not
followed (as in tree_diff.py). When the masked symbols make two stores to different globals look alike, a store order
difference between them can pair them crosswise: rerun with --names.

The rest is tree_diff.py's description:

Compares the expression trees that a function computes in the original and in ours, whatever the instruction
order, the registers and the stack offsets, to find the differences that the masked counts hide: the operands of a
commutative operation in the other order, and values computed from other inputs (a wrong offset, a wrong variable).

operand_flow.py does this for a function whose listings line up instruction for instruction. This doesn't need them
to: it runs each listing symbolically and builds, for every value, the tree of operations that computes it from the
function's inputs (the parameters, loads, call results and constants). It then compares the trees of what each
listing does with its values: the stores (but those to the stack), the call arguments (the registers that the callee's
own code reads), the compares (a record form like `extsh.` counts as a compare with 0) and the returned value (unless
the source declares the function void). Constants are compared by value, read from the data of both listings, so
`@123` and `lbl_80692448` holding 0.5f are the same. Values stored to the stack and loaded back are followed through
the store, and the address of a stack local has no offset, so spills and the frame layout don't count. An extension
that a load already did (`extsh` of an `lha`) is dropped. A value computed twice in one listing and once in the other
gives the same tree, so this says nothing about CSE or the instruction order: it says whether the same computations
are done.

It prints each differing tree pair once, at the deepest node where they part (a constant or an offset at the node that
holds it), with the number of uses and the first instruction of each listing that uses it (`i123` is the index of the
line in func_diff.py's listing, labels included):
  swapped   the same operation with its operands in the other order (a `*` or `+`): the source's operand order, a
            division by a power of two written as a product, a local (see "The operands of a `*` or `+`" in
            docs/matching/compiler-facts.md)
  differs   another operation or other inputs: a logic difference to check in the source (one wrong variable shows as
            one entry per load that it changes)
  only      a use that has no counterpart in the other listing (an extra store, compare or call)

The blocks are run in control-flow order (reverse postorder from the entry; a jump table's targets start from the
block of its bctr). A block starts from the state of its predecessors that ran before it, so in a loop a value from
the back edge is the one from before the loop; where they disagree on a register that is live there, its value is a
`phi` of theirs. A `bl` clobbers the volatile registers. A load is named by its address, not by the stores before it,
and a global read through a pooled base in one listing and by its own symbol in the other differs. Symbol names other
than constants are masked as in func_diff.py's masked count unless --names is given.

usage: memorder.py <unit> <function> [--no-build] [--names] [--depth N]
       --depth N  how deep to print the trees (default 4)
"""
import glob
import os
import re
import struct
import subprocess
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import func_diff  # noqa: E402

VOLATILE = {"r0"} | {"r%d" % i for i in range(3, 13)} | {"f%d" % i for i in range(0, 14)}
ARGS = ["r%d" % i for i in range(3, 11)] + ["f%d" % i for i in range(1, 9)]
COMMUTATIVE = {"fadds", "fadd", "fmuls", "fmul", "add", "mullw", "and", "or", "xor", "nand", "nor"}
FMADD = {"fmadds", "fmadd", "fmsubs", "fmsub", "fnmadds", "fnmadd", "fnmsubs", "fnmsub"}
LOADS = ("lbz", "lhz", "lha", "lwz", "lfs", "lfd")
IDENTITY = {("extsh", "lha"), ("extsh", "lhax"), ("extsb", "extsb"), ("extsh", "extsh"), ("extsh", "extsb")}
SIZE = {"b": 1, "h": 2, "w": 4, "s": 4, "d": 8}
REG = re.compile(r"^(r\d+|f\d+|cr\d)$")
SYMREF = re.compile(r'("[^"]*"|[\w.$]+)(\+0x[0-9a-fA-F]+)?(@ha|@l|@sda21|@h)')
READONLY = (".sdata2", ".rodata")

# --- value trees, hash-consed: a node is (op, child ids or literals); equal trees get the same id -------------------
NODES = []
IDS = {}


class Id(int):
    """A node id; every other part of a node is a literal string."""


def node(*t):
    t = tuple(x if isinstance(x, (Id, str)) else str(x) for x in t)
    i = IDS.get(t)
    if i is None:
        i = IDS[t] = Id(len(NODES))
        NODES.append(t)
    return i


CANON = {}


def canon(i):
    """The id of the tree with the operands of every commutative operation sorted."""
    c = CANON.get(i)
    if c is not None:
        return c
    t = NODES[i]
    kids = [canon(k) if isinstance(k, Id) else k for k in t[1:]]
    if t[0] in COMMUTATIVE and len(kids) == 2:
        kids.sort(key=repr)
    elif t[0] in FMADD:
        kids[:2] = sorted(kids[:2], key=repr)
    c = CANON[i] = node(t[0], *kids)
    return c


SHORT = {"fadds": "+", "fadd": "+", "add": "+", "fsubs": "-", "fsub": "-", "subf": "-r", "fmuls": "*", "fmul": "*",
         "mullw": "*", "fdivs": "/", "fdiv": "/", "divw": "/"}


def render(i, depth):
    """A tree as text: arithmetic infix, loads as [address], depth counted on arithmetic only."""
    if not isinstance(i, Id):
        return str(i)
    t = NODES[i]
    op = t[0]
    if len(t) == 1:
        return op[3:] if op.startswith("in:") else op
    if op == "const":
        return t[1]
    if op == "addr":
        return t[1] + ("+" + hex(int(t[2])) if t[2] != "0" else "")
    if op == "lo":
        return t[1] + "@l"
    if op == "ret":
        return "%s()#%s" % (t[1], t[2])
    if op == "add" and all(isinstance(k, Id) and NODES[k][0] in ("const", "lo") or not isinstance(k, Id)
                           for k in t[2:]):
        rest = "".join("+" + (hex(int(NODES[k][1])) if NODES[k][0] == "const" and NODES[k][1].lstrip("-").isdigit()
                              else render(k, 0)) if isinstance(k, Id) else "+" + hex(int(k)) for k in t[2:])
        return render(t[1], depth) + rest
    if re.match(r"(l|psq_l)", op) and len(t) == 2:
        return "%s[%s]" % (op, render(t[1], depth))
    if depth <= 0:
        return "(...)"
    if op in SHORT and len(t) == 3:
        a, b = (t[2], t[1]) if op == "subf" else (t[1], t[2])
        return "(%s %s %s)" % (render(a, depth - 1), SHORT[op].rstrip("r"), render(b, depth - 1))
    return "%s(%s)" % (op, ", ".join(render(k, depth - 1) for k in t[1:]))


# --- data: constants by value ----------------------------------------------------------------------------------------
def parse_data(path):
    """{symbol: bytes} of the read-only objects of an assembly file (None for a symbol defined twice differently)."""
    out = {}
    section = ""
    name, buf = None, None
    for line in open(path, encoding="utf-8", errors="replace"):
        s = line.strip()
        if s.startswith(".section"):
            section = s.split()[1].rstrip(",")
            continue
        m = re.match(r'\.obj ("[^"]*"|\S+?),', s)
        if m:
            name, buf = m.group(1), bytearray()
            continue
        if s.startswith(".endobj"):
            if name is not None and section in READONLY:
                b = bytes(buf) if buf is not None else None
                out[name] = b if out.get(name, b) == b else None
            elif name is not None:
                out[name] = None    # writable: not a constant
            name = None
            continue
        if name is None or buf is None:
            continue
        d, _, arg = s.partition(" ")
        arg = arg.strip()
        try:
            if d == ".4byte":
                buf += struct.pack(">I", int(arg, 0) & 0xFFFFFFFF)
            elif d == ".2byte":
                buf += struct.pack(">H", int(arg, 0) & 0xFFFF)
            elif d == ".byte":
                for x in arg.split(","):
                    buf += bytes([int(x.strip(), 0) & 0xFF])
            elif d == ".float":
                buf += struct.pack(">f", float(arg))
            elif d == ".double":
                buf += struct.pack(">d", float(arg))
            elif d == ".skip":
                buf += bytes(int(arg, 0))
            elif d:
                buf = None      # a relocation or a string: not a constant
        except ValueError:
            buf = None
    return out


_BODIES = None
_PARAMS = {}


def callee_params(name, extra):
    """The argument registers that function `name` reads before writing them (None if its code isn't found)."""
    global _BODIES
    if name in _PARAMS:
        return _PARAMS[name]
    if _BODIES is None:
        _BODIES = {}
        for p in glob.glob(os.path.join(func_diff.BUILD, "asm", "**", "*.s"), recursive=True) + extra:
            fn, body = None, None
            for line in open(p, encoding="utf-8", errors="replace"):
                if line.startswith(".fn "):
                    fn, body = line[4:].split(",")[0].strip(), []
                elif line.startswith(".endfn"):
                    if fn is not None:
                        _BODIES.setdefault(fn, body)
                    fn = None
                elif fn is not None:
                    m = re.search(r"\*/	(.*)", line)
                    if m:
                        body.append(m.group(1))
    body = _BODIES.get(name)
    if body is None:
        _PARAMS[name] = None
        return None
    _PARAMS[name] = live_in(body)
    return _PARAMS[name]


def split_blocks(lines):
    """The basic blocks of a listing: (lists of line indices, label -> block, successors of each block)."""
    blocks, cur, labels = [], [], {}
    for i, line in enumerate(lines):
        if line.endswith(":"):
            if cur:
                blocks.append(cur)
                cur = []
            labels[line[:-1]] = len(blocks)
            cur.append(i)
            continue
        cur.append(i)
        op = line.split(" ", 1)[0]
        if op.startswith("b") and op not in ("bl", "bctrl", "blrl"):
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    succ = []
    for k, blk in enumerate(blocks):
        last = lines[blk[-1]]
        op, _, rest = last.partition(" ")
        out = []
        if op not in ("b", "blr", "bctr"):
            out.append(k + 1)
        target = rest.split(",")[-1].strip() if op.startswith("b") and op not in ("bl", "bctrl", "blrl") else ""
        if target in labels:
            out.append(labels[target])
        succ.append([x for x in out if x < len(blocks)])
    return blocks, labels, succ


def liveness(lines, blocks, succ, call_uses, ret_uses=()):
    """The registers live at the entry of each block; call_uses(target) gives the registers a call reads."""
    from mwcc_sched import defs_uses
    info = []
    for blk in blocks:
        use, defs = set(), set()
        for i in blk:
            line = lines[i]
            if line.endswith(":"):
                continue
            op = line.split(" ", 1)[0]
            if op == "bl":
                use |= set(call_uses(line.split(" ", 1)[1].strip())) - defs
                defs |= VOLATILE
                continue
            if op == "blr":
                use |= set(ret_uses) - defs
                continue
            if op.startswith("b"):
                continue
            d, u = defs_uses(line)
            if op.startswith("ps_sum"):
                u = u[:1] + u[2:]   # the other half of fC, which the SDK's asm reads without needing it
            use |= {r for r in u if r not in defs}
            defs |= set(d)
        info.append((use, defs))
    live = [set() for _ in blocks]
    changed = True
    while changed:
        changed = False
        for k in range(len(blocks) - 1, -1, -1):
            use, defs = info[k]
            out = set().union(*[live[x] for x in succ[k]]) if succ[k] else set()
            new = use | (out - defs)
            if new != live[k]:
                live[k], changed = new, True
    return live


def live_in(body):
    """The argument registers live at the entry of a listing (read on some path before being written)."""
    blocks, _, succ = split_blocks(body)
    if not blocks:
        return set()
    live = liveness(body, blocks, succ, lambda t: ())
    return {r for r in live[0] if r in ARGS}


def block_order(blocks, succ):
    """Reverse postorder from the entry (fall-through first), then the unreached blocks in text order."""
    seen, post = set(), []
    stack = [(0, iter(succ[0]))] if blocks else []
    seen.add(0)
    while stack:
        k, it = stack[-1]
        nxt = next(it, None)
        if nxt is None:
            post.append(k)
            stack.pop()
        elif nxt not in seen:
            seen.add(nxt)
            stack.append((nxt, iter(succ[nxt])))
    order = post[::-1]
    return order + [k for k in range(len(blocks)) if k not in seen]


# --- memory order: a load's tree includes the earlier stores that may alias it, back to the last call ---------------
def decompose(a):
    """(base node or None, symbol or None, constant offset) of an address tree."""
    t = NODES[a]
    if t[0] == "addr":
        return None, t[1], int(t[2])
    if t[0] == "add" and len(t) == 4 and isinstance(t[2], Id) and NODES[t[2]][0] == "lo":
        return t[1], NODES[t[2]][1], int(t[3])
    if t[0] == "add" and len(t) == 3 and isinstance(t[2], Id) and NODES[t[2]][0] == "const" \
            and NODES[t[2]][1].lstrip("-").isdigit():
        b, s, o = decompose(t[1])
        return b, s, o + int(NODES[t[2]][1])
    return a, None, 0


def may_alias(a, sa, b, sb):
    ba, ya, oa = decompose(a)
    bb, yb, ob = decompose(b)
    if ba is None and bb is None:
        if ya != yb:
            return False        # two different globals
        return oa < ob + sb and ob < oa + sa
    if ba is not None and ba == bb and ya == yb:
        return oa < ob + sb and ob < oa + sa
    return True                 # different pointers, or a pointer and a global: conservative


_PROJ = {}


def project(mem, a, size):
    """The stores of memory state `mem` that may alias [a, a+size), in order, back to the last call."""
    key = (mem, a, size)
    r = _PROJ.get(key)
    if r is not None:
        return r
    t = NODES[mem]
    if t[0] == "m0":
        r = node("m0")
    elif t[0] == "st":
        prev = project(t[1], a, size)
        r = node("ms", prev, t[2], t[3], t[4]) if may_alias(t[2], int(t[3]), a, size) else prev
    elif t[0] == "callm":
        r = node("mc", t[2], t[3])
    elif t[0] == "phi":
        ps = [project(m, a, size) for m in t[2:]]
        r = ps[0] if all(p == ps[0] for p in ps) else node("mphi", t[1], *ps)
    else:
        r = node("m?", mem)
    _PROJ[key] = r
    return r


_SINCE = {}


def since_call(mem):
    """The set of (address, size, value) stored since the last call, on any path."""
    r = _SINCE.get(mem)
    if r is not None:
        return r
    t = NODES[mem]
    if t[0] == "st":
        r = since_call(t[1]) | {node("sv", t[2], t[3], t[4])}
    elif t[0] == "phi":
        r = frozenset().union(*[since_call(m) for m in t[2:]])
    else:
        r = frozenset()
    _SINCE[mem] = frozenset(r)
    return _SINCE[mem]


_GLOBAL = None


def global_data():
    global _GLOBAL
    if _GLOBAL is None:
        _GLOBAL = {}
        for p in glob.glob(os.path.join(func_diff.BUILD, "asm", "**", "*.s"), recursive=True):
            for k, v in parse_data(p).items():
                _GLOBAL[k] = v if _GLOBAL.get(k, v) == v else None
    return _GLOBAL


class Listing:
    def __init__(self, lines, data, names, extra=(), void=False):
        self.extra = list(extra)
        self.void = void
        self.lines = lines
        self.data = data
        self.names = names
        self.uses = []          # (key, instruction index)
        self.calls = Counter()

    def constant(self, sym, off, size, op):
        b = self.data.get(sym)
        if b is None and sym not in self.data and not sym.strip('"').startswith("@"):
            b = global_data().get(sym)
        if not b or off + size > len(b):
            return None
        raw = b[off:off + size]
        if op.startswith("lf"):
            v = struct.unpack(">f", raw)[0] if size == 4 else struct.unpack(">d", raw)[0]
            return node("const", repr(v))
        return node("const", int.from_bytes(raw, "big", signed=op.startswith("lha")))

    def sym(self, s):
        return s if self.names else "SYM"

    def run(self):
        blocks, labels, succ = split_blocks(self.lines)
        self.blocks = blocks
        preds = defaultdict(list)
        for k, out in enumerate(succ):
            for x in out:
                preds[x].append(k)
        ret = () if self.void else ("r3", "f1")
        live = liveness(self.lines, blocks, succ,
                        lambda t: callee_params(t, self.extra) or ARGS, ret)
        names = {k: lab for lab, k in labels.items()}
        outs = {}
        for blk in block_order(blocks, succ):
            regs, fresh, stack = self.entry(blk, preds, outs, live, names)
            for i in blocks[blk]:
                line = self.lines[i]
                if line.endswith(":"):
                    continue
                op, _, rest = line.partition(" ")
                record = op.endswith(".")      # also compares the result with 0
                op = op.rstrip(".")
                ops = [o.strip() for o in rest.split(",")] if rest.strip() else []

                def get(r):
                    v = regs.get(r)
                    if v is None:
                        v = regs[r] = node("in:" + r)
                    return v

                def setr(r, v):
                    regs[r] = v
                    fresh.add(r)

                def mem(o):
                    """(base value or None for absolute, offset int, symbol or None) of a memory operand."""
                    m = re.match(r"(.*)\((r\d+)\)$", o)
                    disp, base = m.group(1), m.group(2)
                    sm = SYMREF.search(disp)
                    if sm:
                        sym, add, rel = sm.group(1), int(sm.group(2) or "0", 16), sm.group(3)
                        if rel == "@sda21" or base == "r0":
                            return None, add, sym
                        bt = NODES[get(base)]
                        if bt[0] == "hi" and bt[1] == self.sym(sym):
                            return None, add, sym
                        return get(base), add, sym
                    return (None if base == "r0" else get(base)), int(disp or "0", 0), None

                def addr_node(base, off, sym):
                    if base is None:
                        return node("addr", self.sym(sym) if sym else "0", off)
                    if sym:
                        return node("add", base, node("lo", self.sym(sym)), off)
                    return base if off == 0 else node("add", base, node("const", off))

                if op == "bl":
                    target = ops[0]
                    params = callee_params(target, self.extra)
                    args = tuple((r, regs[r]) for r in ARGS if r in fresh and r in regs and (params is None or r in params))
                    k = self.calls[target]
                    self.calls[target] += 1
                    memset = node("mset", *sorted(since_call(regs["__mem__"])))
                    self.uses.append((("call", target, k) + tuple(a for _, a in args) + (memset,), i))
                    regs["__mem__"] = node("callm", regs["__mem__"], target, k)
                    for r in list(regs):
                        if r in VOLATILE:
                            del regs[r]
                    fresh.clear()
                    regs["r3"] = regs["f1"] = node("ret", target, k)
                    regs["r4"] = node("ret.r4", target, k)
                    continue
                if op in ("blr", "bctr", "bctrl") or op.startswith("b") and op not in ("bl",):
                    if op == "blr" and not self.void:
                        for r in ("r3", "f1"):
                            if r in fresh and r in regs:
                                self.uses.append((("ret", r, regs[r]), i))
                    continue
                if op in ("mflr", "mtlr", "mfcr", "mtcrf", "mtctr", "mfctr", "nop", "isync", "sync", "cror", "crxor",
                          "crclr", "crset", "mffs", "mtfsf", "mtfsb0", "mtfsb1"):
                    if op == "mtctr":
                        regs["ctr"] = get(ops[0])
                    elif op == "mfctr":
                        setr(ops[0], regs.get("ctr", node("ctr")))
                    elif op in ("mflr", "mfcr", "mffs"):
                        setr(ops[0], node(op))
                    continue
                if op in ("stmw", "lmw"):
                    if op == "lmw":
                        for n in range(int(ops[0][1:]), 32):
                            regs["r%d" % n] = node("in:r%d" % n)
                    continue
                if op == "stwu" and ops[0] == "r1":
                    continue
                m = re.match(r"(l|st)(f?)(b|h|w|s|d|ha|wa|fiw)(z?)(u?)(x?)$", op)
                if m and (ops and ("(" in ops[-1] or m.group(6))):
                    kind, fl, sz, _, upd, idx = m.groups()
                    size = SIZE.get(sz[-1] if sz != "fiw" else "w", 4)
                    if idx:
                        a = node("add", get(ops[1]) if ops[1] != "r0" else node("const", 0), get(ops[2]))
                        base, off, sym = a, 0, None
                        addr = a
                        ubase = ops[1]
                    else:
                        base, off, sym = mem(ops[-1])
                        addr = addr_node(base, off, sym)
                        ubase = re.match(r".*\((r\d+)\)$", ops[-1]).group(1)
                    on_stack = base == regs["r1"] and not sym
                    if kind == "l":
                        if on_stack:
                            v = self.stack_load(stack, off, size, op)
                        elif base is None and sym:
                            v = self.constant(sym, off, size, op) or node(op, addr)
                        else:
                            v = node(op.rstrip("ux") if upd or idx else op, addr,
                                     project(regs["__mem__"], addr, size))
                        setr(ops[0], v)
                    else:
                        v = get(ops[0])
                        if on_stack:
                            stack[off] = (size, v)
                        else:
                            self.uses.append((("store", op.rstrip("ux"), addr, v,
                                               project(regs["__mem__"], addr, size)), i))
                            regs["__mem__"] = node("st", regs["__mem__"], addr, size, v)
                    if upd:
                        setr(ubase, addr)
                    continue
                if op.startswith(("cmp", "fcmp")):
                    regs_in = [o for o in ops if not o.startswith("cr")]
                    vals = tuple(get(o) if REG.match(o) else self.lit(o) for o in regs_in)
                    self.uses.append((("cmp", op) + vals, i))
                    continue
                if not ops or not REG.match(ops[0]):
                    continue
                d = ops[0]
                if op in ("mr", "fmr"):
                    setr(d, get(ops[1]))
                elif op == "li":
                    setr(d, self.lit(ops[1]))
                elif op == "lis":
                    sm = SYMREF.search(ops[1])
                    setr(d, node("hi", self.sym(sm.group(1))) if sm else node("const", int(ops[1], 0) << 16 & 0xFFFFFFFF))
                elif op in ("addi", "subi") and SYMREF.search(ops[2]):
                    sm = SYMREF.search(ops[2])
                    sym, add = sm.group(1), int(sm.group(2) or "0", 16)
                    bt = NODES[get(ops[1])] if ops[1] != "r0" else ("",)
                    if ops[1] == "r0" or sm.group(3) == "@sda21" or (bt[0] == "hi" and bt[1] == self.sym(sym)):
                        setr(d, node("addr", self.sym(sym), add))
                    else:
                        setr(d, node("add", get(ops[1]), node("lo", self.sym(sym)), add))
                elif op in ("addi", "subi"):
                    imm = int(ops[2], 0) * (-1 if op == "subi" else 1)
                    if ops[1] == "r0":
                        setr(d, node("const", imm))
                    elif ops[1] == "r1":
                        setr(d, node("stackaddr"))
                    elif imm == 0:
                        setr(d, get(ops[1]))
                    else:
                        setr(d, node("add", get(ops[1]), node("const", imm)))
                elif op == "frsp" or op == "fmr":
                    setr(d, get(ops[1]))
                else:
                    v = node(op, *[get(o) if REG.match(o) else self.lit(o) for o in ops[1:]])
                    src = NODES[get(ops[1])][0] if len(ops) > 1 and REG.match(ops[1]) else ""
                    if (op, src) in IDENTITY or (op == "clrlwi" and (ops[2:], src) in (
                            (["24"], "lbz"), (["16"], "lhz"))):
                        v = get(ops[1])     # an extension of a value that the load already extended
                    setr(d, v)
                    if record:
                        self.uses.append((("cmp", "cmpwi", v, node("const", 0)), i))
            outs[blk] = (regs, fresh, stack)
        return self.uses

    def entry(self, blk, preds, outs, live, names):
        """The state at a block's entry: its processed predecessors' states, merged; where they disagree on a register
        that is live there, a phi of their values (in predecessor order); dead registers are dropped."""
        if blk == 0:
            return {"r1": node("sp"), "r2": node("sda2"), "r13": node("sda"), "__mem__": node("m0")}, set(), {}
        ins = [outs[p] for p in preds.get(blk, []) if p in outs]
        if not ins:     # not reached from the entry: a jump table's target starts from the block of its bctr
            ins = [outs[k] for k in range(blk - 1, -1, -1)
                   if k in outs and self.lines[self.blocks[k][-1]].startswith("bctr")][:1]
            ins = ins or ([outs[blk - 1]] if blk - 1 in outs else [({"r1": node("sp")}, set(), {})])
        if len(ins) == 1:
            r, f, st = ins[0]
            return dict(r), set(f), dict(st)
        name = names.get(blk, "B%d" % blk)
        keep = live[blk] | {"r1", "r2", "r13", "ctr", "__mem__"}
        regs = {}
        for r in set().union(*[set(x[0]) for x in ins]):
            if r not in keep:
                continue
            vals = [x[0].get(r) for x in ins]
            known = [v for v in vals if v is not None]
            regs[r] = known[0] if all(v == known[0] for v in known) else node("phi", name, *known)
        fresh = set().union(*[x[1] for x in ins])
        stack = {}
        for off in set().union(*[set(x[2]) for x in ins]):
            vals = [x[2].get(off) for x in ins]
            if all(v is not None and v[0] == vals[0][0] for v in vals):
                stack[off] = vals[0] if all(v == vals[0] for v in vals) else \
                    (vals[0][0], node("phi", name, *[v[1] for v in vals]))
        return regs, fresh, stack

    def lit(self, o):
        sm = SYMREF.search(o)
        if sm:
            return node("sym", self.sym(sm.group(1)), sm.group(3))
        try:
            return node("const", int(o, 0))
        except ValueError:
            return node("lit", o)

    def stack_load(self, stack, off, size, op):
        e = stack.get(off)
        if e and e[0] == size:
            return e[1]
        if e and e[0] == 8 and size == 4:
            return node("hi32", e[1])
        lo = stack.get(off - 4)
        if lo and lo[0] == 8 and size == 4:
            return node("lo32", lo[1])
        hi, lo = stack.get(off), stack.get(off + 4)
        if size == 8 and hi and lo and hi[0] == 4 and lo[0] == 4:
            return node("pair", hi[1], lo[1])
        return node("stack." + op)


def listing_paths(unit):
    ours_s = os.path.join(func_diff.BUILD, "func_diff", unit + ".s")
    os.makedirs(os.path.dirname(ours_s), exist_ok=True)
    dtk = os.path.abspath(os.path.join("build", "tools", "dtk.exe"))
    r = subprocess.run([dtk, "elf", "disasm", os.path.join(func_diff.BUILD, "src", unit + ".o"), ours_s],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    return os.path.join(func_diff.BUILD, "asm", unit + ".s"), ours_s


SEEN = set()


def first_difference(a, b, out, parent=None):
    """Collect the deepest node pairs where trees a and b part: ('swapped'|'differs', a, b, enclosing pair). The
    operands are compared in place (a commutative pair crossed when that lines up more of them); a difference in a
    constant or an offset is reported at the node that holds it."""
    if a == b or (a, b) in SEEN:
        return
    SEEN.add((a, b))
    if not (isinstance(a, Id) and isinstance(b, Id)):
        out.append(("differs", a, b, parent))
        return
    ta, tb = NODES[a], NODES[b]
    leaf = not any(isinstance(k, Id) for k in ta[1:]) or not any(isinstance(k, Id) for k in tb[1:])
    if ta[0] != tb[0] or len(ta) != len(tb) or leaf:
        if leaf and parent is not None and NODES[parent[0]][0] == NODES[parent[1]][0] and                 NODES[parent[0]][0] in ("add", "addr", "lo") + LOADS:
            out.append(("differs", parent[0], parent[1], None))
        else:
            out.append(("differs", a, b, parent))
        return
    kids = list(zip(ta[1:], tb[1:]))
    if ta[0] in COMMUTATIVE and len(kids) == 2:
        (x0, y0), (x1, y1) = kids
        c = lambda v: canon(v) if isinstance(v, Id) else v
        if c(x0) == c(y1) and c(x1) == c(y0) and not (c(x0) == c(y0) and c(x1) == c(y1)):
            out.append(("swapped", a, b, None))
            first_difference(x0, y1, out, (a, b))
            first_difference(x1, y0, out, (a, b))
            return
        if (x0 == y1) + (x1 == y0) > (x0 == y0) + (x1 == y1):
            kids = [(x0, y1), (x1, y0)]
    for x, y in kids:
        if x != y:
            first_difference(x, y, out, (a, b))


def pair_key(u):
    """What a use is about, to pair an unmatched use of the original with one of ours."""
    if u[0] == "store":
        return ("store", u[1], canon(u[2]))
    if u[0] == "call":
        return ("call", u[1], u[2])
    if u[0] == "ret":
        return ("ret", u[1])
    return (u[0], u[1])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    depth = 4
    if "--depth" in sys.argv:
        depth = int(sys.argv[sys.argv.index("--depth") + 1])
        args = [a for a in args if a != str(depth)]
    if len(args) != 2:
        sys.exit(__doc__)
    unit, fn = args
    if "--no-build" not in flags:
        func_diff.build(unit)
    orig_s, ours_s = listing_paths(unit)
    orig_l = func_diff.read_function(orig_s, fn)
    ours_l = func_diff.read_function(ours_s, fn)
    if not orig_l or not ours_l:
        sys.exit(f"{fn} not found in {'the original' if not orig_l else 'ours'}")
    names = "--names" in flags
    src = os.path.join("src", unit + ".c")
    void = os.path.exists(src) and re.search(r"^(static\s+)?(inline\s+)?void\s+%s\s*\(" % re.escape(fn),
                                             open(src, encoding="utf-8", errors="replace").read(), re.M) is not None
    uo = Listing(orig_l, parse_data(orig_s), names, [ours_s], void).run()
    uu = Listing(ours_l, parse_data(ours_s), names, [ours_s], void).run()

    co, cu = Counter(k for k, _ in uo), Counter(k for k, _ in uu)
    left_o = co - cu
    left_u = cu - co
    where_o = defaultdict(list)
    where_u = defaultdict(list)
    for k, i in uo:
        where_o[k].append(i)
    for k, i in uu:
        where_u[k].append(i)
    # pair the unmatched uses by what they are about, in listing order
    by_o, by_u = defaultdict(list), defaultdict(list)
    for k in sorted(left_o, key=lambda k: where_o[k][0]):
        by_o[pair_key(k)] += [k] * left_o[k]
    for k in sorted(left_u, key=lambda k: where_u[k][0]):
        by_u[pair_key(k)] += [k] * left_u[k]
    found = {}          # (kind, a, b) -> (orig index, ours index, count)
    parents = {}        # (kind, a, b) -> the enclosing pair, for a small difference
    only = []
    for pk in sorted(set(by_o) | set(by_u), key=lambda pk: min([where_o[k][0] for k in by_o.get(pk, [])] +
                                                                [where_u[k][0] for k in by_u.get(pk, [])])):
        lo, lu = by_o.get(pk, []), by_u.get(pk, [])
        for a, b in zip(lo, lu):
            parts = []
            for x, y in zip(a[1:], b[1:]):
                first_difference(x, y, parts)
            if len(a) != len(b):
                parts.append(("differs", node("use", *a), node("use", *b)))
            for kind, x, y, par in parts:
                key = (kind, x, y)
                parents[key] = parents.get(key) or par
                if key in found:
                    f = found[key]
                    found[key] = (f[0], f[1], f[2] + 1)
                else:
                    found[key] = (where_o[a][0], where_u[b][0], 1)
        for k in lo[len(lu):]:
            if k[0] != "ret":
                only.append(("original", k, where_o[k][0]))
        for k in lu[len(lo):]:
            if k[0] != "ret":
                only.append(("ours", k, where_u[k][0]))

    def show(i, lines):
        return f"i{i} {lines[i]}"

    groups = {}         # (kind, orig text, ours text) -> [first orig index, first ours index, uses, places, parent]
    for key, (io, iu, n) in sorted(found.items(), key=lambda kv: (kv[1][0], kv[1][1])):
        kind, x, y = key
        d = depth
        while render(x, d) == render(y, d) and d < depth + 4:
            d += 1      # print deep enough to show where they part
        g = (kind, render(x, d), render(y, d))
        if g in groups:
            groups[g][2] += n
            groups[g][3] += 1
        else:
            groups[g] = [io, iu, n, 1, parents.get(key), x, y, d]
    for (kind, *_), (io, iu, n, places, par, x, y, d) in groups.items():
        times = f" ({n} uses in {places} places)" if places > 1 else f" ({n} uses)" if n > 1 else ""
        print(f"{kind:8} orig {render(x, d)}")
        print(f"{'':8} ours {render(y, d)}{times}")
        if par and (not isinstance(x, Id) or NODES[x][0] in ("const", "lit", "sym", "stackaddr")):
            print(f"{'':8}   in orig {render(par[0], depth)}")
            print(f"{'':8}   in ours {render(par[1], depth)}")
        print(f"{'':8}   first used at orig {show(io, orig_l)}  /  ours {show(iu, ours_l)}")
    nsw = sum(1 for g in groups if g[0] == "swapped")
    ndiff = sum(1 for g in groups if g[0] == "differs")
    for side, k, i in only:
        lines = orig_l if side == "original" else ours_l
        print(f"only     {side}: {k[0]} {render(node('use', *k[1:]), depth)}")
        print(f"{'':8}   at {show(i, lines)}")
    print(f"{fn}: {len(uo)} uses in the original, {len(uu)} in ours; {nsw} swapped, "
          f"{ndiff} differing, {len(only)} without a counterpart")


if __name__ == "__main__":
    main()
