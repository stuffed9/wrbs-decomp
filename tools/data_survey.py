"""Survey the data sections of every incomplete game unit with objdiff-cli.

For each data section: the target (split) size, our size, objdiff's match, and the kind of difference:
  ok        100%
  pad N     the only differences are N trailing zero bytes in the target (the split includes alignment padding);
            objdiff can put a gap from the middle at the end, so check that the last symbol really ends early
            (wrAnimData: the 4 bytes before its first jump table were a TU boundary, see linking-a-tu.md)
  diff      other differences
  no-target our .o has the section, the split doesn't
  no-base   the split has it, our .o doesn't
usage: tools/data_survey.py [UNIT...]   (default: every unit that is not complete; run from wrbs-decomp after building)
"""
import base64
import json
import os
import subprocess
import sys

OBJDIFF = os.path.abspath("build/tools/objdiff-cli.exe")
rep = json.load(open("build/GWRE01/report.json"))
units = sys.argv[1:]
if not units:
    for u in rep["units"]:
        m = u["measures"]
        if u.get("metadata", {}).get("auto_generated"):
            continue
        if m.get("complete_code_percent", 0) == 100.0:
            continue
        units.append(u["name"].split("/", 1)[1])

totals = {}
for unit in units:
    os.makedirs("build/GWRE01/objdiff", exist_ok=True)
    out = "build/GWRE01/objdiff/%s.json" % unit
    r = subprocess.run([OBJDIFF, "diff", "-p", ".", "-u", "main/" + unit, "-o", out], capture_output=True)
    if r.returncode:
        print(unit, "objdiff failed", r.stderr.decode()[-200:])
        continue
    d = json.load(open(out))

    def secs(side):
        o = d.get(side) or {"sections": [], "symbols": []}
        res = {}
        for s in o["sections"]:
            if s.get("kind") in ("SECTION_DATA", "SECTION_BSS"):
                res[s["name"]] = (int(s["size"]), s.get("match_percent"))
        return res, o

    L, lo = secs("left")
    R, ro = secs("right")
    for name in sorted(set(L) | set(R)):
        if name in (".ctors", ".dtors"):
            continue
        if name not in L:
            kind = "no-target"
        elif name not in R:
            kind = "no-base"
        elif L[name][1] == 100.0:
            kind = "ok"
        else:
            kind = "diff"
            sym = next((s for s in lo["symbols"] if s["name"] == "[%s-0]" % name), None)
            if sym and sym.get("data_diff"):
                off = 0
                bad = []
                for x in sym["data_diff"]:
                    sz = int(x.get("size", 0))
                    if x.get("kind"):
                        bad.append((off, sz, x.get("kind"), x.get("data")))
                    off += sz
                if (len(bad) == 1 and bad[0][2] == "DIFF_DELETE" and bad[0][0] + bad[0][1] == L[name][0]
                        and (not bad[0][3] or not any(base64.b64decode(bad[0][3])))):
                    kind = "pad %d" % bad[0][1]
        tsize = L.get(name, (0,))[0]
        bsize = R.get(name, (0,))[0]
        print("%-22s %-8s %8d %8d %-10s %s" % (unit, name, tsize, bsize, kind,
                                               "" if name not in L else L[name][1]))
        k = kind.split()[0]
        totals[k] = totals.get(k, 0) + (tsize if k != "no-target" else bsize)
print("bytes by kind:", totals)
