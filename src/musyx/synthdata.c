#include <musyx_internal.h>

// Follows the MusyX synthdata.c in refs/pkmn-colosseum.
// Its sources are the same shape, with the tables as static arrays in one .bss pool.

typedef struct DATA_TAB {
    void* data;
    u16 id;
    u16 refCount;
} DATA_TAB; // 0x8

typedef struct LAYER_TAB {
    void* data;
    u16 id;
    u16 num;
    u16 refCount;
} LAYER_TAB; // 0xC

typedef struct SDIR_HEADER {
    u32 info;
    u32 length;
    u32 loopOffset;
    u32 loopLength;
    u32 extraData;
} SDIR_HEADER;

typedef struct SDIR_DATA {
    u16 id;
    u16 refCount;
    u32 offset;
    void* addr;
    SDIR_HEADER header;
} SDIR_DATA; // 0x20

typedef struct SDIR_TAB {
    SDIR_DATA* data;
    void* base;
    u16 numSmp;
} SDIR_TAB; // 0xC

typedef struct FX_GROUP {
    u16 gid;
    u16 fxNum;
    FX_TAB* fxTab;
} FX_GROUP; // 0x8

typedef struct MAC_MAIN {
    u16 num;
    u16 subTabIndex;
} MAC_MAIN; // 0x4

static u16 DataSmpSDirNum;
static u16 DataCurveNum;
static u16 DataKeymapNum;
static u16 DataLayerNum;
static u16 DataMacTotal;
static u16 DataFXGroupNum;

static SDIR_TAB DataSmpSDirs[128];
static DATA_TAB DataCurveTab[2048];
static DATA_TAB DataKeymapTab[256];
static LAYER_TAB DataLayerTab[256];
static MAC_MAIN DataMacMainTab[512];
static DATA_TAB DataMacSubTab[2048];
static FX_GROUP DataFXGroups[128];

static s32 Maccmp(void* a, void* b);
static s32 Smpcmp(void* a, void* b);
static s32 Curvecmp(void* a, void* b);
static s32 Layercmp(void* a, void* b);
static s32 Fxcmp(void* a, void* b);

s32 DataInsertKeymap(u16 cid, void* keymapdata) {
    s32 i, j;

    HwDisableIrq();
    for (i = 0; i < DataKeymapNum && DataKeymapTab[i].id < cid; ++i) {}

    if (i < DataKeymapNum) {
        if (cid != DataKeymapTab[i].id) {
            if (DataKeymapNum < 256) {
                for (j = DataKeymapNum - 1; j >= i; --j) DataKeymapTab[j + 1] = DataKeymapTab[j];
                ++DataKeymapNum;
            } else {
                HwEnableIrq();
                return 0;
            }
        } else {
            DataKeymapTab[i].refCount++;
            HwEnableIrq();
            return 0;
        }
    } else if (DataKeymapNum < 256) {
        ++DataKeymapNum;
    } else {
        HwEnableIrq();
        return 0;
    }

    DataKeymapTab[i].id = cid;
    DataKeymapTab[i].data = keymapdata;
    DataKeymapTab[i].refCount = 1;
    HwEnableIrq();
    return 1;
}

s32 DataRemoveKeymap(u16 sid) {
    s32 i, j;
    u16 n;

    HwDisableIrq();
    n = DataKeymapNum;
    for (i = 0; i < n && DataKeymapTab[i].id != sid; ++i) {}

    if (i != n && --DataKeymapTab[i].refCount == 0) {
        for (j = i + 1; j < n; j++) {
            DataKeymapTab[j - 1] = DataKeymapTab[j];
        }
        --DataKeymapNum;
        HwEnableIrq();
        return 1;
    }

    HwEnableIrq();
    return 0;
}

s32 DataInsertLayer(u16 cid, void* layerdata, u16 size) {
    s32 i, j;

    HwDisableIrq();
    for (i = 0; i < DataLayerNum && DataLayerTab[i].id < cid; ++i) {}

    if (i < DataLayerNum) {
        if (cid != DataLayerTab[i].id) {
            if (DataLayerNum < 256) {
                for (j = DataLayerNum - 1; j >= i; --j) DataLayerTab[j + 1] = DataLayerTab[j];
                ++DataLayerNum;
            } else {
                HwEnableIrq();
                return 0;
            }
        } else {
            DataLayerTab[i].refCount++;
            HwEnableIrq();
            return 0;
        }
    } else if (DataLayerNum < 256) {
        ++DataLayerNum;
    } else {
        HwEnableIrq();
        return 0;
    }

    DataLayerTab[i].id = cid;
    DataLayerTab[i].data = layerdata;
    DataLayerTab[i].num = size;
    DataLayerTab[i].refCount = 1;
    HwEnableIrq();
    return 1;
}

s32 DataRemoveLayer(u16 sid) {
    u16 n;
    s32 i, j;

    HwDisableIrq();
    n = DataLayerNum;
    for (i = 0; i < DataLayerNum && DataLayerTab[i].id != sid; ++i) {}

    if (i != DataLayerNum && --DataLayerTab[i].refCount == 0) {
        for (j = i + 1; j < n; j++) {
            DataLayerTab[j - 1] = DataLayerTab[j];
        }
        --DataLayerNum;
        HwEnableIrq();
        return 1;
    }

    HwEnableIrq();
    return 0;
}

s32 DataInsertCurve(u16 cid, void* curvedata) {
    s32 i, j;

    HwDisableIrq();
    for (i = 0; i < DataCurveNum && DataCurveTab[i].id < cid; ++i) {}

    if (i < DataCurveNum) {
        if (cid != DataCurveTab[i].id) {
            if (DataCurveNum < 2048) {
                for (j = DataCurveNum - 1; j >= i; --j) DataCurveTab[j + 1] = DataCurveTab[j];
                ++DataCurveNum;
            } else {
                HwEnableIrq();
                return 0;
            }
        } else {
            HwEnableIrq();
            DataCurveTab[i].refCount++;
            return 0;
        }
    } else if (DataCurveNum < 2048) {
        ++DataCurveNum;
    } else {
        HwEnableIrq();
        return 0;
    }

    DataCurveTab[i].id = cid;
    DataCurveTab[i].data = curvedata;
    DataCurveTab[i].refCount = 1;
    HwEnableIrq();
    return 1;
}

s32 DataRemoveCurve(u16 sid) {
    s32 i, j;
    u16 n;

    HwDisableIrq();
    n = DataCurveNum;
    for (i = 0; i < DataCurveNum && DataCurveTab[i].id != sid; ++i) {}

    if (i != DataCurveNum && --DataCurveTab[i].refCount == 0) {
        for (j = i + 1; j < n; j++) {
            DataCurveTab[j - 1] = DataCurveTab[j];
        }
        --DataCurveNum;
        HwEnableIrq();
        return 1;
    }

    HwEnableIrq();
    return 0;
}

// TODO: frame-only, all instructions match: ours is 0x30, the original 0x28 (tried s32/u32 locals, store order).
u32 DataInsertSDir(void* sdir_, void* smp_data) {
    SDIR_DATA* sdir = sdir_;
    s32 i;
    SDIR_DATA* s;
    u16 n;
    u16 j;
    u16 k;

    for (i = 0; i < DataSmpSDirNum && DataSmpSDirs[i].data != sdir; ++i) {}

    if (i == DataSmpSDirNum) {
        if (DataSmpSDirNum < 128) {
            n = 0;
            for (s = sdir; s->id != 0xFFFF; ++s) {
                ++n;
            }

            HwDisableIrq();
            for (j = 0; j < n; ++j) {
                for (i = 0; i < DataSmpSDirNum; ++i) {
                    for (k = 0; k < DataSmpSDirs[i].numSmp; ++k) {
                        if (sdir[j].id == DataSmpSDirs[i].data[k].id) goto found_id;
                    }
                }
            found_id:
                if (i != DataSmpSDirNum) {
                    sdir[j].refCount = 0xFFFF;
                } else {
                    sdir[j].refCount = 0;
                }
            }

            DataSmpSDirs[DataSmpSDirNum].data = sdir;
            DataSmpSDirs[DataSmpSDirNum].numSmp = n;
            DataSmpSDirs[DataSmpSDirNum].base = smp_data;
            DataSmpSDirNum++;
            HwEnableIrq();
            return 1;
        } else {
            return 0;
        }
    }

    return 1;
}

s32 DataRemoveSDir(SDIR_DATA* sdir) {
    s32 i;
    s32 j;
    s32 k;
    SDIR_DATA* s;

    for (i = 0; i < DataSmpSDirNum && DataSmpSDirs[i].data != sdir; ++i) {}

    if (i != DataSmpSDirNum) {
        HwDisableIrq();
        for (s = sdir; s->id != 0xFFFF; ++s) {
            if (s->refCount != 0xFFFF) {
                for (j = 0; j < DataSmpSDirNum; ++j) {
                    if (DataSmpSDirs[j].data != sdir) {
                        for (k = 0; k < DataSmpSDirs[j].numSmp; ++k) {
                            if (s->id == DataSmpSDirs[j].data[k].id && DataSmpSDirs[j].data[k].refCount == 0xFFFF) {
                                DataSmpSDirs[j].data[k].refCount = 0;
                                break;
                            }
                        }
                        if (k == DataSmpSDirs[j].numSmp) continue;
                        break;
                    }
                }
            }
        }

        for (s = sdir; s->id != 0xFFFF; ++s) {
            s->refCount = 0;
        }

        for (j = i + 1; j < DataSmpSDirNum; ++j) {
            DataSmpSDirs[j - 1] = DataSmpSDirs[j];
        }
        DataSmpSDirNum--;
        HwEnableIrq();
        return 1;
    }
    return 0;
}

s32 DataAddSampleReference(u16 sid) {
    u32 i;
    SDIR_DATA* data;
    SDIR_DATA* sdir;
    void* header;

    sdir = NULL;
    for (i = 0; i < DataSmpSDirNum; ++i) {
        for (data = DataSmpSDirs[i].data; data->id != 0xFFFF; ++data) {
            if (data->id == sid && data->refCount != 0xFFFF) {
                sdir = data;
                goto done;
            }
        }
    }
done:
    if (sdir->refCount == 0) {
        sdir->addr = (void*)((u32)DataSmpSDirs[i].base + sdir->offset);
        header = &sdir->header;
        HwSaveSample(&header, &sdir->addr);
    }
    ++sdir->refCount;
    return 1;
}

s32 DataRemoveSampleReference(u16 sid) {
    u32 i;
    u8 found;
    u8 inUse;
    SDIR_DATA* sdir;

    found = 0;
    for (i = 0; i < DataSmpSDirNum; ++i) {
        inUse = 0;
        for (sdir = DataSmpSDirs[i].data; sdir->id != 0xFFFF; ++sdir) {
            if (sdir->id == sid) {
                if (sdir->refCount != 0xFFFF) {
                    --sdir->refCount;
                    if (sdir->refCount == 0) {
                        HwRemoveSample(&sdir->header, sdir->addr);
                    }
                    found = 1;
                }
            }
            if (sdir->refCount != 0) {
                inUse = 1;
            }
        }
        if (found) {
            if (!inUse) {
                DataRemoveSDir(DataSmpSDirs[i].data);
            }
            return 1;
        }
    }
    return 0;
}

s32 DataInsertFX(u16 gid, FX_TAB* fx, u16 fxNum) {
    s32 i;

    for (i = 0; i < DataFXGroupNum && gid != DataFXGroups[i].gid; ++i) {}

    if (i == DataFXGroupNum) {
        if (DataFXGroupNum < 128) {
            HwDisableIrq();
            DataFXGroups[DataFXGroupNum].gid = gid;
            DataFXGroups[DataFXGroupNum].fxNum = fxNum;
            DataFXGroups[DataFXGroupNum].fxTab = fx;

            for (i = 0; i < fxNum; ++i, ++fx) {
                fx->vGroup = 31;
            }

            DataFXGroupNum++;
            HwEnableIrq();
            return 1;
        }
    }
    return 0;
}

s32 DataRemoveFX(u16 gid) {
    s32 i;
    s32 j;

    for (i = 0; i < DataFXGroupNum && gid != DataFXGroups[i].gid; ++i) {}

    if (i != DataFXGroupNum) {
        HwDisableIrq();
        for (j = i + 1; j < DataFXGroupNum; ++j) {
            DataFXGroups[j - 1] = DataFXGroups[j];
        }
        DataFXGroupNum--;
        HwEnableIrq();
        return 1;
    }
    return 0;
}

// TODO: one instruction differs: the original stores num with a plain slwi on main, ours has a clrlslwi because main is u16 (s32 gives 4 lines, scheduling).
s32 DataInsertMacro(u16 mid, void* macroaddr) {
    u16 main;
    s32 pos;
    s32 base;
    s32 i;

    HwDisableIrq();
    main = (mid >> 6) & 0x3FF;

    if (DataMacMainTab[main].num == 0) {
        pos = base = DataMacMainTab[main].subTabIndex = DataMacTotal;
    } else {
        base = DataMacMainTab[main].subTabIndex;
        for (i = 0; i < DataMacMainTab[main].num && DataMacSubTab[base + i].id < mid; ++i) {}

        if (i < DataMacMainTab[main].num) {
            pos = base + i;
            if (mid == DataMacSubTab[pos].id) {
                DataMacSubTab[pos].refCount++;
                HwEnableIrq();
                return 0;
            }
        } else {
            pos = base + i;
        }
    }

    if (DataMacTotal < 0x800) {
        for (i = 0; i < 512; ++i) {
            if (DataMacMainTab[i].subTabIndex > base) DataMacMainTab[i].subTabIndex++;
        }

        i = DataMacTotal - 1;
        for (; i >= pos; --i) DataMacSubTab[i + 1] = DataMacSubTab[i];

        DataMacSubTab[pos].id = mid;
        DataMacSubTab[pos].data = macroaddr;
        DataMacSubTab[pos].refCount = 1;
        DataMacMainTab[main].num++;
        DataMacTotal++;
        HwEnableIrq();
        return 1;
    }
    HwEnableIrq();
    return 0;
}

s32 DataRemoveMacro(u16 mid) {
    s32 main;
    s32 base;
    s32 i;

    HwDisableIrq();
    main = (mid >> 6) & 0x3FF;

    if (DataMacMainTab[main].num != 0) {
        base = DataMacMainTab[main].subTabIndex;
        for (i = 0; i < DataMacMainTab[main].num && mid != DataMacSubTab[base + i].id; ++i) {}

        if (i < DataMacMainTab[main].num) {
            if (--DataMacSubTab[base + i].refCount == 0) {
                for (i = base + i + 1; i < DataMacTotal; ++i) {
                    DataMacSubTab[i - 1] = DataMacSubTab[i];
                }

                for (i = 0; i < 512; ++i) {
                    if (DataMacMainTab[i].subTabIndex > base) --DataMacMainTab[i].subTabIndex;
                }

                --DataMacMainTab[main].num;
                --DataMacTotal;
            }
        }
    }

    HwEnableIrq();
    return 0;
}

static s32 Maccmp(void* a, void* b) {
    return ((DATA_TAB*)a)->id - ((DATA_TAB*)b)->id;
}

void* DataGetMacro(u16 mid) {
    static s32 base;
    static s32 main;
    static DATA_TAB key;
    static DATA_TAB* result;

    main = (mid >> 6) & 0x3FFF;

    if (DataMacMainTab[main].num != 0) {
        base = DataMacMainTab[main].subTabIndex;
        key.id = mid;
        if ((result = SndBSearch(&key, &DataMacSubTab[base], DataMacMainTab[main].num, sizeof(DATA_TAB), Maccmp)) != NULL) {
            return result->data;
        }
    }

    return NULL;
}

static s32 Smpcmp(void* a, void* b) {
    return ((SDIR_DATA*)a)->id - ((SDIR_DATA*)b)->id;
}

u32 DataGetSample(u16 sid, SAMPLE_INFO* newsmp) {
    static SDIR_DATA key;
    static SDIR_DATA* result;
    static SDIR_HEADER* sheader;
    s32 i;

    key.id = sid;
    for (i = 0; i < DataSmpSDirNum; i++) {
        if ((result = SndBSearch(&key, DataSmpSDirs[i].data, DataSmpSDirs[i].numSmp, sizeof(SDIR_DATA), Smpcmp)) != NULL
            && result->refCount != 0xFFFF) {
            sheader = &result->header;
            newsmp->info = sheader->info;
            newsmp->addr = result->addr;
            newsmp->offset = 0;
            newsmp->loop = sheader->loopOffset;
            newsmp->length = sheader->length & 0xFFFFFF;
            newsmp->loopLength = sheader->loopLength;
            newsmp->compType = sheader->length >> 24;
            if (result->header.extraData != 0) {
                newsmp->extraData = (void*)(result->header.extraData + (u32)DataSmpSDirs[i].data);
            }
            return 0;
        }
    }
    return -1;
}

static s32 Curvecmp(void* a, void* b) {
    return ((DATA_TAB*)a)->id - ((DATA_TAB*)b)->id;
}

void* DataGetCurve(u16 cid) {
    static DATA_TAB key;
    static DATA_TAB* result;

    key.id = cid;
    if ((result = SndBSearch(&key, DataCurveTab, DataCurveNum, sizeof(DATA_TAB), Curvecmp)) != NULL) {
        return result->data;
    }
    return NULL;
}

void* DataGetKeymap(u16 cid) {
    static DATA_TAB key;
    static DATA_TAB* result;

    key.id = cid;
    if ((result = SndBSearch(&key, DataKeymapTab, DataKeymapNum, sizeof(DATA_TAB), Curvecmp)) != NULL) {
        return result->data;
    }
    return NULL;
}

static s32 Layercmp(void* a, void* b) {
    return ((LAYER_TAB*)a)->id - ((LAYER_TAB*)b)->id;
}

void* DataGetLayer(u16 cid, u16* n) {
    static LAYER_TAB key;
    static LAYER_TAB* result;

    key.id = cid;
    if ((result = SndBSearch(&key, DataLayerTab, DataLayerNum, sizeof(LAYER_TAB), Layercmp)) != NULL) {
        *n = result->num;
        return result->data;
    }
    return NULL;
}

static s32 Fxcmp(void* a, void* b) {
    return ((FX_TAB*)a)->id - ((FX_TAB*)b)->id;
}

FX_TAB* DataGetFX(u16 fid) {
    static FX_TAB key;
    FX_TAB* result;
    s32 i;

    key.id = fid;
    for (i = 0; i < DataFXGroupNum; i++) {
        result = SndBSearch(&key, DataFXGroups[i].fxTab, DataFXGroups[i].fxNum, sizeof(FX_TAB), Fxcmp);
        if (result != NULL) {
            return result;
        }
    }
    return NULL;
}

void DataInit(u32 smpBase, u32 smpLength) {
    s32 i;

    DataSmpSDirNum = 0;
    DataCurveNum = 0;
    DataKeymapNum = 0;
    DataLayerNum = 0;
    DataFXGroupNum = 0;
    DataMacTotal = 0;
    for (i = 0; i < 512; i++) {
        DataMacMainTab[i].num = 0;
        DataMacMainTab[i].subTabIndex = 0;
    }
    HwInitSampleMem(smpBase, smpLength);
}

void DataExit(void) {
    HwExitSampleMem();
}
