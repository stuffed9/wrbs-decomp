"""Runs m2c on a function with a jump table, in a unit whose .data isn't split yet.

m2c fails with `Cannot find jtbl target` when the table isn't in the asm. This copies the function's asm, puts a
label before each table target, and appends the table as a local object, as described in docs/matching/tools.md.

usage: python tools/m2c_jumptable.py <unit> <function> <table symbol> [<more table symbols>...]
The table entries are read from the DOL through symbols.txt (dump_data.py), so the table symbol must be in it.
Writes build/m2c/<function>.jt.s and prints the m2c output.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable


def table_targets(table: str, fn: str) -> list[int]:
    """Returns the offsets in `fn` of the entries of `table`, from dump_data.py's output."""
    syms = (ROOT / "config/GWRE01/symbols.txt").read_text(encoding="utf-8")
    m = re.search(r"^%s = \.\w+:0x([0-9A-Fa-f]+); // .*size:0x([0-9A-Fa-f]+)" % re.escape(table), syms, re.M)
    if not m:
        sys.exit(f"{table} not found in symbols.txt")
    start, size = int(m.group(1), 16), int(m.group(2), 16)
    out = subprocess.run(
        [PY, str(ROOT / "tools/dump_data.py"), hex(start), hex(start + size)],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    offs = [int(x, 16) for x in re.findall(r"\(u8\*\)%s \+ 0x([0-9A-Fa-f]+)" % re.escape(fn), out)]
    if len(offs) != size // 4:
        sys.exit(f"{table}: expected {size // 4} entries pointing into {fn}, got {len(offs)}:\n{out}")
    return offs


def main() -> None:
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    unit, fn, tables = sys.argv[1], sys.argv[2], sys.argv[3:]
    lines = (ROOT / f"build/GWRE01/asm/{unit}.s").read_text(encoding="utf-8").split("\n")
    s = next(i for i, l in enumerate(lines) if l.startswith(f".fn {fn},"))
    e = next(i for i in range(s, len(lines)) if lines[i].startswith(f".endfn {fn}"))
    base = int(re.match(r"/\* ([0-9A-F]{8}) ", lines[s + 1]).group(1), 16)
    entries = {t: [base + o for o in table_targets(t, fn)] for t in tables}
    targets = {a for v in entries.values() for a in v}

    body = []
    for l in lines[s : e + 1]:
        m = re.match(r"/\* ([0-9A-F]{8}) ", l)
        if m and int(m.group(1), 16) in targets:
            body.append(".L_%08X:" % int(m.group(1), 16))
        body.append(l)
    out = [l for l in lines[:5] if l.startswith(".include")] + [".text"] + body
    for t, addrs in entries.items():
        out += [".data", f".obj {t}, local"] + ["    .4byte .L_%08X" % a for a in addrs] + [f".endobj {t}"]
    asm = ROOT / f"build/m2c/{fn}.jt.s"
    asm.parent.mkdir(parents=True, exist_ok=True)
    asm.write_text("\n".join(out) + "\n", encoding="utf-8")

    ctx = ROOT / f"build/m2c/{unit}.ctx.c"
    if not ctx.exists():
        # tools/m2c.py writes the context; run it once on any function of the unit.
        subprocess.run([PY, str(ROOT / "tools/m2c.py"), unit, fn], cwd=ROOT, capture_output=True)
    subprocess.run(
        [PY, str(ROOT.parent / "tools/m2c/m2c.py"), "--target", "ppc-mwcc-c", "--context", str(ctx),
         "--function", fn, str(asm)],
        cwd=ROOT, check=False,
    )


if __name__ == "__main__":
    main()
