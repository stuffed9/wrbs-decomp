#include <dolphin.h>
#include <placeholder.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/sprite.h>
#include <wr/timerecord.h>

// The course intro shown before a race: a flyover of the course with a side panel (weather, waves, points
// or records), while the announcer reads a few voice lines streamed from disc. A skips it after 30 frames.

typedef struct CameraShot {
    s8 cameraType; // 0x0
    Vec pos; // 0x4
    Vec lookAt; // 0x10
    Vec forward; // 0x1C
    Vec up; // 0x28
    u8 unk34[0x44 - 0x34];
    f32 stickOffsetMaybe; // 0x44
    u8 unk48[0x50 - 0x48];
    f32 fov; // 0x50
    u8 unk54; // 0x54
    u8 hideTargetModelMaybe; // 0x55: for cameraType 9, probably a first-person view
    u8 unk56[0xA0 - 0x56];
    f32 frustumShiftX; // 0xA0
    f32 frustumShiftY; // 0xA4
    f32 field112_0xa8; // 0xA8: copied with the pair above
    f32 field113_0xac; // 0xAC
    u8 unkB0[0xC0 - 0xB0];
    f32 elapsedTimeFrames; // 0xC0
    f32 segDurationSecs0; // 0xC4
    f32 segDurationSecs1; // 0xC8
    f32 segDurationSecs2; // 0xCC
} CameraShot;

typedef struct VoiceLineRange {
    s8 first;
    s8 count;
} VoiceLineRange;

typedef struct SndDataEntry {
    u32 offset;
    u32 length;
} SndDataEntry;

typedef struct SndDataTable {
    u32 unk0;
    SndDataEntry entries[1];
} SndDataTable;

extern JetSki JetSkis[];
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern CameraShot lbl_803DFEAC[];
extern GXRenderModeObj* pRenderMode;
extern TimeRecord StuntRecordsNormal[10][3];
extern TimeRecord StuntRecordsHard[10][3];
extern TimeRecord StuntRecordsExpert[10][3];
extern TimeRecord BestTimeRecordsNormal[10][3];
extern TimeRecord BestTimeRecordsHard[10][3];
extern TimeRecord BestTimeRecordsExpert[10][3];
extern TimeRecord BestLapRecordsNormal[10];
extern TimeRecord BestLapRecordsHard[10];
extern TimeRecord BestLapRecordsExpert[10];
extern const s16 ChampionshipPointsPerRank[10];
extern const s16 ChampionshipQualifyingPoints[3][8];
extern s32 ChampionshipScore[];
extern const u8 lbl_8016DBC8[];
extern GXColor lbl_8069065C;
extern GXColor lbl_80690660;
extern s32 VoiceVolSetting;
extern s32 lbl_8069072C;
extern s32 lbl_80691284;
extern SndDataTable* lbl_806912C0;
extern u8 SoundTestCheatEnabled;
extern s16 CourseId;
extern s16 WeatherIndex;
extern s16 CourseDifficulty;
extern s16 WeatherOrRaceIndex;
extern s16 NumCoursesForMode;
extern s16 NumReplayCameraShots;
extern s16 CurrentShotIndex[];
extern s16 KeepCourseDataLoadedMaybe;
extern s16 TransitionStateMaybe;
extern s16 NumHumanPlayers;
extern s8 WaterReflectionEnabled;
extern s32 NextGameState;
extern s32 lbl_80690FF0;
extern u32 ScreenTransitionFlags;

// First voice line for each course; the line is picked from two
static const u8 OpeningCourseLines[10] = { 0, 2, 4, 14, 6, 0, 10, 8, 12 };
// Frame at which each voice line can start at the earliest
static const s32 OpeningLineStartFrames[6] = { 20, 50, 80, 110, 0, 0 };
static const s16 OpeningWeatherIconDescriptors[] = { 4, 0, 1, 2, 3 };

static VoiceLineRange OpeningWeatherLines[16] = {
    { 0x22, 3 }, { 0x3B, 3 }, { 0x27, 3 }, { 0x31, 3 }, { 0x36, 3 }, { 0x40, 3 }, { 0x40, 3 }, { 0x2C, 3 },
    { 0x25, 2 }, { 0x3E, 2 }, { 0x2A, 2 }, { 0x34, 2 }, { 0x39, 2 }, { 0x5E, 3 }, { 0x61, 2 }, { 0, 0 },
};
static VoiceLineRange OpeningWaveLines[6] = {
    { 0x43, 3 }, { 0x46, 3 }, { 0x46, 3 }, { 0x49, 3 }, { 0x4C, 3 }, { 0x4C, 3 },
};

static s32 OpeningVoiceLines[5];

static VoiceLineRange OpeningRaceLines[4] = { { 0x10, 5 }, { 0x15, 6 }, { 0x1B, 7 } };
u32 OpeningStartSfx = -1;

// Global .sbss comes out in reverse declaration order
s32 OpeningSkipTimer;
s32 OpeningFadeOut;
f32 OpeningPulse;
s16 OpeningPulseAlpha;
s16 OpeningPulseFalling;
Sprite* OpeningSprite;
s32 OpeningLineIdx;
s32 OpeningLineTimer;

void RaceStateInit(void);
void RaceStateUpdate(void);
void DefaultStateDraw(void);
void DefaultStateEnd(void);
void StreamAlloc(u8 volume);
void SetStreamVolume(s32 volume);
void StreamOpen(char* path, u32 offset, u32 length, u32 flags, s32 volume, u32 frequency);
void StreamActivate(void);
BOOL IsStreamFinished(void);
void StreamDeactivate(void);
void StreamFree(void);
void GetCourseSfxEnvIdsMaybe_8009b9e0(s16 race, s16* waves, s16* weather);
int rand(void);
s32 SndWriteFlag(u8 num, s32 value);
void PlayMusicStream(s32 stream, s32 a, s32 b, s32 flags);
void FadeOutMusic(int frames);
u32 PlaySfx(u16 fxId, s16 volume, u8 pan);
s32 DrawSpriteUntinted(Sprite* sprite, f32 x, f32 y);
s32 DrawSpriteDuotone(Sprite* sprite, f32 x, f32 y);
void SetFont(s32 font);
void DrawText(s16 x, s16 y, u32 color, char* str);
void Setup2DRenderState(void);
void InvokeScreenTransitionFunction(void);

// fabricated: the stores through an inline don't share the addresses that the clears above and below keep
// in registers, which the original shows. The 0x10 bytes of padding in its caller are unexplained.
static void SetOpeningVoiceLine(s32 idx, s32 line) {
    OpeningVoiceLines[idx] = line;
}

void OpeningStateInit(void) {
    u8 _[6];
    s16 waves;
    s16 weather;
    u32 character;
    s32 idx;
    PAD_STACK(0xA);

    RaceStateInit();
    OpeningFadeOut = 0;
    StreamAlloc(VoiceVolSetting * lbl_8069072C / 127);
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    OpeningVoiceLines[0] = -1;
    OpeningVoiceLines[1] = -1;
    OpeningVoiceLines[2] = -1;
    OpeningVoiceLines[3] = -1;
    OpeningVoiceLines[4] = -1;
    SetOpeningVoiceLine(0, OpeningCourseLines[GameKind.course] + (rand() & 1));
    SetOpeningVoiceLine(1, WeatherOrRaceIndex + OpeningRaceLines[GameKind.difficulty].first);
    if (weather < 0 || weather >= 5) {
        weather = 0;
    }
    if (waves <= -1 || waves >= 6) {
        waves = 0;
    }
    if (GameKind.course == 0) {
        if (GameKind.kind == 0 && GameKind.difficulty == 0) {
            character = JetSkis[0].character;
            idx = character;
            if (character >= 8) {
                idx = 0;
            }
            if (SoundTestCheatEnabled == 0) {
                SetOpeningVoiceLine(2, lbl_8016DBC8[idx] + 0x65);
            } else {
                SetOpeningVoiceLine(2, 0x6D);
            }
        }
    } else {
        if (CourseId == 2) {
            weather += 8;
        } else if (CourseId == 8) {
            if (GameKind.difficulty == 0) {
                if (weather == 0) {
                    weather = 8;
                }
            } else {
                if (weather == 0) {
                    weather = 13;
                }
            }
            if (weather == 3) {
                weather = 5;
            } else if (weather == 4) {
                weather = 6;
            }
        } else if (CourseId == 6) {
            if (WeatherIndex == 0x10) {
                weather = 8;
            }
        } else if (CourseId == 3) {
            if (WeatherIndex == 0x13) {
                weather = 8;
            }
        } else if (CourseId == 4) {
            if (weather == 1) {
                weather = 7;
            }
        }
        SetOpeningVoiceLine(2, OpeningWeatherLines[weather].first + rand() % OpeningWeatherLines[weather].count);
        SetOpeningVoiceLine(3, OpeningWaveLines[waves].first + rand() % OpeningWaveLines[waves].count);
        SetOpeningVoiceLine(4, rand() % 3 + 0x5B);
    }
    if ((u16)(GameKind.kind - 1) <= 3) {
        OpeningVoiceLines[1] = -1;
        OpeningVoiceLines[2] = -1;
        OpeningVoiceLines[3] = -1;
        OpeningVoiceLines[4] = -1;
    }
    OpeningLineTimer = 0;
    OpeningLineIdx = 0;
    OpeningSkipTimer = 0;
    if (GameKind.kind == 0) {
        OpeningStartSfx = -1;
    } else if ((u16)(GameKind.kind - 1) <= 1) {
        OpeningStartSfx = -1;
    } else {
        OpeningStartSfx = 1;
    }
    SndWriteFlag(0xF, 0);
    SndWriteFlag(0xE, 0);
    PlayMusicStream(lbl_80691284 - 3, -1, 0, 1);
}

void OpeningStateUpdate(void) {
    s32 line;
    SndDataEntry* entry;

    if (OpeningFadeOut == 0) {
        if (((PadStatus[0].button & PAD_BUTTON_A) && OpeningSkipTimer > 30)
            || (CurrentShotIndex[0] == NumReplayCameraShots - 1
                && lbl_803DFEAC[0].elapsedTimeFrames
                    >= 30.0f
                        * (lbl_803DFEAC[0].segDurationSecs0 + lbl_803DFEAC[0].segDurationSecs1
                           + lbl_803DFEAC[0].segDurationSecs2)
                && OpeningLineIdx > 5)) {
            OpeningFadeOut = 1;
            KeepCourseDataLoadedMaybe = 1;
            lbl_80690FF0 = 5;
            ScreenTransitionFlags = 0x40000000;
            TransitionStateMaybe = 0xC;
            if (OpeningStartSfx == -1) {
                if (GameKind.kind == 1 || GameKind.kind == 2) {
                    OpeningStartSfx = PlaySfx(0xDC, 0x7F, 0x40);
                } else {
                    OpeningStartSfx = PlaySfx(0xD3, 0x7F, 0x40);
                }
            }
            FadeOutMusic(0xF);
        }
    } else {
        if (OpeningFadeOut < 255) {
            OpeningFadeOut += 20;
        } else {
            OpeningFadeOut = 255;
        }
        SetStreamVolume((255 - OpeningFadeOut) * -(VoiceVolSetting * lbl_8069072C / 127) / 255);
    }
    OpeningSkipTimer++;
    if (OpeningLineIdx <= 5 && OpeningLineTimer >= OpeningLineStartFrames[OpeningLineIdx] && IsStreamFinished() == 1) {
        if (OpeningLineIdx < 5) {
            line = OpeningVoiceLines[OpeningLineIdx];
            StreamDeactivate();
            if (line >= 0) {
                entry = &lbl_806912C0->entries[line];
                StreamOpen("sound/snddata.obj", entry->offset, entry->length, 0, 0x7F, 22050);
                if (OpeningLineIdx == 4) {
                    SetStreamVolume(VoiceVolSetting * -104 / 127);
                }
                StreamActivate();
                OpeningLineIdx++;
            } else {
                if (GameKind.kind != 2 && GameKind.kind != 1 && OpeningStartSfx == -1) {
                    OpeningStartSfx = PlaySfx(0xD3, 0x7F, 0x40);
                }
                OpeningLineIdx = 6;
            }
        } else {
            OpeningLineIdx++;
            if (GameKind.kind != 2 && GameKind.kind != 1 && OpeningStartSfx == -1) {
                OpeningStartSfx = PlaySfx(0xD3, 0x7F, 0x40);
            }
            OpeningLineIdx = 6;
        }
    }
    OpeningLineTimer++;
    RaceStateUpdate();
}

// Inlined into OpeningStateDraw; its constants come before DrawOpeningPanelBackground's in .sdata2
static void UpdateOpeningPulse(void) {
    if (OpeningPulseFalling != 0) {
        OpeningPulseAlpha -= 20;
        if (OpeningPulseAlpha <= 50) {
            OpeningPulseAlpha = 50;
            OpeningPulseFalling = 0;
        }
    } else {
        OpeningPulseAlpha += 20;
        if (OpeningPulseAlpha >= 255) {
            OpeningPulseAlpha = 255;
            OpeningPulseFalling = 1;
        }
    }
    OpeningPulse = (OpeningPulseAlpha - 50.0f) / 205.0f;
}

void DrawOpeningPanelBackground(void) {
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetNumTexGens(0);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(0, 0);
    GXColor1u32(0x05117266);
    GXPosition2s16(206, 0);
    GXColor1u32(0x05117266);
    GXPosition2s16(206, 480);
    GXColor1u32(0x05117266);
    GXPosition2s16(0, 480);
    GXColor1u32(0x05117266);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

void DrawOpeningChampionship(void) {
    s16 waves;
    s16 weather;

    DrawOpeningPanelBackground();
    if (GameKind.course == 0) {
        OpeningSprite->descriptor = 0x1A;
    } else if (WeatherOrRaceIndex == NumCoursesForMode - 1) {
        OpeningSprite->descriptor = 0x19;
    } else {
        OpeningSprite->descriptor = WeatherOrRaceIndex + 0x13;
    }
    DrawSpriteUntinted(OpeningSprite, 34.0f, 37.0f);
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    OpeningSprite->descriptor = OpeningWeatherIconDescriptors[weather];
    DrawSpriteUntinted(OpeningSprite, 76.0f, 76.0f);
    OpeningSprite->descriptor = waves + 0x20;
    OpeningSprite->color1 = 0xFF;
    OpeningSprite->color2 = 0xDDFF8CFF;
    DrawSpriteDuotone(OpeningSprite, 26.0f, 147.0f);
    if (GameKind.course != 0 && WeatherOrRaceIndex < NumCoursesForMode - 1) {
        char tens[2] = "0";
        char ones[2] = "0";
        s16 needed = ChampionshipQualifyingPoints[CourseDifficulty][WeatherOrRaceIndex] - ChampionshipScore[0];
        s16 rank;
        s32 points;

        OpeningSprite->descriptor = 0x1F;
        DrawSpriteUntinted(OpeningSprite, 34.0f, 321.0f);
        if (needed > 0) {
            SetFont(9);
            for (rank = 7; rank >= 0; rank--) {
                if (needed <= ChampionshipPointsPerRank[rank]) {
                    OpeningSprite->descriptor = rank + 5;
                    OpeningSprite->color1 = 0xFF;
                    OpeningSprite->color2 = 0xFFC700FF;
                    DrawSpriteDuotone(OpeningSprite, 75.0f, 370.0f);
                    points = ChampionshipPointsPerRank[rank];
                    if (points < 10) {
                        ones[0] = points + '0';
                    } else {
                        tens[0] = points / 10 + '0';
                        ones[0] = points % 10 + '0';
                    }
                    if (tens[0] == '0') {
                        DrawText(0x4C, 0x19A, -1, ones);
                    } else {
                        DrawText(0x47, 0x19A, -1, tens);
                        DrawText(0x53, 0x19A, -1, ones);
                    }
                    break;
                }
            }
            OpeningSprite->descriptor = 0xE;
            DrawSpriteUntinted(OpeningSprite, 35.0f, 403.0f);
        } else {
            OpeningSprite->descriptor = 0xF;
            OpeningSprite->color1 = 0xFF;
            OpeningSprite->color2 = 0xFFC700FF;
            DrawSpriteDuotone(OpeningSprite, 75.0f, 370.0f);
            OpeningSprite->descriptor = 0x12;
            DrawSpriteUntinted(OpeningSprite, 35.0f, 403.0f);
        }
    }
}

// Draws a time as m'ss"cc, or dashes when there is no record
void DrawOpeningRecordTime(s32 y, s32 time) {
    char text[9];
    char str[2] = "";
    s16 xs[8] = { 0x3D, 0x46, 0x4F, 0x5B, 0x66, 0x71, 0x7D, 0x8A };
    s32 i;
    s32 ms;
    s32 secs;

    if (time < 0) {
        time = 0;
    }
    if (time > 599999) {
        time = 599999;
    }
    if (time == 599999) {
        text[0] = '-';
        text[1] = '\'';
        text[2] = '-';
        text[3] = '-';
        text[4] = '"';
        text[5] = '-';
        text[6] = '-';
        text[7] = '-';
        text[8] = '\0';
    } else {
        secs = (time / 1000) % 60;
        ms = time % 1000;
        text[0] = time / 1000 / 60 + '0';
        text[1] = '\'';
        text[2] = secs / 10 + '0';
        text[3] = secs % 10 + '0';
        text[4] = '"';
        text[5] = ms / 100 + '0';
        if (time == 0) {
            text[7] = '0';
            text[6] = '0';
        } else if (time == 599999) {
            text[7] = '9';
            text[6] = '9';
        } else {
            text[6] = (ms % 100) / 10 + '0';
            text[7] = ms % 10 + '0';
        }
        text[8] = '\0';
    }
    for (i = 0; i < 8; i++) {
        str[0] = text[i];
        DrawText(xs[i], y, 0xFFC800FF, str);
    }
}

void DrawOpeningTimeAttack(void) {
    s16 waves;
    s16 weather;
    PAD_STACK(4);

    DrawOpeningPanelBackground();
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    OpeningSprite->descriptor = OpeningWeatherIconDescriptors[weather];
    DrawSpriteUntinted(OpeningSprite, 76.0f, 76.0f);
    OpeningSprite->descriptor = waves + 0x20;
    OpeningSprite->color1 = 0xFF;
    OpeningSprite->color2 = 0xDDFF8CFF;
    DrawSpriteDuotone(OpeningSprite, 26.0f, 147.0f);
    OpeningSprite->descriptor = 0x1E;
    DrawSpriteUntinted(OpeningSprite, 34.0f, 369.0f);
    SetFont(9);
    switch (GameKind.difficulty) {
    case 0:
        DrawOpeningRecordTime(0x19A, BestTimeRecordsNormal[GameKind.course][0].timeMs);
        break;
    case 1:
        DrawOpeningRecordTime(0x19A, BestTimeRecordsHard[GameKind.course][0].timeMs);
        break;
    case 2:
        DrawOpeningRecordTime(0x19A, BestTimeRecordsExpert[GameKind.course][0].timeMs);
        break;
    }
    OpeningSprite->descriptor = 0x1D;
    DrawSpriteUntinted(OpeningSprite, 34.0f, 292.0f);
    switch (GameKind.difficulty) {
    case 0:
        DrawOpeningRecordTime(0x14D, BestLapRecordsNormal[GameKind.course].timeMs);
        break;
    case 1:
        DrawOpeningRecordTime(0x14D, BestLapRecordsHard[GameKind.course].timeMs);
        break;
    case 2:
        DrawOpeningRecordTime(0x14D, BestLapRecordsExpert[GameKind.course].timeMs);
        break;
    }
}

void DrawOpeningStuntScore(s32 score) {
    char text[12];
    char str[2] = "";
    s16 xs[6] = { 0x4A, 0x44, 0x3E, 0x38, 0x32, 0x2C };
    s32 n;
    s32 width;
    s16 x;

    width = 0;
    if (score < 0) {
        score = 0;
    }
    if (score > 1000000) {
        score = 1000000;
    }
    n = 0;
    while (score > 0) {
        text[n] = score % 10 + '0';
        score /= 10;
        n++;
    }
    x = xs[n];
    // Starts at text[n], one past the last digit: that byte is never written, so it draws stack garbage
    for (; n >= 0; n--) {
        str[0] = text[n];
        DrawText(x + width, 0x16A, 0xFFC800FF, str);
        width += 12;
    }
    OpeningSprite->descriptor = 0x1C;
    DrawSpriteUntinted(OpeningSprite, width + x + 6, 362.0f);
}

void DrawOpeningStuntMode(void) {
    s16 waves;
    s16 weather;
    PAD_STACK(4);

    DrawOpeningPanelBackground();
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    OpeningSprite->descriptor = OpeningWeatherIconDescriptors[weather];
    DrawSpriteUntinted(OpeningSprite, 76.0f, 76.0f);
    OpeningSprite->descriptor = waves + 0x20;
    OpeningSprite->color1 = 0xFF;
    OpeningSprite->color2 = 0xDDFF8CFF;
    DrawSpriteDuotone(OpeningSprite, 26.0f, 147.0f);
    OpeningSprite->descriptor = 0x1B;
    DrawSpriteUntinted(OpeningSprite, 34.0f, 321.0f);
    SetFont(9);
    switch (GameKind.difficulty) {
    case 0:
        DrawOpeningStuntScore(StuntRecordsNormal[GameKind.course][0].timeMs);
        break;
    case 1:
        DrawOpeningStuntScore(StuntRecordsHard[GameKind.course][0].timeMs);
        break;
    case 2:
        DrawOpeningStuntScore(StuntRecordsExpert[GameKind.course][0].timeMs);
        break;
    }
}

// Inlined into OpeningStateDraw: its locals are in the opposite order of its siblings'
static void DrawOpeningMultiplayer(void) {
    s16 waves;
    s16 weather;

    DrawOpeningPanelBackground();
    GetCourseSfxEnvIdsMaybe_8009b9e0(WeatherOrRaceIndex, &waves, &weather);
    OpeningSprite->descriptor = OpeningWeatherIconDescriptors[weather];
    DrawSpriteUntinted(OpeningSprite, 76.0f, 76.0f);
    OpeningSprite->descriptor = waves + 0x20;
    OpeningSprite->color1 = 0xFF;
    OpeningSprite->color2 = 0xDDFF8CFF;
    DrawSpriteDuotone(OpeningSprite, 26.0f, 147.0f);
}

void OpeningStateDraw(void) {
    s32 state = NextGameState;

    DefaultStateDraw();
    UpdateOpeningPulse();
    if (NumHumanPlayers != 1) {
        GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
        GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->xfbHeight);
    }
    Setup2DRenderState();
    if (GameKind.kind == 0) {
        DrawOpeningChampionship();
    } else if (GameKind.kind == 1) {
        DrawOpeningTimeAttack();
    } else if (GameKind.kind == 2) {
        DrawOpeningStuntMode();
    } else if (GameKind.kind == 3) {
        DrawOpeningMultiplayer();
    }
    if (TransitionStateMaybe == 0xC || (ScreenTransitionFlags & 0x80000000)) {
        InvokeScreenTransitionFunction();
    }
    if (NextGameState != state) {
        GXSetCopyClear(lbl_8069065C, 0xFFFFFF);
    } else if (WaterReflectionEnabled) {
        GXSetCopyClear(lbl_80690660, 0xFFFFFF);
    }
}

void OpeningStateEnd(void) {
    StreamDeactivate();
    StreamFree();
    if (GameKind.kind != 0 && GameKind.kind != 2 && GameKind.kind != 1) {
        OpeningStartSfx = -1;
    }
    DefaultStateEnd();
}
