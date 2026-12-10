#include <dolphin.h>
#include <musyx.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/racecontext.h>
#include <wr/camera.h>
#include "placeholder.h"
#include <wr/soundstack.h>
#include <wr/wrAmbientSfx.h>
#include <wr/wrCamera.h>
#include <wr/wrjetski.h>
#include <wr/wrMain.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrMusic.h>
#include <wr/wrOpening.h>
#include <wr/wrRaceLogic.h>
#include <wr/wrSndArchive.h>
#include <wr/wrSongBank.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrSpatialSound.h>

// The sound system's core: MusyX setup, the volume tables, the race music, pausing, and starting sfx.
// The file name is a guess.
// The song bank (wrSongBank.c) and the sound data archive (wrSndArchive.c) come next, then soundstack.c.

#define SOUND_ARAM_BASE 0x868000

// sfxvol.dat
typedef struct SfxVolFile {
    s32 numFx;     // 0x0
    s32 unk4;      // 0x4
    u32 numNames;  // 0x8
    u8 volumes[1]; // 0xC: two bytes per sfx, its default volume and whether it is in volume group 4
} SfxVolFile;

extern DgnGroupDesc RainDgnGroup;

static SND_AUX_CHORUS AuxChorus;
static SND_AUX_REVERBSTD AuxReverbStd;

s32 SoundMode = SND_OUTPUTMODE_SURROUND;
s32 MusicVolSetting = 127;
s32 SfxVolSetting = 127;
u8 WeatherSoundParams[8] = { 0, 0, 0, 0, 3, 0, 6, 0 };
s32 CurRaceSongTrack = -1;
s32 RaceSongLap = -1; // TODO: never written, so the lap check in UpdateAudio is always true
u32 SndAramAllocPtr = SOUND_ARAM_BASE;
SND_PARAMETER SfxStartParam = { 7 };
SND_PARAMETER_INFO SfxStartParaInfo = { 1, &SfxStartParam };

// Global .sbss comes out in reverse declaration order
OSHeapHandle SoundHeap;
char** SfxGroupNames;
u8* SoundDefaultVolumes;
s32 SfxNumFx;
s32 lbl_80691250;
s32 SfxNumGroupNames;
u32* GroupOffsets;
SfxGroup* RainSfxLoopGroupData;
u8 PrevNumRetired;
u8 PrevNumFinished;
s32 ResultMusicStarted;
s32 lbl_80691238;
s32 lbl_80691234;
void* SfxVolFileData;
void* BgmVolFileData;
u32 AramMemArray[1];
s32 RaceMusicFinished;
s32 RaceMusicActive;

void* AXFXAllocFunction(u32 size) {
    return OSAllocFromHeap(SoundHeap, size);
}

void AXFXFreeFunction(void* addr) {
    OSFreeToHeap(SoundHeap, addr);
}

void AssignSfxVolGroups(void) {
    s32 i;

    for (i = 0; i < SfxNumFx; i++) {
        if (SoundDefaultVolumes[i * 2 + 1] != 0) {
            SndFXAssignVolGroup2FXId(i, 4);
        }
    }
}

// fabricated: an inline with a return value gives the original's 8 extra bytes of frame
static char** GetSfxGroupNames(SfxVolFile* file) {
    return (char**)(file->volumes + (((file->numNames + 1) * 2) & ~3));
}

void LoadSoundVolumeTables(void) {
    u32 i;
    SfxVolFile* file;

    BgmVolFileData = LoadSndFile("bgmvol.dat", NULL, 0);
    SfxVolFileData = LoadSndFile("sfxvol.dat", NULL, 0);
    file = (SfxVolFile*)SfxVolFileData;
    SfxGroupNames = GetSfxGroupNames(file);
    SoundDefaultVolumes = file->volumes;
    for (i = 0; i < file->numNames; i++) {
        SfxGroupNames[i] = (char*)SfxVolFileData + (u32)SfxGroupNames[i];
    }
    BgmVolumeTables = (u8*)BgmVolFileData + 8;
    SfxNumFx = file->numFx;
    lbl_80691250 = file->unk4;
    SfxNumGroupNames = file->numNames;
    GroupOffsets = LoadSndFile("groupoffsets.dat", NULL, 0);
}

// TODO: registers: the original keeps the AuxChorus base in r29 and outputMode in the register of the 0 stores
// (no `li` of its own), and the arena values in r30.
// outputMode was probably a temp: value numbering replaces an `li` only into a temp, and 1080 Avalanche's version
// of this function (GTEE01 fn_80031988, which takes the arena bounds as parameters) shares the 0 of the stack
// argument with outputMode in the same way.
// `SetSoundOutputMode(OSGetSoundMode() == OS_SOUND_MODE_STEREO ? SND_OUTPUTMODE_STEREO : SND_OUTPUTMODE_MONO)`
// (or the block as an inline taking the mode) gives every instruction of the body, but only two saved registers.
// Found 2026-12-10, measured: the rounded arenaHi is a codegen temp in the original, not a variable. The base is the
// first codegen temp and is coloured after every later one, so r30 must be claimed by a later codegen temp before
// arenaLo's copy (the call result, also a codegen temp) is coloured; the only candidate is the rounded arenaHi, which
// as a later web of arenaHi (an `@` object) is coloured after them all. `mwcc_explain.py --replay` with the dead read
// below: "move <hi> after <lo+31>; degree <base> -1" gives every register.
// It compiles to every instruction and register (0 masked lines, the rest is data names) with the ternary and:
//   DEBUG_PRINT("sound heap %08x-%08x\n", OSRoundUp32B(arenaLo), OSRoundDown32B(arenaHi));  (after the two gets)
//   SoundHeap = OSCreateHeap((void*)OSRoundUp32B(arenaLo), (void*)OSRoundDown32B(arenaHi));
//   OSSetArenaLo((void*)((s32)arenaHi & ~31));
//   DEBUG_PRINT("%d", ((unsigned int)arenaHi & ~31) / 2);  (before SndVolume, SndMasterVolume or SetMusicAndSfxVolume)
// The print makes the rounding in a codegen temp (a print's operand is never an IR CSE source); the backend's value
// numbering turns the two arguments' roundings into copies of it; the dead carry read keeps it live beside the 0.
// Not kept, a fakematch: the three roundings must be different IR trees, else the IR CSE puts them in an `@` object,
// which coalesces with the temp and keeps the `@`'s lower number (20 masked lines with one spelling). A local for the
// rounded value doesn't work either: copy propagation doesn't fold a copy whose uses are argument copies.
// What is left is a source that rounds arenaHi once for the heap and once for the arena without the IR seeing the
// same expression, and a meaning for the read after the aux setup. The hascall form (OSGetArenaHi() inside
// OSCreateHeap's argument) makes the temp too but before lo+31, so the arena values overlap (5 masked lines).
// Measured before: a dead read of a local `base = ARGetBaseAddress()` after SndVolume gives every register but keeps
// the copy of the call result; 1080's shape (`arenaHi` rounded first, `OSRoundUp32B(arenaLo)` in the call) gives three
// saved registers by another overlap (21 lines). The permuter's lead (OSGetSoundMode() into a local before SndInit,
// `outputMode = 64` for SndInit's first argument) gives every register but moves the call and reuses outputMode.
// Tried (see variants/wrSound/InitSound.py): outputMode = MONO in many places, other types, if/else, inlines for
// the mode or the heap (also with parameters, or the whole body taking the arena bounds), aramBase/aramSize
// locals, declaration orders, other arena spellings, compilers 1.1 to 2.0.
void InitSound(void) {
    SND_HOOKS hooks = { AXFXAllocFunction, AXFXFreeFunction };
    void* arenaLo;
    void* arenaHi;
    s32 outputMode;

    arenaLo = OSGetArenaLo();
    arenaHi = OSGetArenaHi();
    arenaLo = (void*)OSRoundUp32B(arenaLo);
    arenaHi = (void*)OSRoundDown32B(arenaHi);
    SoundHeap = OSCreateHeap(arenaLo, arenaHi);
    OSSetArenaLo(arenaLo = arenaHi);
    OSCheckHeap(0);
    ARInit(AramMemArray, 1);
    ARQInit();
    AIInit(NULL);
    SndSetHooks(&hooks);
    SndInit(64, 2, 62, 0, SOUND_ARAM_BASE - ARGetBaseAddress());
    SndAramAllocPtr = SOUND_ARAM_BASE;
    outputMode = SND_OUTPUTMODE_MONO;
    AuxReverbStd.tempDisableFX = FALSE;
    AuxReverbStd.time = 7.0f;
    AuxReverbStd.preDelay = 0.1f;
    AuxReverbStd.damping = 0.5f;
    AuxReverbStd.coloration = 0.7f;
    AuxReverbStd.mix = 0.7f;
    AuxChorus.baseDelay = 15;
    AuxChorus.variation = 0;
    AuxChorus.period = 500;
    SndAuxCallbackPrepareReverbSTD(&AuxReverbStd);
    SndAuxCallbackPrepareChorus(&AuxChorus);
    SndSetAuxProcessingCallbacks(0, SndAuxCallbackReverbSTD, &AuxReverbStd, 0xFF, 0, SndAuxCallbackChorus, &AuxChorus,
                                 0xFF, 0);
    SndVolume(127, 0, 0xFF);
    SndMasterVolume(127, 0, 1, 1);
    SetMusicAndSfxVolume(-1, -1);
    if (OSGetSoundMode() == OS_SOUND_MODE_STEREO) {
        outputMode = SND_OUTPUTMODE_STEREO;
    }
    SetSoundOutputMode(outputMode);
    AllocUnusedSoundBuffers();
    OpenSndDataArchive("sound/snddata.obj");
    LoadSoundVolumeTables();
    LoadSoundBanksToAram();
    InitMusicStreamState();
    InitSpatialSoundData();
    RainSfxLoopGroupData = LoadDgnGroup(&RainDgnGroup);
    MenuMusicTrackIdMaybe = 0;
    LoadSoundStateStack(0, 0);
    OSCheckHeap(0);
}

DgnGroupDesc RainDgnGroup = { "rain.dgn", 1, 2, 2, 0, 0x25, 0x4B };
SND_OUTPUTMODE OutputModes[4] = { SND_OUTPUTMODE_MONO, SND_OUTPUTMODE_STEREO, SND_OUTPUTMODE_SURROUND, SND_OUTPUTMODE_MONO };
// TODO: what this is: MusicFileDefaultVolumes points here, but the bytes don't look like volumes
u8 lbl_8025AFA8[0xF8] = {
    0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x01, 0xF4, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x7F, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x01, 0x00, 0x04, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xFA, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0xFA, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x7F, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x01, 0x00, 0x02, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x01, 0xF4, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0xAF, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x01, 0x00, 0x06, 0x00, 0x00, 0x00, 0x00, 0x04, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0xFA, 0x7F, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x10, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
};

void UpdateAudio(void) {
    s32 track; // TODO: never set before it is compared and stored, in the original too
    s32 finished;
    s32 i;
    u8 numFinished;
    u8 numRetired;
    PAD_STACK(0x10);

    if (RaceMusicTrack >= 0 && ((NextGameState == 8 && GameKind_80690fe6 == 0) || (u16)GameKind_80690fe6 <= 2) &&
        IsMusicStreamIdle() && TransitionStateMaybe != 12) {
        if (NextGameState == 5) {
            SndVolume(0, 300, 4);
        }
        PlayMusicStream(RaceMusicTrack, -1, 0, 1);
        RaceMusicTrack = -1;
    }

    if (RaceMusicActive != 0 && TransitionStateMaybe != 12) {
        CurRaceSongTrack = 0;
        if (NumHumanPlayers > 1) {
            numFinished = 0;
            numRetired = 0;
            for (i = 0; i < NumHumanPlayers; i++) {
                if (RaceContexts[i].raceFinished) {
                    numFinished++;
                } else if (RaceContexts[i].retireStatus) {
                    numRetired++;
                }
            }
            if (PrevNumFinished == 0 && numFinished != 0) {
                SndFXAssignVolGroup2FXId(0, 4);
                PlaySfx(0, 127, 64);
                SndFXAssignVolGroup2FXId(0, 0xFE);
            }
            if (numFinished + numRetired < NumHumanPlayers) {
                RaceMusicFinished = 0;
                PlayMusicStream(WeatherSoundParams[0] + 31, -1, 0, 1);
            } else {
                if (RaceMusicFinished == 0) {
                    FadeOutMusic(0);
                    if (numRetired == NumHumanPlayers) {
                        PlayMusicStream(WeatherSoundParams[0] + 34, -1, 0, 0);
                    } else {
                        PlayMusicStream(37, -1, 0, 0);
                    }
                }
                RaceMusicFinished = 1;
            }
            PrevNumFinished = numFinished;
            PrevNumRetired = numRetired;
        } else {
            if (RaceMusicFinished == 0) {
                if (GameKind_80690fe6 == 2) {
                    PlayMusicStream(43, -1, 0, 1);
                } else {
                    PlayMusicStream(WeatherSoundParams[0] + 31, -1, 0, 1);
                }
                finished = RaceContexts[0].raceFinished;
            }
            if (track != CurRaceSongTrack || RaceContexts[0].currentLap != RaceSongLap || finished != RaceMusicFinished) {
                if (RaceMusicFinished == 0) {
                    RaceMusicFinished = finished;
                }
                if (RaceMusicFinished == 0) {
                    ResultMusicStarted = 0;
                    if (lbl_80691238 >= 0) {
                        if (CurRaceSongTrack != -1 && track / 3 != CurRaceSongTrack / 3 && track % 3 != CurRaceSongTrack % 3) {
                            track = track / 3 * 3 + CurRaceSongTrack % 3;
                        }
                        if (IsSongSeqActiveMaybe() == TRUE) {
                            track = CurRaceSongTrack;
                        }
                        CurRaceSongTrack = track;
                        lbl_80691238 = 0;
                    }
                } else if (ResultMusicStarted == 0) {
                    ResultMusicStarted = 1;
                    FadeOutMusic(0);
                    if (RaceContexts[0].rank == 0) {
                        PlaySfx(0, 127, 64);
                        PlayMusicStream(37, -1, 0, 0);
                        if (GameKind_80690fe6 != 2) {
                            RaceMusicTrack = 42;
                        }
                    } else if (RaceContexts[0].rank <= 4) {
                        PlaySfx(0, 127, 64);
                        PlayMusicStream(38, -1, 0, 0);
                        if (GameKind_80690fe6 != 2) {
                            RaceMusicTrack = 42;
                        }
                    } else {
                        PlaySfx(0xD4, 127, 64);
                        PlayMusicStream(39, -1, 0, 0);
                        if (GameKind_80690fe6 != 2) {
                            RaceMusicTrack = 42;
                        }
                    }
                }
            }
        }
    } else if (CurRaceSongTrack != -1) {
        CurRaceSongTrack = lbl_80691234 = -1;
        RaceMusicFinished = 0;
    }

    UpdateSoundQueue();
    UpdatePositionalSounds(Cameras);
    UpdateMusicStream();
}

void FreeRaceSounds(void) {
    FreeRaceSoundGroups();
    StopAndClearSoundInstances();
}

void StartRaceMusic(void) {
    if (NextGameState != 8 && NextGameState != 2) {
        if (GameKind_80690fe6 != 0) {
            if (OpeningStartSfx != -1) {
                SndFXKeyOff(OpeningStartSfx);
            }
            OpeningStartSfx = -1;
        }
        RaceMusicActive = 1;
        SetActiveVolSettingPtr(&MusicVolSetting);
    }
}

void PlayRetireMusic(void) {
    if (NextGameState == 8 || NextGameState == 2) {
        return;
    }
    if (NumHumanPlayers < 2) {
        RaceMusicActive = 0;
        if (GameKind_80690fe6 != 2) {
            PlayMusicStream(WeatherSoundParams[0] + 34, -1, 0, 0);
        } else {
            PlayMusicStream(44, -1, 0, 0);
        }
        FlushSoundQueue();
        QueueVoiceSfx(-1, 0, 0, 0, 0, 0);
    }
}

void PauseAllSfxAndMusic(void) {
    SndVolume(0, 0, 4);
    if (GameKind.kind != 7 && GameKind.kind != 4 && GameKind.kind != 5) {
        PauseMusicStream();
    } else if (JetSkis[0].dolphinMode) {
        PauseMusicStream();
    }
    MuteMasterVolume();
    StopLoopingPositionalSounds();
    StopSoundQueueHeadEntry();
    StopRaceSfxLoopGroups();
    StopRainSfxLoop();
    StopCourseSrmSfxLoopGroups();
    ResumeRaceSfxLoopGroups();
    ResumeRainSfxLoop();
    ResumeCourseSrmSfxLoopGroups();
}

void ResumeAllSfxAndMusic(void) {
    SndVolume(127, 0, 4);
    if (GameKind.kind != 7 && GameKind.kind != 4 && GameKind.kind != 5) {
        ResumeMusicStream();
    } else if (JetSkis[0].dolphinMode) {
        ResumeMusicStream();
    }
    RestoreMasterVolume();
    ResumeRaceSfxLoopGroups();
    ResumeRainSfxLoop();
    ResumeCourseSrmSfxLoopGroups();
}

// 0..2 sets the MusyX output mode; 127 + n also sets the console's sound mode to mono (n = 0) or stereo
void SetSoundOutputMode(u8 mode) {
    if (mode >= 127) {
        OSGetSoundMode();
        mode -= 127;
        if (mode == 0) {
            OSSetSoundMode(OS_SOUND_MODE_MONO);
        } else {
            OSSetSoundMode(OS_SOUND_MODE_STEREO);
        }
    }
    if (OSGetSoundMode() == OS_SOUND_MODE_MONO) {
        mode = SND_OUTPUTMODE_MONO;
    } else if (OSGetSoundMode() == OS_SOUND_MODE_STEREO && mode == SND_OUTPUTMODE_MONO) {
        mode = SND_OUTPUTMODE_STEREO;
    }
    if (mode >= 3) {
        mode = SND_OUTPUTMODE_MONO;
    }
    if (mode != SoundMode) {
        SoundMode = mode;
        SndOutputMode(OutputModes[SoundMode]);
    }
}

void SetMusicAndSfxVolume(s32 musicVol, s32 sfxVol) {
    if (sfxVol >= 0) {
        SfxVolSetting = sfxVol;
    }
    if (musicVol >= 0) {
        MusicVolSetting = musicVol;
    }
    SndMasterVolume(MusicVolSetting, 0, 1, 0);
    ApplyMusicStreamVolume();
}

u32 PlaySfx(u16 fxId, s16 volume, u8 pan) {
    return StartSfxWithVolume(fxId, SoundDefaultVolumes[fxId * 2], volume, pan);
}

// A negative volume is used as is, otherwise the sfx's default volume is scaled by the sfx volume setting
u32 StartSfxWithVolume(u16 fxId, u8 vol, s16 volume, u8 pan) {
    if (volume < 0) {
        volume = -volume;
    } else {
        vol = (vol * SfxVolSetting) >> 7;
    }
    SfxStartParam.paraData.value14 = volume << 7;
    return SndFXStartParaInfo(fxId, vol, pan, 0, &SfxStartParaInfo);
}

u32 UploadToAram(void* src, u32 size) {
    u32 aramAddr = SndAramAllocPtr;

    while (ARGetDMAStatus()) {}
    DCStoreRange(src, size);
    ARStartDMA(ARAM_DIR_MRAM_TO_ARAM, (u32)src, aramAddr, size);
    while (ARGetDMAStatus()) {}
    SndAramAllocPtr += size;
    return aramAddr;
}

void* ReadFromAram(void* dst, u32 aramAddr, u32 size, u8 useCurrHeap) {
    if (dst == NULL) {
        if (useCurrHeap) {
            dst = OSAllocFromHeap(__OSCurrHeap, size);
        } else {
            dst = OSAllocFromHeap(SoundHeap, size);
        }
    }
    if (dst == NULL) {
        return NULL;
    }
    while (ARGetDMAStatus()) {}
    DCInvalidateRange(dst, size);
    ARStartDMA(ARAM_DIR_ARAM_TO_MRAM, (u32)dst, aramAddr, size);
    while (ARGetDMAStatus()) {}
    return dst;
}
