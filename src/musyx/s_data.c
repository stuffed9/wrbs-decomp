#include <musyx_internal.h>
// TODO: auto_inline off is a deduction: the original calls ScanIDList from SndPushGroup and SndPopGroup, and we inline it otherwise.
#pragma auto_inline off

// Follows the MusyX s_data.c in refs/pkmn-colosseum, in the older form of this version:
// the group stack has no sdir entry and SndPopGroup and ScanIDListReverse are still there.

typedef struct GROUP_DATA {
    u32 nextOff;
    u16 id;
    u16 type;
    u32 macroOff;
    u32 sampleOff;
    u32 curveOff;
    u32 keymapOff;
    u32 layerOff;
    union {
        struct {
            u32 normpageOff;
            u32 drumpageOff;
            u32 midiSetupOff;
        } song;
        struct {
            u32 tableOff;
        } fx;
    } data;
} GROUP_DATA;

typedef struct GSTACK {
    GROUP_DATA* gAddr;
    void* prjAddr;
} GSTACK;

typedef struct FX_DATA {
    u16 num;
    u16 reserved;
    FX_TAB fx[1];
} FX_DATA;

typedef struct MIDISETUP {
    u16 songId;
    u16 reserved;
    u8 channel[16][5];
} MIDISETUP;

static GSTACK SData_gs[128];
static s16 SData_sp;

void DataInitStack(void) {
    SData_sp = 0;
}

static inline MusyxPoolEntry* GetPoolAddr(u16 id, MusyxPoolEntry* m) {
    while (m->nextOffset != 0xFFFFFFFF) {
        if (m->id == id) {
            return m;
        }
        m = (MusyxPoolEntry*)((u8*)m + m->nextOffset);
    }
    return NULL;
}

static inline MusyxPoolEntry* GetMacroAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->macroOffset));
}

static inline MusyxPoolEntry* GetCurveAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->curveOffset));
}

static inline MusyxPoolEntry* GetKeymapAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->keymapOffset));
}

static inline MusyxPoolEntry* GetLayerAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->layerOffset));
}

void InsertData(u16 id, void* data, u8 dataType, u32 remove) {
    MusyxPoolEntry* m;

    switch (dataType) {
    case 0:
        if (!remove) {
            if ((m = GetMacroAddr(id, data)) != NULL) {
                DataInsertMacro(id, m->data.macros);
            }
        } else {
            DataRemoveMacro(id);
        }
        break;
    case 2:
        id |= 0x4000;
        if (!remove) {
            if ((m = GetKeymapAddr(id, data)) != NULL) {
                DataInsertKeymap(id, m->data.keymaps);
            }
        } else {
            DataRemoveKeymap(id);
        }
        break;
    case 3:
        id |= 0x8000;
        if (!remove) {
            if ((m = GetLayerAddr(id, data)) != NULL) {
                DataInsertLayer(id, m->data.layer.entries, m->data.layer.count);
            }
        } else {
            DataRemoveLayer(id);
        }
        break;
    case 4:
        if (!remove) {
            if ((m = GetCurveAddr(id, data)) != NULL) {
                DataInsertCurve(id, m->data.curve);
            }
        } else {
            DataRemoveCurve(id);
        }
        break;
    case 1:
        if (!remove) {
            DataAddSampleReference(id);
        } else {
            DataRemoveSampleReference(id);
        }
        break;
    }
}

void ScanIDList(u16* ref, void* data, u8 dataType, u32 remove) {
    while (*ref != 0xFFFF) {
        if ((*ref & 0x8000)) {
            u16 id = *ref & 0x3FFF;
            while (id <= ref[1]) {
                InsertData(id, data, dataType, remove);
                ++id;
            }
            ref += 2;
        } else {
            InsertData(*ref++, data, dataType, remove);
        }
    }
}

void ScanIDListReverse(u16* ref, void* data, u8 dataType, u32 remove) {
    s16 id;
    u16* last;

    if (*ref != 0xFFFF) {
        last = ref;
        while (*last != 0xFFFF) {
            ++last;
        }
        --last;
        while (last >= ref) {
            if (last != ref) {
                if (last[-1] & 0x8000) {
                    id = *last;
                    while (id >= (s16)(last[-1] & 0x3FFF)) {
                        InsertData(id, data, dataType, remove);
                        --id;
                    }
                    last -= 2;
                } else {
                    InsertData(*last, data, dataType, remove);
                    --last;
                }
            } else {
                InsertData(*last, data, dataType, remove);
                --last;
            }
        }
    }
}

// TODO: the original computes the SData_gs base (addi) before the slwi of the index; we emit slwi first. 2 instructions.
u32 SndPushGroup(void* prj_data, SND_GROUPID gid, void* samples, void* sdir, void* pool) {
    GROUP_DATA* g;
    u16* sampleList;
    FX_DATA* fd;

    if (SndActive && SData_sp < 128) {
        g = prj_data;

        while (g->nextOff != 0xFFFFFFFF) {
            if (g->id == gid) {
                SData_gs[SData_sp].gAddr = g;
                SData_gs[SData_sp].prjAddr = prj_data;
                sampleList = (u16*)((u8*)prj_data + g->sampleOff);
                if (DataInsertSDir(sdir, HwTransAddr(samples))) {
                    ScanIDList(sampleList, sdir, 1, 0);
                }
                ScanIDList((u16*)((u8*)prj_data + g->macroOff), pool, 0, 0);
                ScanIDList((u16*)((u8*)prj_data + g->curveOff), pool, 4, 0);
                ScanIDList((u16*)((u8*)prj_data + g->keymapOff), pool, 2, 0);
                ScanIDList((u16*)((u8*)prj_data + g->layerOff), pool, 3, 0);
                if (g->type == 1) {
                    fd = (FX_DATA*)((u8*)prj_data + g->data.fx.tableOff);
                    DataInsertFX(gid, fd->fx, fd->num);
                }
                HwSyncSampleMem();
                ++SData_sp;
                return TRUE;
            }

            g = (GROUP_DATA*)((u8*)prj_data + g->nextOff);
        }
    }

    return FALSE;
}

u32 SndPopGroup(void) {
    GROUP_DATA* g;
    void* prj;
    FX_DATA* fd;

    g = SData_gs[--SData_sp].gAddr;
    prj = SData_gs[SData_sp].prjAddr;
    if (g->type == 1) {
        fd = (FX_DATA*)((u8*)prj + g->data.fx.tableOff);
        S3dKillEmitterByFXID(fd->fx, fd->num);
    } else {
        SeqKillInstancesByGroupID(g->id);
    }
    SynthKillVoicesByMacroReferences((u16*)((u8*)prj + g->macroOff));
    ScanIDListReverse((u16*)((u8*)prj + g->sampleOff), NULL, 1, 1);
    ScanIDList((u16*)((u8*)prj + g->macroOff), NULL, 0, 1);
    ScanIDList((u16*)((u8*)prj + g->curveOff), NULL, 4, 1);
    ScanIDList((u16*)((u8*)prj + g->keymapOff), NULL, 2, 1);
    ScanIDList((u16*)((u8*)prj + g->layerOff), NULL, 3, 1);
    if (g->type == 1) {
        DataRemoveFX(g->id);
    }
    return TRUE;
}

u32 SeqPlaySong(u16 sgid, u16 sid, void* arrfile, void* para, u8 irq_call, u8 studio) {
    int i;
    GROUP_DATA* g;
    void* norm;
    void* drum;
    MIDISETUP* midiSetup;
    u32 seqId;
    void* prj;

    for (i = 0; i < SData_sp; ++i) {
        if (SData_gs[i].gAddr->id != sgid) {
            continue;
        }

        if (SData_gs[i].gAddr->type == 0) {
            g = SData_gs[i].gAddr;
            prj = SData_gs[i].prjAddr;
            norm = (u8*)prj + g->data.song.normpageOff;
            drum = (u8*)prj + g->data.song.drumpageOff;
            midiSetup = (MIDISETUP*)((u8*)prj + g->data.song.midiSetupOff);
            while (midiSetup->songId != 0xFFFF) {
                if (midiSetup->songId == sid) {
                    if (irq_call != 0) {
                        seqId = SeqStartPlay(norm, drum, midiSetup, arrfile, para, studio, sgid);
                    } else {
                        HwDisableIrq();
                        seqId = SeqStartPlay(norm, drum, midiSetup, arrfile, para, studio, sgid);
                        HwEnableIrq();
                    }
                    return seqId;
                }

                ++midiSetup;
            }

            return 0xFFFFFFFF;
        } else {
            return 0xFFFFFFFF;
        }
    }

    return 0xFFFFFFFF;
}

u32 SndSeqPlayEx(u16 sgid, u16 sid, void* arrfile, void* para, u8 studio) {
    return SeqPlaySong(sgid, sid, arrfile, para, 0, studio);
}
