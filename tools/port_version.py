#!/usr/bin/env python3
# Carries config/GWRE01's symbols.txt and splits.txt over to another build of the game
# (orig/<version>/sys/main.dol), and writes them to config/<version>/. Run from wrbs-decomp,
# after a GWRE01 build (it reads the relocations of dtk's split objects in build/GWRE01/obj).
#   usage: port_version.py GWRJ01 [--report FILE]
#          then configure.py --version GWRJ01, ninja build/GWRJ01/config.json (the split),
#          and port_version.py GWRJ01 --pads
#          port_version.py GWRJ01 --names, once units are marked MatchingFor that version and compiled:
#          names the symbols that the port left to dtk, from those units' relocations
#
# 1. Functions: each US function is looked for in the other build with its branch targets and
#    16-bit immediates masked (as in version_diff.py), first where the functions before it put it,
#    then anywhere. Functions whose code changed are placed in the gaps between the matched ones
#    by aligning the gap's words.
# 2. Data: every relocation of the US code (bl, sda21, @ha/@l pairs) is read at the same
#    instruction of the other build's copy, which gives the address that the reference has there;
#    the relocations of the US data (pointer tables) are read the same way in mapped objects.
#    A symbol goes where most references to it point.
# 3. Symbols that nothing maps are placed by layout, between two mapped neighbours whose distance
#    didn't change, or next to one when their bytes are the same there.
# Names are kept, including dtk's address names (lbl_80xxxxxx), so that the sources link in every
# version. Symbols it can't place are left out and listed in the report; dtk names whatever is
# new in that build when it splits it.
import argparse
import bisect
import collections
import difflib
import json
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from version_diff import mask  # noqa: E402

TEXT_NAMES = [".init", ".text"]
DATA_NAMES = ["extab", "extabindex", ".ctors", ".dtors", ".rodata", ".data", ".sdata", ".sdata2"]
CODE = (".init", ".text")
BSS = (".bss", ".sbss")

R_PPC_ADDR32, R_PPC_ADDR16_LO, R_PPC_ADDR16_HI, R_PPC_ADDR16_HA, R_PPC_REL24 = 1, 4, 5, 6, 10
R_PPC_EMB_SDA21 = 109
TPL_MAGIC = b"\x00\x20\xaf\x30"


class Dol:
    def __init__(self, path):
        d = open(path, "rb").read()
        self.d = d
        offs = struct.unpack(">18I", d[0:72])
        addrs = struct.unpack(">18I", d[72:144])
        sizes = struct.unpack(">18I", d[144:216])
        bss_addr, bss_size, self.entry = struct.unpack(">3I", d[216:228])
        self.sec = {}
        segs = [(TEXT_NAMES, range(0, 7)), (DATA_NAMES, range(7, 18))]
        for names, idx in segs:
            k = 0
            for i in idx:
                if sizes[i]:
                    self.sec[names[k]] = (addrs[i], sizes[i], offs[i])
                    k += 1
        sd = self.sec[".sdata"]
        self.sec[".bss"] = (bss_addr, sd[0] - bss_addr, None)
        self.sec[".sbss"] = (sd[0] + sd[1], bss_addr + bss_size - sd[0] - sd[1], None)

    def section_of(self, addr):
        for name, (a, s, _) in self.sec.items():
            if a <= addr < a + s:
                return name
        return None

    def read(self, addr, n):
        for a, s, o in self.sec.values():
            if o is not None and a <= addr and addr + n <= a + s:
                return self.d[o + addr - a:o + addr - a + n]
        return None

    def word(self, addr):
        b = self.read(addr, 4)
        return struct.unpack(">I", b)[0] if b else None

    def words(self, addr, n):
        b = self.read(addr, 4 * n)
        return list(struct.unpack(f">{n}I", b)) if b else None

    def sda_bases(self, init_registers):
        """(_SDA2_BASE_, _SDA_BASE_) from __init_registers' lis/ori pairs into r2 and r13."""
        regs = {}
        for w in self.words(init_registers, 7):
            op, rd, ra, imm = w >> 26, (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF
            if op == 15 and ra == 0:
                regs[rd] = imm << 16
            elif op == 24 and rd in regs:  # ori rA, rS, imm: rS is bits 21-25
                regs[ra] = regs[rd] | imm
        return regs.get(2), regs.get(13)


class Sym:
    def __init__(self, idx, name, sec, addr, attrs):
        self.idx, self.name, self.sec, self.addr, self.attrs = idx, name, sec, addr, attrs
        m = re.search(r"size:0x([0-9A-Fa-f]+)", attrs)
        self.size = int(m.group(1), 16) if m else 0
        m = re.search(r"type:(\w+)", attrs)
        self.type = m.group(1) if m else None
        self.new = None       # address in the other build
        self.new_size = None
        self.how = None


def read_symbols(path):
    syms = []
    for line in open(path):
        m = re.match(r"(\S+) = ([\w.]+):0x([0-9A-Fa-f]+);(.*)$", line.rstrip("\r\n"))
        if not m:
            sys.exit(f"can't read symbol line: {line!r}")
        syms.append(Sym(len(syms), m.group(1), m.group(2), int(m.group(3), 16), m.group(4)))
    return syms


def read_splits(path):
    header, units, cur = [], [], None
    for line in open(path):
        line = line.rstrip("\r\n")
        m = re.match(r"\t(\S+)\s+start:0x([0-9A-Fa-f]+) end:0x([0-9A-Fa-f]+)(.*)$", line)
        if cur is not None and m:
            cur[2].append([m.group(1), int(m.group(2), 16), int(m.group(3), 16), m.group(4)])
        elif line and not line.startswith("\t") and line.endswith(":") and line != "Sections:":
            cur = [line[:-1], [], []]
            units.append(cur)
        elif cur is not None and line.startswith("\t"):
            cur[1].append(line)  # a unit attribute line
        elif cur is None:
            header.append(line)
    return header, units


# ---------------------------------------------------------------------------------------------
# Relocations of dtk's split objects


def read_elf_relocs(path):
    """[(section name, offset, type, symbol (name, section name or None, value), addend)], and section names."""
    d = open(path, "rb").read()
    shoff, = struct.unpack(">I", d[0x20:0x24])
    shentsize, shnum, shstrndx = struct.unpack(">HHH", d[0x2E:0x34])
    secs = [struct.unpack(">10I", d[shoff + i * shentsize:shoff + i * shentsize + 40]) for i in range(shnum)]

    def cstr(off):
        return d[off:d.index(b"\0", off)].decode()

    names = [cstr(secs[shstrndx][4] + s[0]) for s in secs]
    out = []
    symtabs = {}
    for i, s in enumerate(secs):
        if s[1] == 2:
            strtab = secs[s[6]][4]
            ents = []
            for k in range(s[5] // 16):
                nm, val, size, info, other, shn = struct.unpack(">IIIBBH", d[s[4] + 16 * k:s[4] + 16 * k + 16])
                sec = names[shn] if 0 < shn < 0xFF00 else None
                ents.append((cstr(strtab + nm), sec, val))
            symtabs[i] = ents
    for s in secs:
        if s[1] != 4:  # SHT_RELA
            continue
        target = names[s[7]]
        ents = symtabs[s[6]]
        for k in range(s[5] // 12):
            off, info, addend = struct.unpack(">IIi", d[s[4] + 12 * k:s[4] + 12 * k + 12])
            out.append((target, off, info & 0xFF, ents[info >> 8], addend))
    return out


def us_relocations(units, section_order, syms):
    """[(site address, type, target address)] of the US build, from build/GWRE01/obj."""
    cfg = json.load(open(os.path.join("build", "GWRE01", "config.json")))
    bases = {}
    for name, _, secs in units:
        bases[name] = {s[0]: s[1] for s in secs}
    by_name = collections.defaultdict(list)
    for s in syms:
        by_name[s.name].append(s)
    out = []
    for u in cfg["units"]:
        m = re.match(r"auto_(\d+)_([0-9A-F]+)_", u["name"])
        if m:
            base = {section_order[int(m.group(1))]: int(m.group(2), 16)}
        else:
            base = bases.get(u["name"])
            if base is None:
                continue
        for sec, off, typ, (sname, ssec, sval), addend in read_elf_relocs(u["object"]):
            if sec not in base:
                continue
            if ssec is not None:
                if ssec not in base:
                    continue
                tgt = base[ssec] + sval
            else:
                cands = by_name.get(sname, [])
                if len(cands) != 1:
                    continue
                tgt = cands[0].addr
            out.append((base[sec] + off, typ, tgt + addend))
    return out


# ---------------------------------------------------------------------------------------------


def simm(x):
    return x - 0x10000 if x & 0x8000 else x


class Porter:
    def __init__(self, version):
        self.version = version
        self.us = Dol(os.path.join("orig", "GWRE01", "sys", "main.dol"))
        self.tg = Dol(os.path.join("orig", version, "sys", "main.dol"))
        self.syms = read_symbols(os.path.join("config", "GWRE01", "symbols.txt"))
        self.split_header, self.units = read_splits(os.path.join("config", "GWRE01", "splits.txt"))
        self.section_order = [l.split()[0] for l in self.split_header if l.startswith("\t")]
        self.by_sec = collections.defaultdict(list)
        for s in self.syms:
            self.by_sec[s.sec].append(s)
        for v in self.by_sec.values():
            v.sort(key=lambda s: (s.addr, -s.size))
        self.starts = {k: [s.addr for s in v] for k, v in self.by_sec.items()}
        self.fn_align = {}  # US function idx -> {US word index: target word index}
        self.extra = []  # symbol lines that write_config() adds

    # --- functions ---------------------------------------------------------------------------

    def tmasked(self, sec):
        a, s, _ = self.tg.sec[sec]
        return a, [mask(w) for w in self.tg.words(a, s // 4)]

    def port_functions(self):
        for sec in CODE:
            funcs = [s for s in self.by_sec[sec] if s.type == "function" and s.size]
            ta, tw = self.tmasked(sec)
            index = collections.defaultdict(list)
            for i in range(len(tw) - 3):
                index[tuple(tw[i:i + 4])].append(i)
            ua = self.us.sec[sec][0]
            delta = (ta - ua) // 4
            found = []
            for f in funcs:
                mw = [mask(w) for w in self.us.words(f.addr, f.size // 4)]
                n = len(mw)
                exp = (f.addr - ua) // 4 + delta
                if 0 <= exp and tw[exp:exp + n] == mw:
                    found.append((f, exp))
                    continue
                if n < 4:
                    continue
                best = None
                for i in index.get(tuple(mw[:4]), []):
                    if tw[i:i + n] == mw and (best is None or abs(i - exp) < abs(best - exp)):
                        best = i
                if best is not None:
                    found.append((f, best))
                    delta = best - (f.addr - ua) // 4
            # Keep the longest run in address order (a short function can match elsewhere too).
            keep = longest_increasing(found)
            for f, i in keep:
                f.new, f.new_size, f.how = ta + 4 * i, f.size, "code"
            self.fill_gaps(sec, funcs, ta, tw)

    def fill_gaps(self, sec, funcs, ta, tw):
        ua, us_size, _ = self.us.sec[sec]
        uw = [mask(w) for w in self.us.words(ua, us_size // 4)]
        i = 0
        while i < len(funcs):
            if funcs[i].new is not None:
                i += 1
                continue
            j = i
            while j < len(funcs) and funcs[j].new is None:
                j += 1
            prev = funcs[i - 1] if i else None
            nxt = funcs[j] if j < len(funcs) else None
            gu0 = (prev.addr + prev.size - ua) // 4 if prev else 0
            gu1 = (nxt.addr - ua) // 4 if nxt else len(uw)
            gt0 = (prev.new + prev.new_size - ta) // 4 if prev else 0
            gt1 = (nxt.new - ta) // 4 if nxt else len(tw)
            ops = difflib.SequenceMatcher(None, uw[gu0:gu1], tw[gt0:gt1], autojunk=False).get_opcodes()

            def at(k):
                for t, i1, i2, j1, j2 in ops:
                    if i1 <= k < i2 or (k == i2 == gu1 - gu0):
                        return j1 + (k - i1 if t == "equal" else min(k - i1, j2 - j1))
                return gt1 - gt0
            starts = [gt0 + at((f.addr - ua) // 4 - gu0) for f in funcs[i:j]]
            last = gt0 - 1  # the start of the last function placed in this gap
            for k, f in enumerate(funcs[i:j]):
                # Up to where its last word went: words that the other build has after it, before
                # the next function, are new code (dtk names them).
                end = gt0 + at((f.addr + f.size - ua) // 4 - 1 - gu0) + 1
                end = min(end, starts[k + 1] if k + 1 < j - i else gt1)
                start = self.snap_to_function_start(ta, starts[k], max(gt0, last + 1), end)
                end = self.cut_at_new_function(ta, start, end)
                size = 4 * (end - start)
                if size <= 0 or start <= last:
                    continue
                # Too little left of the US code to be sure that it is the same function.
                fu = [mask(w) for w in self.us.words(f.addr, f.size // 4)]
                ft = [mask(w) for w in self.tg.words(ta + 4 * start, size // 4)]
                if difflib.SequenceMatcher(None, fu, ft, autojunk=False).ratio() < 0.5:
                    f.how = "unsure"
                    continue
                f.new, f.new_size, f.how = ta + 4 * start, size, "code-changed"
                last = start
            i = j

    def snap_to_function_start(self, ta, start, lower, end):
        """start, or the word after the closest blr, unconditional b or padding before it (not
        before lower), or failing that a few words after it: where a function can start."""
        def ok(i):
            w = self.tg.word(ta + 4 * (i - 1))
            return w is not None and (w == 0x4E800020 or w == 0 or (w >> 26 == 18 and w & 3 == 0))
        for i in range(start, lower - 1, -1):
            if ok(i):
                return i
        for i in range(start + 1, min(start + 5, end)):
            if ok(i):
                return i
        return start

    def cut_at_new_function(self, ta, start, end):
        """end, or the end of the first blr that a prologue follows: the other build split the
        function, or put a new one after it (dtk finds and names it)."""
        ws = self.tg.words(ta + 4 * start, end - start) or []
        for i in range(len(ws) - 1):
            if ws[i] == 0x4E800020 and (ws[i + 1] == 0x7C0802A6 or ws[i + 1] >> 16 == 0x9421):
                return start + i + 1
        return end

    def align_function(self, f):
        """{US word index: target word index} for the words of f that its copy has unchanged."""
        if f.idx in self.fn_align:
            return self.fn_align[f.idx]
        uw = [mask(w) for w in self.us.words(f.addr, f.size // 4)]
        tw = [mask(w) for w in self.tg.words(f.new, f.new_size // 4)]
        m = {}
        if uw == tw:
            m = {k: k for k in range(len(uw))}
        else:
            for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, uw, tw, autojunk=False).get_opcodes():
                if t == "equal":
                    for k in range(i2 - i1):
                        m[i1 + k] = j1 + k
        self.fn_align[f.idx] = m
        return m

    # --- data ----------------------------------------------------------------------------------

    def containing(self, addr, sec=None):
        """The US symbol that addr is in (the last one starting at or before it), or None."""
        sec = sec or self.us.section_of(addr)
        if sec not in self.by_sec:
            return None
        lst = self.by_sec[sec]
        k = bisect.bisect_right(self.starts[sec], addr) - 1
        while k >= 0:
            s = lst[k]
            if s.addr == addr or s.addr <= addr < s.addr + max(s.size, 1):
                # several symbols at one address: prefer one with a size
                return s
            if s.addr < addr and s.size == 0:
                k -= 1
                continue
            return None
        return None

    def port_data(self, relocs):
        sda2, sda = self.us.sda_bases(next(s.addr for s in self.syms if s.name == "__init_registers"))
        init_reg = next(s for s in self.syms if s.name == "__init_registers")
        tsda2, tsda = self.tg.sda_bases(init_reg.new)
        print(f"SDA bases: US r2 {sda2:08X} r13 {sda:08X}, {self.version} r2 {tsda2:08X} r13 {tsda:08X}")
        tbase = {2: tsda2, 13: tsda, 0: 0}
        code = {}
        for sec in CODE:
            for f in self.by_sec[sec]:
                if f.type == "function" and f.new is not None:
                    code[f.addr] = f
        code_starts = sorted(code)

        def site(p):
            """The target address of the instruction at US address p, or None."""
            k = bisect.bisect_right(code_starts, p) - 1
            if k < 0:
                return None
            f = code[code_starts[k]]
            if not f.addr <= p < f.addr + f.size:
                return None
            m = self.align_function(f)
            t = m.get((p - f.addr) // 4)
            return None if t is None else (f, f.new + 4 * t)

        votes = collections.defaultdict(collections.Counter)

        def vote(t, t2):
            self.vote(votes, t, t2)

        # Code references.
        has = collections.defaultdict(list)  # (function addr, target) -> ha sites
        for p, typ, t in relocs:
            if typ == R_PPC_ADDR16_HA and self.us.section_of(p) in CODE:
                has[t].append(p & ~3)
        for p, typ, t in relocs:
            if self.us.section_of(p) not in CODE:
                continue
            r = site(p & ~3)
            if r is None:
                continue
            f, p2 = r
            w2 = self.tg.word(p2)
            if typ == R_PPC_REL24:
                li = w2 & 0x3FFFFFC
                if li & 0x2000000:
                    li -= 0x4000000
                vote(t, p2 + li)
            elif typ == R_PPC_EMB_SDA21:
                vote(t, tbase[(w2 >> 16) & 31] + simm(w2 & 0xFFFF))
            elif typ == R_PPC_ADDR16_LO:
                cands = [h for h in has.get(t, []) if f.addr <= h < f.addr + f.size]
                before = [h for h in cands if h <= (p & ~3)]
                h = max(before) if before else (min(cands) if cands else None)
                if h is None:
                    continue
                rh = site(h)
                if rh is None:
                    continue
                hi = self.tg.word(rh[1]) & 0xFFFF
                vote(t, ((hi << 16) + simm(w2 & 0xFFFF)) & 0xFFFFFFFF)
        self.settle(votes, "ref")

    def port_textures(self):
        """TPL files embedded in .data, matched in order when both builds have as many of them."""
        def tpls(dol):
            a, s, o = dol.sec[".data"]
            b, out, i = dol.d[o:o + s], [], 0
            while (i := b.find(TPL_MAGIC, i)) >= 0:
                if i % 32 == 0:
                    out.append(a + i)
                i += 4
            return out
        us, tg = tpls(self.us), tpls(self.tg)
        if len(us) != len(tg):
            print(f"{len(us)} TPL files in GWRE01's .data but {len(tg)} in {self.version}: not matched")
            return
        pos = dict(zip(us, tg))
        for s in self.by_sec[".data"]:
            if s.new is None and s.addr in pos:
                s.new, s.new_size, s.how = pos[s.addr], s.size, "tpl"

    def vote(self, votes, t, t2):
        """A reference to US address t reads t2 in the other build: a vote for where t's symbol goes."""
        s = self.containing(t)
        if s is None or s.type == "function":
            return
        if self.tg.section_of(t2) != s.sec:
            return
        votes[s.idx][t2 - (t - s.addr)] += 4 if t == s.addr else 1

    def port_pointers(self, relocs):
        """Data references (pointer tables) of the objects placed so far."""
        self.pointer_sites = {p for p, typ, _ in relocs if typ == R_PPC_ADDR32}
        votes = collections.defaultdict(collections.Counter)
        for p, typ, t in relocs:
            if typ != R_PPC_ADDR32 or self.us.section_of(p) in CODE:
                continue
            s = self.containing(p)
            if s is None or s.new is None:
                continue
            t2 = self.tg.word(s.new + (p - s.addr))
            if t2 is not None:
                self.vote(votes, t, t2)
        return self.settle(votes, "data-ref")

    def settle(self, votes, how):
        n = 0
        for idx, c in votes.items():
            s = self.syms[idx]
            if s.new is not None:
                continue
            (addr, _), = c.most_common(1)
            s.new, s.new_size, s.how = addr, s.size, how
            n += 1
        return n

    def port_layout(self):
        """Place the rest between mapped neighbours."""
        placed = 0
        for sec, lst in self.by_sec.items():
            # The section's ends count as neighbours.
            ua, us_size, _ = self.us.sec[sec]
            ta, tsize, _ = self.tg.sec[sec]
            ends = (Anchor(ua, ta), Anchor(ua + us_size, ta + tsize))
            for k, s in enumerate(lst):
                if s.new is not None:
                    continue
                a = next((lst[i] for i in range(k - 1, -1, -1) if lst[i].new is not None), None) or ends[0]
                b = next((lst[i] for i in range(k + 1, len(lst)) if lst[i].new is not None), None) or ends[1]
                if a and b and b.new - a.new == b.addr - a.addr:
                    s.new, s.new_size, s.how = a.new + (s.addr - a.addr), s.size, "layout"
                    placed += 1
                    continue
                if sec in BSS:
                    continue
                for anchor in (a, b):
                    if anchor is None:
                        continue
                    t = anchor.new + (s.addr - anchor.addr)
                    if s.size and self.same_bytes(s, t):
                        s.new, s.new_size, s.how = t, s.size, "bytes"
                        placed += 1
                        break
        return placed

    def port_gaps(self):
        """A lone unplaced object between two placed ones takes the space between them, as long
        as it followed the first directly in GWRE01 (unreferenced zeros, kept by force_active)."""
        for sec, lst in self.by_sec.items():
            if sec in CODE:
                continue
            for k in range(1, len(lst) - 1):
                a, s, b = lst[k - 1], lst[k], lst[k + 1]
                if s.new is not None or a.new is None or b.new is None or not s.size:
                    continue
                if s.addr != a.addr + a.size:
                    continue
                start = a.new + a.new_size
                if b.new <= start:
                    continue
                # In initialized data, only zeros (padding-like objects): anything else may be
                # something new, like a jump table of a changed switch.
                if sec not in BSS and (any(self.us.read(s.addr, s.size)) or any(self.tg.read(start, b.new - start))):
                    continue
                s.new, s.new_size, s.how = start, b.new - start, "gap"

    def same_bytes(self, s, t):
        """Whether s's bytes are at t in the other build, apart from the pointers in them."""
        u = self.us.read(s.addr, s.size)
        v = self.tg.read(t, s.size)
        if u is None or v is None:
            return False
        if u == v:
            return True
        u, v = bytearray(u), bytearray(v)
        for k in range(s.size):
            p = s.addr + k - (s.addr + k) % 4
            if p in self.pointer_sites:
                # A pointer still points into the same section.
                if k == p - s.addr:
                    pu, pv = self.us.word(p), self.tg.word(t + k)
                    if pv is None or self.us.section_of(pu) != self.tg.section_of(pv):
                        return False
                u[k] = v[k] = 0
        return u == v

    def check(self):
        """Drop placements that overlap, or that leave their section."""
        bad = []
        for sec, lst in self.by_sec.items():
            placed = sorted((s for s in lst if s.new is not None), key=lambda s: (s.new, s.addr))
            ta, tsize, _ = self.tg.sec[sec]
            for s in placed:
                if not ta <= s.new <= ta + tsize:
                    bad.append(s)
            # Out of US order: usually a wrong vote. A symbol may still move within its own unit
            # (a reordered constant pool), as long as it stays among the unit's other symbols.
            order = sorted(placed, key=lambda s: s.addr)
            keep = set(id(s) for s, _ in longest_increasing([(s, (s.new, s.addr, i)) for i, s in enumerate(order)]))
            span = {}
            for s in order:
                if id(s) in keep:
                    u = self.unit_of(s)
                    lo, hi = span.get(u, (s.new, s.new))
                    span[u] = (min(lo, s.new), max(hi, s.new + s.size))
            for s in order:
                if id(s) in keep:
                    continue
                lo, hi = span.get(self.unit_of(s), (1, 0))
                if not (lo <= s.new and s.new + s.size <= hi):
                    bad.append(s)
        for s in bad:
            s.how = "dropped " + (s.how or "")
            s.new = None
        # A string is as long as it is in the other build.
        for s in self.syms:
            if s.new is not None and "data:string" in s.attrs and s.sec not in BSS:
                b = self.tg.read(s.new, 0x400) or self.tg.read(s.new, s.size) or b""
                if b"\0" in b:
                    s.new_size = b.index(b"\0") + 1
        # An embedded texture that ran up to the next object in GWRE01 still does: its size changed.
        # (Not other objects: the other build can have something new after them.)
        for sec, lst in self.by_sec.items():
            if sec in CODE:
                continue
            for s, nx in zip(lst, lst[1:]):
                if (s.how == "tpl" and nx.new is not None and nx.addr == s.addr + s.size
                        and nx.new > s.new):
                    s.new_size = nx.new - s.new
        # Clamp sizes that run into the next placed symbol.
        for sec, lst in self.by_sec.items():
            placed = sorted((s for s in lst if s.new is not None), key=lambda s: s.new)
            for s, nx in zip(placed, placed[1:]):
                if nx.new > s.new and s.new + s.new_size > nx.new:
                    s.new_size = nx.new - s.new
            if placed:
                ta, tsize, _ = self.tg.sec[sec]
                last = placed[-1]
                last.new_size = min(last.new_size, ta + tsize - last.new)

    def unit_of(self, s):
        """The name of the unit whose split range holds US symbol s, or None."""
        if not hasattr(self, "_ranges"):
            self._ranges = collections.defaultdict(list)
            for name, _, secs in self.units:
                for sec, start, end, _ in secs:
                    self._ranges[sec].append((start, end, name))
            for v in self._ranges.values():
                v.sort()
        r = self._ranges.get(s.sec, [])
        k = bisect.bisect_right(r, (s.addr, 0xFFFFFFFF, "")) - 1
        return r[k][2] if k >= 0 and r[k][0] <= s.addr < r[k][1] else None

    # --- output --------------------------------------------------------------------------------

    def map_address(self, addr, sec=None):
        """addr in the other build, through the symbol that starts there or contains it."""
        sec = sec or self.us.section_of(addr)
        lst = self.by_sec.get(sec, [])
        at = [s for s in lst if s.addr == addr and s.new is not None]
        if at:
            return at[0].new
        s = self.containing(addr, sec)
        if s is not None and s.new is not None:
            if s.type == "function":
                m = self.align_function(s)
                k = m.get((addr - s.addr) // 4)
                return None if k is None else s.new + 4 * k
            return s.new + (addr - s.addr)
        ua, us_size, _ = self.us.sec[sec]
        if addr == ua + us_size:
            ta, tsize, _ = self.tg.sec[sec]
            return ta + tsize
        return None

    def write_symbols(self, path):
        lines = []
        for s in self.syms:
            if s.new is None:
                continue
            attrs = s.attrs
            if s.new_size != s.size:
                attrs = re.sub(r"size:0x[0-9A-Fa-f]+", f"size:0x{s.new_size:X}", attrs)
            lines.append((self.section_order.index(s.sec), s.new, s.idx, f"{s.name} = {s.sec}:0x{s.new:08X};{attrs}"))
        for x in self.extra:
            m = re.match(r"\S+ = ([\w.]+):0x([0-9A-F]+);", x)
            lines.append((self.section_order.index(m.group(1)), int(m.group(2), 16), -1, x))
        lines.sort()
        with open(path, "w", newline="\n") as f:
            f.write("".join(l[3] + "\n" for l in lines))

    def write_splits(self, path):
        body, lost, ends = [], [], {}
        for name, attrs, secs in self.units:
            lines = []
            for sec, start, end, rest in secs:
                inside = [s for s in self.by_sec.get(sec, []) if start <= s.addr < end and s.new is not None]
                s2 = self.map_address(start, sec)
                if s2 is None and inside:
                    # With the padding that the range had before its first symbol.
                    first = min(inside, key=lambda s: s.addr)
                    s2 = min(s.new for s in inside)
                    if first.addr - start < 32:
                        s2 = min(s2, first.new - (first.addr - start))
                e2 = self.map_end(end, sec, start)
                if inside and e2 is not None:
                    e2 = max(e2, max(s.new + s.new_size for s in inside))
                if s2 is None or e2 is None or e2 < s2:
                    lost.append(f"{name} {sec} {start:08X}-{end:08X}")
                    continue
                if e2 == s2:
                    continue
                lines.append(f"\t{sec:<11} start:0x{s2:08X} end:0x{e2:08X}{rest}")
                ends[sec] = max(ends.get(sec, 0), e2)
            if lines:
                body += [f"{name}:"] + attrs + lines + [""]
        body = self.clamp_overlaps(body)
        out = []
        for line in self.split_header:
            # The padding before a section can be longer in the other build, so that only a larger
            # alignment puts it where it is there: raise it to the smallest that does.
            m = re.match(r"\t(\S+)(\s+type:\w+ align:)(\d+)(.*)$", line)
            if m and m.group(1) in self.tg.sec:
                align = int(m.group(3))
                ta = self.tg.sec[m.group(1)][0]
                prev = self.content_end_before(ta, ends)
                if prev is not None:
                    a = align
                    while a <= 32 and (prev + a - 1) // a * a != ta:
                        a *= 2
                    if a <= 32 and a != align:
                        align = a
                line = f"\t{m.group(1)}{m.group(2)}{align}{m.group(4)}"
            out.append(line)
        out += body
        with open(path, "w", newline="\n") as f:
            f.write("\n".join(out).rstrip("\n") + "\n")
        return lost

    def content_end_before(self, addr, ends):
        """Where the contents of the section before addr end in the other build: its last nonzero
        word (it can have code that no split range holds), or for .bss, its last split range."""
        before = [(a, name) for name, (a, s, o) in self.tg.sec.items() if a < addr]
        if not before:
            return None
        a, name = max(before)
        _, size, off = self.tg.sec[name]
        if off is None:
            return ends.get(name)
        k = size
        while k >= 4 and self.tg.d[off + k - 4:off + k] == b"\0\0\0\0":
            k -= 4
        return max(a + k, ends.get(name, 0))

    @staticmethod
    def clamp_overlaps(body):
        """Ends that run into the next range of the same section (padding guessed too long)."""
        ranges = collections.defaultdict(list)
        for k, line in enumerate(body):
            m = re.match(r"\t(\S+)\s+start:0x([0-9A-F]+) end:0x([0-9A-F]+)", line)
            if m:
                ranges[m.group(1)].append((int(m.group(2), 16), int(m.group(3), 16), k))
        for lst in ranges.values():
            lst.sort()
            for (s, e, k), (s2, _, _) in zip(lst, lst[1:]):
                if e > s2:
                    body[k] = body[k].replace(f"end:0x{e:08X}", f"end:0x{max(s, s2):08X}")
        return body

    def write_config(self, path):
        """GWRE01's config.yml with the other build's paths, hash and addresses."""
        import hashlib
        dol = os.path.join("orig", self.version, "sys", "main.dol")
        sha = hashlib.sha1(open(dol, "rb").read()).hexdigest().upper()
        placed = {s.name for s in self.syms if s.new is not None}
        text = open(os.path.join("config", "GWRE01", "config.yml")).read()
        text = text.replace("orig/GWRE01", f"orig/{self.version}").replace("config/GWRE01/", f"config/{self.version}/")
        text = text.replace("build/GWRE01", f"build/{self.version}")
        text = re.sub(r"^hash: \w+", f"hash: {sha}", text, flags=re.M)
        problems = []

        def addr(m):
            a = int(m.group(2), 16)
            b = self.map_address(a, m.group(1)[:-1] if m.group(1) else None)
            if b is None:
                problems.append(f"{a:08X}")
                return m.group(0)
            return f"{m.group(1) or ''}0x{b:08X}"
        out, lines, i = [], text.split("\n"), 0
        while i < len(lines):
            line = lines[i]
            # An add_relocations entry is three lines; drop it whole if its site or target is lost.
            if line.startswith("  - source: .text:") and i + 2 < len(lines):
                block = lines[i:i + 3]
                n = len(problems)
                block = [re.sub(r"([\w.]+:)?0x([0-9A-Fa-f]{8})", addr, x) for x in block]
                target = re.search(r'target: "([^"!]+)', block[2])
                if len(problems) > n or (target and target.group(1) not in placed):
                    problems.append("dropped add_relocations entry at " + lines[i].split()[-1])
                else:
                    out += block
                i += 3
                continue
            m = re.match(r"  - lbl_([0-9A-F]{8})\b", line)
            if m and f"lbl_{m.group(1)}" not in placed:
                # A gap between symbols, which the US source defines under this name: the same gap
                # in the other build gets the same name.
                a = int(m.group(1), 16)
                b = self.map_gap(a)
                if b is not None:
                    sec = self.us.section_of(a)
                    k = bisect.bisect_right(self.starts[sec], a)
                    size = self.by_sec[sec][k].addr - a
                    self.extra.append(f"lbl_{a:08X} = {sec}:0x{b:08X}; // type:object size:0x{size:X}")
                    out.append(line)
                    i += 1
                    continue
            m = re.match(r"\s*- (?:symbol: )?(\S+)", line)
            if m and (line.lstrip().startswith("- symbol:") or re.match(r"  - lbl_", line)) and m.group(1) not in placed:
                problems.append(f"dropped {m.group(1)} (not placed)")
                if line.lstrip().startswith("- symbol:"):  # extract entries are four lines
                    i += 4
                    continue
                i += 1
                continue
            if re.match(r"\s+(- )?(source|end): 0x", line):
                line = re.sub(r"()0x([0-9A-Fa-f]{8})", addr, line)
            out.append(line)
            i += 1
        with open(path, "w", newline="\n") as f:
            f.write("\n".join(out))
        with open(os.path.join(os.path.dirname(path), "build.sha1"), "w", newline="\n") as f:
            f.write(f"{sha}  build/{self.version}/main.dol\n")
        return problems

    def map_gap(self, addr):
        """addr, which no symbol covers, in the other build: as far after the symbol before it,
        when that symbol and the one after it are placed with the same space between them."""
        sec = self.us.section_of(addr)
        lst = self.by_sec.get(sec, [])
        k = bisect.bisect_right(self.starts[sec], addr)
        if k == 0 or k >= len(lst):
            return None
        a, b = lst[k - 1], lst[k]
        if a.new is None or b.new is None or b.new - a.new != b.addr - a.addr:
            return None
        return a.new + (addr - a.addr)

    def map_end(self, end, sec, start):
        e2 = self.map_address(end, sec)
        if e2 is not None:
            return e2
        # The end of the last symbol in the range, with the US padding after it.
        lst = [s for s in self.by_sec.get(sec, []) if start <= s.addr < end and s.new is not None]
        if not lst:
            return None
        last = max(lst, key=lambda s: s.addr)
        pad = end - last.addr - last.size
        return last.new + last.new_size + (pad if 0 < pad < 32 else 0)


class Anchor:
    """A section end, as a neighbour for port_layout()."""
    def __init__(self, addr, new):
        self.addr, self.new, self.size = addr, new, 0


def longest_increasing(pairs):
    """The longest subsequence of (item, key) pairs whose keys increase, in order."""
    tails, prev, idxs = [], [None] * len(pairs), []
    for i, (_, k) in enumerate(pairs):
        j = _bisect_keys(pairs, tails, k)
        if j > 0:
            prev[i] = tails[j - 1]
        if j == len(tails):
            tails.append(i)
        else:
            tails[j] = i
    out, i = [], tails[-1] if tails else None
    while i is not None:
        out.append(pairs[i])
        i = prev[i]
    return out[::-1]


def _bisect_keys(pairs, tails, k):
    lo, hi = 0, len(tails)
    while lo < hi:
        mid = (lo + hi) // 2
        if pairs[tails[mid]][1] < k:
            lo = mid + 1
        else:
            hi = mid
    return lo


def add_pads(version):
    """After a split: names dtk's padding-only gap objects (lbl_<addr> in symbols.txt) and keeps
    them with force_active. Nothing references them, so mwld strips them, and only the compiled
    units around them keep that padding in GWRE01."""
    order = [l.split()[0] for l in open(os.path.join("config", version, "splits.txt"))
             if l.startswith("\t") and "type:" in l]
    sym_path = os.path.join("config", version, "symbols.txt")
    yml_path = os.path.join("config", version, "config.yml")
    syms, yml = open(sym_path).read(), open(yml_path).read()
    for u in json.load(open(os.path.join("build", version, "config.json")))["units"]:
        m = re.match(r"auto_(\d+)_([0-9A-F]+)_(\w+)$", u["name"])
        if not (u["autogenerated"] and m):
            continue
        pad = f"pad_{m.group(1)}_{m.group(2)}_{m.group(3)}"
        found = [s for s in read_elf_symbols(u["object"]) if s[0] == pad]
        if not found:
            continue
        name, size = f"lbl_{m.group(2)}", found[0][3]
        print(f"{name}: padding in {order[int(m.group(1))]}, {size:#x} bytes")
        if f"{name} = " not in syms:
            syms += f"{name} = {order[int(m.group(1))]}:0x{m.group(2)}; // type:object size:0x{size:X}\n"
        if f"  - {name}" not in yml:
            yml = yml.replace("force_active:\n", f"force_active:\n  - {name} # padding that nothing references\n", 1)
    open(sym_path, "w", newline="\n").write(syms)
    open(yml_path, "w", newline="\n").write(yml)


def names_from_source(version):
    """After configuring and compiling the version: names the symbols that the port left to dtk, or
    put in the wrong place, from the units that configure.py links for it (they match). Each
    relocation of the split of such a unit gives the address of the name that the compiled object
    refers to there, for the names that the unit doesn't define itself; the data that it defines
    gives its names to the same addresses."""
    sym_path = os.path.join("config", version, "symbols.txt")
    syms = read_symbols(sym_path)
    header, units = read_splits(os.path.join("config", version, "splits.txt"))
    order = [l.split()[0] for l in header if l.startswith("\t")]
    by_name = collections.defaultdict(list)
    for s in syms:
        by_name[s.name].append(s)
    bases = {name: {sec[0]: sec[1] for sec in secs} for name, _, secs in units}
    # The units that configure.py links for this version (objdiff.json is written by configure.py).
    linked = {u["metadata"]["source_path"][len("src/"):] for u in json.load(open("objdiff.json"))["units"]
              if u.get("metadata", {}).get("complete")}
    votes = collections.defaultdict(collections.Counter)
    renames_only = {}
    for u in json.load(open(os.path.join("build", version, "config.json")))["units"]:
        src = os.path.join("build", version, "src", os.path.splitext(u["name"])[0] + ".o")
        if u["autogenerated"] or u["name"] not in bases or u["name"] not in linked or not os.path.exists(src):
            continue
        base = bases[u["name"]]
        # By instruction: the compiler puts a 16-bit relocation at its halfword, dtk at the word.
        # By the function (or object) that holds the relocation and its offset in it: the compiled
        # object can lay them out with other padding. And by instruction: the compiler puts a
        # 16-bit relocation at its halfword, dtk at the word. Only references to other units: the
        # unit's own symbols don't need the config's names.
        def keyed(path, externs_only):
            holders = collections.defaultdict(list)
            for name, sec, val, size in read_elf_symbols(path):
                if sec and size and not name.startswith("@"):
                    holders[sec].append((val, size, name))
            out = {}
            for s, o, typ, sym, a in read_elf_relocs(path):
                if externs_only and sym[1] is not None:
                    continue
                h = [x for x in holders.get(s, []) if x[0] <= o < x[0] + x[1]]
                if len(h) == 1:
                    out[(h[0][2], (o - h[0][0]) & ~3, typ)] = (sym, a)
            return out
        # A global that the unit defines and that the split only has an address name for: other
        # units' splits refer to it by that address name. (Only renames: the compiled object can
        # lay its data out with other padding than the split, so its offsets don't place symbols.)
        defined = {(nsec, val): name for name, nsec, val, _, bind in read_elf_symbols(src, True)
                   if bind == 1 and nsec in base and nsec not in CODE}
        for name, nsec, val, _, bind in read_elf_symbols(u["object"], True):
            if re.match(r"(fn|lbl)_[0-9A-F]{8}$", name) and (nsec, val) in defined:
                renames_only[name] = defined[(nsec, val)]
        ours = keyed(src, True)
        theirs = keyed(u["object"], False)
        for key, ((n, ssec, val), a) in theirs.items():
            if key not in ours:
                continue
            (name, _, _), a2 = ours[key]
            if name[:1] in ("@", ".") or name == n:
                continue
            if ssec is not None:
                if ssec not in base:
                    continue
                target = base[ssec] + val
            elif len(by_name.get(n, [])) == 1:
                target = by_name[n][0].addr
            else:
                continue
            votes[name][target + a - a2] += 1
    us = collections.defaultdict(list)
    for s in read_symbols(os.path.join("config", "GWRE01", "symbols.txt")):
        us[s.name].append(s)
    dol = Dol(os.path.join("orig", version, "sys", "main.dol"))
    at = collections.defaultdict(list)
    for s in syms:
        at[s.addr].append(s)
    changed = 0
    for name, c in sorted(votes.items()):
        if len(c) != 1:
            print(f"{name}: several addresses {', '.join(f'{x:08X}' for x in c)}, left")
            continue
        addr = next(iter(c))
        if any(s.addr == addr for s in by_name.get(name, [])):
            continue
        sec = dol.section_of(addr)
        auto = [s for s in at.get(addr, []) if re.match(r"(fn|lbl)_[0-9A-F]{8}$", s.name)]
        if by_name.get(name):
            for s in by_name[name]:
                print(f"{name}: {s.addr:08X} -> {addr:08X}")
                s.addr, s.sec = addr, sec
        elif auto:
            print(f"{auto[0].name} -> {name}")
            auto[0].name = name
        else:
            model = us.get(name, [None])[0]
            attrs = model.attrs if model and model.attrs else (" // type:label" if sec in CODE else " // type:object")
            print(f"{name}: new at {addr:08X}")
            syms.append(Sym(len(syms), name, sec, addr, attrs))
        changed += 1
    for old, name in sorted(renames_only.items()):
        if name in by_name or old not in by_name:
            continue
        for s in by_name[old]:
            s.name = name
        print(f"{old} -> {name}")
        changed += 1
    # Sizes that now run over the next symbol.
    per = collections.defaultdict(list)
    for s in syms:
        per[s.sec].append(s)
    for lst in per.values():
        lst.sort(key=lambda s: (s.addr, -s.size))
        for s, nx in zip(lst, lst[1:]):
            if s.size and nx.addr > s.addr and s.addr + s.size > nx.addr and nx.size:
                s.attrs = re.sub(r"size:0x[0-9A-Fa-f]+", f"size:0x{nx.addr - s.addr:X}", s.attrs)
    syms.sort(key=lambda s: (order.index(s.sec), s.addr, -s.size))
    with open(sym_path, "w", newline="\n") as f:
        f.write("".join(f"{s.name} = {s.sec}:0x{s.addr:08X};{s.attrs}\n" for s in syms))
    print(f"{changed} symbols named or moved")


def read_elf_symbols(path, binding=False):
    """[(name, section name or None, value, size)] of an ELF object's symbols, and with binding,
    each symbol's binding too (0 local, 1 global, 2 weak)."""
    d = open(path, "rb").read()
    shoff, = struct.unpack(">I", d[0x20:0x24])
    shentsize, shnum = struct.unpack(">HH", d[0x2E:0x32])
    secs = [struct.unpack(">10I", d[shoff + i * shentsize:shoff + i * shentsize + 40]) for i in range(shnum)]
    shstrndx, = struct.unpack(">H", d[0x32:0x34])
    names = [d[secs[shstrndx][4] + s[0]:d.index(b"\0", secs[shstrndx][4] + s[0])].decode() for s in secs]
    out = []
    for s in secs:
        if s[1] == 2:
            strtab = secs[s[6]][4]
            for k in range(s[5] // 16):
                nm, val, size, info, _, shn = struct.unpack(">IIIBBH", d[s[4] + 16 * k:s[4] + 16 * k + 16])
                sec = names[shn] if 0 < shn < 0xFF00 else None
                entry = (d[strtab + nm:d.index(b"\0", strtab + nm)].decode(), sec, val, size)
                out.append(entry + (info >> 4,) if binding else entry)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("version")
    ap.add_argument("--report", help="write the symbols left out, and how each was placed")
    ap.add_argument("--pads", action="store_true", help="after a split of the new config: keep its padding objects")
    ap.add_argument("--names", action="store_true",
                    help="after compiling the version's sources: name what the port left to dtk, from them")
    a = ap.parse_args()
    if a.pads:
        return add_pads(a.version)
    if a.names:
        return names_from_source(a.version)
    p = Porter(a.version)
    p.port_functions()
    relocs = us_relocations(p.units, p.section_order, p.syms)
    print(f"{len(relocs)} US relocations")
    p.port_data(relocs)
    p.port_textures()
    while p.port_pointers(relocs) + p.port_layout():
        pass
    p.port_gaps()
    p.check()
    out = os.path.join("config", a.version)
    os.makedirs(out, exist_ok=True)
    for x in p.write_config(os.path.join(out, "config.yml")):
        print("config.yml: " + x)
    p.write_symbols(os.path.join(out, "symbols.txt"))
    lost = p.write_splits(os.path.join(out, "splits.txt"))
    hows = collections.Counter((s.how or "unplaced").split()[0] if s.new is None and s.how else (s.how or "unplaced")
                               for s in p.syms)
    print(f"{len(p.syms)} symbols: " + ", ".join(f"{k} {v}" for k, v in hows.most_common()))
    changed = [s for s in p.syms if s.how == "code-changed"]
    print(f"{len(changed)} functions changed; {len(lost)} split ranges not placed")
    if a.report:
        with open(a.report, "w", newline="\n") as f:
            f.write("# split ranges not placed\n" + "".join(x + "\n" for x in lost))
            f.write("# functions whose code changed\n")
            for s in changed:
                f.write(f"{s.name} {s.addr:08X} {s.size:#x} -> {s.new:08X} {s.new_size:#x}\n")
            f.write("# symbols not placed\n")
            for s in p.syms:
                if s.new is None:
                    f.write(f"{s.name} {s.sec} {s.addr:08X} {s.size:#x} {s.how or ''}\n")


if __name__ == "__main__":
    main()
