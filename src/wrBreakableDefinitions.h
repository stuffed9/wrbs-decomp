// Breakable type definitions, included by wrBreakable.c after wrBreakableFrags.h.

BreakableDefinition BreakableDefinitions[] = {
#if VERSION >= VERSION_USA
    { 200.0f, 160.0f, 14.0f, 0.0f, 3, 15, 0, 33, 29, 0, WindowFragmentPos, "window", 0x8000004A, 0xFFFFFFFF },
#else
    { 200.0f, 160.0f, 14.0f, 0.0f, 3, 15, 0, 10, 29, 0, WindowFragmentPos, "window", 0x8000004A, 0xFFFFFFFF },
#endif
#if VERSION >= VERSION_USA
    { 200.0f, 130.0f, 14.0f, 0.0f, 3, 30, 0, 64, 11, 0, BoardsFragmentPos, "boards", 0x80000063, 0x4000000D },
#else
    { 200.0f, 130.0f, 14.0f, 0.0f, 3, 30, 0, 41, 11, 0, BoardsFragmentPos, "boards", 0x80000063, 0x4000000D },
#endif
    { 75.0f, 75.0f, 14.0f, 0.3f, 3, 90, 0, 8, 8, 0, PipeFragmentPos, "pipe", 0x80000066, 0x40000079 },
    { 90.0f, 41.0f, 14.0f, 0.0f, 3, 5, 0, 127, 11, 0, TikiFrontFragmentPos, "tikiFront", 0x80000063, 0x4000000D },
    { 120.0f, 50.0f, 14.0f, 0.0f, 3, 5, 0, 97, 13, 0, TikiBackFragmentPos, "tikiBack", 0x80000064, 0x4000000D },
#if VERSION >= VERSION_USA
    { 112.0f, 40.0f, 28.0f, 0.0f, 3, 45, 0, 10, 8, 0, WallFragmentPos, "wall", 0x8000006E, 0x4000005B },
#else
    { 112.0f, 40.0f, 28.0f, 0.0f, 3, 45, 0, 0, 8, 0, WallFragmentPos, "wall", 0x8000006E, 0x4000005B },
#endif
    { 95.0f, 45.0f, 14.0f, 0.3f, 3, 60, 0, 28, 9, 0, SignFragmentPos, "sign", 0x80000073, 0x4000000D },
#if VERSION >= VERSION_USA
    { 25.0f, 90.0f, 14.0f, 0.5f, 4, 90, 0, 0, 1, 0, PoleFragmentPos, "pole", 0x80000073, 0x4000000D },
#else
    { 25.0f, 122.0f, 14.0f, 0.5f, 2, 90, 0, 0, 1, 0, PoleFragmentPos, "pole", 0x80000073, 0x4000000D },
#endif
    { 115.0f, 30.0f, 14.0f, 0.0f, 3, 15, 0, 0, 5, 0, NoAdmitFragmentPos, "noAdmit", 0x80000072, 0x4000000A },
    { 206.0f, 23.0f, 14.0f, 0.4f, 3, 15, 0, 18, 3, 0, Railing01FragmentPos, "railing01", 0x80000074, 0x4000000D },
    { 206.0f, 23.0f, 14.0f, 0.4f, 3, 15, 0, 23, 3, 0, Railing01FragmentPos, "railing02", 0x80000073, 0x4000000D },
    { 282.0f, 53.0f, 14.0f, 0.3f, 3, 15, 0, 6, 4, 50, StSignFragmentPos, "StSign", 0x800000A1, 0x4000000D },
    { 95.0f, 45.0f, 14.0f, 0.3f, 3, 60, 0, 153, 8, 0, Xsign2FragmentPos, "xsign2", 0x80000073, 0x4000000D },
    { 195.0f, 182.0f, 14.0f, 0.3f, 3, 60, 0, 34, 22, 0, PipesFragmentPos, "pipes", 0x80000072, 0x4000000A },
    { 195.0f, 196.0f, 14.0f, 0.3f, 3, 60, 0, 58, 20, 0, TfenceFragmentPos, "tfence", 0x80000066, 0x4000000A },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 50.0f, 58.0f, 49.0f, 0.3f, 3, 30, 0, 199, 12, 0, WhitepostFragmentPos, "whitepost", 0x80000063, 0x4000000D },
    { 320.0f, 49.0f, 61.0f, 0.3f, 3, 30, 0, 0, 14, 0, OldWallFragmentPos, "OldWall", 0x8000006E, 0x4000005B },
    { 51.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 39, 6, 0, TikiFrameLFragmentPos, "TikiFrameL", 0x800000AB, 0x4000000D },
    { 60.0f, 61.0f, 14.0f, 0.3f, 3, 30, 0, 55, 6, 0, TikiFrameRFragmentPos, "TikiFrameR", 0x800000AB, 0x4000000D },
    { 49.0f, 55.0f, 14.0f, 0.3f, 3, 30, 0, 71, 3, 0, TikiSideLFragmentPos, "TikiSideL", 0x80000073, 0x4000000D },
    { 69.0f, 51.0f, 14.0f, 0.3f, 3, 30, 0, 81, 6, 0, TikiSideRFragmentPos, "TikiSideR", 0x80000073, 0x4000000D },
    { 96.0f, 41.0f, 14.0f, 0.3f, 3, 30, 0, 163, 3, 0, FenceFLFragmentPos, "fenceFL", 0x800000A1, 0x4000000D },
    { 36.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 171, 3, 0, FenceFRFragmentPos, "fenceFR", 0x800000A1, 0x4000000D },
    { 31.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 179, 3, 0, FenceLFragmentPos, "fenceL", 0x800000AC, 0x4000000D },
    { 53.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 189, 3, 0, FenceRFragmentPos, "fenceR", 0x800000AC, 0x4000000D },
#if VERSION >= VERSION_USA
    { 165.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 103, 24, 0, WallbrkFragmentPos, "wallbrk", 0x8000006E, 0x4000005B },
#else
    { 165.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 54, 24, 0, WallbrkFragmentPos, "wallbrk", 0x8000006E, 0x4000005B },
#endif
    { 0 },
    { 0 },
    { 320.0f, 49.0f, 61.0f, 0.3f, 3, 30, 0, 22, 20, 0, StmWallFragmentPos, "StmWall", 0x8000006E, 0x40000034 },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 41.0f, 41.0f, 41.0f, 0.3f, 2, 30, 1, 0, 22, 0, BBoxFragmentPos, "BBox", 0x80000073, 0x4000000D },
    { 62.0f, 287.0f, 14.0f, 0.3f, 3, 30, 0, 0, 9, 0, BigIceFragmentPos, "BigIce", 0x800000D5, 0x40000034 },
    { 139.0f, 168.0f, 14.0f, 0.3f, 3, 30, 0, 11, 15, 0, Icewall1FragmentPos, "Icewall1", 0x800000D5, 0x40000034 },
    { 134.0f, 96.0f, 14.0f, 0.3f, 3, 30, 0, 45, 16, 0, Icewall2FragmentPos, "Icewall2", 0x800000D5, 0x40000034 },
    { 156.0f, 169.0f, 14.0f, 0.3f, 3, 30, 0, 81, 16, 0, Icewall3FragmentPos, "Icewall3", 0x800000D5, 0x40000034 },
    { 0 },
    { 157.0f, 8.0f, 14.0f, 0.3f, 3, 30, 0, 24, 5, 0, BustpipeFragmentPos, "Bustpipe", 0x80000066, 0x40000079 },
    { 53.0f, 68.0f, 14.0f, 0.3f, 3, 30, 0, 31, 1, 0, GateFragmentPos, "Gate", 0x80000066, 0x40000079 },
    { 13.0f, 26.0f, 14.0f, 0.3f, 2, 10, 0, 52, 7, 0, LntrnFragmentPos, "lntrn", 0x80000066, 0x40000079 },
#if VERSION >= VERSION_USA
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 29, 13, 0, BreaktableFragmentPos, "breaktable", 0x800000A1, 0x4000000D },
#else
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 0, 13, 0, BreaktableFragmentPos, "breaktable", 0x800000A1, 0x4000000D },
#endif
#if VERSION >= VERSION_USA
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 43, 13, 0, BreaktablebFragmentPos, "breaktableb", 0x800000A1, 0x4000000D },
#else
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 14, 13, 0, BreaktablebFragmentPos, "breaktableb", 0x800000A1, 0x4000000D },
#endif
#if VERSION >= VERSION_USA
    { 35.0f, 17.0f, 14.0f, 0.3f, 2, 10, 0, 66, 6, 0, GibenchFragmentPos, "gibench", 0x800000A1, 0x4000000D },
#else
    { 35.0f, 17.0f, 14.0f, 0.3f, 2, 10, 0, 29, 6, 0, GibenchFragmentPos, "gibench", 0x800000A1, 0x4000000D },
#endif
#if VERSION >= VERSION_USA
    { 44.0f, 80.0f, 18.0f, 0.3f, 3, 20, 0, 88, 12, 0, GiBigdoorFragmentPos, "giBigdoor", 0x80000073, 0x4000000D },
#else
    { 44.0f, 80.0f, 18.0f, 0.3f, 3, 20, 0, 37, 12, 0, GiBigdoorFragmentPos, "giBigdoor", 0x80000073, 0x4000000D },
#endif
#if VERSION >= VERSION_USA
    { 12.0f, 19.0f, 14.0f, 0.3f, 2, 10, 0, 108, 4, 0, GichairFragmentPos, "gichair", 0x800000A1, 0x40000008 },
#else
    { 12.0f, 19.0f, 14.0f, 0.3f, 2, 10, 0, 51, 4, 0, GichairFragmentPos, "gichair", 0x800000A1, 0x40000008 },
#endif
#if VERSION >= VERSION_USA
    { 10.0f, 10.0f, 14.0f, 0.3f, 2, 10, 0, 134, 2, 0, GipoleFragmentPos, "gipole", 0x80000073, 0x4000000D },
#else
    { 10.0f, 10.0f, 14.0f, 0.3f, 2, 10, 0, 65, 2, 0, GipoleFragmentPos, "gipole", 0x80000073, 0x4000000D },
#endif
    { 15.0f, 15.0f, 14.0f, 0.3f, 2, 10, 0, 44, 6, 0, GiBoxFragmentPos, "giBox", 0x800000AC, 0x4000000D },
#if VERSION >= VERSION_USA
    { 120.0f, 35.0f, 14.0f, 0.5f, 2, 10, 1, 122, 6, 0, GiGondolaFragmentPos, "giGondola", 0x80000073, 0x4000000D },
#else
    { 120.0f, 35.0f, 14.0f, 0.5f, 2, 10, 1, 57, 6, 0, GiGondolaFragmentPos, "giGondola", 0x80000073, 0x4000000D },
#endif
    { 35.0f, 122.0f, 14.0f, 0.5f, 2, 90, 0, 3, 1, 0, SpoleFragmentPos, "Spole", 0x80000073, 0x4000000D },
    { 139.0f, 168.0f, 14.0f, 0.3f, 3, 30, 0, 28, 15, 0, Icewall1StmFragmentPos, "Icewall1_Stm", 0x8000006E, 0x40000034 },
    { 134.0f, 96.0f, 14.0f, 0.3f, 3, 30, 0, 63, 16, 0, Icewall2StmFragmentPos, "Icewall2_Stm", 0x8000006E, 0x40000034 },
    { 156.0f, 169.0f, 14.0f, 0.3f, 3, 30, 0, 99, 16, 0, Icewall3StmFragmentPos, "Icewall3_Stm", 0x8000006E, 0x40000034 },
    { 90.0f, 41.0f, 14.0f, 0.0f, 3, 5, 0, 140, 11, 0, TikiFrontStmFragmentPos, "tikiFront_stm", 0x80000063, 0x4000000D },
    { 120.0f, 50.0f, 14.0f, 0.0f, 3, 5, 0, 112, 13, 0, TikiBackStmFragmentPos, "tikiBack_stm", 0x80000064, 0x4000000D },
    { 51.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 47, 6, 0, TikiFrameLStmFragmentPos, "TikiFrameL_stm", 0x800000AB, 0x4000000D },
    { 60.0f, 61.0f, 14.0f, 0.3f, 3, 30, 0, 63, 6, 0, TikiFrameRStmFragmentPos, "TikiFrameR_stm", 0x800000AB, 0x4000000D },
    { 49.0f, 55.0f, 14.0f, 0.3f, 3, 30, 0, 76, 3, 0, TikiSideLStmFragmentPos, "TikiSideL_stm", 0x80000073, 0x4000000D },
    { 69.0f, 51.0f, 14.0f, 0.3f, 3, 30, 0, 89, 6, 0, TikiSideRStmFragmentPos, "TikiSideR_stm", 0x80000073, 0x4000000D },
    { 96.0f, 41.0f, 14.0f, 0.3f, 3, 30, 0, 167, 3, 0, FenceFLStmFragmentPos, "fenceFL_stm", 0x800000A1, 0x4000000D },
    { 36.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 175, 3, 0, FenceFRStmFragmentPos, "fenceFR_stm", 0x800000A1, 0x4000000D },
    { 31.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 184, 3, 0, FenceLStmFragmentPos, "fenceL_stm", 0x800000AC, 0x4000000D },
    { 53.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 194, 3, 0, FenceRStmFragmentPos, "fenceR_stm", 0x800000AC, 0x4000000D },
#if VERSION >= VERSION_USA
    { 200.0f, 130.0f, 14.0f, 0.0f, 3, 30, 0, 20, 11, 0, BoardNFragmentPos, "boardN", 0x80000063, 0x4000000D },
    { 112.0f, 40.0f, 28.0f, 0.0f, 3, 45, 0, 0, 8, 0, WalNFragmentPos, "walN", 0x8000006E, 0x4000005B },
    { 165.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 77, 24, 0, WallbrNFragmentPos, "wallbrN", 0x8000006E, 0x4000005B },
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 15, 13, 0, BreaktablNFragmentPos, "breaktablN", 0x800000A1, 0x4000000D },
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 0, 13, 0, BreaktablNFragmentPos, "breaktableN", 0x800000A1, 0x4000000D },
    { 35.0f, 17.0f, 14.0f, 0.3f, 2, 10, 0, 58, 6, 0, GibencNFragmentPos, "gibencN", 0x800000A1, 0x4000000D },
    { 44.0f, 80.0f, 18.0f, 0.3f, 3, 20, 0, 74, 12, 0, GiBigdooNFragmentPos, "giBigdooN", 0x80000073, 0x4000000D },
    { 12.0f, 19.0f, 14.0f, 0.3f, 2, 10, 0, 102, 4, 0, GichaiNFragmentPos, "gichaiN", 0x800000A1, 0x40000008 },
    { 10.0f, 10.0f, 14.0f, 0.3f, 2, 10, 0, 130, 2, 0, GipolNFragmentPos, "gipolN", 0x80000073, 0x4000000D },
    { 120.0f, 35.0f, 14.0f, 0.5f, 2, 10, 1, 114, 6, 0, GiGondolNFragmentPos, "giGondolN", 0x80000073, 0x4000000D },
#endif
    { -1.0f, -1.0f, -1.0f, -1.0f, -1, -1, 0, 0, 0, 0, NULL, NULL, 0x0, 0x0 },
};
