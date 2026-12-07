#!/usr/bin/env python3
"""Tests of tools/asm_equiv.py on the WRBS build. Run from wrbs-decomp after a full build.

    python tools/test_asm_equiv.py [--seed N] [--per-fn N] [--max-fns N]

1. decoder: every instruction of every original object, decoded, names the
   same registers as dtk's listing, and writes the operands that the
   mnemonic rules below say it writes (rules written apart from the decoder).
2. identical: every function whose words and relocations are the same in both
   objects is IDENTICAL.
3. mutations of the byte-identical functions, as our object against the original:
   - one register field of a write-only operand changed: accepted only if a
     backward liveness analysis (written apart from the tool's reaching
     definitions) finds both the old and the new register dead after it;
   - one register field of a read changed: listed when accepted, to inspect;
   - the two reads of a non-commutative instruction swapped (different
     registers): never accepted;
   - the two reads of a commutative integer instruction swapped: accepted;
   - a volatile register renamed to one the function doesn't use, in a leaf
     function, where it is not a parameter or a result: accepted.
An accepted mutation that liveness calls harmful is a soundness bug: the
script exits 1 and prints it.
"""
import argparse
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asm_equiv as ae  # noqa: E402

# --------------------------------------------------------------------------
# 1. Decoder against dtk's listing.

# Mnemonics whose first register operand is read, not written.
FIRST_READ = re.compile(r"^(st|psq_st|cmp|fcmp|ps_cmp|mt|dcb|icbi|tw|b|isync|sync|eieio|crclr|crset|cr)")


def listing_regs(text):
    """The register operands of a dtk listing line, in order, with r0 as a
    literal-zero base dropped (`0x0(r0)`, `sym@sda21(r0)`)."""
    m = re.match(r"^(\S+)\s*(.*)$", text)
    mnem, ops = m.group(1), m.group(2)
    regs = []
    for tok in re.split(r",\s*", ops):
        base = re.match(r"^.*\((r\d+)\)$", tok)
        if base:
            regs.append(("base", base.group(1)))
            continue
        if re.match(r"^[rf]\d+$", tok):
            regs.append(("reg", tok))
        elif re.match(r"^cr\d$", tok):
            regs.append(("reg", tok))
    return mnem, regs


def check_decoder(objects):
    bad, n, skipped = [], 0, 0
    for path in objects:
        listing = ae._dtk_listing(path)
        for name, value, size, info, shndx, sec in ae.list_symbols(path):
            if (info & 0xF) != 2 or not size or not sec.startswith(".text"):
                continue
            try:
                data = ae.load_function(path, name)
            except Exception as e:  # noqa: BLE001
                bad.append(f"{path} {name}: load failed: {e}")
                continue
            for k, w in enumerate(data["words"]):
                text = listing.get((sec, value + 4 * k))
                if text is None or text.startswith(".4byte"):
                    skipped += 1  # no listing, or a word dtk calls illegal
                    continue
                sda = any(r[1] == ae.SDA21 for r in data["relocs"][k])
                try:
                    ins = ae.decode(k, w, sda)
                except ae.Unsupported:
                    skipped += 1
                    continue
                n += 1
                mnem, regs = listing_regs(text)
                if mnem.startswith(("lmw", "stmw")) or mnem == "nop":
                    continue  # the register range is implicit; nop is ori r0, r0, 0
                got = [o[0] for o in ins.ops if re.match(r"^[rf]\d+$", o[0])]
                want = [r for kind, r in regs if r.startswith(("r", "f"))
                        and not (kind == "base" and (r == "r0" or sda))]
                if ins.lit_zero_a and "r0" not in got:
                    want = [r for r in want if r != "r0"]  # `dcbz r0, r3`: rA=0 is a literal zero
                if set(got) != set(want):
                    bad.append(f"{name}+0x{4 * k:x} `{text}`: decoder {got}, listing {want}")
                    continue
                # which explicit operands are written
                wrote = sorted(o[0] for o in ins.ops if o[2] and re.match(r"^[rf]\d+$", o[0]))
                plain = [r for kind, r in regs if kind == "reg" and r.startswith(("r", "f"))]
                expect = []
                if plain and not FIRST_READ.match(mnem):
                    expect.append(plain[0])
                if re.match(r"^(l\w*u|l\w*ux|psq_lu|psq_lux|st\w*u|st\w*ux|psq_stu|psq_stux)$", mnem):
                    expect += [r for kind, r in regs if kind == "base"]
                    if mnem.endswith("x") and len(plain) >= 2:
                        expect.append(plain[1])  # lwzux rD, rA, rB: rA is the second plain operand
                if sorted(set(expect)) != sorted(set(wrote)):
                    bad.append(f"{name}+0x{4 * k:x} `{text}`: writes {wrote}, rules say {sorted(set(expect))}")
    return n, skipped, bad


# --------------------------------------------------------------------------
# Liveness, apart from the tool's reaching definitions.


def live_out(F, out_regs):
    """{pos: registers live after the instruction}, by backward dataflow over
    F's blocks with each instruction's reads() and writes() (after
    F.reaching() added the implicit ones of calls). A return reads the
    results, the callee-saved registers and the fixed ones."""
    exit_live = set(out_regs) | set(ae.PRESERVED) | {"r1", "r2", "r13"}
    nb = len(F.blocks)
    live_in = [set() for _ in range(nb)]
    after = {}
    changed = True
    while changed:
        changed = False
        for bi in reversed(range(nb)):
            a, b = F.blocks[bi]
            live = set()
            for s_ in F.succ[bi]:
                live |= live_in[s_]
            for p in range(b - 1, a - 1, -1):
                ins = F.insns[p]
                after[p] = set(live)
                if ins.kind in ("return", "cret"):
                    live |= exit_live
                live = (live - set(ins.writes())) | set(ins.reads())
            if live != live_in[bi]:
                live_in[bi] = live
                changed = True
    return after


# --------------------------------------------------------------------------
# Mutations.

NONCOMM = {  # (primary, xo) of integer instructions whose two reads may not swap
    (31, 40), (31, 8), (31, 136), (31, 491), (31, 459), (31, 24), (31, 536), (31, 792), (31, 0), (31, 32)}


def fields(ins):
    """[(op index, name, shift, is_write, is_read)] of renamable GPR/FPR fields."""
    out = []
    for i, (name, shift, w, r) in enumerate(ins.ops):
        if shift is not None and re.match(r"^[rf]\d+$", name):
            out.append((i, name, shift, w, r))
    return out


def with_word(data, k, w):
    d = dict(data)
    d["words"] = list(data["words"])
    d["words"][k] = w
    return d


def verdict_of(A_data, B_data, in_regs, out_regs):
    ae.DATA_BY_BYTES.clear()
    try:
        A = ae.Func(A_data, "A")
        B = ae.Func(B_data, "B")
        problems = ae.compare(A, B, in_regs, out_regs, {}, False)
    except ae.Unsupported:
        return "unsupported"
    return "rejected" if problems else "accepted"


def prototype_regs(fn):
    proto = ae.find_prototype(fn)
    in_regs = proto[0] if proto and proto[0] is not None else ae.GPR_ARGS + ae.FPR_ARGS
    out_regs = proto[1] if proto else ["r3", "r4", "f1", "f2"]
    return in_regs, out_regs


def mutate_function(pa, pb, fn, rng, per_fn, stats, failures, inspect):
    A_data = ae.load_function(pa, fn)
    B_data = ae.load_function(pb, fn)
    if not ae.same_words(A_data, B_data):
        return
    in_regs, out_regs = prototype_regs(fn)
    try:
        base = ae.Func(A_data, "A")
    except ae.Unsupported:
        return
    if verdict_of(A_data, B_data, in_regs, out_regs) != "accepted":
        failures.append(f"{fn}: the unmutated function is not accepted")
        return
    # liveness on the original, with the calls' implicit operands
    ae.compare(base, ae.Func(A_data, "A2"), in_regs, out_regs, {}, False)
    after = live_out(base, out_regs)

    sites = [(k, f) for k, ins in enumerate(base.insns) for f in fields(ins)]
    rng.shuffle(sites)
    for k, (i, name, shift, w, r) in sites[:per_fn]:
        ins = base.insns[k]
        cls = name[0]
        old = int(name[1:])
        choices = [n for n in range(32) if n != old and not (cls == "r" and n in (1, 2, 13))]
        new = rng.choice(choices)
        word = (ins.word & ~(0x1F << shift)) | (new << shift)
        v = verdict_of(A_data, with_word(B_data, k, word), in_regs, out_regs)
        kind = "write" if w and not r else "read" if r and not w else "readwrite"
        stats[(kind, v)] = stats.get((kind, v), 0) + 1
        if v != "accepted":
            continue
        newname = f"{cls}{new}"
        if kind == "write":
            live = after.get(k, set())
            names = lambda x: {x, x + ".1"} if cls == "f" else {x}  # noqa: E731
            if (names(name) | names(newname)) & live:
                failures.append(f"{fn}+0x{4 * k:x} `{ins.text}`: write {name}->{newname} accepted, "
                                f"but liveness has {sorted((names(name) | names(newname)) & live)} live after it")
        else:
            inspect.append(f"{fn}+0x{4 * k:x} `{ins.text}`: {kind} {name}->{newname} accepted")

    # swapped reads
    for k, ins in enumerate(base.insns):
        rf = [f for f in fields(ins) if f[4] and not f[3]]
        if len(rf) != 2 or rf[0][1] == rf[1][1]:
            continue
        (i0, n0, s0, _, _), (i1, n1, s1, _, _) = rf
        op = ins.word >> 26
        xo = ae.fld(ins.word, 1, 9) if op == 31 else None
        comm = ae.commutative(ins.word)
        noncomm = (op == 31 and ((op, ae.fld(ins.word, 1, 10)) in NONCOMM or (op, xo) in NONCOMM)) or (
            op in (59, 63) and ae.fld(ins.word, 1, 5) in (18, 20))  # fdivs/fsubs, fdiv/fsub
        if not (comm or noncomm):
            continue
        a, b = (ins.word >> s0) & 0x1F, (ins.word >> s1) & 0x1F
        word = ins.word & ~(0x1F << s0) & ~(0x1F << s1) | (b << s0) | (a << s1)
        v = verdict_of(A_data, with_word(B_data, k, word), in_regs, out_regs)
        tag = "swap-comm" if comm else "swap-noncomm"
        stats[(tag, v)] = stats.get((tag, v), 0) + 1
        if comm and v != "accepted":
            failures.append(f"{fn}+0x{4 * k:x} `{ins.text}`: commutative swap rejected")
        if noncomm and v == "accepted":
            inspect.append(f"{fn}+0x{4 * k:x} `{ins.text}`: non-commutative swap accepted")
        break

    # consistent rename in a leaf function
    if any(i.kind in ("call", "callreg", "tailcall", "switch") for i in base.insns):
        return
    used = {o[0] for i in base.insns for o in i.ops} | {r for i in base.insns for r in i.imp_reads + i.imp_writes}
    for cls, pool in (("r", range(5, 13)), ("f", range(2, 14))):
        cands = [n for n in pool if f"{cls}{n}" in used and f"{cls}{n}" not in in_regs + out_regs]
        free = [n for n in pool if f"{cls}{n}" not in used and f"{cls}{n}.1" not in used]
        if not cands or not free:
            continue
        old, new = rng.choice(cands), rng.choice(free)
        words = list(B_data["words"])
        for k, ins in enumerate(base.insns):
            w = words[k]
            for i, name, shift, iw, ir in fields(ins):
                if name == f"{cls}{old}":
                    w = (w & ~(0x1F << shift)) | (new << shift)
            words[k] = w
        d = dict(B_data)
        d["words"] = words
        v = verdict_of(A_data, d, in_regs, out_regs)
        stats[("rename", v)] = stats.get(("rename", v), 0) + 1
        if v != "accepted":
            # fine only when the old register's entry value is read (then the rename changes it)
            reads_entry = any(("entry", f"{cls}{old}") in base.get(base.at.get(p, {}), f"{cls}{old}")
                              for p, i in enumerate(base.insns) if f"{cls}{old}" in i.reads())
            if not reads_entry:
                failures.append(f"{fn}: rename {cls}{old}->{cls}{new} rejected")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--per-fn", type=int, default=6, help="single-register mutations per function")
    ap.add_argument("--max-fns", type=int, default=0, help="0: every byte-identical function")
    ap.add_argument("--skip-decoder", action="store_true")
    a = ap.parse_args()
    rng = random.Random(a.seed)

    units = []
    for u in ae.report_units():
        if not u.get("functions"):
            continue
        unit = u["name"][len("main/"):]
        pa, pb, src = ae.unit_paths(unit)
        if os.path.exists(pa) and os.path.exists(pb):
            units.append((unit, pa, pb, src))

    status = 0
    if not a.skip_decoder:
        n, skipped, bad = check_decoder([pa for _, pa, _, _ in units])
        print(f"decoder: {n} instructions checked against dtk, {skipped} skipped (unsupported or no listing), "
              f"{len(bad)} disagree")
        for line in bad[:20]:
            print("  " + line)
        status |= bool(bad)

    jobs = []
    for unit, pa, pb, src in units:
        for fn in ae.unit_functions(unit):
            jobs.append((unit, pa, pb, src, fn))
    rng.shuffle(jobs)
    if a.max_fns:
        jobs = jobs[:a.max_fns]

    stats, failures, inspect, done = {}, [], [], 0
    for unit, pa, pb, src, fn in jobs:
        ae.set_preferred_source(src)
        try:
            before = len(failures)
            mutate_function(pa, pb, fn, rng, a.per_fn, stats, failures, inspect)
            done += len(failures) == before
        except Exception as e:  # noqa: BLE001
            failures.append(f"{fn}: test crashed: {type(e).__name__}: {e}")
    print(f"mutations over {len(jobs)} functions:")
    for (kind, v), c in sorted(stats.items()):
        print(f"  {kind:13} {v:12} {c}")
    print(f"to inspect ({len(inspect)}):")
    for line in inspect[:60]:
        print("  " + line)
    print(f"failures ({len(failures)}):")
    for line in failures[:60]:
        print("  " + line)
    status |= bool(failures)
    return status


if __name__ == "__main__":
    sys.exit(main())
