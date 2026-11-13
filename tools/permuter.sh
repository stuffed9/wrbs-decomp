#!/bin/bash
# Runs decomp-permuter on a directory made by tools/permuter_setup.py.
# Run from wrbs-decomp.
#   usage: tools/permuter.sh <function> [permuter args, e.g. -j24 --debug]
fn=$1; shift
export PATH="$(cygpath -u "$PWD")/build/binutils:$PATH"
# The permuter writes thousands of temp files per minute. Keeping them in one folder lets that folder
# be excluded from antivirus scanning, which otherwise eats a lot of CPU.
tmp="$(cygpath -w "$PWD/build/permuter/tmp" 2>/dev/null || echo "$PWD/build/permuter/tmp")"
mkdir -p build/permuter/tmp
export TMPDIR="$tmp" TMP="$tmp" TEMP="$tmp"
exec ../venv/Scripts/python.exe ../tools/decomp-permuter/permuter.py "build/permuter/$fn" "$@"
