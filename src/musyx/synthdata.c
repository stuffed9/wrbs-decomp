#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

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

static u16 dataSmpSDirNum;
static u16 dataCurveNum;
static u16 dataKeymapNum;
static u16 dataLayerNum;
static u16 dataMacTotal;
static u16 dataFXGroupNum;

static SDIR_TAB dataSmpSDirs[128];
static DATA_TAB dataCurveTab[2048];
static DATA_TAB dataKeymapTab[256];
static LAYER_TAB dataLayerTab[256];
static MAC_MAIN dataMacMainTab[512];
static DATA_TAB DataMacSubTab[2048];
static FX_GROUP dataFXGroups[128];

static s32 maccmp(void* a, void* b);
static s32 smpcmp(void* a, void* b);
static s32 curvecmp(void* a, void* b);
static s32 layercmp(void* a, void* b);
static s32 fxcmp(void* a, void* b);

s32 dataInsertKeymap(u16 cid, void* keymapdata) {
    s32 i, j;

    hwDisableIrq();
    for (i = 0; i < dataKeymapNum && dataKeymapTab[i].id < cid; ++i) {}

    if (i < dataKeymapNum) {
        if (cid != dataKeymapTab[i].id) {
            if (dataKeymapNum < 256) {
                for (j = dataKeymapNum - 1; j >= i; --j) dataKeymapTab[j + 1] = dataKeymapTab[j];
                ++dataKeymapNum;
            } else {
                hwEnableIrq();
                return 0;
            }
        } else {
            dataKeymapTab[i].refCount++;
            hwEnableIrq();
            return 0;
        }
    } else if (dataKeymapNum < 256) {
        ++dataKeymapNum;
    } else {
        hwEnableIrq();
        return 0;
    }

    dataKeymapTab[i].id = cid;
    dataKeymapTab[i].data = keymapdata;
    dataKeymapTab[i].refCount = 1;
    hwEnableIrq();
    return 1;
}

s32 dataRemoveKeymap(u16 sid) {
    s32 i, j;
    u16 n;

    hwDisableIrq();
    n = dataKeymapNum;
    for (i = 0; i < n && dataKeymapTab[i].id != sid; ++i) {}

    if (i != n && --dataKeymapTab[i].refCount == 0) {
        for (j = i + 1; j < n; j++) {
            dataKeymapTab[j - 1] = dataKeymapTab[j];
        }
        --dataKeymapNum;
        hwEnableIrq();
        return 1;
    }

    hwEnableIrq();
    return 0;
}

s32 dataInsertLayer(u16 cid, void* layerdata, u16 size) {
    s32 i, j;

    hwDisableIrq();
    for (i = 0; i < dataLayerNum && dataLayerTab[i].id < cid; ++i) {}

    if (i < dataLayerNum) {
        if (cid != dataLayerTab[i].id) {
            if (dataLayerNum < 256) {
                for (j = dataLayerNum - 1; j >= i; --j) dataLayerTab[j + 1] = dataLayerTab[j];
                ++dataLayerNum;
            } else {
                hwEnableIrq();
                return 0;
            }
        } else {
            dataLayerTab[i].refCount++;
            hwEnableIrq();
            return 0;
        }
    } else if (dataLayerNum < 256) {
        ++dataLayerNum;
    } else {
        hwEnableIrq();
        return 0;
    }

    dataLayerTab[i].id = cid;
    dataLayerTab[i].data = layerdata;
    dataLayerTab[i].num = size;
    dataLayerTab[i].refCount = 1;
    hwEnableIrq();
    return 1;
}

s32 dataRemoveLayer(u16 sid) {
    u16 n;
    s32 i, j;

    hwDisableIrq();
    n = dataLayerNum;
    for (i = 0; i < dataLayerNum && dataLayerTab[i].id != sid; ++i) {}

    if (i != dataLayerNum && --dataLayerTab[i].refCount == 0) {
        for (j = i + 1; j < n; j++) {
            dataLayerTab[j - 1] = dataLayerTab[j];
        }
        --dataLayerNum;
        hwEnableIrq();
        return 1;
    }

    hwEnableIrq();
    return 0;
}

s32 dataInsertCurve(u16 cid, void* curvedata) {
    s32 i, j;

    hwDisableIrq();
    for (i = 0; i < dataCurveNum && dataCurveTab[i].id < cid; ++i) {}

    if (i < dataCurveNum) {
        if (cid != dataCurveTab[i].id) {
            if (dataCurveNum < 2048) {
                for (j = dataCurveNum - 1; j >= i; --j) dataCurveTab[j + 1] = dataCurveTab[j];
                ++dataCurveNum;
            } else {
                hwEnableIrq();
                return 0;
            }
        } else {
            hwEnableIrq();
            dataCurveTab[i].refCount++;
            return 0;
        }
    } else if (dataCurveNum < 2048) {
        ++dataCurveNum;
    } else {
        hwEnableIrq();
        return 0;
    }

    dataCurveTab[i].id = cid;
    dataCurveTab[i].data = curvedata;
    dataCurveTab[i].refCount = 1;
    hwEnableIrq();
    return 1;
}

s32 dataRemoveCurve(u16 sid) {
    s32 i, j;
    u16 n;

    hwDisableIrq();
    n = dataCurveNum;
    for (i = 0; i < dataCurveNum && dataCurveTab[i].id != sid; ++i) {}

    if (i != dataCurveNum && --dataCurveTab[i].refCount == 0) {
        for (j = i + 1; j < n; j++) {
            dataCurveTab[j - 1] = dataCurveTab[j];
        }
        --dataCurveNum;
        hwEnableIrq();
        return 1;
    }

    hwEnableIrq();
    return 0;
}

u32 dataInsertSDir(SDIR_DATA* sdir, void* smp_data) {
    s32 i;
    SDIR_DATA* s;
    u16 n;
    u16 j;
    u16 k;

    for (i = 0; i < dataSmpSDirNum && dataSmpSDirs[i].data != sdir; ++i) {}

    if (i == dataSmpSDirNum) {
        if (dataSmpSDirNum < 128) {
            n = 0;
            for (s = sdir; s->id != 0xFFFF; ++s) {
                ++n;
            }

            hwDisableIrq();
            for (j = 0; j < n; ++j) {
                for (i = 0; i < dataSmpSDirNum; ++i) {
                    for (k = 0; k < dataSmpSDirs[i].numSmp; ++k) {
                        if (sdir[j].id == dataSmpSDirs[i].data[k].id) goto found_id;
                    }
                }
            found_id:
                if (i != dataSmpSDirNum) {
                    sdir[j].refCount = 0xFFFF;
                } else {
                    sdir[j].refCount = 0;
                }
            }

            dataSmpSDirs[dataSmpSDirNum].data = sdir;
            dataSmpSDirs[dataSmpSDirNum].numSmp = n;
            dataSmpSDirs[dataSmpSDirNum].base = smp_data;
            dataSmpSDirNum++;
            hwEnableIrq();
            return 1;
        } else {
            return 0;
        }
    }

    return 1;
}

s32 dataRemoveSDir(SDIR_DATA* sdir) {
    s32 i;
    s32 j;
    s32 k;
    SDIR_DATA* s;

    for (i = 0; i < dataSmpSDirNum && dataSmpSDirs[i].data != sdir; ++i) {}

    if (i != dataSmpSDirNum) {
        hwDisableIrq();
        for (s = sdir; s->id != 0xFFFF; ++s) {
            if (s->refCount != 0xFFFF) {
                for (j = 0; j < dataSmpSDirNum; ++j) {
                    if (dataSmpSDirs[j].data != sdir) {
                        for (k = 0; k < dataSmpSDirs[j].numSmp; ++k) {
                            if (s->id == dataSmpSDirs[j].data[k].id && dataSmpSDirs[j].data[k].refCount == 0xFFFF) {
                                dataSmpSDirs[j].data[k].refCount = 0;
                                break;
                            }
                        }
                        if (k == dataSmpSDirs[j].numSmp) continue;
                        break;
                    }
                }
            }
        }

        for (s = sdir; s->id != 0xFFFF; ++s) {
            s->refCount = 0;
        }

        for (j = i + 1; j < dataSmpSDirNum; ++j) {
            dataSmpSDirs[j - 1] = dataSmpSDirs[j];
        }
        dataSmpSDirNum--;
        hwEnableIrq();
        return 1;
    }
    return 0;
}

s32 dataAddSampleReference(u16 sid) {
    u32 i;
    SDIR_DATA* data;
    SDIR_DATA* sdir;
    void* header;

    sdir = NULL;
    for (i = 0; i < dataSmpSDirNum; ++i) {
        for (data = dataSmpSDirs[i].data; data->id != 0xFFFF; ++data) {
            if (data->id == sid && data->refCount != 0xFFFF) {
                sdir = data;
                goto done;
            }
        }
    }
done:
    MUSY_ASSERT_MSG(sdir != NULL, "Sample ID to be inserted could not be found in any sample directory.m");
    if (sdir->refCount == 0) {
        sdir->addr = (void*)((u32)dataSmpSDirs[i].base + sdir->offset);
        header = &sdir->header;
        hwSaveSample(&header, &sdir->addr);
    }
    ++sdir->refCount;
    return 1;
}

s32 dataRemoveSampleReference(u16 sid) {
    u32 i;
    u8 found;
    u8 inUse;
    SDIR_DATA* sdir;

    found = 0;
    for (i = 0; i < dataSmpSDirNum; ++i) {
        inUse = 0;
        for (sdir = dataSmpSDirs[i].data; sdir->id != 0xFFFF; ++sdir) {
            if (sdir->id == sid) {
                if (sdir->refCount != 0xFFFF) {
                    --sdir->refCount;
                    if (sdir->refCount == 0) {
                        hwRemoveSample(&sdir->header, sdir->addr);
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
                dataRemoveSDir(dataSmpSDirs[i].data);
            }
            return 1;
        }
    }
    return 0;
}

s32 dataInsertFX(u16 gid, FX_TAB* fx, u16 fxNum) {
    s32 i;

    for (i = 0; i < dataFXGroupNum && gid != dataFXGroups[i].gid; ++i) {}

    if (i == dataFXGroupNum) {
        if (dataFXGroupNum < 128) {
            hwDisableIrq();
            dataFXGroups[dataFXGroupNum].gid = gid;
            dataFXGroups[dataFXGroupNum].fxNum = fxNum;
            dataFXGroups[dataFXGroupNum].fxTab = fx;

            for (i = 0; i < fxNum; ++i, ++fx) {
                fx->vGroup = 31;
            }

            dataFXGroupNum++;
            hwEnableIrq();
            return 1;
        }
    }
    return 0;
}

s32 dataRemoveFX(u16 gid) {
    s32 i;
    s32 j;

    for (i = 0; i < dataFXGroupNum && gid != dataFXGroups[i].gid; ++i) {}

    if (i != dataFXGroupNum) {
        hwDisableIrq();
        for (j = i + 1; j < dataFXGroupNum; ++j) {
            dataFXGroups[j - 1] = dataFXGroups[j];
        }
        dataFXGroupNum--;
        hwEnableIrq();
        return 1;
    }
    return 0;
}

s32 dataInsertMacro(u16 mid, void* macroaddr) {
    s32 main;
    s32 pos;
    s32 base;
    s32 i;

    hwDisableIrq();
    main = mid >> 6;

    if (dataMacMainTab[main].num == 0) {
        pos = base = dataMacMainTab[main].subTabIndex = dataMacTotal;
    } else {
        base = dataMacMainTab[main].subTabIndex;
        for (i = 0; i < dataMacMainTab[main].num && DataMacSubTab[base + i].id < mid; ++i) {}

        if (i < dataMacMainTab[main].num) {
            pos = base + i;
            if (mid == DataMacSubTab[pos].id) {
                DataMacSubTab[pos].refCount++;
                hwEnableIrq();
                return 0;
            }
        } else {
            pos = base + i;
        }
    }

    if (dataMacTotal < 0x800) {
        for (i = 0; i < 512; ++i) {
            if (dataMacMainTab[i].subTabIndex > base) dataMacMainTab[i].subTabIndex++;
        }

        i = dataMacTotal - 1;
        for (; i >= pos; --i) DataMacSubTab[i + 1] = DataMacSubTab[i];

        DataMacSubTab[pos].id = mid;
        DataMacSubTab[pos].data = macroaddr;
        DataMacSubTab[pos].refCount = 1;
        dataMacMainTab[main].num++;
        dataMacTotal++;
        hwEnableIrq();
        return 1;
    }
    hwEnableIrq();
    return 0;
}

s32 dataRemoveMacro(u16 mid) {
    s32 main;
    s32 base;
    s32 i;

    hwDisableIrq();
    main = (mid >> 6) & 0x3FF;

    if (dataMacMainTab[main].num != 0) {
        base = dataMacMainTab[main].subTabIndex;
        for (i = 0; i < dataMacMainTab[main].num && mid != DataMacSubTab[base + i].id; ++i) {}

        if (i < dataMacMainTab[main].num) {
            if (--DataMacSubTab[base + i].refCount == 0) {
                for (i = base + i + 1; i < dataMacTotal; ++i) {
                    DataMacSubTab[i - 1] = DataMacSubTab[i];
                }

                for (i = 0; i < 512; ++i) {
                    if (dataMacMainTab[i].subTabIndex > base) --dataMacMainTab[i].subTabIndex;
                }

                --dataMacMainTab[main].num;
                --dataMacTotal;
            }
        }
    }

    hwEnableIrq();
    return 0;
}

static s32 maccmp(void* a, void* b) {
    return ((DATA_TAB*)a)->id - ((DATA_TAB*)b)->id;
}

void* dataGetMacro(u16 mid) {
    static s32 base;
    static s32 main;
    static DATA_TAB key;
    static DATA_TAB* result;

    main = (mid >> 6) & 0x3FFF;

    if (dataMacMainTab[main].num != 0) {
        base = dataMacMainTab[main].subTabIndex;
        key.id = mid;
        if ((result = (DATA_TAB*)sndBSearch(&key, &DataMacSubTab[base], dataMacMainTab[main].num, sizeof(DATA_TAB), maccmp)) != NULL) {
            return result->data;
        }
    }

    return NULL;
}

static s32 smpcmp(void* a, void* b) {
    return ((SDIR_DATA*)a)->id - ((SDIR_DATA*)b)->id;
}

u32 dataGetSample(u16 sid, SAMPLE_INFO* newsmp) {
    static SDIR_DATA key;
    static SDIR_DATA* result;
    static SDIR_HEADER* sheader;
    s32 i;

    key.id = sid;
    for (i = 0; i < dataSmpSDirNum; i++) {
        if ((result = (SDIR_DATA*)sndBSearch(&key, dataSmpSDirs[i].data, dataSmpSDirs[i].numSmp, sizeof(SDIR_DATA), smpcmp)) != NULL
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
                newsmp->extraData = (void*)(result->header.extraData + (u32)dataSmpSDirs[i].data);
            }
            return 0;
        }
    }
    return -1;
}

static s32 curvecmp(void* a, void* b) {
    return ((DATA_TAB*)a)->id - ((DATA_TAB*)b)->id;
}

void* dataGetCurve(u16 cid) {
    static DATA_TAB key;
    static DATA_TAB* result;

    key.id = cid;
    if ((result = (DATA_TAB*)sndBSearch(&key, dataCurveTab, dataCurveNum, sizeof(DATA_TAB), curvecmp)) != NULL) {
        return result->data;
    }
    return NULL;
}

void* dataGetKeymap(u16 cid) {
    static DATA_TAB key;
    static DATA_TAB* result;

    key.id = cid;
    if ((result = (DATA_TAB*)sndBSearch(&key, dataKeymapTab, dataKeymapNum, sizeof(DATA_TAB), curvecmp)) != NULL) {
        return result->data;
    }
    return NULL;
}

static s32 layercmp(void* a, void* b) {
    return ((LAYER_TAB*)a)->id - ((LAYER_TAB*)b)->id;
}

void* dataGetLayer(u16 cid, u16* n) {
    static LAYER_TAB key;
    static LAYER_TAB* result;

    key.id = cid;
    if ((result = (LAYER_TAB*)sndBSearch(&key, dataLayerTab, dataLayerNum, sizeof(LAYER_TAB), layercmp)) != NULL) {
        *n = result->num;
        return result->data;
    }
    return NULL;
}

static s32 fxcmp(void* a, void* b) {
    return ((FX_TAB*)a)->id - ((FX_TAB*)b)->id;
}

FX_TAB* dataGetFX(u16 fid) {
    static FX_TAB key;
    FX_TAB* result;
    s32 i;

    key.id = fid;
    for (i = 0; i < dataFXGroupNum; i++) {
        result = (FX_TAB*)sndBSearch(&key, dataFXGroups[i].fxTab, dataFXGroups[i].fxNum, sizeof(FX_TAB), fxcmp);
        if (result != NULL) {
            return result;
        }
    }
    return NULL;
}

void dataInit(u32 smpBase, u32 smpLength) {
    s32 i;

    dataSmpSDirNum = 0;
    dataCurveNum = 0;
    dataKeymapNum = 0;
    dataLayerNum = 0;
    dataFXGroupNum = 0;
    dataMacTotal = 0;
    for (i = 0; i < 512; i++) {
        dataMacMainTab[i].num = 0;
        dataMacMainTab[i].subTabIndex = 0;
    }
    hwInitSampleMem(smpBase, smpLength);
}

void dataExit(void) {
    hwExitSampleMem();
}

#ifdef __cplusplus
}
#endif
