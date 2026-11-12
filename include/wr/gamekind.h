#ifndef WR_GAMEKIND_H
#define WR_GAMEKIND_H

#include <dolphin.h>

// What the menus selected for the next race.
typedef struct GameKindInfo {
    s16 kind; // 0x0: 0 championship, 1 time attack, 2 stunt, 3 multiplayer, 4 free roam, 5 tutorial, 7 options
    s16 numPlayers; // 0x2
    s16 numCharacters; // 0x4
    s16 course; // 0x6
    s16 weather; // 0x8
    s16 difficulty; // 0xA
    s16 maxBuoyMisses; // 0xC
    s16 numLaps; // 0xE
    s16 unk10; // 0x10: in multiplayer, 1 shows another result background
    u8 unk12[0x14 - 0x12];
} GameKindInfo;

extern GameKindInfo GameKind;

#endif // WR_GAMEKIND_H
