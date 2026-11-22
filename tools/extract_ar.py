import os
import sys

# Extracts the members of a CodeWarrior .a (System V ar with odd member names) into a directory.
# GNU ar can't extract the debug MusyX library: its member names run into the path.
#   usage: extract_ar.py <lib.a> <out dir>
src, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
data = open(src, "rb").read()
assert data[:8] == b"!<arch>\n"
pos = 8
longnames = b""
while pos + 60 <= len(data):
    hdr = data[pos:pos + 60]
    name = hdr[:16].decode("latin-1").rstrip()
    size = int(hdr[48:58].decode().strip())
    body = data[pos + 60:pos + 60 + size]
    if name == "//":
        longnames = body
    elif name not in ("/", "/SYM64/"):
        if name.startswith("/") and name[1:].isdigit():
            off = int(name[1:])
            end = longnames.find(b"\n", off)
            name = longnames[off:end].decode("latin-1")
        name = name.rstrip("/").split("/")[-1]
        if name.endswith(".o") or ".o" in name:
            name = name[:name.index(".o") + 2]
        open(os.path.join(outdir, name), "wb").write(body)
        print(name, size)
    pos += 60 + size
    if pos % 2:
        pos += 1
