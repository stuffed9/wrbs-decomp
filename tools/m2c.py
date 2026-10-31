#!/usr/bin/env python3
# Runs m2c (../tools/m2c) on one function, with our src/<unit>.c as context so it knows
# the types and prototypes. Run from wrbs-decomp.
#   usage: m2c.py <unit> <function> [m2c args]
#   e.g.   m2c.py wrSoundQueue QueueVoiceSfx

import os
import subprocess
import sys

from permuter_setup import BUILD, preprocess


def main():
    unit, fn = sys.argv[1], sys.argv[2]
    ctx = os.path.join("build", "m2c", unit + ".ctx.c")
    os.makedirs(os.path.dirname(ctx), exist_ok=True)
    src = f"src/{unit}.c"
    with open(ctx, "w") as f:
        f.write(preprocess(src) if os.path.exists(src) else "")
    subprocess.run([sys.executable, os.path.join("..", "tools", "m2c", "m2c.py"),
                    "--target", "ppc-mwcc-c", "--context", ctx, "--function", fn,
                    *sys.argv[3:], os.path.join(BUILD, "asm", unit + ".s")])


if __name__ == "__main__":
    main()
