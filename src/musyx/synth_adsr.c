#include <musyx_internal.h>
#include <cmath.h>

#ifdef __cplusplus
extern "C" {
#endif

// Same as the MusyX synth_adsr.c in refs/pkmn-colosseum (AxioDL/musyx), except that the DLS sustain
// state of SalChangeADSRState doesn't clear currentDelta, and AdsrRelease doesn't inline AdsrStartRelease.

static u32 AdsrGetIndex(ADSR_VARS* adsr) {
    s32 i = 193 - ((adsr->currentIndex + 0x8000) >> 16);
    return i < 0 ? 0 : i;
}

u32 AdsrConvertTimeCents(s32 tc) {
    return 1000.f * powf(2.f, 1.2715658e-08f * tc);
}

u32 SalChangeADSRState(ADSR_VARS* adsr) {
    u32 VoiceDone;
    VoiceDone = FALSE;

    switch (adsr->mode) {
    case 0:
        switch (adsr->state) {
        case 0:
            if ((adsr->cnt = adsr->data.linear.aTime)) {
                adsr->state = 1;
                adsr->currentVolume = 0;
                adsr->currentDelta = 0x7fff0000 / adsr->data.linear.aTime;
                goto done;
            }
        case 1:
            if ((adsr->cnt = adsr->data.linear.dTime)) {
                adsr->state = 2;
                adsr->currentVolume = 0x7fff0000;
                adsr->currentDelta = -((0x7fff0000 - (adsr->data.linear.sLevel << 16)) / adsr->data.linear.dTime);
                goto done;
            }
        case 2:
            if (adsr->data.linear.sLevel != 0) {
                adsr->state = 3;
                adsr->currentVolume = adsr->data.linear.sLevel << 16;
                adsr->currentDelta = 0;
                goto done;
            }
        case 4:
            break;
        default:
            goto done;
        }
        adsr->currentVolume = 0;
        VoiceDone = TRUE;
        break;
    case 1:
        switch (adsr->state) {
        case 0:
            if ((adsr->cnt = adsr->data.dls.aTime)) {
                adsr->state = 1;
                if (adsr->data.dls.aMode == 0) {
                    adsr->currentVolume = 0;
                    adsr->currentDelta = 0x7fff0000 / adsr->cnt;
                } else {
                    adsr->currentVolume = adsr->currentIndex = 0;
                    adsr->currentDelta = 0xc10000 / adsr->cnt;
                }
                goto done;
            }
        case 1:
            adsr->cnt = adsr->data.dls.dTime * (((0xc1u - adsr->data.dls.sLevel) << 16) / 0xc1) >> 16;
            if (adsr->cnt) {
                adsr->state = 2;
                adsr->currentVolume = 0x7fff0000;
                adsr->currentIndex = 0xc10000;
                adsr->currentDelta = -(((0xc1 - (u32)adsr->data.dls.sLevel) << 16) / adsr->cnt);
                goto done;
            }
        case 2:
            if (adsr->data.dls.sLevel) {
                adsr->state = 3;
                adsr->currentIndex = adsr->data.dls.sLevel << 16;
                adsr->currentVolume = DspAttenuationTab[AdsrGetIndex(adsr)] << 16;
                goto done;
            }
            break;
        case 4:
            break;
        default:
            goto done;
        }
        adsr->currentVolume = 0;
        VoiceDone = TRUE;
        break;
    }
done:
    return VoiceDone;
}

u32 AdsrSetup(ADSR_VARS* adsr) {
    adsr->state = 0;
    return SalChangeADSRState(adsr);
}

u32 AdsrStartRelease(ADSR_VARS* adsr, u32 rtime) {
    switch (adsr->mode) {
    case 0:
        adsr->state = 4;
        adsr->cnt = rtime;
        if (rtime == 0) {
            adsr->cnt = 1;
            adsr->currentDelta = 0;
            return 1;
        }
        adsr->currentDelta = -(adsr->currentVolume / rtime);
        break;
    case 1:
        if (adsr->data.dls.aMode == 0 && adsr->state == 1) {
            adsr->currentIndex = (193 - DspScale2IndexTab[adsr->currentVolume >> 21]) << 16;
        }

        adsr->cnt = (u32)(3.238342E-4f * (f32)adsr->currentIndex * (f32)rtime) >> 12;
        adsr->state = 4;
        if (adsr->cnt == 0) {
            adsr->cnt = 1;
            adsr->currentDelta = adsr->currentIndex = adsr->currentVolume = 0;
            return 1;
        }

        adsr->currentDelta = -(adsr->currentIndex / adsr->cnt);
        break;
    }

    return 0;
}

u32 AdsrRelease(ADSR_VARS* adsr) {
    switch (adsr->mode) {
    case 0:
    case 1:
        return AdsrStartRelease(adsr, adsr->data.dls.rTime);
    }

    return FALSE;
}

u32 AdsrHandle(ADSR_VARS* adsr, u16* adsr_start, u16* adsr_delta) {
    s32 old_volume;
    u32 VoiceDone;
    s32 vDelta;

    VoiceDone = FALSE;

    switch (adsr->mode) {
    case 0:
        if (adsr->state != 3) {
            old_volume = adsr->currentVolume;
            adsr->currentVolume += adsr->currentDelta;
            *adsr_start = old_volume >> 16;
            if (adsr->currentDelta >= 0) {
                *adsr_delta = adsr->currentDelta >> 21;
            } else {
                *adsr_delta = -(-adsr->currentDelta >> 21);
            }

            if (--adsr->cnt == 0) {
                VoiceDone = SalChangeADSRState(adsr);
            }
        } else {
            *adsr_start = adsr->currentVolume >> 16;
            *adsr_delta = 0;
        }
        break;
    case 1:
        if (adsr->state != 3) {
            old_volume = adsr->currentVolume;
            if (adsr->data.dls.aMode == 0 && adsr->state == 1) {
                adsr->currentVolume += adsr->currentDelta;
            } else {
                adsr->currentIndex += adsr->currentDelta;
                adsr->currentVolume = DspAttenuationTab[AdsrGetIndex(adsr)] << 16;
            }
            *adsr_start = old_volume >> 16;
            vDelta = adsr->currentVolume - old_volume;
            if (vDelta >= 0) {
                *adsr_delta = vDelta >> 21;
            } else {
                *adsr_delta = -(-vDelta >> 21);
            }

            if (--adsr->cnt == 0) {
                VoiceDone = SalChangeADSRState(adsr);
            }
        } else {
            *adsr_start = adsr->currentVolume >> 16;
            *adsr_delta = 0;
        }
        break;
    }

    return VoiceDone;
}

u32 AdsrHandleLowPrecision(ADSR_VARS* adsr, u16* adsr_start, u16* adsr_delta) {
    u8 i;

    for (i = 0; i < 15; i++) {
        if (AdsrHandle(adsr, adsr_start, adsr_delta)) {
            return 1;
        }
    }

    return 0;
}

#ifdef __cplusplus
}
#endif
