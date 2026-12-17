#ifndef VERSION_H
#define VERSION_H

// The builds of the game, numbered in the order they were made; configure.py passes the one
// being built as VERSION. Code that changed between builds goes in #if blocks, written as a
// range when the later builds kept the change: #if VERSION >= VERSION_USA.
// The order comes from the code: 71 game functions differ in JP where the US, demo and PAL
// builds agree, and the demo and PAL share code that the US build doesn't have.
#define VERSION_JPN 0  // GWRJ01, Japan, Sept 2001
#define VERSION_USA 1  // GWRE01, USA, Nov 2001
#define VERSION_DEMO 2 // WR0925KUS, the US kiosk demo of Sept 25 2001 (not configured)
#define VERSION_PAL 3  // GWRP01, Europe, May 2002

#ifndef VERSION
#error "VERSION is not defined: configure.py passes it"
#endif

#endif
