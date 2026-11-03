#ifndef WR_TIMERECORD_H
#define WR_TIMERECORD_H

#include <dolphin.h>

// One entry of the save data's record tables.
typedef struct TimeRecord {
    s32 timeMs; // 0x0: or score in stunt mode
    s32 character; // 0x4
    s32 weather; // 0x8
    char name[4]; // 0xC: three-letter initials
} TimeRecord;

#endif // WR_TIMERECORD_H
