#ifndef WR_COURSEFILES_H
#define WR_COURSEFILES_H

#include <dolphin.h>

typedef struct CourseFiles {
    char normalEnvFile[20]; // 0x0
    char stuntEnvFile[20]; // 0x14: stunt mode
    char weatherFile[20]; // 0x28
    u8 weatherType; // 0x3C: 0..4, the 5 options given to the player
    u8 field4_0x3d; // 0x3D
} CourseFiles; // 0x3E

// The course files of the championship reward screen.
typedef struct RewardCourseFiles {
    s16 weather; // 0x0
    char envFile[20]; // 0x2
    char weatherFile[20]; // 0x16
} RewardCourseFiles; // 0x2A

typedef struct CourseSelectDifficultyState {
    u16 champCourseRaced[10]; // 0x0: indexed by CourseId, set when a championship race on that course ends
    s16 courseSelection; // 0x14: cursor index into CourseMenuOrder
    u8 unk16[0x1C - 0x16];
} CourseSelectDifficultyState; // 0x1C

#endif // WR_COURSEFILES_H
