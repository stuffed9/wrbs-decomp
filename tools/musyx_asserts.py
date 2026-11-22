"""Lists the OSPanic (assert) and OSReport (debug message) calls of each function in a MusyX debug object.

The MusyX SDK's debug library (musyxD.a) keeps the asserts and debug messages that the release
build compiles to nothing; they still count as statements for MWCC's inlining gate, so the
source needs them where the debug build has them.
For each call it prints the function, the kind and, for an assert, its source line.

  usage: musyx_asserts.py <debug .o>
  e.g.:  musyx_asserts.py build/musyxlib/dbg/stream.o
Extract the debug objects with tools/extract_ar.py.
"""
import os
import re
import subprocess
import sys

OBJDUMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "binutils", "powerpc-eabi-objdump.exe")


def main():
    dis = subprocess.run([OBJDUMP, "-dr", sys.argv[1]], capture_output=True, text=True).stdout
    cur = None
    line_no = None
    for line in dis.splitlines():
        m = re.match(r"^[0-9a-f]+ <([^>]+)>:", line)
        if m:
            cur, line_no = m.group(1), None
            continue
        if "R_PPC_REL24" in line:
            if line.rstrip().endswith("OSPanic"):
                print("%-28s assert line %s" % (cur, line_no))
            elif line.rstrip().endswith("OSReport"):
                print("%-28s report" % cur)
            continue
        m = re.search(r"\tli\s+r4,(-?\d+)\s*$", line)
        if m:
            line_no = int(m.group(1))


main()
