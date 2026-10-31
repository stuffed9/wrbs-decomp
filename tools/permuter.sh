#!/bin/bash
# Runs decomp-permuter on a directory made by tools/permuter_setup.py.
# Run from wrbs-decomp.
#   usage: tools/permuter.sh <function> [permuter args, e.g. -j8 --debug]
fn=$1; shift
export PATH="$PWD/build/binutils:$PATH"
exec ../venv/Scripts/python.exe ../tools/decomp-permuter/permuter.py "build/permuter/$fn" "$@"
