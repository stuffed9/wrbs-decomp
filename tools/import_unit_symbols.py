"""Import our named data objects of unlinked units into symbols.txt, so that objdiff pairs them.

For each unit that isn't complete (or that is named on the command line) and each of its split data sections, reads our .o's named objects (not @N
literals, section symbols, pool bases or function-local statics) and puts each in symbols.txt at
split start + offset with our size:
  - a dtk symbol at the same address takes our name and size (keeping its align:),
  - a dtk symbol (lbl_, jumptable_, gap_) that starts before and runs into our object ends where ours starts,
  - a dtk symbol that starts inside our object is removed,
  - a symbol with a real name that differs from ours, or that starts inside our object, is a conflict:
    the unit's section is left alone and reported.
Prints a summary; --write writes symbols.txt.
usage: tools/import_unit_symbols.py [--literals] [--write] [UNIT...]   (run from wrbs-decomp after building;
       then check the padding again ("Splitting data" in docs/matching/linking-a-tu.md), build and check the DOL hash)
"""
import json
import os
import re
import subprocess
import sys

OBJDUMP = os.path.abspath("build/binutils/powerpc-eabi-objdump.exe")
DATA_SECTIONS = (".data", ".rodata", ".bss", ".sdata", ".sbss", ".sdata2")
write = "--write" in sys.argv
literals = "--literals" in sys.argv  # also our @N literals, string pools and jump tables
only = [a for a in sys.argv[1:] if not a.startswith("--")]


def is_auto(name):
    # dtk's labels, and our older names that carry their address (DiscErrorMsgTexPalette_80181440)
    return bool(re.match(r"^(lbl_|jumptable_|gap_|@)", name) or re.search(r"_[0-9A-Fa-f]{8}$", name))


rep = json.load(open("build/GWRE01/report.json"))
units = []
for u in rep["units"]:
    m = u["measures"]
    n = u["name"].split("/", 1)[1]
    # a unit named on the command line is taken even when complete (a newly linked unit)
    if u.get("metadata", {}).get("auto_generated") or (m.get("complete_code_percent", 0) == 100.0 and n not in only):
        continue
    if not only or n in only:
        units.append(n)

splits = {}
cur = None
for line in open("config/GWRE01/splits.txt"):
    if line.rstrip().endswith(":") and not line.startswith("\t"):
        cur = line.strip()[:-1]
    m = re.match(r"\t(\.\w+)\s+start:0x(\w+) end:0x(\w+)", line)
    if m:
        splits[(cur, m.group(1))] = (int(m.group(2), 16), int(m.group(3), 16))

raw = open("config/GWRE01/symbols.txt", "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in raw else "\n"
lines = raw.split(nl)
sym_re = re.compile(r"^(\S+) = (\.\w+):0x([0-9A-Fa-f]+); // (.*)$")


def parse(i):
    m = sym_re.match(lines[i])
    if not m:
        return None
    sm = re.search(r"size:0x([0-9A-Fa-f]+)", m.group(4))
    return {"i": i, "name": m.group(1), "sec": m.group(2), "addr": int(m.group(3), 16),
            "size": int(sm.group(1), 16) if sm else 0, "attrs": m.group(4)}


all_names = {}
for i in range(len(lines)):
    s = parse(i)
    if s:
        all_names.setdefault(s["name"], []).append(s["addr"])

edits = {}      # line index -> new line or None (delete)
inserts = []    # (sec, addr, line)
summary = []
for unit in units:
    o = "build/GWRE01/src/%s.o" % unit
    if not os.path.exists(o):
        continue
    out = subprocess.run([OBJDUMP, "-t", o], capture_output=True, text=True).stdout
    ours = {}
    for l in out.splitlines():
        m = re.match(r"^([0-9a-f]{8}) (.{7}) (\S+)\s+([0-9a-f]{8}) (\S+)$", l)
        if not m or m.group(3) not in DATA_SECTIONS:
            continue
        name = m.group(5)
        if (name.startswith("@") and not literals) or name.startswith("...") or name == m.group(3) or "$" in name:
            continue
        flags = m.group(2)
        if "O" not in flags:
            continue
        ours.setdefault(m.group(3), []).append((int(m.group(1), 16), int(m.group(4), 16), name, flags[0] == "l"))
    for sec, objs in ours.items():
        rng = splits.get((unit + ".c", sec))
        if not rng:
            continue
        start, end = rng
        targets = [s for s in (parse(i) for i in range(len(lines))) if s and s["sec"] == sec
                   and s["addr"] < end and s["addr"] + max(s["size"], 1) > start]
        conflicts = []
        plan = []
        local_edits = {}
        ours_at = {start + off: name for off, size, name, local in objs}
        for off, size, name, local in sorted(objs):
            a = start + off
            b = a + size
            if b > end:
                conflicts.append("%s runs past the split" % name)
                continue
            if not name.startswith("@") and name in all_names and a not in all_names[name]:
                conflicts.append("%s is already at 0x%X" % (name, all_names[name][0]))
                continue
            same = [t for t in targets if t["addr"] == a]
            if name.startswith("@") and same and same[0]["name"].startswith("@") and same[0]["name"] != name:
                conflicts.append("%s vs %s at 0x%X" % (name, same[0]["name"], a))
                continue
            if same and same[0]["name"] != name and not is_auto(same[0]["name"]):
                conflicts.append("%s vs %s at 0x%X" % (name, same[0]["name"], a))
                continue
            for t in targets:
                if t["addr"] in ours_at and t["addr"] != a:
                    continue  # at one of ours, which gets our name and size
                if t["name"].startswith("jumptable_") and (t["addr"] < a < t["addr"] + t["size"] or a < t["addr"] < b):
                    conflicts.append("%s cuts %s: our offsets differ" % (name, t["name"]))
                    continue
                if t["addr"] < a < t["addr"] + t["size"]:
                    if is_auto(t["name"]):
                        prev = local_edits.get(t["i"])
                        # a label that starts inside an earlier object of ours goes, whatever later ones say
                        if not (prev and (prev[0] == "delete" or prev[0] == "shrink" and prev[1] <= a - t["addr"])):
                            local_edits[t["i"]] = ("shrink", a - t["addr"])
                    else:
                        conflicts.append("%s (0x%X+0x%X) runs into %s" % (t["name"], t["addr"], t["size"], name))
                elif a < t["addr"] < b:
                    if is_auto(t["name"]):
                        local_edits[t["i"]] = ("delete", None)
                    else:
                        conflicts.append("%s inside %s" % (t["name"], name))
            scope = " scope:local" if local and name.startswith("@") else ""
            if same:
                attrs = re.sub(r"size:0x[0-9A-Fa-f]+", "size:0x%X" % size, same[0]["attrs"], count=1)
                if local and name.startswith("@") and "scope:local" not in attrs:
                    attrs = attrs.replace("size:0x%X" % size, "size:0x%X scope:local" % size, 1)
                newl = "%s = %s:0x%08X; // %s" % (name, sec, a, attrs)
                if newl != lines[same[0]["i"]]:
                    local_edits[same[0]["i"]] = ("set", newl)
            else:
                plan.append((sec, a, "%s = %s:0x%08X; // type:object size:0x%X%s" % (name, sec, a, size, scope)))
        if conflicts:
            summary.append("%-18s %-7s CONFLICT, left alone: %s" % (unit, sec, "; ".join(conflicts[:3])))
            continue
        n_set = sum(1 for v in local_edits.values() if v[0] == "set")
        summary.append("%-18s %-7s %d named, %d at existing symbols, %d new, %d shrunk, %d removed" % (
            unit, sec, len(objs), n_set, len(plan), sum(1 for v in local_edits.values() if v[0] == "shrink"),
            sum(1 for v in local_edits.values() if v[0] == "delete")))
        for i, (kind, val) in local_edits.items():
            if kind == "delete":
                edits[i] = None
            elif kind == "shrink":
                if edits.get(i, "") is not None:
                    edits[i] = re.sub(r"size:0x[0-9A-Fa-f]+", "size:0x%X" % val, lines[i], count=1)
            else:
                edits[i] = val
        inserts.extend(plan)

print("\n".join(summary))
if write:
    new = []
    for i, l in enumerate(lines):
        if i in edits:
            if edits[i] is not None:
                new.append(edits[i])
        else:
            new.append(l)
    # insert new symbols before the first symbol of the same section at a higher address
    for sec, a, line in sorted(inserts, key=lambda x: (x[0], x[1])):
        pos = None
        for k, l in enumerate(new):
            m = sym_re.match(l)
            if m and m.group(2) == sec and int(m.group(3), 16) > a:
                pos = k
                break
        if pos is None:
            pos = max(k for k, l in enumerate(new) if (sym_re.match(l) or [None, None, ""])[2] == sec) + 1
        new.insert(pos, line)
    open("config/GWRE01/symbols.txt", "wb").write(nl.join(new).encode("utf-8"))
    print("wrote: %d lines changed, %d inserted" % (len(edits), len(inserts)))
