// Generated from the DOL: the per-course tables at the start of wrCourse.c's .data.

char* CourseNames[10] = {
    "Dolphin Park",
    "Sunny Beach",
    "Big City Bay",
    "Marine Fortress",
    "Drake Lake",
    "Stadium",
    "Venice",
    "Southern Island",
    "Glacier Coast",
    "Big Wave Course",
};

// One movie per course, weather and difficulty.
// The kiosk demo gives every weather of the first difficulty the files of one weather per course, here and
// in CourseVariantFiles.
char* MovieFilePathList[10][5][3] = {
    {
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
    },
    {
        "Movies/sbsunny.mvm", "Movies/sbsunset.mvm", "Movies/sbsunset.mvm",
#if VERSION == VERSION_DEMO
        "Movies/sbsunny.mvm", "Movies/sbcloud1.mvm", "Movies/sbcloud1.mvm",
        "Movies/sbsunny.mvm", "Movies/sbrainy.mvm", "Movies/sbrainy.mvm",
        "Movies/sbsunny.mvm", "Movies/sbrainy.mvm", "Movies/sbrainy1.mvm",
        "Movies/sbsunny.mvm", "Movies/sbstorm1.mvm", "Movies/sbstorm1.mvm",
#else
        "Movies/sbcloudy.mvm", "Movies/sbcloud1.mvm", "Movies/sbcloud1.mvm",
        "Movies/sbrainy.mvm", "Movies/sbrainy.mvm", "Movies/sbrainy.mvm",
        "Movies/sbrainy.mvm", "Movies/sbrainy.mvm", "Movies/sbrainy1.mvm",
        "Movies/sbstormy.mvm", "Movies/sbstorm1.mvm", "Movies/sbstorm1.mvm",
#endif
    },
    {
#if VERSION == VERSION_DEMO
        "Movies/bcstormy.mvm", "Movies/bcsunny.mvm", "Movies/bcsunny.mvm",
        "Movies/bcstormy.mvm", "Movies/bccloudy.mvm", "Movies/bccloudy.mvm",
        "Movies/bcstormy.mvm", "Movies/bccloudy.mvm", "Movies/bccloudy.mvm",
        "Movies/bcstormy.mvm", "Movies/bcrainy.mvm", "Movies/bcrainy.mvm",
#else
        "Movies/bcsunny.mvm", "Movies/bcsunny.mvm", "Movies/bcsunny.mvm",
        "Movies/bccloudy.mvm", "Movies/bccloudy.mvm", "Movies/bccloudy.mvm",
        "Movies/bccloudy.mvm", "Movies/bccloudy.mvm", "Movies/bccloudy.mvm",
        "Movies/bcrainy.mvm", "Movies/bcrainy.mvm", "Movies/bcrainy.mvm",
#endif
        "Movies/bcstormy.mvm", "Movies/bcstormy.mvm", "Movies/bcstormy.mvm",
    },
    {
        "Movies/mfsunny.mvm", "Movies/mfsunny.mvm", "Movies/mfsunny.mvm",
        "Movies/mfcloudy.mvm", "Movies/mfcloudy.mvm", "Movies/mfcloudy.mvm",
        "Movies/mfclrain.mvm", "Movies/mfclrain.mvm", "Movies/mfclrain.mvm",
        "Movies/mfrain.mvm", "Movies/mfrain.mvm", "Movies/mfrain.mvm",
        "Movies/mfstorm.mvm", "Movies/mfstorm.mvm", "Movies/mfstorm.mvm",
    },
    {
#if VERSION == VERSION_DEMO
        "Movies/dlrainy.mvm", "Movies/dlsunny.mvm", "Movies/dlsunny.mvm",
        "Movies/dlrainy.mvm", "Movies/dlcloudy.mvm", "Movies/dlcloudy.mvm",
        "Movies/dlrainy.mvm", "Movies/dlclrain.mvm", "Movies/dlclrain.mvm",
#else
        "Movies/dlsunny.mvm", "Movies/dlsunny.mvm", "Movies/dlsunny.mvm",
        "Movies/dlcloudy.mvm", "Movies/dlcloudy.mvm", "Movies/dlcloudy.mvm",
        "Movies/dlclrain.mvm", "Movies/dlclrain.mvm", "Movies/dlclrain.mvm",
#endif
        "Movies/dlrainy.mvm", "Movies/dlrainy.mvm", "Movies/dlclrain.mvm",
#if VERSION == VERSION_DEMO
        "Movies/dlrainy.mvm", "Movies/dlstormy.mvm", "Movies/dlstormy.mvm",
#else
        "Movies/dlstormy.mvm", "Movies/dlstormy.mvm", "Movies/dlstormy.mvm",
#endif
    },
    {
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
    },
    {
#if VERSION >= VERSION_USA
        "Movies/vesunny.mvm", "Movies/vesunny.mvm", "Movies/venight.mvm",
#else
        "Movies/vesunny.mvm", "Movies/vesunny.mvm", "Movies/vesunny.mvm",
#endif
        "Movies/vecloudy.mvm", "Movies/vecloud1.mvm", "Movies/vecloudy.mvm",
        "Movies/vecloudy.mvm", "Movies/vecloudy.mvm", "Movies/vecloudy.mvm",
        "Movies/vestormy.mvm", "Movies/vestormy.mvm", "Movies/vestormy.mvm",
        "Movies/vestormy.mvm", "Movies/vestormy.mvm", "Movies/vestormy.mvm",
    },
    {
        "Movies/sisunny.mvm", "Movies/sisunny.mvm", "Movies/sisunny.mvm",
#if VERSION == VERSION_DEMO
        "Movies/sisunny.mvm", "Movies/sicloudy.mvm", "Movies/sicloudy.mvm",
        "Movies/sisunny.mvm", "Movies/sicloudy.mvm", "Movies/sicloudy.mvm",
        "Movies/sisunny.mvm", "Movies/sirainy.mvm", "Movies/sirainy.mvm",
        "Movies/sisunny.mvm", "Movies/sistorm1.mvm", "Movies/sistorm1.mvm",
#else
        "Movies/sicloudy.mvm", "Movies/sicloudy.mvm", "Movies/sicloudy.mvm",
        "Movies/sicloudy.mvm", "Movies/sicloudy.mvm", "Movies/sicloudy.mvm",
        "Movies/sirainy.mvm", "Movies/sirainy.mvm", "Movies/sirainy.mvm",
        "Movies/sistormy.mvm", "Movies/sistorm1.mvm", "Movies/sistorm1.mvm",
#endif
    },
    {
        "Movies/gcnight.mvm", "Movies/gcsunny.mvm", "Movies/gcsunny.mvm",
#if VERSION == VERSION_DEMO
        "Movies/gcnight.mvm", "Movies/gccloudy.mvm", "Movies/gccloudy.mvm",
        "Movies/gcnight.mvm", "Movies/gcstormy.mvm", "Movies/gcclrain.mvm",
        "Movies/gcnight.mvm", "Movies/gcclrain.mvm", "Movies/gcstormy.mvm",
        "Movies/gcnight.mvm", "Movies/gcstormy.mvm", "Movies/gcclrain.mvm",
#else
        "Movies/gccloudy.mvm", "Movies/gccloudy.mvm", "Movies/gccloudy.mvm",
        "Movies/gcclrain.mvm", "Movies/gcstormy.mvm", "Movies/gcclrain.mvm",
        "Movies/gcrainy.mvm", "Movies/gcclrain.mvm", "Movies/gcstormy.mvm",
        "Movies/gcstormy.mvm", "Movies/gcstormy.mvm", "Movies/gcclrain.mvm",
#endif
    },
    {
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
        "Movies/dolphin.mvm", "Movies/dolphin.mvm", "Movies/dolphin.mvm",
    },
};

CourseFiles CourseVariantFiles[10][21] = {
    {
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 2 },
        { "Crs00/Crs00Tut.env", "Crs00/Crs00S.env", "Crs00/Crs00W00.wea", 0, 1 },
    },
    {
        { "Crs01/Crs01SnN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W10.wea", 0, 1 },
#if VERSION == VERSION_DEMO
        { "Crs01/Crs01SnN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W10.wea", 0, 1 },
        { "Crs01/Crs01SnN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W10.wea", 0, 1 },
        { "Crs01/Crs01SnN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W10.wea", 0, 1 },
        { "Crs01/Crs01SnN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W10.wea", 0, 1 },
#else
        { "Crs01/Crs01SnN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W16.wea", 1, 1 },
        { "Crs01/Crs01StN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W08.wea", 3, 1 },
        { "Crs01/Crs01StN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W03.wea", 4, 3 },
        { "Crs01/Crs01SnN.env", "Crs01/Crs01S_N.env", "Crs01/Crs01W16.wea", 2, 2 },
#endif
        { "Crs01/Crs01StH.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W08.wea", 3, 3 },
        { "Crs01/Crs01StH.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W03.wea", 4, 4 },
        { "Crs01/Crs01SnH.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W07.wea", 2, 3 },
        { "Crs01/Crs01SnH.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W00.wea", 0, 2 },
        { "Crs01/Crs01SnH.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W07.wea", 2, 3 },
        { "Crs01/Crs01StH.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W03.wea", 4, 4 },
        { "Crs01/Crs01SnH.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W02.wea", 1, 2 },
        { "Crs01/Crs01SnE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W02.wea", 1, 2 },
        { "Crs01/Crs01StE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W09.wea", 3, 3 },
        { "Crs01/Crs01StE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W03.wea", 4, 4 },
        { "Crs01/Crs01SnE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W07.wea", 2, 4 },
        { "Crs01/Crs01SnE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W00.wea", 0, 2 },
        { "Crs01/Crs01SnE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W02.wea", 1, 4 },
        { "Crs01/Crs01SnE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W07.wea", 2, 3 },
        { "Crs01/Crs01StE.env", "Crs01/Crs01S_E.env", "Crs01/Crs01W03.wea", 4, 4 },
        { "Crs01/Crs01All.env", "Crs01/Crs01S_H.env", "Crs01/Crs01W00.wea", 0, 2 },
    },
    {
#if VERSION == VERSION_DEMO
        { "Crs02/Crs02StN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02StN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02StN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02StN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02StN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 4, 4 },
#else
        { "Crs02/Crs02SnN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 1, 2 },
        { "Crs02/Crs02SnN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 2, 3 },
        { "Crs02/Crs02StN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 4, 3 },
        { "Crs02/Crs02StN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W02.wea", 3, 4 },
        { "Crs02/Crs02SnN.env", "Crs02/Crs02S_N.env", "Crs02/Crs02W00.wea", 0, 2 },
#endif
        { "Crs02/Crs02StH.env", "Crs02/Crs02S_H.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02SnH.env", "Crs02/Crs02S_H.env", "Crs02/Crs02W02.wea", 2, 3 },
        { "Crs02/Crs02SnH.env", "Crs02/Crs02S_H.env", "Crs02/Crs02W00.wea", 0, 2 },
        { "Crs02/Crs02SnH.env", "Crs02/Crs02S_H.env", "Crs02/Crs02W02.wea", 2, 3 },
        { "Crs02/Crs02SnH.env", "Crs02/Crs02S_H.env", "Crs02/Crs02W02.wea", 1, 2 },
        { "Crs02/Crs02StH.env", "Crs02/Crs02S_H.env", "Crs02/Crs02W02.wea", 3, 4 },
        { "Crs02/Crs02StH.env", "Crs02/Crs02S_H.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02SnE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W02.wea", 1, 2 },
        { "Crs02/Crs02SnE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W02.wea", 2, 3 },
        { "Crs02/Crs02StE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02StE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W02.wea", 3, 3 },
        { "Crs02/Crs02SnE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W00.wea", 0, 2 },
        { "Crs02/Crs02StE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02SnE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W02.wea", 2, 3 },
        { "Crs02/Crs02StE.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W02.wea", 4, 4 },
        { "Crs02/Crs02All.env", "Crs02/Crs02S_E.env", "Crs02/Crs02W00.wea", 0, 1 },
    },
    {
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03StH.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W08.wea", 0, 2 },
        { "Crs03/Crs03StH.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W08.wea", 0, 2 },
        { "Crs03/Crs03SnH.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03StH.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W03.wea", 0, 2 },
        { "Crs03/Crs03SnH.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03SnH.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W06.wea", 0, 2 },
        { "Crs03/Crs03SnH.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 2 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W06.wea", 2, 2 },
        { "Crs03/Crs03Stm.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W08.wea", 3, 3 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 1 },
        { "Crs03/Crs03Stm.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W03.wea", 4, 3 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W02.wea", 1, 1 },
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W06.wea", 2, 2 },
        { "Crs03/Crs03Stm.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W08.wea", 3, 3 },
#if VERSION >= VERSION_USA
        { "Crs03/Crs03X.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W01.wea", 0, 1 },
#else
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 1 },
#endif
        { "Crs03/Crs03.env", "Crs03/Crs03S_E.env", "Crs03/Crs03W00.wea", 0, 1 },
    },
    {
#if VERSION == VERSION_DEMO
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W08.wea", 3, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W08.wea", 3, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W08.wea", 3, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W08.wea", 3, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W08.wea", 3, 0 },
#else
        { "Crs04/Crs04.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W00.wea", 1, 0 },
        { "Crs04/Crs04.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W02.wea", 0, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W07.wea", 2, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W08.wea", 3, 1 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_N.env", "Crs04/Crs04W03.wea", 4, 1 },
#endif
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_H.env", "Crs04/Crs04W07.wea", 2, 0 },
        { "Crs04/Crs04.env", "Crs04/Crs04S_H.env", "Crs04/Crs04W00.wea", 1, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_H.env", "Crs04/Crs04W03.wea", 4, 1 },
        { "Crs04/Crs04.env", "Crs04/Crs04S_H.env", "Crs04/Crs04W02.wea", 0, 0 },
        { "Crs04/Crs04Stm.env", "Crs04/Crs04S_H.env", "Crs04/Crs04W08.wea", 3, 1 },
        { "Crs04/Crs04.env", "Crs04/Crs04S_H.env", "Crs04/Crs04W00.wea", 1, 0 },
        { "Crs04/Crs04.env", "Crs04/Crs04S_H.env", "Crs04/Crs04W02.wea", 1, 0 },
        { "Crs04/Crs04SnE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W00.wea", 1, 0 },
        { "Crs04/Crs04SnE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W02.wea", 1, 0 },
        { "Crs04/Crs04StE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W07.wea", 2, 1 },
        { "Crs04/Crs04StE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W08.wea", 3, 1 },
        { "Crs04/Crs04StE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W03.wea", 4, 2 },
        { "Crs04/Crs04SnE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W02.wea", 0, 2 },
        { "Crs04/Crs04SnE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W02.wea", 1, 0 },
        { "Crs04/Crs04StE.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W07.wea", 2, 1 },
        { "Crs04/Crs04.env", "Crs04/Crs04S_E.env", "Crs04/Crs04W02.wea", 0, 2 },
    },
    {
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
        { "Crs05/Crs05.env", "Crs05/Crs05S.env", "Crs05/Crs05W00.wea", 0, 2 },
    },
    {
        { "Crs06/Crs06StH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W00.wea", 0, 2 },
        { "Crs06/Crs06StH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W00.wea", 0, 2 },
        { "Crs06/Crs06StH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W00.wea", 0, 2 },
        { "Crs06/Crs06SnH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W00.wea", 0, 2 },
        { "Crs06/Crs06SnH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W00.wea", 0, 2 },
        { "Crs06/Crs06StH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W06.wea", 2, 1 },
        { "Crs06/Crs06SnH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W02.wea", 1, 1 },
        { "Crs06/Crs06SnH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W00.wea", 0, 1 },
        { "Crs06/Crs06StH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W03.wea", 3, 2 },
        { "Crs06/Crs06SnH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W00.wea", 0, 1 },
        { "Crs06/Crs06StH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W06.wea", 2, 1 },
        { "Crs06/Crs06StH.env", "Crs06/Crs06S_H.env", "Crs06/Crs06W03.wea", 4, 2 },
        { "Crs06/Crs06StE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W06.wea", 2, 2 },
        { "Crs06/Crs06StE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W03.wea", 4, 3 },
        { "Crs06/Crs06StE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W06.wea", 3, 2 },
        { "Crs06/Crs06SnE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W02.wea", 1, 1 },
#if VERSION >= VERSION_USA
        { "Crs06/Crs06X.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W07.wea", 0, 1 },
#else
        { "Crs06/Crs06SnE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W00.wea", 0, 1 },
#endif
        { "Crs06/Crs06StE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W06.wea", 2, 2 },
        { "Crs06/Crs06StE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W03.wea", 3, 3 },
        { "Crs06/Crs06StE.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W06.wea", 3, 2 },
        { "Crs06/Crs06All.env", "Crs06/Crs06S_E.env", "Crs06/Crs06W00.wea", 0, 2 },
    },
    {
#if VERSION == VERSION_DEMO
        { "Crs07/Crs07SnN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W00.wea", 0, 2 },
        { "Crs07/Crs07SnN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W00.wea", 0, 2 },
#else
        { "Crs07/Crs07StN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W03.wea", 4, 4 },
        { "Crs07/Crs07StN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W01.wea", 3, 3 },
#endif
        { "Crs07/Crs07SnN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W00.wea", 0, 2 },
#if VERSION == VERSION_DEMO
        { "Crs07/Crs07SnN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W00.wea", 0, 2 },
        { "Crs07/Crs07SnN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W00.wea", 0, 2 },
#else
        { "Crs07/Crs07StN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W02.wea", 2, 3 },
        { "Crs07/Crs07SnN.env", "Crs07/Crs07S_N.env", "Crs07/Crs07W02.wea", 1, 2 },
#endif
        { "Crs07/Crs07SnH.env", "Crs07/Crs07S_H.env", "Crs07/Crs07W00.wea", 0, 2 },
        { "Crs07/Crs07StH.env", "Crs07/Crs07S_H.env", "Crs07/Crs07W02.wea", 2, 3 },
        { "Crs07/Crs07StH.env", "Crs07/Crs07S_H.env", "Crs07/Crs07W08.wea", 3, 3 },
        { "Crs07/Crs07StH.env", "Crs07/Crs07S_H.env", "Crs07/Crs07W08.wea", 3, 3 },
        { "Crs07/Crs07StH.env", "Crs07/Crs07S_H.env", "Crs07/Crs07W03.wea", 4, 4 },
        { "Crs07/Crs07StH.env", "Crs07/Crs07S_H.env", "Crs07/Crs07W03.wea", 4, 4 },
        { "Crs07/Crs07SnH.env", "Crs07/Crs07S_H.env", "Crs07/Crs07W02.wea", 1, 2 },
        { "Crs07/Crs07StE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W03.wea", 4, 4 },
        { "Crs07/Crs07StE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W08.wea", 3, 3 },
        { "Crs07/Crs07SnE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W00.wea", 0, 3 },
        { "Crs07/Crs07SnE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W02.wea", 1, 3 },
        { "Crs07/Crs07StE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W03.wea", 4, 4 },
        { "Crs07/Crs07StE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W08.wea", 3, 3 },
        { "Crs07/Crs07StE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W02.wea", 2, 3 },
        { "Crs07/Crs07SnE.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W00.wea", 0, 3 },
        { "Crs07/Crs07SnH.env", "Crs07/Crs07S_E.env", "Crs07/Crs07W06.wea", 0, 3 },
    },
    {
#if VERSION == VERSION_DEMO
        { "Crs08/Crs08SnN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W04.wea", 0, 2 },
        { "Crs08/Crs08SnN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W04.wea", 0, 2 },
        { "Crs08/Crs08SnN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W04.wea", 0, 2 },
        { "Crs08/Crs08SnN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W04.wea", 0, 2 },
#else
        { "Crs08/Crs08StN.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W05.wea", 1, 2 },
        { "Crs08/Crs08StN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W01.wea", 3, 3 },
        { "Crs08/Crs08StN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W03.wea", 4, 4 },
        { "Crs08/Crs08StN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W02.wea", 2, 2 },
#endif
        { "Crs08/Crs08SnN.env", "Crs08/Crs08S_N.env", "Crs08/Crs08W04.wea", 0, 2 },
        { "Crs08/Crs08SnH.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W00.wea", 0, 2 },
        { "Crs08/Crs08SnH.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W02.wea", 1, 2 },
        { "Crs08/Crs08StH.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W01.wea", 3, 3 },
        { "Crs08/Crs08StH.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W03.wea", 4, 4 },
        { "Crs08/Crs08StH.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W02.wea", 3, 4 },
        { "Crs08/Crs08SnH.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W00.wea", 0, 2 },
        { "Crs08/Crs08StH.env", "Crs08/Crs08S_H.env", "Crs08/Crs08W03.wea", 2, 3 },
        { "Crs08/Crs08SnE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W00.wea", 0, 2 },
        { "Crs08/Crs08SnE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W02.wea", 1, 2 },
        { "Crs08/Crs08StE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W01.wea", 3, 3 },
        { "Crs08/Crs08StE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W03.wea", 4, 4 },
        { "Crs08/Crs08StE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W02.wea", 2, 3 },
        { "Crs08/Crs08SnE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W00.wea", 0, 2 },
        { "Crs08/Crs08StE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W03.wea", 3, 4 },
        { "Crs08/Crs08SnE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W02.wea", 1, 2 },
        { "Crs08/Crs08SnE.env", "Crs08/Crs08S_E.env", "Crs08/Crs08W00.wea", 0, 2 },
    },
    {
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
        { "Crs09/Crs09.env", "Crs09/Crs09S.env", "Crs09/Crs09W00.wea", 0, 2 },
    },
};

// Stunt mode weather by course and difficulty.
s16 StuntCourseVariants[10][3] = {
    { 12, 12, 12 },
    { 0, 5, 13 },
#if VERSION == VERSION_PAL
    { 0, 7, 12 },
#else
    { 4, 7, 12 },
#endif
    { 12, 12, 12 },
    { 1, 10, 16 },
    { 0, 0, 0 },
    { 7, 7, 17 },
    { 2, 6, 16 },
    { 4, 6, 18 },
    { 0, 0, 0 },
};

RewardCourseFiles RewardVariantFiles[10][3] = {
    {
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
    },
    {
        { 0, "Crs01/Crs01SnN.env", "Crs01/Crs01W10.wea" },
        { 6, "Crs01/Crs01StH.env", "Crs01/Crs01W03.wea" },
        { 16, "Crs01/Crs01SnE.env", "Crs01/Crs01W00.wea" },
    },
    {
        { 0, "Crs02/Crs02SnN.env", "Crs02/Crs02W00.wea" },
        { 0, "Crs02/Crs02SnN.env", "Crs02/Crs02W00.wea" },
        { 0, "Crs02/Crs02SnN.env", "Crs02/Crs02W00.wea" },
    },
    {
        { 14, "Crs03/Crs03awa.env", "Crs03/Crs03W00.wea" },
        { 14, "Crs03/Crs03awa.env", "Crs03/Crs03W00.wea" },
        { 14, "Crs03/Crs03awa.env", "Crs03/Crs03W04.wea" },
    },
    {
        { 1, "Crs04/Crs04.env", "Crs04/Crs04W02.wea" },
        { 1, "Crs04/Crs04.env", "Crs04/Crs04W02.wea" },
        { 1, "Crs04/Crs04.env", "Crs04/Crs04W02.wea" },
    },
    {
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
    },
    {
        { 16, "Crs06/Crs06awa.env", "Crs06/Crs06W00.wea" },
#if VERSION >= VERSION_USA
        { 7, "Crs06/Crs06awa.env", "Crs06/Crs06W00.wea" },
#else
        { 16, "Crs06/Crs06awa.env", "Crs06/Crs06W00.wea" },
#endif
        { 16, "Crs06/Crs06awa.env", "Crs06/Crs06W00.wea" },
    },
    {
        { 2, "Crs07/Crs07SnN.env", "Crs07/Crs07W00.wea" },
        { 2, "Crs07/Crs07SnN.env", "Crs07/Crs07W00.wea" },
        { 2, "Crs07/Crs07SnN.env", "Crs07/Crs07W00.wea" },
    },
    {
        { 0, "Crs08/Crs08SnN.env", "Crs08/Crs08W08.wea" },
        { 0, "Crs08/Crs08SnN.env", "Crs08/Crs08W08.wea" },
        { 0, "Crs08/Crs08SnN.env", "Crs08/Crs08W08.wea" },
    },
    {
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
        { 0, "Crs00/Crs00.env", "Crs00/Crs00W00.wea" },
    },
};

// Added to world positions to get cell coordinates.
Vec2 CourseCenters[10] = {
    { 0.0f, 0.0f },
    { 0.0f, 0.0f },
    { 0.0f, 0.0f },
    { 790.0f, 880.0f },
    { 0.0f, 0.0f },
    { 0.0f, 0.0f },
    { 0.0f, 0.0f },
    { 400.0f, 570.0f },
    { 0.0f, 0.0f },
    { 0.0f, 0.0f },
};
