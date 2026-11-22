#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

// Follows the MusyX s_data.c in refs/pkmn-colosseum, in the older form of this version:
// the group stack has no sdir entry and SndPopGroup and ScanIDListReverse are still there.
// The static helpers and names (gs, sp) are those of the MusyX SDK's musyx.a and musyxD.a.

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

static GSTACK gs[128];
static s16 sp;

void DataInitStack(void) {
    sp = 0;
}

static MusyxPoolEntry* GetPoolAddr(u16 id, MusyxPoolEntry* m) {
    while (m->nextOffset != 0xFFFFFFFF) {
        if (m->id == id) {
            return m;
        }
        m = (MusyxPoolEntry*)((u8*)m + m->nextOffset);
    }
    return NULL;
}

static MusyxPoolEntry* GetMacroAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->macroOffset));
}

static MusyxPoolEntry* GetCurveAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->curveOffset));
}

static MusyxPoolEntry* GetKeymapAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->keymapOffset));
}

static MusyxPoolEntry* GetLayerAddr(u16 id, MusyxPoolData* pool) {
    return GetPoolAddr(id, (MusyxPoolEntry*)((u8*)pool + pool->layerOffset));
}

static void InsertData(u16 id, void* data, u8 dataType, u32 remove) {
    MusyxPoolEntry* m;

    switch (dataType) {
    case 0:
        if (!remove) {
            if ((m = GetMacroAddr(id, (MusyxPoolData*)data)) != NULL) {
                DataInsertMacro(id, m->data.macros);
            }
        } else {
            DataRemoveMacro(id);
        }
        break;
    case 2:
        id |= 0x4000;
        if (!remove) {
            if ((m = GetKeymapAddr(id, (MusyxPoolData*)data)) != NULL) {
                DataInsertKeymap(id, m->data.keymaps);
            }
        } else {
            DataRemoveKeymap(id);
        }
        break;
    case 3:
        id |= 0x8000;
        if (!remove) {
            if ((m = GetLayerAddr(id, (MusyxPoolData*)data)) != NULL) {
                DataInsertLayer(id, m->data.layer.entries, m->data.layer.count);
            }
        } else {
            DataRemoveLayer(id);
        }
        break;
    case 4:
        if (!remove) {
            if ((m = GetCurveAddr(id, (MusyxPoolData*)data)) != NULL) {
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

static void ScanIDList(u16* ref, void* data, u8 dataType, u32 remove) {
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

static void ScanIDListReverse(u16* ref, void* data, u8 dataType, u32 remove) {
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

static void InsertMacros(u16* ref, void* pool) {
    ScanIDList(ref, pool, 0, 0);
}

static void InsertCurves(u16* ref, void* pool) {
    ScanIDList(ref, pool, 4, 0);
}

static void InsertKeymaps(u16* ref, void* pool) {
    ScanIDList(ref, pool, 2, 0);
}

static void InsertLayers(u16* ref, void* pool) {
    ScanIDList(ref, pool, 3, 0);
}

static void RemoveMacros(u16* ref) {
    ScanIDList(ref, NULL, 0, 1);
}

static void RemoveCurves(u16* ref) {
    ScanIDList(ref, NULL, 4, 1);
}

static void RemoveKeymaps(u16* ref) {
    ScanIDList(ref, NULL, 2, 1);
}

static void RemoveLayers(u16* ref) {
    ScanIDList(ref, NULL, 3, 1);
}

static void InsertSamples(u16* ref, void* samples, void* sdir) {
    samples = HwTransAddr(samples);
    if (DataInsertSDir((SDIR_DATA*)sdir, samples)) {
        ScanIDList(ref, sdir, 1, 0);
    }
}

static void RemoveSamples(u16* ref) {
    ScanIDListReverse(ref, NULL, 1, 1);
}

static void InsertFXTab(SND_GROUPID gid, FX_DATA* fd) {
    DataInsertFX(gid, fd->fx, fd->num);
}

static void RemoveFXTab(SND_GROUPID gid) {
    DataRemoveFX(gid);
}

u32 SndPushGroup(void* prj_data, SND_GROUPID gid, void* samples, void* sdir, void* pool) {
    GROUP_DATA* g;

    MUSY_ASSERT_MSG(prj_data != NULL, "Project data pointer is NULL");
    MUSY_ASSERT_MSG(samples != NULL, "Sample data pointer is NULL");
    MUSY_ASSERT_MSG(sdir != NULL, "Sample directory pointer is NULL");
    MUSY_ASSERT_MSG(pool != NULL, "Pool data pointer is NULL");
    if (SndActive && sp < 128) {
        g = (GROUP_DATA*)prj_data;

        while (g->nextOff != 0xFFFFFFFF) {
            if (g->id == gid) {
                gs[sp].gAddr = g;
                gs[sp].prjAddr = prj_data;
                InsertSamples((u16*)((u8*)prj_data + g->sampleOff), samples, sdir);
                InsertMacros((u16*)((u8*)prj_data + g->macroOff), pool);
                InsertCurves((u16*)((u8*)prj_data + g->curveOff), pool);
                InsertKeymaps((u16*)((u8*)prj_data + g->keymapOff), pool);
                InsertLayers((u16*)((u8*)prj_data + g->layerOff), pool);
                if (g->type == 1) {
                    InsertFXTab(gid, (FX_DATA*)((u8*)prj_data + g->data.fx.tableOff));
                }
                HwSyncSampleMem();
                ++sp;
                return TRUE;
            }

            g = (GROUP_DATA*)((u8*)prj_data + g->nextOff);
        }

        MUSY_DEBUG("Group ID=%d could not be pushed.\n", gid);
    }

    return FALSE;
}

u32 SndPopGroup(void) {
    GROUP_DATA* g;
    void* prj;
    FX_DATA* fd;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    MUSY_ASSERT_MSG(sp != 0, "Soundstack is empty.");
    g = gs[--sp].gAddr;
    prj = gs[sp].prjAddr;
    if (g->type == 1) {
        fd = (FX_DATA*)((u8*)prj + g->data.fx.tableOff);
        S3dKillEmitterByFXID(fd->fx, fd->num);
    } else {
        SeqKillInstancesByGroupID(g->id);
    }
    SynthKillVoicesByMacroReferences((u16*)((u8*)prj + g->macroOff));
    RemoveSamples((u16*)((u8*)prj + g->sampleOff));
    RemoveMacros((u16*)((u8*)prj + g->macroOff));
    RemoveCurves((u16*)((u8*)prj + g->curveOff));
    RemoveKeymaps((u16*)((u8*)prj + g->keymapOff));
    RemoveLayers((u16*)((u8*)prj + g->layerOff));
    if (g->type == 1) {
        RemoveFXTab(g->id);
    }
    return TRUE;
}

u32 SeqPlaySong(u16 sgid, u16 sid, void* arrfile, SND_PLAYPARA* para, u8 irq_call, u8 studio) {
    int i;
    GROUP_DATA* g;
    PAGE* norm;
    PAGE* drum;
    MIDISETUP* midiSetup;
    u32 seqId;
    void* prj;

    MUSY_ASSERT_MSG(SndActive, "Sound system is not initialized.");
    for (i = 0; i < sp; ++i) {
        if (gs[i].gAddr->id != sgid) {
            continue;
        }

        if (gs[i].gAddr->type == 0) {
            g = gs[i].gAddr;
            prj = gs[i].prjAddr;
            norm = (PAGE*)((u8*)prj + g->data.song.normpageOff);
            drum = (PAGE*)((u8*)prj + g->data.song.drumpageOff);
            midiSetup = (MIDISETUP*)((u8*)prj + g->data.song.midiSetupOff);
            while (midiSetup->songId != 0xFFFF) {
                if (midiSetup->songId == sid) {
                    if (irq_call != 0) {
                        seqId = SeqStartPlay(norm, drum, midiSetup, (u32*)arrfile, para, studio, sgid);
                    } else {
                        HwDisableIrq();
                        seqId = SeqStartPlay(norm, drum, midiSetup, (u32*)arrfile, para, studio, sgid);
                        HwEnableIrq();
                    }
                    return seqId;
                }

                ++midiSetup;
            }

            MUSY_DEBUG("Song ID=%d is not in group ID=%d.", sid, sgid);
            return 0xFFFFFFFF;
        } else {
            MUSY_DEBUG("Group ID=%d is no songgroup.", sgid);
            return 0xFFFFFFFF;
        }
    }

    MUSY_DEBUG("Group ID=%d is not on soundstack.", sgid);
    return 0xFFFFFFFF;
}

u32 SndSeqPlayEx(u16 sgid, u16 sid, void* arrfile, SND_PLAYPARA* para, u8 studio) {
    return SeqPlaySong(sgid, sid, arrfile, para, 0, studio);
}

#ifdef __cplusplus
}
#endif
