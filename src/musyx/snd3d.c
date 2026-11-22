#include <musyx_internal.h>

#ifdef __cplusplus
extern "C" {
#endif

// 3D emitters, listeners, rooms and doors.
// Follows the AxioDL MusyX snd3d.c (via refs/pkmn-colosseum), but this version is older, like the SDK 1.5 header:
// the listener has no volPosOff, the emitter no maxVoices, a start group has no numRunning,
// there are 32 start groups instead of 64, and S3dInit takes no flags.
// The game doesn't use the 3D API (sndAddEmitter, sndAddListener, the rooms and doors...), so the linker stripped it.

// The MSL sqrtf of MusyX's library build, as in snd_math.c.
static inline f32 sqrtf(f32 x) {
    volatile f32 y;

    if (x > 0.0f) {
        f64 guess = __frsqrte((f64)x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        y = (f32)(x * guess);
        return y;
    }
    return x;
}

static u8 S3dCallCnt;
static SND_EMITTER* S3dEmitterRoot;
static SND_LISTENER* S3dListenerRoot;
static SND_ROOM* S3dRoomRoot;
static SND_DOOR* S3dDoorRoot;
static u32 Snd_used_studios;
static u8 Snd_base_studio;
static u8 Snd_max_studios;

static void UpdateRoomDistances(void) {
    SND_ROOM* r;
    SND_LISTENER* li;
    f32 distance;
    u32 n;
    SND_FVECTOR d;

    for (n = 0, li = S3dListenerRoot; li != NULL; li = li->next, ++n)
        ;

    if (n != 0) {
        for (r = S3dRoomRoot; r != NULL; r = r->next) {
            if (r->studio != 0xFF) {
                distance = 0.0f;
                for (li = S3dListenerRoot; li != NULL; li = li->next) {
                    d.x = r->pos.x - li->pos.x;
                    d.y = r->pos.y - li->pos.y;
                    d.z = r->pos.z - li->pos.z;
                    distance += d.x * d.x + d.y * d.y + d.z * d.z;
                }

                r->distance = distance / n;
            }
        }
    }
}

static void CheckRoomStatus(void) {
    SND_LISTENER* li;
    SND_EMITTER* em;
    SND_ROOM* r;
    SND_ROOM* max_room;
    SND_ROOM* room;
    SND_FVECTOR d;
    f32 distance;
    f32 maxDis;
    u32 li_num;
    u32 i;
    u32 mask;
    u8 has_listener;

    UpdateRoomDistances();

    for (li_num = 0, li = S3dListenerRoot; li != NULL; li = li->next, ++li_num)
        ;

    if (li_num != 0) {
        for (room = S3dRoomRoot; room != NULL; room = room->next) {
            if (room->studio == 0xFF) {
                distance = 0.0f;
                for (li = S3dListenerRoot; li != NULL; li = li->next) {
                    d.x = room->pos.x - li->pos.x;
                    d.y = room->pos.y - li->pos.y;
                    d.z = room->pos.z - li->pos.z;
                    distance += d.x * d.x + d.y * d.y + d.z * d.z;
                }

                distance = distance / li_num;

                has_listener = FALSE;
                for (li = S3dListenerRoot; li != NULL; li = li->next) {
                    if (li->room == room) {
                        has_listener = TRUE;
                        break;
                    }
                }

                mask = ~(-1 << Snd_max_studios);

                if (mask != (Snd_used_studios & mask)) {
                    for (i = 0; i < Snd_max_studios; ++i) {
                        if (!(Snd_used_studios & (1 << i))) {
                            break;
                        }
                    }

                    Snd_used_studios |= (1 << i);
                    room->studio = i + Snd_base_studio;
                } else {
                    maxDis = -1.0f;

                    for (r = S3dRoomRoot; r != NULL; r = r->next) {
                        if (r->studio != 0xFF && maxDis < r->distance) {
                            maxDis = r->distance;
                            max_room = r;
                        }
                    }

                    if (has_listener || maxDis > distance) {
                        for (em = S3dEmitterRoot; em != NULL; em = em->next) {
                            if (em->room == max_room) {
                                SynthSendKeyOff(em->vid);
                                em->flags |= 0x80000;
                                em->vid = -1;
                            }
                        }

                        if (max_room->deActivateReverb != NULL) {
                            max_room->deActivateReverb(max_room->studio);
                        }

                        SynthDeactivateStudio(max_room->studio);
                        room->studio = max_room->studio;
                        max_room->studio = 0xFF;
                        max_room->flags = 0;
                    } else {
                        continue;
                    }
                }

                room->distance = distance;
                room->curMVol = has_listener ? 0x7F0000 : 0;

                if (room->curMVol * (1.0f / 0x7F0000) >= 0.5) {
                    SynthActivateStudio(room->studio, TRUE, 0);
                } else {
                    SynthActivateStudio(room->studio, FALSE, 0);
                }

                if (room->activateReverb != NULL) {
                    room->activateReverb(room->studio, room->user);
                }
            } else {
                if (room->flags & 0x80000000) {
                    room->curMVol += 0x40000;
                    if (room->curMVol >= 0x7F0000) {
                        room->curMVol = 0x7F0000;
                        room->flags &= ~0x80000000;
                    }

                    if (room->curMVol * (1.0f / 0x7F0000) >= 0.5) {
                        SynthActivateStudio(room->studio, TRUE, 0);
                    } else {
                        SynthActivateStudio(room->studio, FALSE, 0);
                    }
                }

                if (room->flags & 0x40000000) {
                    room->curMVol -= 0x40000;
                    // >= 0 where <= 0 was probably meant, as in refs/pkmn-colosseum.
                    if ((s32)room->curMVol >= 0) {
                        room->curMVol = 0;
                        room->flags &= ~0x40000000;
                    }

                    if (room->curMVol * (1.0f / 0x7F0000) >= 0.5) {
                        SynthActivateStudio(room->studio, TRUE, 0);
                    } else {
                        SynthActivateStudio(room->studio, FALSE, 0);
                    }
                }
            }
        }
    }
}

static void CalcDoorParameters(SND_DOOR* door) {
    f32 f;
    f32 v;

    v = door->open;
    f = (1.0f - door->open) * door->dampen;
    door->input.volA = door->fxVol * v;
    door->input.volB = 0;
    door->input.vol = v * 127.0f;
}

static void CheckDoorStatus(void) {
    SND_DOOR* door;

    for (door = S3dDoorRoot; door != NULL; door = door->next) {
        if (!(door->flags & 0x80000000)) {
            if (door->a->studio != 0xFF && door->b->studio != 0xFF) {
                CalcDoorParameters(door);
                if (door->flags & SND_DOOR_B2A) {
                    door->input.srcStudio = door->b->studio;
                    SynthAddStudioInput(door->a->studio, &door->input);
                } else {
                    door->input.srcStudio = door->a->studio;
                    SynthAddStudioInput(door->b->studio, &door->input);
                }

                door->flags |= 0x80000000;
            }
        } else if (door->a->studio == 0xFF || door->b->studio == 0xFF) {
            if ((door->a->studio != 0xFF && door->a->studio == door->destStudio) ||
                (door->b->studio != 0xFF && door->b->studio == door->destStudio)) {
                SynthRemoveStudioInput(door->destStudio, &door->input);
            }

            door->flags &= ~0x80000000;
        } else {
            CalcDoorParameters(door);
        }
    }
}

typedef struct START_LIST {
    struct START_LIST* next;
    f32 vol;
    f32 xPan;
    f32 yPan;
    f32 zPan;
    f32 pitch;
    SND_EMITTER* em;
} START_LIST;

typedef struct RUN_LIST {
    struct RUN_LIST* next;
    f32 vol;
    SND_EMITTER* em;
} RUN_LIST;

typedef struct START_GROUP {
    u32 id;
    START_LIST* list;
    RUN_LIST* running;
} START_GROUP;

// fabricated: an unknown 0x50-byte object comes before StartGroup in .bss, maybe from a stripped function.
static u8 Unknown_80684CD8[0x50];
static START_GROUP StartGroup[32];
static u8 StartGroupNum;
static START_LIST StartListNum[32];
static u8 StartListNumnum;
static RUN_LIST RunList[32];
static u8 RunListNum;

// TODO: AddEmitter's static local in AxioDL, but AddEmitter was stripped, so this is a placeholder for it.
static SND_EMITTER tmp_em;

static void CalcEmitter(SND_EMITTER* em, f32* vol, f32* doppler, f32* xPan, f32* yPan, f32* zPan) {
    SND_LISTENER* li;
    SND_FVECTOR d;
    SND_FVECTOR v;
    SND_FVECTOR p;
    f32 relspeed;
    f32 distance;
    f32 new_distance;
    f32 ft;
    f32 vd;
    SND_FVECTOR pan;
    u32 n;

    ft = 1.0f / 60;
    *vol = 0.0f;
    *doppler = 1.0f;

    pan.x = pan.y = pan.z = 0.0f;

    for (n = 0, li = S3dListenerRoot; li != NULL; li = li->next, ++n) {
        d.x = em->pos.x - li->pos.x;
        d.y = em->pos.y - li->pos.y;
        d.z = em->pos.z - li->pos.z;

        distance = sqrtf(d.x * d.x + d.y * d.y + d.z * d.z);

        if (em->maxDis >= distance) {
            vd = distance / em->maxDis;

            if (em->volPush >= 0.0f) {
                *vol += li->vol * (em->minVol + (em->maxVol - em->minVol) *
                                                    (1.0f - ((1.0f - em->volPush) * vd + em->volPush * vd * vd)));
            } else {
                *vol += li->vol * (em->minVol + (em->maxVol - em->minVol) *
                                                    (1.0f - ((em->volPush + 1.0f) * vd -
                                                             em->volPush * (1.0f - (1.0f - vd) * (1.0f - vd)))));
            }

            if (em->flags & 0x80000) {
                continue;
            }

            if ((em->flags & SND_EMITTER_DOPPLERFX) || (li->flags & SND_LISTENER_DOPPLERFX)) {
                v.x = li->dir.x - em->dir.x;
                v.y = li->dir.y - em->dir.y;
                v.z = li->dir.z - em->dir.z;
                relspeed = sqrtf(v.x * v.x + v.y * v.y + v.z * v.z);

                if (relspeed > 0.0f) {
                    d.x = (em->pos.x + em->dir.x * ft) - (li->pos.x + li->dir.x * ft);
                    d.y = (em->pos.y + em->dir.y * ft) - (li->pos.y + li->dir.y * ft);
                    d.z = (em->pos.z + em->dir.z * ft) - (li->pos.z + li->dir.z * ft);

                    new_distance = sqrtf(d.x * d.x + d.y * d.y + d.z * d.z);

                    if (new_distance < distance) {
                        *doppler = li->soundSpeed / (li->soundSpeed - relspeed);
                    } else {
                        *doppler = li->soundSpeed / (li->soundSpeed + relspeed);
                    }
                }
            }

            if (distance != 0.0f) {
                SalApplyMatrix(&li->mat, &em->pos, &p);

                if (p.z <= 0.0f) {
                    pan.z += -li->surroundDisFront < p.z ? -p.z / li->surroundDisFront : 1.0f;
                } else {
                    pan.z += li->surroundDisBack > p.z ? -p.z / li->surroundDisBack : -1.0f;
                }

                if (p.x != 0.0f || p.y != 0.0f || p.z != 0.0f) {
                    SalNormalizeVector(&p);
                }

                pan.x += p.x;
                pan.y -= p.y;
            }
        }
    }

    if (n != 0) {
        *xPan = pan.x / n;
        *yPan = pan.y / n;
        *zPan = pan.z / n;
    }
}

static u8 clip127(u8 v) {
    if (v > 0x7F) {
        return 0x7F;
    }
    return v;
}

static u16 clip3FFF(u32 v) {
    if (v > 0x3FFF) {
        return 0x3FFF;
    }
    return v;
}

static void SetFXParameters(SND_EMITTER* em, f32 vol, f32 xPan, f32 yPan, f32 zPan, f32 doppler) {
    SND_VOICEID vid;
    u8 i;
    SND_PARAMETER* pPtr;

    vid = em->vid;
    if (em->flags & 0x100000) {
        SynthFXSetCtrl(vid, 7, clip127(em->fade * vol * 127.0f));
    } else {
        SynthFXSetCtrl(vid, 7, clip127(vol * 127.0f));
    }

    SynthFXSetCtrl(vid, 10, clip127((1.0f + xPan) * 64.0f));
    SynthFXSetCtrl(vid, 131, clip127((1.0f - zPan) * 64.0f));
    SynthFXSetCtrl14(vid, 132, clip3FFF(doppler * 8192.0f));

    if (em->paraInfo != NULL) {
        pPtr = em->paraInfo->paraArray;
        for (i = 0; i < em->paraInfo->numPara; ++pPtr, ++i) {
            if (pPtr->ctrl < 0x40 || pPtr->ctrl == 0x80 || pPtr->ctrl == 0x84) {
                SynthFXSetCtrl14(vid, pPtr->ctrl, pPtr->paraData.value14);
            } else {
                SynthFXSetCtrl(vid, pPtr->ctrl, pPtr->paraData.value7);
            }
        }
    }
}

static void EmitterShutdown(SND_EMITTER* em) {
    if (em->next != NULL) {
        em->next->prev = em->prev;
    }

    if (em->prev != NULL) {
        em->prev->next = em->next;
    } else {
        S3dEmitterRoot = em->next;
    }

    em->flags &= 0xFFFF;
    if (em->vid != -1) {
        SynthSendKeyOff(em->vid);
    }
}

u32 SndRemoveEmitter(SND_EMITTER* em) {
    if (SndActive) {
        HwDisableIrq();
        if (em->flags & 0x10000) {
            EmitterShutdown(em);
        }
        HwEnableIrq();
        return TRUE;
    }
    return FALSE;
}

void S3dKillAllEmitter(void) {
    SND_EMITTER* em;
    SND_EMITTER* nem;

    for (em = S3dEmitterRoot; em != NULL; em = nem) {
        nem = em->next;
        SndRemoveEmitter(em);
    }
}

void S3dKillEmitterByFXID(FX_TAB* fxTab, u32 num) {
    SND_EMITTER* em;
    SND_EMITTER* nem;
    u32 i;

    for (em = S3dEmitterRoot; em != NULL; em = nem) {
        nem = em->next;
        for (i = 0; i < num; ++i) {
            if (em->fxid == fxTab[i].id) {
                SndRemoveEmitter(em);
                break;
            }
        }
    }
}

static void ClearStartList(void) {
    StartGroupNum = 0;
    StartListNumnum = 0;
    RunListNum = 0;
}

static void AddRunningEmitter(SND_EMITTER* em, f32 vol) {
    s32 i;
    RUN_LIST* rl;
    RUN_LIST* lrl;

    for (i = 0; i < StartGroupNum; ++i) {
        if (em->group == StartGroup[i].id) {
            break;
        }
    }

    if (i == StartGroupNum) {
        StartGroup[i].list = NULL;
        StartGroup[i].running = NULL;
        StartGroup[i].id = em->group;
        ++StartGroupNum;
    }

    lrl = NULL;
    for (rl = StartGroup[i].running; rl != NULL; rl = rl->next) {
        if (rl->vol > vol) {
            break;
        }
        lrl = rl;
    }

    if (lrl == NULL) {
        StartGroup[i].running = &RunList[RunListNum];
    } else {
        lrl->next = &RunList[RunListNum];
    }

    RunList[RunListNum].next = rl;
    RunList[RunListNum].em = em;
    RunList[RunListNum++].vol = vol;
}

static u32 AddStartingEmitter(SND_EMITTER* em, f32 vol, f32 xPan, f32 yPan, f32 zPan, f32 pitch) {
    s32 i;
    START_LIST* sl;

    for (i = 0; i < StartGroupNum; ++i) {
        if (em->group == StartGroup[i].id) {
            break;
        }
    }

    if (i == StartGroupNum) {
        if (StartGroupNum == 32) {
            return FALSE;
        }

        StartGroup[i].list = NULL;
        StartGroup[i].running = NULL;
        StartGroup[i].id = em->group;
        ++StartGroupNum;
    }

    if (StartListNumnum == 32) {
        return FALSE;
    }

    if ((sl = StartGroup[i].list) != NULL) {
        for (; sl->next != NULL; sl = sl->next) {
            if (sl->vol < vol) {
                break;
            }
        }
        StartListNum[StartListNumnum].next = sl->next;
        sl->next = &StartListNum[StartListNumnum];
    } else {
        StartListNum[StartListNumnum].next = StartGroup[i].list;
        StartGroup[i].list = &StartListNum[StartListNumnum];
    }

    StartListNum[StartListNumnum].em = em;
    StartListNum[StartListNumnum].pitch = pitch;
    StartListNum[StartListNumnum].xPan = xPan;
    StartListNum[StartListNumnum].yPan = yPan;
    StartListNum[StartListNumnum].zPan = zPan;
    StartListNum[StartListNumnum++].vol = vol;

    return TRUE;
}

static void StartContinousEmitters(void) {
    s32 i;
    START_LIST* sl;
    SND_EMITTER* em;
    f32 dv;

    for (i = 0; i < StartGroupNum; ++i) {
        for (sl = StartGroup[i].list; sl != NULL; sl = sl->next) {
            if (StartGroup[i].running != NULL) {
                dv = sl->vol - StartGroup[i].running->vol;
                if (dv <= 0.08f) {
                    continue;
                } else if (dv <= 0.15f) {
                    if (++sl->em->VolLevelCnt < 20) {
                        continue;
                    }
                } else {
                    sl->em->VolLevelCnt = 0;
                }
            }

            em = sl->em;
            if (em->room != NULL && em->room->studio == 0xFF) {
                goto failed;
            }
            if ((em->vid = SynthFXStart(em->fxid, 127, 64, em->room != NULL ? em->room->studio : em->studio,
                                        (em->flags & SND_EMITTER_ITD) != 0)) == -1) {
            failed:
                if (!(em->flags & SND_EMITTER_RESTARTABLE)) {
                    em->flags |= 0x40000;
                    em->flags &= ~0x20000;
                }
            } else {
                if (!(em->flags & SND_EMITTER_HARDSTART)) {
                    em->flags |= 0x100000;
                    em->fade = 0.0f;
                } else {
                    em->fade = 1.0f;
                }
                SetFXParameters(em, sl->vol, sl->xPan, sl->yPan, sl->zPan, sl->pitch);
                em->flags &= ~0x20000;
                if (StartGroup[i].running != NULL) {
                    StartGroup[i].running = StartGroup[i].running->next;
                }
            }
        }
    }
}

void S3dHandle(void) {
    SND_EMITTER* em;
    SND_EMITTER* nem;
    f32 vol;
    f32 xPan;
    f32 yPan;
    f32 zPan;
    f32 pitch;

    if (S3dCallCnt != 0) {
        --S3dCallCnt;
        return;
    }

    S3dCallCnt = 3;
    ClearStartList();

    for (em = S3dEmitterRoot; em != NULL; em = nem) {
        nem = em->next;
        if (em->flags & 0x40000) {
            EmitterShutdown(em);
            continue;
        }

        if (em->flags & 0x20001) {
            CalcEmitter(em, &vol, &pitch, &xPan, &yPan, &zPan);
        }

        if (!(em->flags & 0x80000)) {
            if (em->flags & 0x20000) {
                if (vol == 0.0f && (em->flags & SND_EMITTER_PAUSABLE)) {
                    em->flags |= 0x80000;
                    em->flags &= ~0x20000;
                    goto found_emitter;
                }

                if (em->flags & SND_EMITTER_CONTINOUS) {
                    if (AddStartingEmitter(em, vol, xPan, yPan, zPan, pitch)) {
                        continue;
                    }
                } else if (em->room == NULL || em->room->studio != 0xFF) {
                    if ((em->vid = SynthFXStart(em->fxid, 127, 64, em->room != NULL ? em->room->studio : em->studio,
                                                (em->flags & SND_EMITTER_ITD) != 0)) == -1) {
                    failed:
                        if (!(em->flags & SND_EMITTER_RESTARTABLE)) {
                            em->flags |= 0x40000;
                            em->flags &= ~0x20000;
                        } else {
                            continue;
                        }
                    }
                } else {
                    goto failed;
                }
            } else if ((em->vid = SndFXCheck(em->vid)) == -1) {
                if (em->flags & SND_EMITTER_RESTARTABLE) {
                    em->flags |= 0x20000;
                } else {
                    em->flags |= 0x40000;
                }
            }

        found_emitter:
            if (em->vid != -1) {
                if (em->flags & SND_EMITTER_CONTINOUS) {
                    AddRunningEmitter(em, vol);
                }

                if (vol == 0.0f && (em->flags & SND_EMITTER_PAUSABLE)) {
                    SynthSendKeyOff(em->vid);
                    em->vid = -1;
                    if (em->flags & SND_EMITTER_RESTARTABLE) {
                        em->flags |= 0x80000;
                    } else {
                        em->flags |= 0x40000;
                    }
                } else {
                    SetFXParameters(em, vol, xPan, yPan, zPan, pitch);
                }
            }

            if (em->flags & 0x100000) {
                em->fade += 0.3f;
                if (em->fade >= 1.0f) {
                    em->flags &= ~0x100000;
                }
            }
        } else if ((em->room == NULL || (em->room != NULL && em->room->studio != 0xFF)) && vol != 0.0f) {
            em->flags &= ~0x80000;
            em->flags |= 0x20000;
        }
    }

    StartContinousEmitters();
    CheckRoomStatus();
    CheckDoorStatus();
}

void S3dInit(void) {
    S3dEmitterRoot = NULL;
    S3dListenerRoot = NULL;
    S3dRoomRoot = NULL;
    S3dDoorRoot = NULL;
    Snd_used_studios = 0;
    Snd_base_studio = 1;
    Snd_max_studios = 3;
    S3dCallCnt = 0;
}

void S3dExit(void) {
}

#ifdef __cplusplus
}
#endif
