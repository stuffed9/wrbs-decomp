#include <dolphin.h>

// Copies the game's persistent data (records, settings, unlocks, ghost) to and from the memory card save buffer.
// The offsets are into that buffer.

typedef struct TimeRecord {
    s32 timeMs; // or score in stunt mode
    s32 character;
    s32 weather;
    char name[4]; // three-letter initials
} TimeRecord;

typedef struct CourseFile {
    u8 unk0[0x3C];
    u8 weatherType;
    u8 unk3D;
} CourseFile; // 0x3E

typedef struct CourseSelectState {
    s16 champCourseRaced[10];
    u8 unk14[8];
} CourseSelectState; // 0x1C

void getCardData(void* dst, s32 offset, s32 size);
void setCardData(void* src, s32 offset, s32 size);
void SetSoundOutputMode(s32 mode);
void SetMusicAndSfxVolume(s32 musicVol, s32 sfxVol);

extern TimeRecord StuntRecordsNormal[30];
extern TimeRecord StuntRecordsHard[30];
extern TimeRecord StuntRecordsExpert[30];
extern TimeRecord BestTimeRecordsNormal[30];
extern TimeRecord BestTimeRecordsHard[30];
extern TimeRecord BestTimeRecordsExpert[30];
extern TimeRecord BestLapRecordsNormal[10];
extern TimeRecord BestLapRecordsHard[10];
extern TimeRecord BestLapRecordsExpert[10];
extern s16 ChampionshipPodiumFinishes[3];
extern s32 NumGhostPoints;
extern u8* lbl_80690E74; // TODO: points at LoadedReplayGhostData (0x2000 bytes)
extern s16 LoadedGhostCourseId;
extern s16 LoadedGhostWeather;
extern s16 LoadedGhostDifficulty;
extern s16 LoadedGhostGameKind;
extern s32 LoadedGhostTotalTimeMs;
extern u8 CourseVariantUnlocked[10][21];
extern s32 DolphinParkCleared;
extern s32 MusicVolSetting;
extern s32 SfxVolSetting;
extern s32 VoiceVolSetting;
extern s32 SoundMode;
extern u8 lbl_80631E80[0x1E];
extern s32 RumbleEnabledMaybe;
extern u8 TutorialLessonCleared[8][8];
extern s32 SavedChampionshipCareerPoints[4];
extern s8 BestChampionshipRank[3];
extern s16 NormalChampionshipCleared[4]; // normal, hard, expert, unknown
extern s32 ChampionshipCareerPoints[4];
extern s32 BestTimeLapSplitsMs[10][9];
extern s32 StartingGrid[28];
extern s32 NumCharactersInRace;
extern s16 lbl_8069170E;
extern CourseSelectState CourseSelectStates[3];
extern CourseFile lbl_802C9FC4[10][21];

void ClearLoadedGhost(void);

#include "wrSaveDataDefaults.h"

// TODO: nonmatching. The first loop uses more callee-saved registers than the original (r15-r31, original r24-r31),
// the rest has the same shape with other registers. Default* names are Ghidra's labels, and the layout is unverified.
void ResetGameDataToDefaults(void) {
    int i;
    int j;
    int k;

    for (i = 0; i < 10; i++) {
        for (j = 0; j < 3; j++) {
            BestTimeRecordsNormal[i * 3 + j] = DefaultBestTimeRecordsNormal[i * 3 + j];
            BestTimeRecordsHard[i * 3 + j] = DefaultBestTimeRecordsHard[i * 3 + j];
            BestTimeRecordsExpert[i * 3 + j] = DefaultBestTimeRecordsExpert[i * 3 + j];
        }
        BestLapRecordsNormal[i] = DefaultBestLapRecordsNormal[i];
        BestLapRecordsHard[i] = DefaultBestLapRecordsHard[i];
        BestLapRecordsExpert[i] = DefaultBestLapRecordsExpert[i];
        for (k = 0; k < 9; k++) {
            BestTimeLapSplitsMs[i][k] = -1;
        }
    }
    BestChampionshipRank[0] = -1;
    BestChampionshipRank[1] = -1;
    BestChampionshipRank[2] = -1;
    for (i = 0; i < 10; i++) {
        for (j = 0; j < 21; j++) {
            if (lbl_802C9FC4[i][j].weatherType == 0) {
                CourseVariantUnlocked[i][j] = 1;
            } else {
                CourseVariantUnlocked[i][j] = 0;
            }
        }
    }
    for (i = 0; i < 10; i++) {
        for (j = 0; j < 3; j++) {
            StuntRecordsNormal[i * 3 + j] = DefaultStuntRecordsNormal[i * 3 + j];
            StuntRecordsHard[i * 3 + j] = DefaultStuntRecordsHard[i * 3 + j];
            StuntRecordsExpert[i * 3 + j] = DefaultStuntRecordsExpert[i * 3 + j];
        }
    }
    for (i = 0; i < NumCharactersInRace; i++) {
        StartingGrid[i] = NumCharactersInRace - 1 - i;
    }
    memset(lbl_80631E80, 0, 0x1E);
    ChampionshipPodiumFinishes[2] = 0;
    ChampionshipPodiumFinishes[1] = 0;
    ChampionshipPodiumFinishes[0] = 0;
    NormalChampionshipCleared[0] = 0;
    NormalChampionshipCleared[1] = 0;
    NormalChampionshipCleared[2] = 0;
    NormalChampionshipCleared[3] = 0;
    ChampionshipCareerPoints[0] = 0;
    SavedChampionshipCareerPoints[0] = 0;
    ChampionshipCareerPoints[1] = 0;
    SavedChampionshipCareerPoints[1] = 0;
    ChampionshipCareerPoints[2] = 0;
    SavedChampionshipCareerPoints[2] = 0;
    ChampionshipCareerPoints[3] = 0;
    SavedChampionshipCareerPoints[3] = 0;
    DolphinParkCleared = 0;
    for (i = 0; i < 3; i++) {
        for (j = 0; j < 10; j++) {
            CourseSelectStates[i].champCourseRaced[j] = 0;
        }
    }
    MusicVolSetting = 0x7F;
    lbl_8069170E = 3;
    SfxVolSetting = 0x7F;
    VoiceVolSetting = 0x7F;
    ClearLoadedGhost();
    for (i = 0; i < 8; i++) {
        for (j = 0; j < 8; j++) {
            TutorialLessonCleared[i][j] = 0;
        }
    }
}

void LoadGameDataFromSaveSlot(void) {
    s32 soundMode;

    getCardData(StuntRecordsNormal, 0x36, 0x1E0);
    getCardData(StuntRecordsHard, 0x216, 0x1E0);
    getCardData(StuntRecordsExpert, 0x3F6, 0x1E0);
    getCardData(BestTimeRecordsNormal, 0x5D6, 0x1E0);
    getCardData(BestLapRecordsNormal, 0x7B6, 0xA0);
    getCardData(BestTimeRecordsHard, 0x856, 0x1E0);
    getCardData(BestLapRecordsHard, 0xA36, 0xA0);
    getCardData(BestTimeRecordsExpert, 0xAD6, 0x1E0);
    getCardData(BestLapRecordsExpert, 0xCB6, 0xA0);
    getCardData(ChampionshipPodiumFinishes, 0x20, 6);
    getCardData(&NumGhostPoints, 0x1300, 4);
    getCardData(lbl_80690E74, 0x1310, 0x2000);
    getCardData(&LoadedGhostCourseId, 0x1304, 2);
    getCardData(&LoadedGhostWeather, 0x1306, 2);
    getCardData(&LoadedGhostDifficulty, 0x1308, 2);
    getCardData(&LoadedGhostGameKind, 0x130A, 2);
    getCardData(&LoadedGhostTotalTimeMs, 0x130C, 4);
    getCardData(CourseVariantUnlocked, 0x122E, 0xD2);
    getCardData(&DolphinParkCleared, 0x3310, 4);
    getCardData(&MusicVolSetting, 0x26, 4);
    getCardData(&SfxVolSetting, 0x2A, 4);
    getCardData(&VoiceVolSetting, 0x2E, 4);
    // 3 is the default when the save has no sound mode yet
    soundMode = 3;
    getCardData(&soundMode, 0x32, 4);
    if (soundMode != 3) {
        SetSoundOutputMode((u8)soundMode);
        setCardData(&SoundMode, 0x32, 4);
    }
    SetMusicAndSfxVolume(MusicVolSetting, SfxVolSetting);
    getCardData(lbl_80631E80, 0x3314, 0x1E);
    getCardData(&RumbleEnabledMaybe, 0x3332, 4);
    getCardData(TutorialLessonCleared, 0x3336, 0x40);
    getCardData(SavedChampionshipCareerPoints, 0x3376, 0x10);
    getCardData(BestChampionshipRank, 0x3386, 3);
    getCardData(NormalChampionshipCleared, 0x3389, 8);
}

void StoreGameDataToSaveSlot(void) {
    setCardData(StuntRecordsNormal, 0x36, 0x1E0);
    setCardData(StuntRecordsHard, 0x216, 0x1E0);
    setCardData(StuntRecordsExpert, 0x3F6, 0x1E0);
    setCardData(BestTimeRecordsNormal, 0x5D6, 0x1E0);
    setCardData(BestLapRecordsNormal, 0x7B6, 0xA0);
    setCardData(BestTimeRecordsHard, 0x856, 0x1E0);
    setCardData(BestLapRecordsHard, 0xA36, 0xA0);
    setCardData(BestTimeRecordsExpert, 0xAD6, 0x1E0);
    setCardData(BestLapRecordsExpert, 0xCB6, 0xA0);
    setCardData(ChampionshipPodiumFinishes, 0x20, 6);
    setCardData(&NumGhostPoints, 0x1300, 4);
    setCardData(lbl_80690E74, 0x1310, 0x2000);
    setCardData(&LoadedGhostCourseId, 0x1304, 2);
    setCardData(&LoadedGhostWeather, 0x1306, 2);
    setCardData(&LoadedGhostDifficulty, 0x1308, 2);
    setCardData(&LoadedGhostGameKind, 0x130A, 2);
    setCardData(&LoadedGhostTotalTimeMs, 0x130C, 4);
    setCardData(CourseVariantUnlocked, 0x122E, 0xD2);
    setCardData(&DolphinParkCleared, 0x3310, 4);
    setCardData(&MusicVolSetting, 0x26, 4);
    setCardData(&SfxVolSetting, 0x2A, 4);
    setCardData(&VoiceVolSetting, 0x2E, 4);
    setCardData(&SoundMode, 0x32, 4);
    SetSoundOutputMode(SoundMode + 0x7F); // TODO: odd offset
    setCardData(lbl_80631E80, 0x3314, 0x1E);
    setCardData(&RumbleEnabledMaybe, 0x3332, 4);
    setCardData(TutorialLessonCleared, 0x3336, 0x40);
    setCardData(SavedChampionshipCareerPoints, 0x3376, 0x10);
    setCardData(BestChampionshipRank, 0x3386, 3);
    setCardData(NormalChampionshipCleared, 0x3389, 8);
}

void SaveGhostToCard(void) {
    setCardData(&NumGhostPoints, 0x1300, 4);
    setCardData(lbl_80690E74, 0x1310, 0x2000);
    setCardData(&LoadedGhostCourseId, 0x1304, 2);
    setCardData(&LoadedGhostWeather, 0x1306, 2);
    setCardData(&LoadedGhostDifficulty, 0x1308, 2);
    setCardData(&LoadedGhostGameKind, 0x130A, 2);
    setCardData(&LoadedGhostTotalTimeMs, 0x130C, 4);
}
