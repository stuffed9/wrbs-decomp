#ifndef WR_GAMEKIND_H
#define WR_GAMEKIND_H

#include <dolphin.h>

// What the menus selected for the next race.
typedef struct GameKindInfo {
    s16 kind; // 0x0: 0 championship, 1 time attack, 2 stunt, 3 multiplayer, 4 free roam, 5 tutorial, 7 options
    s16 numPlayers; // 0x2
    s16 unk4; // 0x4
    s16 course; // 0x6
    u8 unk8[0xA - 0x8];
    s16 difficulty; // 0xA
    u8 unkC[0x14 - 0xC];
} GameKindInfo;

extern GameKindInfo GameKind;

#endif // WR_GAMEKIND_H
