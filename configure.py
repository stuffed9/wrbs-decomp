#!/usr/bin/env python3

###
# Generates build files for the project.
# This file also includes the project configuration,
# such as compiler flags and the object matching status.
#
# Usage:
#   python3 configure.py
#   ninja
#
# Append --help to see available options.
###

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List

from tools.project import (
    Object,
    ProgressCategory,
    ProjectConfig,
    calculate_progress,
    generate_build,
    is_windows,
)

# Game versions. VERSIONS[0] is the default; config/<version>/ holds each one's dtk config.
# The JP, demo and PAL configs were made from GWRE01's by tools/port_version.py.
DEFAULT_VERSION = 0
VERSIONS = [
    "GWRE01",  # USA
    "GWRJ01",  # Japan
    "WR0925KUS",  # the US kiosk demo of Sept 25 2001 (its image on the G99E01 disc)
    "GWRP01",  # Europe
]

# The VERSION define: builds numbered in the order they were made, so that the source can say
# "#if VERSION >= VERSION_USA" for a change that every later build kept (see include/version.h).
VERSION_NUMBERS = {
    "GWRJ01": 0,
    "GWRE01": 1,
    "WR0925KUS": 2,
    "GWRP01": 3,
}

parser = argparse.ArgumentParser()
parser.add_argument(
    "mode",
    choices=["configure", "progress"],
    default="configure",
    help="script mode (default: configure)",
    nargs="?",
)
parser.add_argument(
    "-v",
    "--version",
    choices=VERSIONS,
    type=str.upper,
    default=VERSIONS[DEFAULT_VERSION],
    help="version to build",
)
parser.add_argument(
    "--build-dir",
    metavar="DIR",
    type=Path,
    default=Path("build"),
    help="base build directory (default: build)",
)
parser.add_argument(
    "--binutils",
    metavar="BINARY",
    type=Path,
    help="path to binutils (optional)",
)
parser.add_argument(
    "--compilers",
    metavar="DIR",
    type=Path,
    help="path to compilers (optional)",
)
parser.add_argument(
    "--map",
    action="store_true",
    help="generate map file(s)",
)
parser.add_argument(
    "--debug",
    action="store_true",
    help="build with debug info (non-matching)",
)
if not is_windows():
    parser.add_argument(
        "--wrapper",
        metavar="BINARY",
        type=Path,
        help="path to wibo or wine (optional)",
    )
parser.add_argument(
    "--dtk",
    metavar="BINARY | DIR",
    type=Path,
    help="path to decomp-toolkit binary or source (optional)",
)
parser.add_argument(
    "--objdiff",
    metavar="BINARY | DIR",
    type=Path,
    help="path to objdiff-cli binary or source (optional)",
)
parser.add_argument(
    "--sjiswrap",
    metavar="EXE",
    type=Path,
    help="path to sjiswrap.exe (optional)",
)
parser.add_argument(
    "--ninja",
    metavar="BINARY",
    type=Path,
    help="path to ninja binary (optional)",
)
parser.add_argument(
    "--verbose",
    action="store_true",
    help="print verbose output",
)
parser.add_argument(
    "--non-matching",
    dest="non_matching",
    action="store_true",
    help="builds equivalent (but non-matching) or modded objects",
)
parser.add_argument(
    "--warn",
    dest="warn",
    type=str,
    choices=["all", "off", "error"],
    help="how to handle warnings",
)
parser.add_argument(
    "--no-progress",
    dest="progress",
    action="store_false",
    help="disable progress calculation",
)
args = parser.parse_args()

config = ProjectConfig()
config.version = str(args.version)
version_num = VERSION_NUMBERS[config.version]

# Apply arguments
config.build_dir = args.build_dir
config.dtk_path = args.dtk
config.objdiff_path = args.objdiff
config.binutils_path = args.binutils
config.compilers_path = args.compilers
config.generate_map = args.map
config.non_matching = args.non_matching
config.sjiswrap_path = args.sjiswrap
config.ninja_path = args.ninja
config.progress = args.progress
if not is_windows():
    config.wrapper = args.wrapper
# Don't build asm unless we're --non-matching
if not config.non_matching:
    config.asm_dir = None

# Tool versions
config.binutils_tag = "2.42-2"
config.compilers_tag = "20251118"
config.dtk_tag = "v1.9.1"
config.objdiff_tag = "v3.8.3"
config.sjiswrap_tag = "v1.2.2"
config.wibo_tag = "1.0.3"

# Project
config.config_path = Path("config") / config.version / "config.yml"
config.check_sha_path = Path("config") / config.version / "build.sha1"
config.asflags = [
    "-mgekko",
    "--strip-local-absolute",
    "-I include",
    f"-I build/{config.version}/include",
    f"--defsym VERSION={version_num}",
]
config.ldflags = [
    "-fp hardware",
    "-nodefaults",
]
if args.debug:
    config.ldflags.append("-g")  # Or -gdwarf-2 for Wii linkers
if args.map:
    config.ldflags.append("-mapunused")
    # config.ldflags.append("-listclosure") # For Wii linkers

# Use for any additional files that should cause a re-configure when modified
config.reconfig_deps = []

# Optional numeric ID for decomp.me preset
# Can be overridden in libraries or objects
config.scratch_preset_id = None

# Base flags, taken from the Melee decomp (refs/melee/configure.py).
cflags_base = [
    "-nowraplines",
    "-cwd source",
    "-Cpp_exceptions off",
    "-proc gekko",
    "-fp hardware",
    "-align powerpc",
    "-nosyspath",
    "-fp_contract on",
    "-multibyte",
    "-enum int",
    "-nodefaults",
    '-pragma "cats off"',
    '-pragma "warn_notinlined off"',
    "-RTTI off",
    "-str reuse",
    "-O4,p",
    "-maxerrors 1",
    "-i include",
    "-i include/libc",
    f"-i build/{config.version}/include",
    f"-DVERSION={version_num}",
]

# Debug flags
if args.debug:
    # Or -sym dwarf-2 for Wii compilers
    cflags_base.extend(["-sym on", "-DDEBUG=1"])
else:
    cflags_base.append("-DNDEBUG=1")

# Warning flags
if args.warn == "all":
    cflags_base.append("-W all")
elif args.warn == "off":
    cflags_base.append("-W off")
elif args.warn == "error":
    cflags_base.append("-W error")

# Metrowerks library flags
cflags_runtime = [
    *cflags_base,
    "-use_lmw_stmw on",
    "-str reuse,pool,readonly",
    "-common off",
    "-inline auto",
]

# Metrowerks libc flags
cflags_libc = [
    *cflags_base,
    "-use_lmw_stmw on",
    "-str pool,readonly",
    "-common off",
    "-inline deferred,auto",
]

# MetroTRK flags
# -proc 603e: the instruction scheduling of msgbuf, notify and serpoll only matches with the 603e
# machine model (gekko, 750, 604 and 7400 don't).
cflags_trk = [
    *["-proc 603e" if f == "-proc gekko" else f for f in cflags_base],
    "-use_lmw_stmw on",
    "-pool off",
    "-sdata 0",
    "-sdata2 0",
    "-rostr",
    "-inline on,noauto",
]

config.linker_version = "GC/1.3.2"


# Game code. Not GC/1.2.5n: the game has code scheduled after the stack frame is
# freed (e.g. OnMusicStreamStatusFetched), which the 1.2.5n patch prevents.
# GC/1.0 and GC/1.1 give the same code as 1.2.5 for all the queue's units, and other
# flags break matched code: settled (docs/matching/compiler-facts.md).
# fp_contract off: no game code has fmadds/fmsubs, and wrRumble needs it off to match.
def GameLib(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.2.5",
        "cflags": [*cflags_base, "-fp_contract off", "-inline auto"],
        "progress_category": "game",
        "objects": objects,
    }


# Helper function for Dolphin SDK libraries.
# Release flags of refs/dolsdk2001's Makefile: -O4,p -inline auto -char unsigned
# (mtx and two card files use -char signed: pass it in extra_cflags).
# -ir src/dolphin is for the SDK's private headers ("__os.h", "os/__os.h"), like the SDK's -ir src.
# PAL's card, mtx and pad libraries were built with GC/1.2.5n, as pikmin's builds of the Nov 2001 SDK
# (its G98E01 demo) are. The demo's mtx library (Sep 2001 SDK) is too, its card and pad libraries aren't.
SDK_125N_LIBS = {
    "WR0925KUS": ("mtx",),
    "GWRP01": ("card", "mtx", "pad"),
}


def DolphinLib(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.2.5n" if lib_name in SDK_125N_LIBS.get(config.version, ()) else "GC/1.2.5",
        "cflags": [
            *cflags_base,
            "-fp_contract off",
            "-inline auto",
            "-char unsigned",
            "-ir src/dolphin",
        ],
        "progress_category": "sdk",
        "objects": objects,
    }


# The later SDKs (the demo's of Sep 2001, PAL's of Nov 2001) built a few files with -char signed,
# as pikmin's builds of the Oct to Dec 2001 SDKs do (OSUartExi.c, dvdfs.c, fstload.c).
DEMO_CHAR_SIGNED = ["-char signed"] if config.version in ("WR0925KUS", "GWRP01") else []


# Metrowerks runtime (Runtime.PPCEABI.H)
def RuntimeLib(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.2.5",
        "cflags": cflags_runtime,
        "progress_category": "sdk",
        "objects": objects,
    }


# Metrowerks libc (MSL_C)
def Libc(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.2.5",
        "cflags": cflags_libc,
        "progress_category": "sdk",
        "objects": objects,
    }


# MetroTRK debugger stub
# PAL's MetroTRK is a later build, compiled with GC/1.1p1 like melee's (Nov 2001 SDK).
def TRKLib(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.1p1" if config.version == "GWRP01" else "GC/1.2.5",
        "cflags": cflags_trk,
        "progress_category": "sdk",
        "objects": objects,
    }


# MusyX audio library. musyxD.a's DWARF says every unit is C++, built with -bool off, and the
# sources wrap their bodies in extern "C" (see docs/matching/headers-and-sdk.md).
def MusyXLib(lib_name: str, objects: List[Object]) -> Dict[str, Any]:
    return {
        "lib": lib_name,
        "mw_version": "GC/1.2.5",
        # The original splits have extab/extabindex, so MusyX was built with exceptions on.
        "cflags": [
            *[f for f in cflags_base if f != "-Cpp_exceptions off"],
            "-Cpp_exceptions on",
            "-fp_contract off",
            "-inline auto",
            "-lang=c++",
            "-bool off",
        ],
        "progress_category": "sdk",
        "objects": objects,
    }


# Objects are matched against GWRE01. The other versions link dtk's split of their own DOL for
# every object, until an object is shown to match there too: then list it with MatchingFor().
Matching = config.version == "GWRE01"  # Object matches (in GWRE01) and should be linked
NonMatching = False               # Object does not match and should not be linked
Equivalent = config.non_matching  # Object should be linked when configured with --non-matching


# Object is only matching for specific versions
def MatchingFor(*versions):
    return config.version in versions


config.warn_missing_config = True
config.warn_missing_source = False
config.libs = [
    RuntimeLib(
        "Runtime.PPCEABI.H",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "Runtime.PPCEABI.H/__mem.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "Runtime.PPCEABI.H/__va_arg.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "Runtime.PPCEABI.H/Gecko_ExceptionPPC.cp"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "Runtime.PPCEABI.H/runtime.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "Runtime.PPCEABI.H/global_destructor_chain.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "Runtime.PPCEABI.H/__init_cpp_exceptions.cpp"),
        ],
    ),
    Libc(
        "MSL_C.PPCEABI.bare.H",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/ansi_files.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/abort_exit.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/errno.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/ansi_fp.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/buffer_io.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/critical_regions.gamecube.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/ctype.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/direct_io.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/mbstring.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/mem.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/mem_funcs.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/misc_io.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/printf.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/rand.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/string.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/uart_console_io.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/wchar_io.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/float.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/e_asin.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/e_pow.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/fminmaxdim.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/s_copysign.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/s_frexp.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/s_ldexp.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/w_pow.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/hyperbolicsf.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/inverse_trig.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/log10f.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/trigf.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/math_inlines.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/common_float_tables.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MSL_C.PPCEABI.bare.H/exponentialsf.c", extra_cflags=["-O2,p", "-opt nopeephole,nopropagation"]),
        ],
    ),
    TRKLib(
        "TRK_MINNOW_DOLPHIN",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/mem_TRK.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/__exception.s"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/mainloop.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/nubevent.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/nubinit.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/msg.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/msgbuf.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/serpoll.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/usr_put.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/dispatch.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/msghndlr.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/support.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/mutex_TRK.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/notify.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/flush_cache.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/targimpl.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/dolphin_trk.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/mpc_7xx_603e.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/main_TRK.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/dolphin_trk_glue.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "TRK_MINNOW_DOLPHIN/targcont.c"),
        ],
    ),
    MusyXLib(
        "musyx",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/seq.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/synth.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/seq_api.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/snd_synthapi.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/stream.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/synthdata.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/synthmacros.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/synthvoice.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/synth_ac.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/synth_dbtab.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/synth_adsr.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/s_data.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/hw_dspctrl.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/hw_volconv.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/snd3d.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/snd_init.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/snd_math.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/snd_midictrl.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/snd_service.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/hardware.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/hw_aramdma.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/hw_dolphin.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/hw_memory.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/creverb_fx.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/creverb.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "musyx/chorus_fx.c"),
        ],
    ),
    GameLib(
        "game",
        [
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrMain.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS"), "waveBG.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrSound.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrSongBank.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrSndArchive.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrSoundQueue.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrMusic.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "GWRP01", "WR0925KUS"), "wrAnimal.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderSkeleton.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrAnim.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrJetSkiCpu.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "quickView.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "binView.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "editMesh.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "ptclObj.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrLoader.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "GWRP01", "WR0925KUS"), "wrReset.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrMath.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRumble.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrWater.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrhudmap.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrIntroMovie.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrBreakable.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrPad.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrSaveData.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "THPDraw.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrjetskishadow.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "MTHPMain.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrTransition.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrReward.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrGroundTracks.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrFreeRoam.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrSpatialSound.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrStream.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrLighthouse.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrViewport.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrGhost.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrCredits.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrOpening.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrPause.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrMemCard.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrCamera.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrParticle.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrParticleTypes.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrAudioVisualizer.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrSetCourse.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRace.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrCourse.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrCourseCull.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrCollision.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "image.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrGuiDrawText.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wave.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "waveJetSkiShadow.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "waveDraw.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrReplay.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrRainDroplets.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrEffects.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "soundstack.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRaceSfx.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrAmbientSfx.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRider.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrAnimData.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderJointModes.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderPose.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderAnim.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderPlayer.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderCpu.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderReward.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRiderStuntPose.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrBuoy.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrRaceLogic.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrjetski.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrMainMenu.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrStatus.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "wrNameEntry.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrWeather.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrTutorial.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "GWRP01", "WR0925KUS"), "wrResult.c"),
            Object(MatchingFor("GWRJ01", "GWRE01", "WR0925KUS", "GWRP01"), "wrjetskidraw.c"),
        ],
    ),
    DolphinLib(
        "base",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/base/PPCArch.c"),
        ],
    ),
    DolphinLib(
        "os",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OS.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSAlarm.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSAlloc.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSArena.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSAudioSystem.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSCache.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSContext.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSError.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSFont.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSInterrupt.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSLink.c"),
            Object(MatchingFor("WR0925KUS", "GWRP01"), "dolphin/os/OSMemory.c"),  # only in the later SDKs of the demo and PAL
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSMutex.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSReboot.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSReset.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSResetSW.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSRtc.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSSync.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSThread.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSTime.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/OSUartExi.c", extra_cflags=DEMO_CHAR_SIGNED),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/__start.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/os/__ppc_eabi_init.cpp"),
        ],
    ),
    DolphinLib(
        "db",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/db/db.c"),
        ],
    ),
    DolphinLib(
        "mtx",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/mtx/mtx.c", extra_cflags=["-char signed"]),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/mtx/mtx44.c", extra_cflags=["-char signed"]),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/mtx/vec.c", extra_cflags=["-char signed"]),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/mtx/mtxvec.c", extra_cflags=["-char signed"]),
        ],
    ),
    DolphinLib(
        "dvd",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dvd/dvdlow.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dvd/dvdfs.c", extra_cflags=DEMO_CHAR_SIGNED),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dvd/dvd.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dvd/dvdqueue.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dvd/dvderror.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dvd/fstload.c", extra_cflags=DEMO_CHAR_SIGNED),
        ],
    ),
    DolphinLib(
        "exi",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/exi/EXIBios.c"),
        ],
    ),
    DolphinLib(
        "si",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/si/SIBios.c"),
        ],
    ),
    DolphinLib(
        "thp",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/thp/THPDec.c"),
        ],
    ),
    DolphinLib(
        "vi",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/vi/vi.c"),
        ],
    ),
    DolphinLib(
        "demo",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/demo/DEMOPad.c"),
        ],
    ),
    DolphinLib(
        "pad",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/pad/Padclamp.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/pad/Pad.c"),
        ],
    ),
    DolphinLib(
        "ai",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/ai/ai.c"),
        ],
    ),
    DolphinLib(
        "ar",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/ar/ar.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/ar/arq.c"),
        ],
    ),
    DolphinLib(
        "dsp",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dsp/dsp.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dsp/dsp_debug.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/dsp/dsp_task.c"),
        ],
    ),
    DolphinLib(
        "card",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDBios.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDUnlock.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDRdwr.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDBlock.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDDir.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDCheck.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDMount.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDFormat.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDOpen.c", extra_cflags=["-char signed"]),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDCreate.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDRead.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDWrite.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/card/CARDStat.c"),
            Object(MatchingFor("GWRP01"), "dolphin/card/CARDNet.c"),  # not in the JP, US and demo SDK
        ],
    ),
    DolphinLib(
        "gx",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXInit.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXFifo.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXAttr.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXMisc.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXGeometry.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXFrameBuf.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXLight.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXTexture.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXBump.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXTev.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXPixel.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXStubs.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXDisplayList.c"),
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/gx/GXTransform.c"),
            Object(MatchingFor("WR0925KUS", "GWRP01"), "dolphin/gx/GXPerf.c"),  # not in the JP and US SDK
        ],
    ),
    DolphinLib(
        "texPalette",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/texPalette/texPalette.c"),
        ],
    ),
    DolphinLib(
        "fileCache",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/fileCache/fileCache.c"),
        ],
    ),
    DolphinLib(
        "support",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/support/List.c"),
        ],
    ),
    DolphinLib(
        "amcstubs",
        [
            Object(MatchingFor("GWRE01", "GWRJ01", "WR0925KUS", "GWRP01"), "dolphin/amcstubs/AmcExi2Stubs.c"),
        ],
    ),
]


# Optional callback to adjust link order. This can be used to add, remove, or reorder objects.
# This is called once per module, with the module ID and the current link order.
#
# For example, this adds "dummy.c" to the end of the DOL link order if configured with --non-matching.
# "dummy.c" *must* be configured as a Matching (or Equivalent) object in order to be linked.
def link_order_callback(module_id: int, objects: List[str]) -> List[str]:
    # Don't modify the link order for matching builds
    if not config.non_matching:
        return objects
    if module_id == 0:  # DOL
        return objects + ["dummy.c"]
    return objects


# Uncomment to enable the link order callback.
# config.link_order_callback = link_order_callback


# Optional extra categories for progress tracking
# Adjust as desired for your project
config.progress_categories = [
    ProgressCategory("game", "Game Code"),
    ProgressCategory("sdk", "SDK Code"),
]
config.progress_each_module = args.verbose
# Optional extra arguments to `objdiff-cli report generate`
config.progress_report_args = [
    # Marks relocations as mismatching if the target value is different
    # Default is "functionRelocDiffs=none", which is most lenient
    # "--config functionRelocDiffs=data_value",
]

if args.mode == "configure":
    # Write build.ninja and objdiff.json
    generate_build(config)
elif args.mode == "progress":
    # Print progress information
    calculate_progress(config)
else:
    sys.exit("Unknown mode: " + args.mode)
