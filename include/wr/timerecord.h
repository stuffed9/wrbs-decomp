#ifndef WR_TIMERECORD_H
#define WR_TIMERECORD_H

#include <dolphin.h>

// One entry of the save data's record tables.
typedef struct TimeRecord {
    int timeMs; // 0x0: or score in stunt mode
    int character; // 0x4
    int weather; // 0x8
    char name[4]; // 0xC: three-letter initials
} TimeRecord;

#endif // WR_TIMERECORD_H
