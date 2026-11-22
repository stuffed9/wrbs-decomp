#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

// Voice IDs, voice priorities and voice allocation.
// Follows the AxioDL MusyX synthvoice.c (via refs/pkmn-colosseum), but this version is older:
// voiceAllocate skips blocked voices before it compares the allocation ID and checks the priority of a voice from the free list too,
// voiceBlock doesn't set the allocation ID, and voices are stopped with HwRelease instead of hwBreak.

typedef struct SYNTH_VOICELIST {
    u8 prev;
    u8 next;
    u16 user;
} SYNTH_VOICELIST;

typedef struct SYNTH_ROOTLIST {
    u16 next;
    u16 prev;
} SYNTH_ROOTLIST;

static VID_LIST VidList[128];
static u8 Synth_last_started[8][16];
static u8 Synth_last_fxstarted[64];
static SYNTH_VOICELIST VoicePrioSortVoices[64];
static u8 VoicePrioSortVoicesRoot[256];
static SYNTH_ROOTLIST VoicePrioSortRootList[256];
static SYNTH_VOICELIST VoiceList[64];
static u32 VidCurrentId;
static VID_LIST* VidRoot;
static VID_LIST* VidFree;
static u16 VoicePrioSortRootListRoot;
static u8 VoiceMusicRunning;
static u8 VoiceFxRunning;
static u8 VoiceListInsert;
static u8 VoiceListRoot;

void VidInit(void) {
    int i;
    VID_LIST* lvl;

    VidCurrentId = 0;
    VidRoot = NULL;
    VidFree = VidList;
    for (lvl = NULL, i = 0; i < 128; lvl = &VidList[i], ++i) {
        VidList[i].prev = lvl;
        if (lvl != NULL) {
            lvl->next = &VidList[i];
        }
    }
    lvl->next = NULL;
}

VID_LIST* Get_vidlist(u32 vid) {
    VID_LIST* vl = VidRoot;

    while (vl != NULL) {
        if (vl->vid == vid) {
            return vl;
        }
        if (vl->vid > vid) {
            break;
        }
        vl = vl->next;
    }

    return NULL;
}

static u32 get_newvid(void) {
    u32 vid;

    do {
        vid = VidCurrentId++;
    } while (vid == 0xFFFFFFFF);

    return vid;
}

static void vidRemove(VID_LIST** vidList) {
    if ((*vidList)->prev != NULL) {
        (*vidList)->prev->next = (*vidList)->next;
    } else {
        VidRoot = (*vidList)->next;
    }

    if ((*vidList)->next != NULL) {
        (*vidList)->next->prev = (*vidList)->prev;
    }

    (*vidList)->next = VidFree;

    if (VidFree != NULL) {
        VidFree->prev = *vidList;
    }

    (*vidList)->prev = NULL;
    VidFree = *vidList;
    *vidList = NULL;
}

void VidRemoveVoiceReferences(SYNTH_VOICE* svoice) {
    if (svoice->id == 0xFFFFFFFF) {
        return;
    }

    VoiceResetLastStarted(svoice);
    if (svoice->parent != 0xFFFFFFFF) {
        SynthVoice[svoice->parent & 0xFF].child = svoice->child;
        if (svoice->child != 0xFFFFFFFF) {
            SynthVoice[svoice->child & 0xFF].parent = svoice->parent;
        }

        vidRemove(&svoice->vidList);
    } else if (svoice->child != 0xFFFFFFFF) {
        svoice->vidList->root = svoice->child;
        SynthVoice[svoice->child & 0xFF].parent = 0xFFFFFFFF;
        SynthVoice[svoice->child & 0xFF].vidMasterList = svoice->vidMasterList;
        if (svoice->vidList != svoice->vidMasterList) {
            vidRemove(&svoice->vidList);
        }

        svoice->vidMasterList = svoice->vidList = NULL;
    } else if (svoice->vidList != svoice->vidMasterList) {
        vidRemove(&svoice->vidList);
        vidRemove(&svoice->vidMasterList);
    } else {
        vidRemove(&svoice->vidList);
        svoice->vidMasterList = NULL;
    }
}

u32 VidMakeRoot(SYNTH_VOICE* svoice) {
    svoice->vidMasterList = svoice->vidList;
    return svoice->vidList->vid;
}

u32 VidMakeNew(SYNTH_VOICE* svoice, u32 isMaster) {
    u32 vid;
    VID_LIST* nvl;
    VID_LIST* lvl;
    VID_LIST* vl;

    vid = get_newvid();
    lvl = NULL;
    nvl = VidRoot;

    while (nvl != NULL) {
        if (nvl->vid > vid) {
            break;
        }

        if (nvl->vid == vid) {
            vid = get_newvid();
        }
        lvl = nvl;
        nvl = nvl->next;
    }

    if ((vl = VidFree) == NULL) {
        return 0xFFFFFFFF;
    }

    if ((VidFree = VidFree->next) != NULL) {
        VidFree->prev = NULL;
    }

    if (lvl == NULL) {
        VidRoot = vl;
    } else {
        lvl->next = vl;
    }

    vl->prev = lvl;
    vl->next = nvl;

    if (nvl != NULL) {
        nvl->prev = vl;
    }

    vl->vid = vid;
    vl->root = svoice->id;
    svoice->vidMasterList = isMaster ? vl : NULL;
    svoice->vidList = vl;

    return isMaster ? vid : svoice->id;
}

u32 VidGetInternalId(u32 vid) {
    VID_LIST* vl;

    if (vid != 0xFFFFFFFF) {
        if ((vl = Get_vidlist(vid)) != NULL) {
            return vl->root;
        }
    }

    return 0xFFFFFFFF;
}

static void voiceInitPrioSort(void) {
    u32 i;

    for (i = 0; i < SynthInfo.voiceNum; ++i) {
        VoicePrioSortVoices[i].user = 0;
    }

    for (i = 0; i < 256; ++i) {
        VoicePrioSortVoicesRoot[i] = 0xFF;
    }

    VoicePrioSortRootListRoot = 0xFFFF;
}

void VoiceRemovePriority(SYNTH_VOICE* svoice) {
    SYNTH_VOICELIST* vps;
    SYNTH_ROOTLIST* rps;

    vps = &VoicePrioSortVoices[svoice->id & 0xFF];
    if (vps->user != 1) {
        return;
    }

    if (vps->prev != 0xFF) {
        VoicePrioSortVoices[vps->prev].next = vps->next;
    } else {
        VoicePrioSortVoicesRoot[svoice->prio] = vps->next;
    }

    if (vps->next != 0xFF) {
        VoicePrioSortVoices[vps->next].prev = vps->prev;
    } else if (vps->prev == 0xFF) {
        rps = &VoicePrioSortRootList[svoice->prio];

        if (rps->prev != 0xFFFF) {
            VoicePrioSortRootList[rps->prev].next = rps->next;
        } else {
            VoicePrioSortRootListRoot = rps->next;
        }

        if (rps->next != 0xFFFF) {
            VoicePrioSortRootList[rps->next].prev = rps->prev;
        }
    }

    vps->user = 0;
}

void VoiceSetPriority(SYNTH_VOICE* svoice, u8 prio) {
    SYNTH_VOICELIST* vps;
    u16 i;
    u8 v;
    u16 li;

    v = (u8)svoice->id;
    vps = &VoicePrioSortVoices[v];
    if (vps->user == 1) {
        if (svoice->prio == prio) {
            return;
        }

        VoiceRemovePriority(svoice);
    }

    vps->user = 1;
    vps->prev = 0xFF;
    if ((vps->next = VoicePrioSortVoicesRoot[prio]) != 0xFF) {
        VoicePrioSortVoices[VoicePrioSortVoicesRoot[prio]].prev = v;
    } else if (VoicePrioSortRootListRoot != 0xFFFF) {
        if (prio >= VoicePrioSortRootListRoot) {
            for (i = VoicePrioSortRootListRoot; i != 0xFFFF; i = VoicePrioSortRootList[i].next) {
                if ((u16)i > prio) {
                    break;
                }
                li = i;
            }

            VoicePrioSortRootList[li].next = (u16)prio;
            VoicePrioSortRootList[prio].prev = li;
            VoicePrioSortRootList[prio].next = i;
            if (i != 0xFFFF) {
                VoicePrioSortRootList[i].prev = prio;
            }
        } else {
            VoicePrioSortRootList[prio].next = VoicePrioSortRootListRoot;
            VoicePrioSortRootList[prio].prev = 0xFFFF;
            VoicePrioSortRootList[VoicePrioSortRootListRoot].prev = prio;
            VoicePrioSortRootListRoot = prio;
        }
    } else {
        VoicePrioSortRootList[prio].next = 0xFFFF;
        VoicePrioSortRootList[prio].prev = 0xFFFF;
        VoicePrioSortRootListRoot = prio;
    }

    VoicePrioSortVoicesRoot[prio] = v;
    svoice->prio = prio;
    HwSetPriority(svoice->id & 0xFF, ((u32)prio << 24) | (svoice->age >> 15));
}

u32 VoiceAllocate(u8 priority, u8 maxVoices, u16 allocId, u8 fxFlag) {
    s32 i;
    s32 num;
    s32 voice;
    u16 p;
    u32 type_alloc;
    SYNTH_VOICELIST* sfv;

    if (!SynthIdleWaitActive) {
        if (fxFlag) {
            type_alloc = (VoiceFxRunning >= SynthInfo.maxSFX && SynthInfo.voiceNum > SynthInfo.maxSFX);

            if (SynthInfo.maxSFX <= maxVoices) {
                goto _skip_alloc;
            }

            goto _do_alloc;
        } else {
            type_alloc = (VoiceMusicRunning >= SynthInfo.maxMusic && SynthInfo.voiceNum > SynthInfo.maxMusic);

            if (SynthInfo.maxMusic <= maxVoices) {
                goto _skip_alloc;
            }

        _do_alloc:
            num = 0;
            voice = -1;

            p = VoicePrioSortRootListRoot;
            while (p != 0xFFFF && priority >= p && voice == -1) {
                for (i = VoicePrioSortVoicesRoot[p]; i != 0xFF; i = VoicePrioSortVoices[i].next) {
                    if (SynthVoice[i].block)
                        continue;
                    if (allocId != SynthVoice[i].allocId)
                        continue;
                    ++num;

                    if (!type_alloc || fxFlag == SynthVoice[i].fxFlag) {
                        if ((SynthVoice[i].cFlags & 2))
                            continue;
                        if (voice != -1) {
                            if (SynthVoice[i].age < SynthVoice[voice].age)
                                voice = i;
                        } else
                            voice = i;
                    }
                }

                p = VoicePrioSortRootList[p].next;
            }
        }

        if (num < maxVoices) {
            while (p != 0xFFFF && num < maxVoices) {
                i = VoicePrioSortVoicesRoot[p];
                while (i != 0xFF) {
                    if (!SynthVoice[i].block && allocId == SynthVoice[i].allocId) {
                        num++;
                    }

                    i = VoicePrioSortVoices[i].next;
                }

                p = VoicePrioSortRootList[p].next;
            }

            if (num < maxVoices) {
            _skip_alloc:
                voice = -1;
                if (VoiceListRoot != 0xFF && type_alloc == 0) {
                    voice = VoiceListRoot;
                } else {
                    if (priority < VoicePrioSortRootListRoot) {
                        return -1;
                    }
                    p = VoicePrioSortRootListRoot;

                    while (p != 0xFFFF && priority >= p && voice == -1) {
                        for (i = VoicePrioSortVoicesRoot[p]; i != 0xFF; i = VoicePrioSortVoices[i].next) {
                            if (SynthVoice[i].block != 0)
                                continue;

                            if (!type_alloc || fxFlag == SynthVoice[i].fxFlag) {
                                if ((SynthVoice[i].cFlags & 2))
                                    continue;
                                if (voice != -1) {
                                    if (SynthVoice[voice].age > SynthVoice[i].age)
                                        voice = i;
                                } else
                                    voice = i;
                            }
                        }
                        p = VoicePrioSortRootList[p].next;
                    }

                    if (voice == -1) {
                        return 0xFFFFFFFF;
                    }
                }

                if (SynthVoice[voice].prio > priority) {
                    goto _fail;
                }
            }
        }

    _update:
        if (voice == -1) {
            goto _fail;
        }

        if (VoiceList[voice].user == 1) {
            sfv = VoiceList + voice;
            i = sfv->prev;

            if (i != 0xFF) {
                VoiceList[i].next = sfv->next;
            } else {
                VoiceListRoot = sfv->next;
            }

            i = sfv->next;
            if (i != 0xFF) {
                VoiceList[i].prev = sfv->prev;
            }

            if (voice == VoiceListInsert) {
                VoiceListInsert = sfv->prev;
            }

            sfv->user = 0;
        } else if (SynthVoice[voice].fxFlag) {
            VoiceFxRunning--;
        } else {
            VoiceMusicRunning--;
        }
        if (fxFlag != FALSE) {
            ++VoiceFxRunning;
        } else {
            ++VoiceMusicRunning;
        }
        return voice;
    }

_fail:
    return -1;
}

void VoiceFree(SYNTH_VOICE* svoice) {
    u32 i;
    SYNTH_VOICELIST* sfv;

    MUSY_ASSERT(svoice->id != 0xFFFFFFFF);
    MacMakeInactive(svoice, 2);
    VoiceRemovePriority(svoice);
    svoice->addr = NULL;
    svoice->prio = 0;
    sfv = &VoiceList[(i = svoice->id & 0xFF)];
    if (sfv->user == 0) {
        sfv->user = 1;
        if (VoiceListRoot != 0xFF) {
            sfv->next = 0xFF;
            sfv->prev = VoiceListInsert;
            VoiceList[VoiceListInsert].next = i;
        } else {
            sfv->next = 0xFF;
            sfv->prev = 0xFF;
            VoiceListRoot = i;
        }

        VoiceListInsert = i;
        if (svoice->fxFlag != 0) {
            --VoiceFxRunning;
        } else {
            --VoiceMusicRunning;
        }
    }

    svoice->id = 0xFFFFFFFF;
}

static void voiceInitFreeList(void) {
    u32 i;

    for (i = 0; i < SynthInfo.voiceNum; ++i) {
        VoiceList[i].prev = i - 1;
        VoiceList[i].next = i + 1;
        VoiceList[i].user = 1;
    }

    VoiceList[0].prev = 0xFF;
    VoiceList[SynthInfo.voiceNum - 1].next = 0xFF;
    VoiceListRoot = 0;
    VoiceListInsert = SynthInfo.voiceNum - 1;
}

void SynthInitAllocationAids(void) {
    voiceInitFreeList();
    voiceInitPrioSort();
    VoiceFxRunning = 0;
    VoiceMusicRunning = 0;
}

u32 VoiceBlock(u8 prio) {
    u32 voice;

    if ((voice = VoiceAllocate(prio, 0xFF, 0xFFFF, 1)) != 0xFFFFFFFF) {
        SynthVoice[voice].block = 1;
        SynthVoice[voice].fxFlag = 1;
        VidRemoveVoiceReferences(&SynthVoice[voice]);
        SynthVoice[voice].id = voice | 0xFFFFFF00;

        if (HwIsActive(voice)) {
            HwBreak(voice);
        }

        MacMakeInactive(&SynthVoice[voice], 2);
        SynthVoice[voice].addr = NULL;
        VoiceSetPriority(&SynthVoice[voice], prio);
    }

    return voice;
}

void VoiceUnblock(u32 voice) {
    if (voice == 0xFFFFFFFF) {
        return;
    }

    if (HwIsActive(voice)) {
        HwBreak(voice);
    }

    SynthVoice[voice].id = voice;
    VoiceFree(&SynthVoice[voice]);
    SynthVoice[voice].block = 0;
}

void VoiceKill(u32 vi) {
    SYNTH_VOICE* sv = &SynthVoice[vi];

    if (sv->addr != NULL) {
        VidRemoveVoiceReferences(sv);
        sv->cFlags &= ~3;
        sv->age = 0;
        VoiceFree(sv);
    }

    if (sv->block != 0) {
        StreamKill(vi);
    }

    HwRelease(vi);
}

s32 VoiceKillSound(u32 voiceid) {
    s32 ret = -1;
    u32 next_voiceid;
    u32 i;

    if (SndActive != FALSE) {
        for (voiceid = VidGetInternalId(voiceid); voiceid != 0xFFFFFFFF; voiceid = next_voiceid) {
            i = voiceid & 0xFF;
            next_voiceid = SynthVoice[i].child;
            if (voiceid == SynthVoice[i].id) {
                VoiceKill(i);
                ret = 0;
            }
        }
    }

    return ret;
}

void SynthKillAllVoices(u8 musiconly) {
    u32 i;

    for (i = 0; i < SynthInfo.voiceNum; ++i) {
        if (SynthVoice[i].addr != NULL) {
            if (musiconly == FALSE || (musiconly != FALSE && SynthVoice[i].fxFlag == FALSE)) {
                VoiceKill(i);
            }
        } else {
            VoiceKill(i);
        }
    }
}

void SynthKillVoicesByMacroReferences(u16* ref) {
    u32 i;

    while (*ref != 0xFFFF) {
        for (i = 0; i < SynthInfo.voiceNum; ++i) {
            if (SynthVoice[i].addr != NULL) {
                if (*ref == SynthVoice[i].macroId) {
                    VoiceKill(i);
                }
            } else {
                VoiceKill(i);
            }
        }
        ++ref;
    }
}

u32 VoiceIsLastStarted(SYNTH_VOICE* svoice) {
    u32 i;

    if (svoice->id != 0xFFFFFFFF && svoice->midi != 0xFF) {
        i = svoice->id & 0xFF;
        if (svoice->midiSet == 0xFF) {
            if (Synth_last_fxstarted[i] == i) {
                return TRUE;
            }
        } else if (Synth_last_started[svoice->midiSet][svoice->midi] == i) {
            return TRUE;
        }
    }

    return FALSE;
}

void VoiceSetLastStarted(SYNTH_VOICE* svoice) {
    u32 i;

    if (svoice->id != 0xFFFFFFFF && svoice->midi != 0xFF) {
        i = svoice->id & 0xFF;
        if (svoice->midiSet == 0xFF) {
            Synth_last_fxstarted[i] = i;
        } else {
            Synth_last_started[svoice->midiSet][svoice->midi] = i;
        }
    }
}

void VoiceResetLastStarted(SYNTH_VOICE* svoice) {
    u32 i;

    if ((svoice->id != 0xFFFFFFFF) && (svoice->midi != 0xFF)) {
        i = svoice->id & 0xFF;
        if (svoice->midiSet == 0xFF) {
            if (Synth_last_fxstarted[i] == i) {
                Synth_last_fxstarted[i] = 0xFF;
            }
        } else if (i == Synth_last_started[svoice->midiSet][svoice->midi]) {
            Synth_last_started[svoice->midiSet][svoice->midi] = 0xFF;
        }
    }
}

void VoiceInitLastStarted(void) {
    u32 i;
    u32 j;

    for (i = 0; i < 8; ++i) {
        for (j = 0; j < 16; ++j) {
            Synth_last_started[i][j] = 0xFF;
        }
    }

    for (j = 0; j < 64; ++j) {
        Synth_last_fxstarted[j] = 0xFF;
    }
}

#ifdef __cplusplus
}
#endif
