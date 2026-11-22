#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

// The MusyX sequencer.
// Follows the AxioDL MusyX seq.c (via refs/pkmn-colosseum), but this version is older:
// one note bank and one tick counter per section (no timeIndex), a 0x2C-byte section,
// 0x17A4-byte instances, and bpm without the 0x40000000 flag.

typedef struct NOTE {
    struct NOTE* next; // 0x0
    struct NOTE* prev; // 0x4
    u32 id;            // 0x8
    s32 endTime;       // 0xC
    u8 section;        // 0x10
} NOTE; // size 0x14

typedef struct {
    u32 seqId1;        // 0x0
    u16 time1;         // 0x4
    u32 seqId2;        // 0x8
    u16 time2;         // 0xC
    void* arr2;        // 0x10
    u16 gid2;          // 0x14
    u16 sid2;          // 0x16
    u8 vol2;           // 0x18
    u8 studio2;        // 0x19
    u32 trackMute2[2]; // 0x1C
    u16 speed2;        // 0x24
    u8 flags;          // 0x26
} SND_CROSSFADE; // size 0x28

typedef struct {
    volatile u32 time;
    u32 bpm;
} MTRACK_DATA;

typedef struct {
    MTRACK_DATA* base;
    MTRACK_DATA* addr;
} MTRACK;

typedef struct {
    u32 low;
    s32 high;
} TICKS;

typedef struct {
    u32 time;
    u8 prgChange;
    u8 velocity;
    u8 res[2];
    u16 pattern;
    s8 transpose;
    s8 velocityAdd;
} TENTRY; // size 0xC

typedef struct {
    TENTRY* base;
    TENTRY* addr;
} TRACK;

typedef struct {
    u16 time;
    u8 key;
    u8 velocity;
    u16 length;
} NOTE_DATA; // size 0x6

typedef struct {
    u8* nextAddr;
    u16 value;
    s16 nextDelta;
    u32 nextTime;
} SEQ_STREAM; // size 0xC

typedef struct {
    u32 lTime;               // 0x0
    u32 baseTime;            // 0x4
    NOTE_DATA* addr;         // 0x8
    TENTRY* patternInfo;     // 0xC
    SEQ_STREAM pitchBend;    // 0x10
    SEQ_STREAM modulation;   // 0x1C
    u8 midi;                 // 0x28
} CPAT; // size 0x2C

typedef struct SEQ_EVENT {
    struct SEQ_EVENT* next; // 0x0
    struct SEQ_EVENT* prev; // 0x4
    u32 time;               // 0x8
    union {
        TENTRY* trackAddr;
        struct {
            NOTE_DATA* addr; // 0xC
            CPAT* base;      // 0x10
        } pattern;
    } info;                 // 0xC
    u8 type;                // 0x14
    u8 trackId;             // 0x15
} SEQ_EVENT; // size 0x18

typedef struct {
    u16 macId;
    u8 priority;
    u8 maxVoices;
} PRG_STATE;

typedef struct PAGE {
    u16 macro;
    u8 prio;
    u8 maxVoices;
    u8 index;
    u8 reserved;
} PAGE; // size 0x6

typedef struct {
    u32 tTab;
    u32 pTab;
    u32 tmTab;
    u32 mTrack;
    u32 info;
    u32 loopPoint[16];
    u32 tsTab;
} ARR;

typedef struct {
    MTRACK mTrack;           // 0x0
    u32 bpm;                 // 0x8
    TICKS tickDelta;         // 0xC
    SEQ_EVENT* globalEventRoot; // 0x14
    TICKS time;              // 0x18
    s32 noteTime;            // 0x20
    u16 speed;               // 0x24
    u16 loopCnt;             // 0x26
    u8 loopDisable;          // 0x28
} SEQ_SECTION; // size 0x2C

typedef struct SEQ_INSTANCE {
    struct SEQ_INSTANCE* next; // 0x0
    struct SEQ_INSTANCE* prev; // 0x4
    u8 state;                  // 0x8
    u8 index;                  // 0x9
    u16 groupID;               // 0xA
    u32 publicId;              // 0xC
    PAGE* normtab;             // 0x10
    u8 normTrans[128];         // 0x14
    PAGE* drumtab;             // 0x94
    u8 drumTrans[128];         // 0x98
    ARR* arrbase;              // 0x118
    u32 trackMute[2];          // 0x11C
    TRACK track[64];           // 0x124
    u8 trackVolGroup[64];      // 0x324
    CPAT pattern[64];          // 0x364
    NOTE* noteUsed;            // 0xE64
    NOTE* noteKeyOff;          // 0xE68
    PRG_STATE prgState[16];    // 0xE6C
    u8 defVGroup;              // 0xEAC
    SND_CROSSFADE syncCrossInfo; // 0xEB0
    u32* syncSeqIdPtr;         // 0xED8
    u8 syncActive;             // 0xEDC
    u8 defStudio;              // 0xEDD
    u8 keyOffCheck;            // 0xEDE
    SEQ_EVENT event[64];       // 0xEE0
    u8* trackSectionTab;       // 0x14E0
    SEQ_SECTION section[16];   // 0x14E4
} SEQ_INSTANCE; // size 0x17A4

#define SND_SEQ_ERROR_ID 0xFFFFFFFFU
#define SND_SEQ_CROSSFADE_ID 0x80000000U
#define SND_CROSSFADE_SYNC 4
#define SND_CROSSFADE_PAUSENEW 8
#define SND_CROSSFADE_TRACKMUTE 16
#define SND_CROSSFADE_SPEED 32
#define SND_CROSSFADE_MUTE 64
#define SND_CROSSFADE_MUTENEW 128
#define SND_SEQVOL_CONTINUE 0
#define SND_SEQVOL_STOP 1
#define SND_SEQVOL_PAUSE 2
#define SND_SEQVOL_MUTE 3
#define SND_SEQVOL_MODEMASK 0xF

typedef struct {
    u8 program;
    u8 volume;
    u8 panning;
    u8 reverb;
    u8 chorus;
} MIDI_CHANNEL_SETUP;

typedef struct MIDISETUP {
    u16 songId;
    u16 reserved;
    MIDI_CHANNEL_SETUP channel[16];
} MIDISETUP;

typedef struct {
    u8 track;
    u8 volGroup;
} SND_SEQVOLDEF;

typedef struct SND_PLAYPARA {
    u32 flags;
    u32 trackMute[2];
    u16 speed;
    struct {
        u16 time;
        u8 target;
    } volume;
    u8 numSeqVolDef;
    SND_SEQVOLDEF* seqVolDef;
    u8 numFaded;
    u8* faded;
} SND_PLAYPARA;

#define SND_PLAYPARA_TRACKMUTE 1
#define SND_PLAYPARA_SPEED 2
#define SND_PLAYPARA_VOLUME 4
#define SND_PLAYPARA_SEQVOLDEF 8
#define SND_PLAYPARA_PAUSE 0x10

#define SND_CROSSFADE_STOP 0
#define SND_CROSSFADE_PAUSE 1
#define SND_CROSSFADE_CONTINUE 2

typedef struct {
    u32 headerLen;
    u32 pitchBend;
    u32 modulation;
    u32 noteData;
} SEQ_PATTERN;

#define ARR_GET(arr, offset) ((void*)((offset) + (u32)(arr)))
#define ARR_GET_TYPE(arr, offset, ty) ((ty)ARR_GET(arr, offset))

static NOTE SeqNote[256];
static SEQ_INSTANCE SeqInstance[8];
u16 SeqMIDIPriority[8][16];

static u32 Seq_next_id;
static u8 CurFadeOutState;
static u32 CurSeqId;
static NOTE* NoteFree;
static SEQ_INSTANCE* Cseq;
static SEQ_INSTANCE* SeqFreeRoot;
static SEQ_INSTANCE* SeqPausedRoot;
static SEQ_INSTANCE* SeqActiveRoot;

static void StartPause(SEQ_INSTANCE* si);
static void InitTrackEvents(void);

static void ResetNotes(SEQ_INSTANCE* seq) {
    NOTE* n;

    if ((n = seq->noteUsed) != NULL) {
        for (; n->next != NULL; n = n->next) {
        }

        if (NoteFree != NULL) {
            n->next = NoteFree;
            NoteFree->prev = n;
        }

        NoteFree = seq->noteUsed;
        seq->noteUsed = NULL;
    }

    if ((n = seq->noteKeyOff) != NULL) {
        for (; n->next != NULL; n = n->next) {
        }

        if (NoteFree != NULL) {
            n->next = NoteFree;
            NoteFree->prev = n;
        }

        NoteFree = seq->noteKeyOff;
        seq->noteKeyOff = NULL;
    }
}

static NOTE* AllocateNote(u32 endTime, u8 section) {
    NOTE* n;
    NOTE* nl;
    NOTE* last;

    if ((n = NoteFree) != NULL) {
        if ((NoteFree = n->next) != NULL) {
            NoteFree->prev = NULL;
        }
        n->endTime = endTime;
        n->section = section;
        last = NULL;
        for (nl = Cseq->noteUsed; nl != NULL; last = nl, nl = nl->next) {
            if (nl->endTime > n->endTime) {
                n->next = nl;
                n->prev = last;
                if (last != NULL) {
                    last->next = n;
                } else {
                    Cseq->noteUsed = n;
                }
                nl->prev = n;
                return n;
            }
        }
        n->prev = last;
        if (last != NULL) {
            last->next = n;
        } else {
            Cseq->noteUsed = n;
        }
        n->next = NULL;
    }
    return n;
}

void SeqFreeKeyOffNote(NOTE* n) {
    if (n->next != NULL) {
        n->next->prev = n->prev;
    }

    if (n->prev != NULL) {
        n->prev->next = n->next;
    } else {
        Cseq->noteKeyOff = n->next;
    }

    if ((n->next = NoteFree) != NULL) {
        NoteFree->prev = n;
    }

    n->prev = NULL;
    NoteFree = n;
}

static void InitPublicIds(void) {
    Seq_next_id = 0;
}

static u32 GetPublicId(u32 seqId) {
    u32 publicId;
    SEQ_INSTANCE* seq;

    do {
        publicId = Seq_next_id++;
        Seq_next_id &= ~SND_SEQ_CROSSFADE_ID;
        for (seq = SeqActiveRoot; seq != NULL; seq = seq->next) {
            if (seq->publicId == publicId) {
                publicId = SND_SEQ_ERROR_ID;
                break;
            }
        }
        for (seq = SeqPausedRoot; seq != NULL; seq = seq->next) {
            if (seq->publicId == publicId) {
                publicId = SND_SEQ_ERROR_ID;
                break;
            }
        }
    } while (publicId == SND_SEQ_ERROR_ID);

    SeqInstance[seqId].publicId = publicId;
    return publicId;
}

u32 SeqGetPrivateId(u32 seqId) {
    SEQ_INSTANCE* si;

    for (si = SeqActiveRoot; si != NULL; si = si->next) {
        if (si->publicId == (seqId & ~SND_SEQ_CROSSFADE_ID)) {
            return si->index | (seqId & SND_SEQ_CROSSFADE_ID);
        }
    }
    for (si = SeqPausedRoot; si != NULL; si = si->next) {
        if (si->publicId == (seqId & ~SND_SEQ_CROSSFADE_ID)) {
            return si->index | (seqId & SND_SEQ_CROSSFADE_ID);
        }
    }
    return SND_SEQ_ERROR_ID;
}

static void DoPrgChange(SEQ_INSTANCE* seq, u8 program, u8 midi) {
    SeqMIDIPriority[CurSeqId][midi] = 0xFFFF;
    if (midi != 9) {
        program = seq->normTrans[program];
        if (program != 0xFF) {
            seq->prgState[midi].macId = seq->normtab[program].macro;
            seq->prgState[midi].priority = seq->normtab[program].prio;
            seq->prgState[midi].maxVoices = seq->normtab[program].maxVoices;
        }
    } else {
        program = seq->drumTrans[program];
        if (program != 0xFF) {
            seq->prgState[midi].macId = seq->drumtab[program].macro;
            seq->prgState[midi].priority = seq->drumtab[program].prio;
            seq->prgState[midi].maxVoices = seq->drumtab[program].maxVoices;
        }
    }
}

static void BuildTransTab(u8* table, PAGE* page) {
    u8 i;

    for (i = 0; i < 128; i++) {
        table[i] = 0xFF;
    }
    for (i = 0; page->index != 0xFF; i++, page++) {
        table[page->index] = i;
    }
}

u32 SeqStartPlay(PAGE* norm, PAGE* drum, MIDISETUP* midiSetup, u32* song, SND_PLAYPARA* para, u8 studio, u16 sgid) {
    ARR* arr;
    u32* tracktab;
    s32 i;
    SEQ_INSTANCE* nseq;
    SEQ_INSTANCE* oldCSeq;
    u32 seqId;
    u32 bpm;

    if ((nseq = SeqFreeRoot) == NULL) {
        return SND_SEQ_ERROR_ID;
    }
    if ((SeqFreeRoot = nseq->next) != NULL) {
        SeqFreeRoot->prev = NULL;
    }
    if ((nseq->next = SeqActiveRoot) != NULL) {
        SeqActiveRoot->prev = nseq;
    }
    nseq->prev = NULL;
    SeqActiveRoot = nseq;
    nseq->state = 1;
    for (i = 0; i < 16; i++) {
        nseq->section[i].globalEventRoot = NULL;
    }

    seqId = nseq->index;
    nseq->syncActive = 0;
    nseq->normtab = norm;
    nseq->drumtab = drum;
    nseq->arrbase = (ARR*)song;
    nseq->groupID = sgid;
    BuildTransTab(nseq->normTrans, nseq->normtab);
    BuildTransTab(nseq->drumTrans, nseq->drumtab);
    nseq->defVGroup = seqId + 23;
    for (i = 0; i < 64; i++) {
        nseq->trackVolGroup[i] = nseq->defVGroup;
    }
    nseq->defStudio = studio;

    if (para == NULL) {
        nseq->trackMute[0] = -1;
        nseq->trackMute[1] = -1;
        for (i = 0; i < 16; i++) {
            nseq->section[i].speed = 256;
        }
        SynthVolume(127, 0, nseq->defVGroup, 0, SND_SEQ_ERROR_ID);
    } else {
        if ((para->flags & SND_PLAYPARA_TRACKMUTE) != 0) {
            nseq->trackMute[0] = para->trackMute[0];
            nseq->trackMute[1] = para->trackMute[1];
        } else {
            nseq->trackMute[0] = -1;
            nseq->trackMute[1] = -1;
        }
        if ((para->flags & SND_PLAYPARA_SPEED) != 0) {
            for (i = 0; i < 16; i++) {
                nseq->section[i].speed = para->speed;
            }
        } else {
            for (i = 0; i < 16; i++) {
                nseq->section[i].speed = 256;
            }
        }
        if ((para->flags & SND_PLAYPARA_SEQVOLDEF) != 0) {
            for (i = 0; i < para->numSeqVolDef; i++) {
                nseq->trackVolGroup[para->seqVolDef[i].track] = para->seqVolDef[i].volGroup;
                SynthSetMusicVolumeType(para->seqVolDef[i].volGroup, 0);
            }
        }
        if ((para->flags & SND_PLAYPARA_VOLUME) != 0) {
            SynthVolume(para->volume.target, para->volume.time, nseq->defVGroup, 0, SND_SEQ_ERROR_ID);
            for (i = 0; i < para->numFaded; i++) {
                SynthVolume(para->volume.target, para->volume.time, para->faded[i], 0, SND_SEQ_ERROR_ID);
            }
        }
    }

    arr = (ARR*)song;
    if ((arr->info & 0x80000000) != 0) {
        nseq->trackSectionTab = ARR_GET_TYPE(arr, arr->tsTab, u8*);
    } else {
        nseq->trackSectionTab = NULL;
    }
    bpm = arr->info & 0x0FFFFFFF;
    for (i = 0; i < 16; i++) {
        nseq->section[i].bpm = bpm;
        SynthSetBpm(bpm, seqId, i);
        if (arr->mTrack != 0) {
            nseq->section[i].mTrack.base = ARR_GET_TYPE(arr, arr->mTrack, MTRACK_DATA*);
            nseq->section[i].mTrack.addr = nseq->section[i].mTrack.base;
        } else {
            nseq->section[i].mTrack.base = NULL;
        }
        nseq->section[i].loopDisable = 0;
        nseq->section[i].loopCnt = 0;
    }

    tracktab = ARR_GET_TYPE(arr, arr->tTab, u32*);
    for (i = 0; i < 64; i++) {
        SynthTrackVolume[i] = 127;
        nseq->pattern[i].addr = NULL;
        if (tracktab[i] != 0) {
            nseq->track[i].addr = nseq->track[i].base = ARR_GET_TYPE(arr, tracktab[i], TENTRY*);
        } else {
            nseq->track[i].addr = nseq->track[i].base = NULL;
        }
    }
    nseq->noteUsed = NULL;
    nseq->noteKeyOff = NULL;
    for (i = 0; i < 16; i++) {
        InpResetMidiCtrl(i, seqId, 1);
    }
    for (i = 0; i < 16; i++) {
        nseq->prgState[i].macId = 0xFFFF;
    }
    for (i = 0; i < 16; i++) {
        InpResetChannelDefaults(i, seqId);
    }
    if (midiSetup != NULL) {
        for (i = 0; i < 16; i++) {
            DoPrgChange(nseq, midiSetup->channel[i].program, i);
            InpSetMidiCtrl(7, i, seqId, midiSetup->channel[i].volume);
            InpSetMidiCtrl(10, i, seqId, midiSetup->channel[i].panning);
            InpSetMidiCtrl(91, i, seqId, midiSetup->channel[i].reverb);
            InpSetMidiCtrl(93, i, seqId, midiSetup->channel[i].chorus);
        }
    }
    for (i = 0; i < 16; i++) {
        SeqMIDIPriority[seqId][i] = 0xFFFF;
    }
    for (i = 0; i < 16; i++) {
        nseq->section[i].time.high = 0;
        nseq->section[i].time.low = 0;
    }
    nseq->keyOffCheck = 0;
    if (para != NULL && (para->flags & SND_PLAYPARA_PAUSE) != 0) {
        StartPause(nseq);
    }
    oldCSeq = Cseq;
    Cseq = nseq;
    InitTrackEvents();
    Cseq = oldCSeq;
    return GetPublicId(seqId);
}

static void HandleMasterTrack(u8 secIndex) {
    SEQ_SECTION* section;

    section = &Cseq->section[secIndex];
    if (section->mTrack.base != NULL) {
        while (section->mTrack.addr->time != -1) {
            if (section->mTrack.addr->time > section->time.high) {
                break;
            }
            SynthSetBpm(section->bpm = section->mTrack.addr->bpm, CurSeqId, secIndex);
            ++section->mTrack.addr;
        }
    }
}

static void StartPause(SEQ_INSTANCE* si) {
    if (si->prev != NULL) {
        si->prev->next = si->next;
    } else {
        SeqActiveRoot = si->next;
    }

    if (si->next != NULL) {
        si->next->prev = si->prev;
    }

    if ((si->next = SeqPausedRoot) != NULL) {
        SeqPausedRoot->prev = si;
    }

    si->prev = NULL;
    SeqPausedRoot = si;
    si->state = 2;
}

static void KillNotes(SEQ_INSTANCE* seq) {
    NOTE* n;

    for (n = seq->noteUsed; n != NULL; n = n->next) {
        VoiceKillSound(n->id);
    }
    for (n = seq->noteKeyOff; n != NULL; n = n->next) {
        VoiceKillSound(n->id);
    }
}

void SeqPause(u32 seqId) {
    SEQ_INSTANCE* si;

    seqId = SeqGetPrivateId(seqId);

    if (seqId == SND_SEQ_ERROR_ID) {
        return;
    }

    if ((seqId & SND_SEQ_CROSSFADE_ID) == 0) {
        si = &SeqInstance[seqId];
        if (si->state == 1) {
            StartPause(si);
            KillNotes(si);
            ResetNotes(si);
        }
    } else {
        si = &SeqInstance[seqId & ~SND_SEQ_CROSSFADE_ID];
        if (si->state != 0) {
            si->syncCrossInfo.flags |= SND_CROSSFADE_PAUSENEW;
        }
    }
}

void SeqStop(u32 seqId) {
    SEQ_INSTANCE* si;

    if ((seqId = SeqGetPrivateId(seqId)) == SND_SEQ_ERROR_ID) {
        return;
    }

    if ((seqId & SND_SEQ_CROSSFADE_ID) == 0) {
        si = &SeqInstance[seqId];
        switch (si->state) {
        case 1:
            if (si->prev != NULL) {
                si->prev->next = si->next;
            } else {
                SeqActiveRoot = si->next;
            }

            KillNotes(&SeqInstance[seqId]);
            ResetNotes(&SeqInstance[seqId]);
            break;
        case 2:
            if (si->prev != NULL) {
                si->prev->next = si->next;
            } else {
                SeqPausedRoot = si->next;
            }
            break;
        }

        if (si->next != NULL) {
            si->next->prev = si->prev;
        }
        si->state = 0;
        if (SeqFreeRoot != NULL) {
            SeqFreeRoot->prev = si;
        }
        si->next = SeqFreeRoot;
        si->prev = NULL;
        SeqFreeRoot = si;
    } else {
        si = &SeqInstance[seqId & ~SND_SEQ_CROSSFADE_ID];
        if (si->state != 0) {
            si->syncSeqIdPtr = NULL;
        }
    }
}

void SeqKillAllInstances(void) {
    SEQ_INSTANCE* si;

    for (si = SeqActiveRoot; si != NULL; si = si->next) {
        SeqStop(si->publicId);
    }
    for (si = SeqPausedRoot; si != NULL; si = si->next) {
        SeqStop(si->publicId);
    }
}

void SeqKillInstancesByGroupID(u16 gid) {
    SEQ_INSTANCE* si;

    for (si = SeqActiveRoot; si != NULL; si = si->next) {
        if (si->groupID == gid) {
            SeqStop(si->publicId);
        }
    }
    for (si = SeqPausedRoot; si != NULL; si = si->next) {
        if (si->groupID == gid) {
            SeqStop(si->publicId);
        }
    }
}

void SeqSpeed(u32 seqId, u16 speed) {
    u32 i;

    seqId = SeqGetPrivateId(seqId);
    MUSY_ASSERT_MSG(seqId != SND_SEQ_ERROR_ID, "Sequencer ID is not valid.");

    if ((seqId & SND_SEQ_CROSSFADE_ID) == 0) {
        for (i = 0; i < 16; i++) {
            SeqInstance[seqId].section[i].speed = speed;
        }
    } else {
        seqId &= ~SND_SEQ_CROSSFADE_ID;
        SeqInstance[seqId].syncCrossInfo.flags |= SND_CROSSFADE_SPEED;
        SeqInstance[seqId].syncCrossInfo.speed2 = speed;
    }
}

void SeqContinue(u32 seqId) {
    SEQ_INSTANCE* si;

    seqId = SeqGetPrivateId(seqId);
    MUSY_ASSERT_MSG(seqId != SND_SEQ_ERROR_ID, "Sequencer ID is not valid.");

    if ((seqId & SND_SEQ_CROSSFADE_ID) == 0) {
        si = &SeqInstance[seqId];

        if (si->state == 2) {
            if (si->prev != NULL) {
                si->prev->next = si->next;
            } else {
                SeqPausedRoot = si->next;
            }

            if (si->next != NULL) {
                si->next->prev = si->prev;
            }

            if ((si->next = SeqActiveRoot) != NULL) {
                SeqActiveRoot->prev = si;
            }

            si->prev = NULL;
            SeqActiveRoot = si;
            si->state = 1;
        }
    } else {
        SeqInstance[seqId & ~SND_SEQ_CROSSFADE_ID].syncCrossInfo.flags &= ~SND_CROSSFADE_PAUSENEW;
    }
}

void SeqMute(u32 seqId, u32 mask1, u32 mask2) {
    seqId = SeqGetPrivateId(seqId);
    if (seqId == SND_SEQ_ERROR_ID) {
        return;
    }

    if ((seqId & SND_SEQ_CROSSFADE_ID) == 0) {
        SeqInstance[seqId].trackMute[0] = mask1;
        SeqInstance[seqId].trackMute[1] = mask2;
    } else {
        seqId &= ~SND_SEQ_CROSSFADE_ID;
        SeqInstance[seqId].syncCrossInfo.flags |= SND_CROSSFADE_TRACKMUTE;
        SeqInstance[seqId].syncCrossInfo.trackMute2[0] = mask1;
        SeqInstance[seqId].syncCrossInfo.trackMute2[1] = mask2;
    }
}

void SeqVolume(u8 volume, u16 time, u32 seqId, u8 mode) {
    u32 i;
    u32 pub_id;

    pub_id = seqId;
    seqId = SeqGetPrivateId(seqId);
    if (seqId == SND_SEQ_ERROR_ID) {
        return;
    }

    if ((seqId & SND_SEQ_CROSSFADE_ID) == 0) {
        SynthVolume(volume, time, SeqInstance[seqId].defVGroup, mode, pub_id);
        for (i = 0; i < 64; i++) {
            if (SeqInstance[seqId].trackVolGroup[i] != SeqInstance[seqId].defVGroup) {
                SynthVolume(volume, time, SeqInstance[seqId].trackVolGroup[i], SND_SEQVOL_CONTINUE,
                            SND_SEQ_ERROR_ID);
            }
        }
    } else {
        seqId &= ~SND_SEQ_CROSSFADE_ID;
        switch (mode & SND_SEQVOL_MODEMASK) {
        case SND_SEQVOL_CONTINUE:
            SeqInstance[seqId].syncCrossInfo.vol2 = volume;
            break;
        case SND_SEQVOL_STOP:
            SeqInstance[seqId].syncSeqIdPtr = NULL;
            break;
        case SND_SEQVOL_PAUSE:
            SeqInstance[seqId].syncCrossInfo.flags |= SND_CROSSFADE_PAUSENEW;
            SeqInstance[seqId].syncCrossInfo.vol2 = volume;
            break;
        case SND_SEQVOL_MUTE:
            SeqInstance[seqId].syncCrossInfo.flags |= SND_CROSSFADE_MUTENEW;
            SeqInstance[seqId].syncCrossInfo.vol2 = volume;
            break;
        default:
            MUSY_ASSERT_MSG(FALSE, "Illegal sequencer fade mode detected.");
            break;
        }
    }
}

void SeqCrossFade(SND_CROSSFADE* ci, u32* new_seqId, u8 irq_call) {
    SND_PLAYPARA pp;
    u32 seqId;
    u16 time;

    seqId = SeqGetPrivateId(ci->seqId1);
    MUSY_ASSERT_MSG(seqId != SND_SEQ_ERROR_ID, "Sequencer ID is not valid.");

    if ((ci->flags & SND_CROSSFADE_SYNC) != 0) {
        SeqInstance[seqId].syncCrossInfo = *ci;
        SeqInstance[seqId].syncActive = TRUE;
        SeqInstance[seqId].syncSeqIdPtr = new_seqId;
        SeqInstance[seqId].syncCrossInfo.flags &= ~SND_CROSSFADE_SYNC;
        *new_seqId = ci->seqId1 | SND_SEQ_CROSSFADE_ID;
        return;
    }

    if (irq_call) {
        time = ci->time1 < 5 ? 5 : ci->time1;
        if ((ci->flags & SND_CROSSFADE_PAUSE) != 0) {
            SeqVolume(0, time, ci->seqId1, SND_SEQVOL_PAUSE);
        } else if ((ci->flags & SND_CROSSFADE_MUTE) != 0) {
            SeqVolume(0, time, ci->seqId1, SND_SEQVOL_MUTE);
        } else {
            SeqVolume(0, time, ci->seqId1, SND_SEQVOL_STOP);
        }
    } else {
        if ((ci->flags & SND_CROSSFADE_PAUSE) != 0) {
            SndSeqVolume(0, ci->time1, ci->seqId1, SND_SEQVOL_PAUSE);
        } else if ((ci->flags & SND_CROSSFADE_MUTE) != 0) {
            SndSeqVolume(0, ci->time1, ci->seqId1, SND_SEQVOL_MUTE);
        } else {
            SndSeqVolume(0, ci->time1, ci->seqId1, SND_SEQVOL_STOP);
        }
    }

    if (new_seqId == NULL) {
        return;
    }

    if ((ci->flags & SND_CROSSFADE_CONTINUE) != 0) {
        if (SeqGetPrivateId(ci->seqId2) != SND_SEQ_ERROR_ID) {
            if (irq_call) {
                SeqContinue(ci->seqId2);
                SeqVolume(ci->vol2, ci->time2, ci->seqId2, SND_SEQVOL_CONTINUE);
                if ((ci->flags & SND_CROSSFADE_TRACKMUTE) != 0) {
                    SeqMute(ci->seqId2, ci->trackMute2[0], ci->trackMute2[1]);
                }
                if ((ci->flags & SND_CROSSFADE_SPEED) != 0) {
                    SeqSpeed(ci->seqId2, ci->speed2);
                }
            } else {
                SndSeqContinue(ci->seqId2);
                SndSeqVolume(ci->vol2, ci->time2, ci->seqId2, SND_SEQVOL_CONTINUE);
                if ((ci->flags & SND_CROSSFADE_TRACKMUTE) != 0) {
                    SndSeqMute(ci->seqId2, ci->trackMute2[0], ci->trackMute2[1]);
                }
                if ((ci->flags & SND_CROSSFADE_SPEED) != 0) {
                    SndSeqSpeed(ci->seqId2, ci->speed2);
                }
            }
            *new_seqId = ci->seqId2;
        } else {
            *new_seqId = SND_SEQ_ERROR_ID;
        }
    } else {
        pp.flags = SND_PLAYPARA_VOLUME;
        if ((ci->flags & SND_CROSSFADE_PAUSENEW) != 0) {
            pp.flags |= SND_PLAYPARA_PAUSE;
        }
        if ((ci->flags & SND_CROSSFADE_SPEED) != 0) {
            pp.flags |= SND_PLAYPARA_SPEED;
            pp.speed = ci->speed2;
        }
        if ((ci->flags & SND_CROSSFADE_TRACKMUTE) != 0) {
            pp.flags |= SND_PLAYPARA_TRACKMUTE;
            pp.trackMute[0] = ci->trackMute2[0];
            pp.trackMute[1] = ci->trackMute2[1];
        }
        pp.volume.time = ci->time2;
        pp.volume.target = ci->vol2;
        pp.numFaded = 0;
        if (irq_call != 0) {
            if ((*new_seqId = SeqPlaySong(ci->gid2, ci->sid2, ci->arr2, &pp, TRUE, ci->studio2)) != SND_SEQ_ERROR_ID &&
                (ci->flags & SND_CROSSFADE_MUTENEW) != 0) {
                SeqMute(*new_seqId, 0, 0);
            }
        } else {
            if ((*new_seqId = SndSeqPlayEx(ci->gid2, ci->sid2, ci->arr2, &pp, ci->studio2)) != SND_SEQ_ERROR_ID &&
                (ci->flags & SND_CROSSFADE_MUTENEW) != 0) {
                SndSeqMute(*new_seqId, 0, 0);
            }
        }
    }
}

static s16 SignExtend(s16 v, s32 bits) {
    v <<= 16 - bits;
    v >>= 16 - bits;
    return v;
}

static u8* GetStreamValue(u8* stream, u16* deltaTime, s16* deltaData) {
    u8 b1;
    u8 b2;
    s16 value;

    b1 = stream[0];
    b2 = stream[1];
    if (b1 == 0x80 && b2 == 0) {
        return NULL;
    }
    if ((b1 & 0x80) != 0) {
        *deltaTime = (((u16)b1 & 0x7F) << 8) | b2;
        stream += 2;
    } else {
        *deltaTime = b1;
        stream++;
    }
    b1 = stream[0];
    b2 = stream[1];
    if ((b1 & 0x80) != 0) {
        value = (((u16)b1 & 0x7F) << 8) | b2;
        *deltaData = SignExtend(value, 15);
        stream += 2;
    } else {
        *deltaData = SignExtend(b1, 7);
        stream++;
    }
    return stream;
}

static SEQ_EVENT* GenerateNextTrackEvent(u8 trackId) {
    TRACK* track;
    CPAT* pattern;
    SEQ_EVENT* ev;
    u32 patternTime;
    u32 pitchTime;
    u32 modTime;

    track = &Cseq->track[trackId];
    pattern = &Cseq->pattern[trackId];

    if (track->addr != NULL) {
        ev = &Cseq->event[trackId];
        ev->trackId = trackId;
        ev->info.pattern.base = pattern;

        if (pattern->addr == NULL) {
        null_pattern_addr:
            if (track->addr->pattern == 0xffff) {
                track->addr = NULL;
                return NULL;
            }

            if (track->addr->pattern == 0xfffe) {
                if (Cseq->trackSectionTab == NULL) {
                    if (Cseq->section[0].loopDisable) {
                        track->addr = NULL;
                        return NULL;
                    }
                } else if (Cseq->section[Cseq->trackSectionTab[trackId]].loopDisable) {
                    track->addr = NULL;
                    return NULL;
                }

                ev->type = 3;
                ev->time = track->addr->time;
                track->addr = &track->base[*((u16*)&track->addr->transpose)];
                return ev;
            }

            ev->type = 4;
            ev->time = track->addr->time;
            ev->info.trackAddr = track->addr;
            ++track->addr;
            return ev;
        }

        pitchTime = pattern->pitchBend.nextTime;
        modTime = pattern->modulation.nextTime;

    loop:
        patternTime = pattern->addr->time + pattern->lTime;
        if (patternTime >= pitchTime) {
            goto use_pitch_time;
        }
        if (patternTime >= modTime) {
            goto use_mod_time;
        }
        if (pattern->addr->key == 0xff && pattern->addr->velocity == 0xff) {
            pattern->addr = NULL;
            goto null_pattern_addr;
        }

        ev->info.trackAddr = (TENTRY*)pattern->addr;
        pattern->lTime = patternTime;

        if ((pattern->addr->key & 0x80) != 0) {
            pattern->addr = (NOTE_DATA*)((u8*)pattern->addr + 4);
            goto use_pattern_time;
        }
        if ((pattern->addr->key | pattern->addr->velocity) == 0) {
            pattern->addr = (NOTE_DATA*)((u8*)pattern->addr + 4);
            goto loop;
        }
        ++pattern->addr;

    use_pattern_time:
        ev->type = 0;
        ev->time = patternTime + pattern->baseTime;
        goto end;

    use_pitch_time:
        if (pitchTime < modTime) {
            ev->time = pitchTime + pattern->baseTime;
            ev->type = 2;
            goto end;
        }

    use_mod_time:
        ev->time = modTime + pattern->baseTime;
        ev->type = 1;

    end:
        return ev;
    }

    return NULL;
}

static void InsertGlobalEvent(SEQ_SECTION* section, SEQ_EVENT* event) {
    SEQ_EVENT* el;
    SEQ_EVENT* last_el;

    last_el = NULL;
    el = section->globalEventRoot;
    for (; el != NULL; last_el = el, el = el->next) {
        if (el->time > event->time) {
            event->next = el;
            event->prev = last_el;
            if (last_el != NULL) {
                last_el->next = event;
            } else {
                section->globalEventRoot = event;
            }
            el->prev = event;
            return;
        }
    }

    event->prev = last_el;
    if (last_el != NULL) {
        last_el->next = event;
    } else {
        section->globalEventRoot = event;
    }
    event->next = NULL;
}

static void FreeNote(NOTE* n) {
    if (n->next != NULL) {
        n->next->prev = n->prev;
    }
    if (n->prev != NULL) {
        n->prev->next = n->next;
    } else {
        Cseq->noteUsed = n->next;
    }
    if ((n->next = NoteFree) != NULL) {
        NoteFree->prev = n;
    }
    n->prev = NULL;
    NoteFree = n;
}

static void KeyOffNotes(void) {
    NOTE* note;
    NOTE* next;

    for (note = Cseq->noteUsed; note != NULL; note = next) {
        next = note->next;
        SynthSendKeyOff(note->id);
        if ((Cseq->noteUsed = note->next) != NULL) {
            Cseq->noteUsed->prev = NULL;
        }
        if ((note->next = Cseq->noteKeyOff) != NULL) {
            Cseq->noteKeyOff->prev = note;
        }
        Cseq->noteKeyOff = note;
    }
}

static void InitStream(SEQ_STREAM* stream, u32 offset) {
    u16 delta;

    if (offset != 0) {
        stream->nextAddr = GetStreamValue(ARR_GET_TYPE(Cseq->arrbase, offset, u8*), &delta, &stream->nextDelta);
        stream->nextTime = delta;
    } else {
        stream->nextTime = 0x7FFFFFFF;
    }
}

static u16 HandleStream(SEQ_STREAM* stream) {
    u16 delta;

    stream->value += stream->nextDelta;
    if (stream->nextAddr != NULL) {
        stream->nextAddr = GetStreamValue(stream->nextAddr, &delta, &stream->nextDelta);
        stream->nextTime += delta;
    } else {
        stream->nextTime = 0x7FFFFFFF;
    }
    return stream->value;
}

static SEQ_EVENT* HandleEvent(SEQ_EVENT* event, u8 secIndex, u32* loopFlag) {
    CPAT* pa;
    NOTE_DATA* pe;
    s32 velocity;
    s32 key;
    u8 midi;
    u16 macId;
    NOTE* note;
    TENTRY* trackEntry;
    CPAT* pattern;
    u32* patternTable;
    SEQ_PATTERN* patternData;

    switch (event->type) {
    case 4:
        trackEntry = event->info.trackAddr;
        pattern = &Cseq->pattern[event->trackId];
        patternTable = ARR_GET_TYPE(Cseq->arrbase, Cseq->arrbase->pTab, u32*);
        patternData = ARR_GET_TYPE(Cseq->arrbase, patternTable[trackEntry->pattern], SEQ_PATTERN*);
        pattern->addr = (NOTE_DATA*)&patternData->noteData;
        pattern->lTime = 0;
        pattern->baseTime = trackEntry->time;
        pattern->patternInfo = trackEntry;
        InitStream(&pattern->pitchBend, patternData->pitchBend);
        pattern->pitchBend.value = 0x2000;
        InitStream(&pattern->modulation, patternData->modulation);
        pattern->modulation.value = 0;
        pattern->midi = ARR_GET_TYPE(Cseq->arrbase, Cseq->arrbase->tmTab, u8*)[event->trackId];
        if (trackEntry->prgChange != 0xFF) {
            DoPrgChange(Cseq, trackEntry->prgChange, pattern->midi);
        }
        if (trackEntry->velocity != 0xFF) {
            InpSetMidiCtrl(7, pattern->midi, CurSeqId, trackEntry->velocity);
        }
        break;

    case 0:
        pe = event->info.pattern.addr;
        pa = event->info.pattern.base;
        key = pe->key;
        velocity = pe->velocity;
        midi = pa->midi;
        if ((key & 0x80) != 0) {
            switch (velocity) {
            case 0:
                DoPrgChange(Cseq, key & 0x7F, midi);
                break;
            case 1:
                InpSetMidiCtrl(0x82, midi, CurSeqId, key & 0x7F);
                break;
            default:
                if ((velocity & 0x80) != 0x80) {
                    break;
                }
                switch (velocity & 0x7F) {
                case 0x68:
                    if (Cseq->syncActive) {
                        SeqCrossFade(&Cseq->syncCrossInfo, Cseq->syncSeqIdPtr, 1);
                        Cseq->syncActive = 0;
                    }
                    break;
                case 0x69:
                    SeqMIDIPriority[CurSeqId][midi] = key & 0x7F;
                    break;
                case 0x6A:
                    SeqMIDIPriority[CurSeqId][midi] = (key & 0x7F) + 0x80;
                    break;
                case 0x79:
                    InpResetMidiCtrl(midi, CurSeqId, 0);
                    break;
                case 0x7B:
                    KeyOffNotes();
                    break;
                default:
                    InpSetMidiCtrl(velocity & 0x7F, midi, CurSeqId, key & 0x7F);
                    break;
                }
            }
            break;
        }
        if ((Cseq->trackMute[event->trackId / 32] & (1 << (event->trackId & 0x1F))) != 0) {
            if ((macId = Cseq->prgState[midi].macId) != 0xFFFF) {
                key += pa->patternInfo->transpose;
                key = key > 0x7F ? 0x7F : (key < 0 ? 0 : key);
                velocity += pa->patternInfo->velocityAdd;
                velocity = velocity > 0x7F ? 0x7F : (velocity < 0 ? 0 : velocity);
                note = AllocateNote(event->time + pe->length, secIndex);
                if (note != NULL) {
                    if ((note->id = SynthStartSound(macId, Cseq->prgState[midi].priority,
                                                    Cseq->prgState[midi].maxVoices, key, velocity, 64, midi,
                                                    CurSeqId, secIndex, 0, event->trackId,
                                                    Cseq->trackVolGroup[event->trackId], CurFadeOutState ? -1 : 0,
                                                    Cseq->defStudio, SynthITDDefault[Cseq->defStudio].music)) ==
                        SND_SEQ_ERROR_ID) {
                        FreeNote(note);
                    }
                }
            }
        }
        break;

    case 2:
        pa = event->info.pattern.base;
        InpSetMidiCtrl14(0x80, pa->midi, CurSeqId, HandleStream(&pa->pitchBend));
        break;
    case 1:
        pa = event->info.pattern.base;
        InpSetMidiCtrl14(1, pa->midi, CurSeqId, HandleStream(&pa->modulation));
        break;
    case 3:
        *loopFlag |= 1;
        return NULL;
    }
    return GenerateNextTrackEvent(event->trackId);
}

static void InitTrackEvents(void) {
    u32 i;
    SEQ_EVENT* ev;

    if (Cseq->trackSectionTab == NULL) {
        for (i = 0; i < 0x40; i += 1) {
            if ((ev = GenerateNextTrackEvent(i)) != NULL) {
                InsertGlobalEvent(Cseq->section, ev);
            }
        }
    } else {
        for (i = 0; i < 0x40; i += 1) {
            if ((ev = GenerateNextTrackEvent(i)) != NULL) {
                InsertGlobalEvent(Cseq->section + Cseq->trackSectionTab[i], ev);
            }
        }
    }
}

static void InitTrackEventsSection(u8 secIndex) {
    u32 i;
    SEQ_EVENT* ev;

    if (Cseq->trackSectionTab == NULL) {
        for (i = 0; i < 64; i += 1) {
            if ((ev = GenerateNextTrackEvent(i)) != NULL) {
                InsertGlobalEvent(Cseq->section, ev);
            }
        }
    } else {
        for (i = 0; i < 64; i += 1) {
            if (secIndex == Cseq->trackSectionTab[i] && (ev = GenerateNextTrackEvent(i)) != NULL) {
                InsertGlobalEvent(Cseq->section + secIndex, ev);
            }
        }
    }
}

static u32 GetNextEventTime(SEQ_SECTION* section) {
    if (section->globalEventRoot == NULL) {
        return 0;
    }
    return section->globalEventRoot->time;
}

// TODO: musyx.a's copy has `if ((ev = section->globalEventRoot) != NULL)` codegen (no mr), but that spelling breaks
// the inlined copy in HandleTrackEvents (9 lines); this one matches the game.
static SEQ_EVENT* GetGlobalEvent(SEQ_SECTION* section) {
    SEQ_EVENT* ev;

    ev = section->globalEventRoot;
    if (ev != NULL && (section->globalEventRoot = ev->next) != NULL) {
        section->globalEventRoot->prev = NULL;
    }
    return ev;
}

static void SetTickDelta(SEQ_SECTION* section, u32 deltaTime) {
    u32 t;

    t = ((deltaTime << 8) / 1000 * ((section->bpm * 0xC00) / 60)) >> 3;
    t *= section->speed;
    section->tickDelta.low = (u16)(t >> 8);
    section->tickDelta.high = t >> 24;
}

static void RewindMTrack(u8 secIndex, u32 deltaTime) {
    if (Cseq->section[secIndex].mTrack.base != NULL) {
        Cseq->section[secIndex].mTrack.addr = Cseq->section[secIndex].mTrack.base;
        HandleMasterTrack(secIndex);
        SetTickDelta(&Cseq->section[secIndex], deltaTime);
    }
}

static u32 HandleTrackEvents(u8 secIndex, u32 deltaTime) {
    SEQ_EVENT* ev;
    u32 loopFlag;
    SEQ_SECTION* section;

    section = &Cseq->section[secIndex];
    loopFlag = FALSE;

    while (GetNextEventTime(section) <= section->time.high) {
        if ((ev = GetGlobalEvent(section)) == NULL) {
            if (!loopFlag) {
                return FALSE;
            }

            loopFlag = FALSE;
            section->time.high = Cseq->arrbase->loopPoint[secIndex];
            RewindMTrack(secIndex, deltaTime);
            section->loopCnt += 1;
            InitTrackEventsSection(secIndex);
            continue;
        }

        if ((ev = HandleEvent(ev, secIndex, &loopFlag)) != NULL) {
            InsertGlobalEvent(section, ev);
        }
    }

    return TRUE;
}

static u32 HandleNotes(void) {
    NOTE* note;

    if ((note = Cseq->noteUsed) == NULL) {
        return FALSE;
    }
    while (note->endTime <= Cseq->section[note->section].noteTime) {
        SynthSendKeyOff(note->id);

        if ((Cseq->noteUsed = note->next) != NULL) {
            Cseq->noteUsed->prev = NULL;
        }

        if ((note->next = Cseq->noteKeyOff) != NULL) {
            Cseq->noteKeyOff->prev = note;
        }
        Cseq->noteKeyOff = note;

        if ((note = Cseq->noteUsed) == NULL) {
            break;
        }
    }

    return Cseq->noteUsed != NULL;
}

static void HandleKeyOffNotes(void) {
    NOTE* n;
    NOTE* nn;

    if (!Cseq->keyOffCheck) {
        n = Cseq->noteKeyOff;
        while (n != NULL) {
            nn = n->next;
            if (n->id != SND_SEQ_ERROR_ID && SndFXCheck(n->id) == SND_SEQ_ERROR_ID) {
                SeqFreeKeyOffNote(n);
            }
            n = nn;
        }
    }

    Cseq->keyOffCheck = (Cseq->keyOffCheck + 1) % 5;
}

static void SetNoteTime(u8 secIndex) {
    Cseq->section[secIndex].noteTime = Cseq->section[secIndex].time.high;
}

// TODO: 10 lines left: the frame is 8 bytes smaller than the original's, and Cseq is reloaded after the CurFadeOutState
// store. musyx.a's RewindMTrack, which also inlines HandleMasterTrack and SetTickDelta, has the same 8 extra bytes,
// although both helpers match their library copies.
void SeqHandle(u32 deltaTime) {
    u32 x;
    u32 i;
    u32 eventsActive;
    u32 notesActive;
    SEQ_INSTANCE* si;
    SEQ_INSTANCE* nextSi;

    if (deltaTime == 0) {
        return;
    }

    si = SeqActiveRoot;
    while (si != NULL) {
        nextSi = si->next;
        Cseq = si;
        CurSeqId = si->index;
        CurFadeOutState = SynthIsFadeOutActive(si->defVGroup);

        if (Cseq->trackSectionTab == NULL) {
            HandleMasterTrack(0);
            SetTickDelta(Cseq->section, deltaTime);
            SetNoteTime(0);
            eventsActive = HandleTrackEvents(0, deltaTime);
            notesActive = HandleNotes();
            HandleKeyOffNotes();

            x = Cseq->section[0].time.low + Cseq->section[0].tickDelta.low;
            Cseq->section[0].time.low = x & 0xffff;
            x >>= 16;
            Cseq->section[0].time.high += x + Cseq->section[0].tickDelta.high;
        } else {
            eventsActive = 0;
            for (i = 0; i < 16; i++) {
                HandleMasterTrack(i);
                SetTickDelta(&Cseq->section[i], deltaTime);
                SetNoteTime(i);
                eventsActive |= HandleTrackEvents(i, deltaTime);
            }
            notesActive = HandleNotes();
            HandleKeyOffNotes();

            for (i = 0; i < 16; i++) {
                x = Cseq->section[i].time.low + Cseq->section[i].tickDelta.low;
                Cseq->section[i].time.low = x & 0xffff;
                x >>= 16;
                Cseq->section[i].time.high += x + Cseq->section[i].tickDelta.high;
            }
        }

        if (eventsActive == 0 && notesActive == 0) {
            if (si->prev != NULL) {
                si->prev->next = nextSi;
            } else {
                SeqActiveRoot = nextSi;
            }
            if (nextSi != NULL) {
                nextSi->prev = si->prev;
            }
            ResetNotes(si);
            si->state = 0;
            si->prev = NULL;
            if ((si->next = SeqFreeRoot) != NULL) {
                SeqFreeRoot->prev = si;
            }
            SeqFreeRoot = si;
        }
        si = nextSi;
    }
}

static void ClearNotes(void) {
    NOTE* ln;
    s32 i;

    ln = NULL;
    NoteFree = &SeqNote[0];
    for (i = 0; i < 256; i++) {
        SeqNote[i].prev = ln;
        if (ln != NULL) {
            ln->next = &SeqNote[i];
        }
        ln = &SeqNote[i];
    }

    ln->next = NULL;
}

void SeqInit(void) {
    u32 i;
    u32 j;

    SeqActiveRoot = NULL;
    SeqPausedRoot = NULL;

    for (i = 0; i < 8; i++) {
        if (i == 0) {
            SeqFreeRoot = &SeqInstance[i];
            SeqInstance[i].prev = NULL;
        } else {
            SeqInstance[i - 1].next = &SeqInstance[i];
            SeqInstance[i].prev = &SeqInstance[i - 1];
        }
        SeqInstance[i].index = i;
        SeqInstance[i].state = 0;

        for (j = 0; j < 0x10; j++) {
            SeqMIDIPriority[i][j] = 0xFFFF;
        }
    }
    SeqInstance[i - 1].next = NULL;

    ClearNotes();
    InitPublicIds();
}

#ifdef __cplusplus
}
#endif
