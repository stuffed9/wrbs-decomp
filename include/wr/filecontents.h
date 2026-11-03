#ifndef WR_FILECONTENTS_H
#define WR_FILECONTENTS_H

#include <dolphin.h>

// A file loaded to main memory.
typedef struct FileContents {
    void* addr; // 0x0
    u32 length; // 0x4
} FileContents;

// A file loaded to ARAM.
typedef struct AramFile {
    u32 aramAddr; // 0x0
    u32 length; // 0x4
} AramFile;

#endif // WR_FILECONTENTS_H
