#ifndef WR_DEBUGPRINT_H
#define WR_DEBUGPRINT_H

// fabricated: a stand-in for a debug print that the developers compiled out of the release build.
// We can't know what NST really used, or what it printed. This macro documents what the code shows: some functions
// read values that nothing then uses. We use it where nothing more likely explains the asm and the code still reads
// cleanly.
// It follows Pikmin's PRINT (refs/pikmin/include/DebugLog.h), which expands to nothing in its release builds.
// `DEBUG_PRINT("fmt", a, b);` then leaves the expression `("fmt", a, b);`. No code is generated for it, and the
// string is not emitted, but its reads can still count as uses in the compiler's early optimizer passes. A read of
// memory (a global, a field, an array element) can then change the registers, the schedule or even the branches of
// the code around it. A read that only names a local usually changes nothing.
// See docs/matching/regalloc-named-locals.md for where it works and where it doesn't.
// The messages and arguments of our calls are invented: only the reads they make are known to be needed.
#define DEBUG_PRINT

#endif // WR_DEBUGPRINT_H
