"""Find WRBS functions whose code also appears in another GameCube DOL.

Built to compare WRBS with 1080 Avalanche (GTEE01), the next NST game, which shares engine and sound code.
1080 ships with its NSTAssert messages, which name the function that they are in, so a WRBS function that matches
a 1080 function with an assert can borrow that name (as evidence, not proof: the code may have changed in between).

Instructions are compared masked: branch-and-link targets, lis immediates, and immediates of D-form instructions
whose base register is r2, r13 or a register loaded by lis (relocated addresses and small-data offsets differ).

Exact mode (default): search each WRBS function's masked bytes anywhere in the other DOL's text.
Fuzzy mode (--other-symbols): compare against the other DOL's functions (from a dtk symbols.txt, see
../1080-decomp/README.md for how to make one) with difflib, and keep the best match above --min-ratio.

For each match the script lists the strings that the other DOL's function references.

Usage:
  python tools/cross_game_match.py ../GTEE01/sys/main.dol [--all] [--csv out.csv]
  python tools/cross_game_match.py ../GTEE01/sys/main.dol --other-symbols path/to/symbols.txt [--min-ratio 0.6]
"""

import argparse
import difflib
import re
import struct
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WRBS_DOL = ROOT.parent / "GWRE01" / "sys" / "main.dol"
SYMBOLS = ROOT / "config" / "GWRE01" / "symbols.txt"

FUNC_RE = re.compile(r"^(\S+) = \.(?:text|init):0x([0-9A-Fa-f]+); // type:function size:0x([0-9A-Fa-f]+)")
UNNAMED_RE = re.compile(r"^(fn_|FUN_|lbl_)")
# "NSTAssert Fail: expr &&\"Name: msg\"", "Name(): msg", "Name: msg"
ASSERT_NAME_RE = re.compile(r'&&"([A-Za-z_][A-Za-z0-9_]*)(?:\(\))?\s*:')
PLAIN_NAME_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)(?:\(\))?\s*:\s")


class Dol:
    def __init__(self, path):
        self.data = Path(path).read_bytes()
        hdr = struct.unpack(">18I18I18I", self.data[:0xD8])
        self.sections = []  # (addr, size, file offset, is_text)
        for i in range(18):
            off, addr, size = hdr[i], hdr[18 + i], hdr[36 + i]
            if size:
                self.sections.append((addr, size, off, i < 7))
        self.sda_bases = self._find_sda_bases()

    def text_sections(self):
        return [s for s in self.sections if s[3]]

    def read(self, addr, size):
        for a, s, off, _ in self.sections:
            if a <= addr and addr + size <= a + s:
                return self.data[off + addr - a: off + addr - a + size]
        return None

    def words(self, addr, size):
        raw = self.read(addr, size)
        return None if raw is None else struct.unpack(f">{size // 4}I", raw)

    def _find_sda_bases(self):
        """r2 and r13 from the first lis/ori pairs that set them in the text (__init_registers)."""
        bases = {}
        for addr, size, off, _ in self.text_sections()[:2]:
            ws = struct.unpack(f">{size // 4}I", self.data[off:off + size])
            hi = {}
            for w in ws:
                op, rd, ra, imm = w >> 26, (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF
                if op == 15 and ra == 0 and rd in (2, 13):
                    hi[rd] = imm << 16
                elif op == 24 and rd in hi and ra == rd and ra not in bases:  # ori rA, rS, imm (rS in rd field)
                    bases[ra] = hi[rd] | imm
                if len(bases) == 2:
                    return bases
        return bases

    def cstring(self, addr, maxlen=300):
        for a, s, off, is_text in self.sections:
            if not is_text and a <= addr < a + s:
                raw = self.data[off + addr - a: off + min(addr - a + maxlen, s)]
                end = raw.find(b"\0")
                if end < 4:
                    return None
                raw = raw[:end]
                if all(32 <= c < 127 or c in (9, 10) for c in raw):
                    return raw.decode("ascii")
        return None


DFORM_IMM = {7, 8, 10, 11, 12, 13, 14, 15, 24, 25, 26, 27, 28, 29} | set(range(32, 56))
NO_RD_WRITE = {10, 11, 16, 18, 19, 36, 37, 38, 39, 44, 45, 47, 52, 53, 54, 55}


def mask_words(words):
    out = []
    lis_regs = set()
    for w in words:
        op, rd, ra = w >> 26, (w >> 21) & 31, (w >> 16) & 31
        m = w
        if op == 18:
            if w & 1:
                m = w & 0xFC000003
        elif op == 15:
            m = w & 0xFFFF0000
            if ra == 0:
                lis_regs.add(rd)
        elif op in DFORM_IMM and (ra in (2, 13) or ra in lis_regs):
            m = w & 0xFFFF0000
        if op != 15 and rd in lis_regs and op not in NO_RD_WRITE:
            lis_regs.discard(rd)
        out.append(m)
    return out


def string_refs(dol, addr, size):
    """Strings referenced in [addr, addr+size) by lis/addi pairs, r2/r13-relative addi, or addi from a register
    that holds a string pool base (MWCC loads the pool once and adds offsets to it).

    Register values are tracked in a straight line, ignoring branches, so this can miss or (rarely) invent a string.
    """
    val = {}  # register -> known address
    found = []
    for w in dol.words(addr, size):
        op, rd, ra, imm = w >> 26, (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF
        simm = imm - 0x10000 if imm & 0x8000 else imm
        if op == 15 and ra == 0:
            val[rd] = imm << 16
            continue
        if op == 14:
            base = val.get(ra, dol.sda_bases.get(ra) if ra in (2, 13) else None)
            if base is not None:
                v = (base + simm) & 0xFFFFFFFF
                val[rd] = v
                s = dol.cstring(v)
                if s and s not in found:
                    found.append(s)
                continue
        if op == 31 and ((w >> 1) & 0x3FF) == 444 and rd == ((w >> 11) & 31):  # mr rA, rS
            if rd in val:
                val[ra] = val[rd]
            else:
                val.pop(ra, None)
            continue
        if op not in NO_RD_WRITE:
            val.pop(rd, None)
            if op in (24, 25, 26, 27, 28, 29, 31):  # logical ops write rA
                val.pop(ra, None)
    return found


def name_from_strings(strs):
    """The function name that the function's own messages give, if they agree."""
    names = []
    for s in strs:
        m = ASSERT_NAME_RE.search(s) or PLAIN_NAME_RE.match(s)
        if m:
            names.append(m.group(1))
    if not names:
        return ""
    # most common, first seen wins ties
    best = max(dict.fromkeys(names), key=names.count)
    return best


def load_functions(path):
    funcs = []
    for line in Path(path).read_text().splitlines():
        m = FUNC_RE.match(line)
        if m:
            funcs.append((m.group(1), int(m.group(2), 16), int(m.group(3), 16)))
    return funcs


def exact(wrbs, other, funcs, args):
    blobs = []
    for addr, size, off, _ in other.text_sections():
        ws = struct.unpack(f">{size // 4}I", other.data[off:off + size])
        blobs.append((addr, struct.pack(f">{len(ws)}I", *mask_words(ws))))
    rows = []
    for name, addr, size in funcs:
        ws = wrbs.words(addr, size)
        if ws is None:
            continue
        needle = struct.pack(f">{len(ws)}I", *mask_words(ws))
        hits = []
        for base, blob in blobs:
            start = 0
            while (i := blob.find(needle, start)) >= 0:
                if i % 4 == 0:
                    hits.append(base + i)
                start = i + 1
        if hits:
            strs = string_refs(other, hits[0], size)
            rows.append((name, addr, size, " ".join(f"{h:08X}" for h in hits), 1.0, name_from_strings(strs), strs))
    return rows


def other_tus(other, others):
    """Source file of each of the other DOL's functions, from the __FILE__ strings that it references.

    A function between two functions of the same file gets that file too; the rest stay unknown.
    """
    tus = []
    for _, oaddr, osize, *_ in others:
        files = [s for s in string_refs(other, oaddr, osize) if re.fullmatch(r"[\w.]+\.c", s)]
        tus.append(files[0] if files else "")
    known = [i for i, t in enumerate(tus) if t]
    for a, b in zip(known, known[1:]):
        if tus[a] == tus[b]:
            for i in range(a + 1, b):
                tus[i] = tus[a] + "?"  # inferred from its neighbours
    return tus


def fuzzy(wrbs, other, funcs, args):
    others = []
    for oname, oaddr, osize in load_functions(args.other_symbols):
        ws = other.words(oaddr, osize)
        if ws:
            others.append((oname, oaddr, osize, mask_words(ws)))
    tus = other_tus(other, others)
    k = 4
    index = defaultdict(set)
    for i, (_, _, _, mw) in enumerate(others):
        for j in range(len(mw) - k + 1):
            index[tuple(mw[j:j + k])].add(i)

    rows = []
    for name, addr, size in funcs:
        ws = wrbs.words(addr, size)
        if ws is None:
            continue
        mw = mask_words(ws)
        votes = defaultdict(int)
        grams = {tuple(mw[j:j + k]) for j in range(len(mw) - k + 1)}
        for g in grams:
            cands = index.get(g)
            if cands and len(cands) < 50:  # skip grams that are everywhere (prologues, epilogues)
                for c in cands:
                    votes[c] += 1
        best = None
        for c, _ in sorted(votes.items(), key=lambda x: -x[1])[:8]:
            o = others[c]
            sm = difflib.SequenceMatcher(None, mw, o[3], autojunk=False)
            r = sm.ratio()
            if best is None or r > best[0]:
                best = (r, c)
        if best and best[0] >= args.min_ratio:
            r, c = best
            oname, oaddr, osize, _ = others[c]
            strs = string_refs(other, oaddr, osize)
            where = f"{oaddr:08X}/{osize:X} {tus[c]}".strip()
            rows.append((name, addr, size, where, r, name_from_strings(strs), strs))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("other_dol")
    ap.add_argument("--other-symbols", help="dtk symbols.txt of the other DOL: enables fuzzy mode")
    ap.add_argument("--min-ratio", type=float, default=0.6)
    ap.add_argument("--min-size", type=lambda x: int(x, 0), default=0x20)
    ap.add_argument("--all", action="store_true", help="also list WRBS functions that already have names")
    ap.add_argument("--csv")
    ap.add_argument("--dump-other", action="store_true",
                    help="list the other DOL's functions with their source file and assert name (needs --other-symbols)")
    args = ap.parse_args()

    wrbs = Dol(WRBS_DOL)
    other = Dol(args.other_dol)
    if args.dump_other:
        # the other DOL's functions with the name and source file that their strings give
        others = [(n, a, s, None) for n, a, s in load_functions(args.other_symbols)]
        tus = other_tus(other, others)
        for (n, a, s, _), tu in zip(others, tus):
            strs = string_refs(other, a, s)
            print(f"{a:08X}\t{s:X}\t{tu}\t{name_from_strings(strs)}\t" + " | ".join(x.replace("\n", "\\n") for x in strs)[:200])
        return
    funcs = [f for f in load_functions(SYMBOLS) if f[2] >= args.min_size]
    rows = (fuzzy if args.other_symbols else exact)(wrbs, other, funcs, args)

    for name, addr, size, where, r, oname, strs in rows:
        if not args.all and not UNNAMED_RE.match(name):
            continue
        s = " | ".join(x.replace("\n", "\\n") for x in strs[:2])
        print(f"{addr:08X} {size:5X} {name:36s} {r:4.2f} -> {where:15s} {oname:28s} {s[:120]}")
    print(f"# {len(rows)} WRBS functions (>= {args.min_size:#x} bytes) matched in {args.other_dol}", file=sys.stderr)
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="\n") as f:
            f.write("wrbs_addr\tsize\twrbs_name\tratio\tother\tother_name\tother_strings\n")
            for name, addr, size, where, r, oname, strs in rows:
                s = " | ".join(x.replace("\n", "\\n").replace("\t", " ") for x in strs)
                f.write(f"{addr:08X}\t{size:X}\t{name}\t{r:.2f}\t{where}\t{oname}\t{s}\n")


if __name__ == "__main__":
    main()
