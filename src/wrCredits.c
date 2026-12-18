#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <string.h>
#include <wr/soundstack.h>
#include <wr/wave.h>
#include <wr/waveBG.h>
#include <wr/wrCredits.h>
#include <wr/wrMain.h>
#include <wr/wrMusic.h>
#include <version.h>

// The staff credits: a new line starts every 45 frames. Its letters fly in underwater with some decoys,
// move to their place, surface together and scroll up, then sink.

typedef struct CreditsLetter {
    s16 x; // 0x0
    s16 y; // 0x2
    s16 targetX; // 0x4
    s16 targetY; // 0x6: scrolls up 1 per frame in states 1 and 2
    s16 xSpeed; // 0x8
    s16 state; // 0xA: 0 free, 1 flying in, 2 moving to target, 3 surfacing, 4 surfaced, 5 sinking
    s16 timer; // 0xC: state 1 frames left, state 3 0..0x100 surfacing progress, state 5 0xFF..0 fade
    s16 glyph; // 0xE: texture index: 0-9, A-Z, 0x24 '-', 0x25 '.', 0x26 ',', 0x27 blank
    s16 flags; // 0x10: 1 decoy, 4 staff name (cyan plates), 0x10 first of its line, 0x20 last of its line
    s16 lineId; // 0x12: credits line + 3, the letters of a line surface together
} CreditsLetter;

#define CREDITS_NUM_LETTERS 210
#define CREDITS_BLANK_GLYPH 0x27

#define WAVE_STATE 0
#define MENU_STATE 4
#define CREDITS_STATE 11
#define CREDITS2_STATE 12

typedef struct CreditsMusic {
    s32 track;
    s32 frames; // how long it plays before it fades out
} CreditsMusic;

CreditsLetter CreditsLetters[CREDITS_NUM_LETTERS];

// Global .sbss comes out in reverse declaration order
s32 CreditsUnusedCounter; // only incremented, never read
CreditsMusic* CreditsMusicTable;
s32 CreditsMusicIndex;
s32 CreditsMusicTimer;
s16 CreditsStrIndex;
TEXPalettePtr CreditsTexPalettePtr;
s32 CreditsImagesEndFrame;
s32 CreditsImagesStartFrame;
s32 CreditsFrameCounter;
s16 CreditsNextLetterSlot;

// A line starting with '!' is drawn in isName
// JP adds a Japanese voice and has no NOA PRODUCT TESTING list: six of its testers are in SPECIAL THANKS
char* CreditsStrArray[] = {
#if VERSION >= VERSION_USA
    "WAVE RACE BLUE STORM", "", "", "",
    "PRODUCER", "!Minoru Arakawa", "!Shigeru Miyamoto", "!Shigeki YamashirO",
    "", "ASSOCIATE PRODUCER", "!Tsutomu Koganezawa", "!Kenji Miki",
    "!Yukimi Shimura", "", "GENERAL AFFAIRS", "!Claude Comair",
    "!Scott Tsumura", "", "", "",
    "NINTENDO SOFTWARE", "TECHNOLOGY CORPORATION", "U.S.A.", "",
    "GAME DIRECTOR", "!Shigeki Yamashiro", "", "ASSOCIATE",
    "GAME DIRECTOR", "!Josh Atkins", "", "GAME DESIGN",
    "!Steve Bolender", "!Marc Doyal", "!Bill Giese", "!Richard Vorodi",
    "", "ENGINEERING", "", "CHIEF TECHNICAL OFFICER",
    "!CLAUDE COMAIR", "", "LEAD ENGINEER", "!Prasanna Ghali",
    "", "ENGINEERS", "!Sun Tjen Fam", "!Sheldon Baines",
    "!Scott Bassett", "!Jonathan Johnson", "!Yoonjoon Lee", "!Chantal Levert",
    "!Xin Li", "", "AUDIO", "!Rory Johnston",
    "", "SYSTEM ADMINISTRATOR", "!David Gallarda", "",
    "ART", "", "ART PRODUCTION DIRECTOR", "!Raymond Yan",
    "", "ART DIRECTOR", "!Michael Harrington", "",
    "ART LEADS", "!Trevor Johnson", "!Steve Meahan", "!Alain Schneuwly",
    "!Jun Tsujimoto", "", "ARTISTS", "!Matthew Collins",
    "!Roland dela Cuesta", "!Jodi DeGeorge", "!Ronald Lamont Hall", "!Greg Ipp",
    "!Emerson H. Lavadia", "!Ryan Leeper", "!Michelle Lu", "!John Luchak",
    "!Steven Petofalvi", "!Ryan Rivera", "!Lawrence Ruelos", "!Jack O. Snowden",
    "!Mark Trono", "", "AUDIO", "",
    "AUDIO DIRECTOR", "!Lawrence Schwedler", "", "SOUND DESIGN",
    "!James Phillipsen", "", "MUSIC", "!Lawrence Schwedler",
    "!James Phillipsen", "", "", "",
    "NINTENDO CO.,LTD.", "JAPAN", "", "ART",
    "!Tomoaki Kuroume", "!Takahiro Hamaguchi", "", "CHARACTER",
    "ILLUSTRATION", "!Yusuke Nakano", "", "LOGO DESIGN",
    "!Michiyo Oshio", "", "Original WAVE RACE", "project leads",
    "!Katsuya Eguchi", "!Shinya Takahashi", "!Keizo Ohta", "",
    "", "ADDITIONAL WORK", "!Brett Ballow", "!Nate Bihldorff",
    "!Ken Christiansen", "!Adi Granov", "!Scott Lubker", "!Nathan Hocken",
    "!William Short", "!David Tran", "!Gavin Vaden", "",
    "", "SPECIAL THANKS", "!Samir Abou Samra", "!Tim Bechtel",
    "!Howard Cheng", "!Mike Fukuda", "!Masashi Goto", "!Jan Hannaford",
    "!Takayuki Hashida", "!Kazuki Hirose", "!Satoru Iwata", "!Masashi Kawamura",
    "!Kouji Kondo", "!Eugene Kwon", "!Tian Lim", "!Carl Mueller",
    "!Akira Otani", "!Nicola Pratt-Barlow", "!Dante Treglia", "!Hiro Yamada",
    "!Mitsunori Yamada", "", "NOA PRODUCT TESTING", "!Michael Kelbaugh",
    "!Kiyohiko Ando", "!Dougall Campbell", "!Michael Chipman", "!Chris Dolan",
    "!Melvin Forrest", "!Thomas Hertzog", "!Sam Hosier III", "!Kyle Hudson",
    "!Dave Hunziker", "!Michael Leslie", "!Shane D. Lewis", "!Jason Mahaffa",
    "!Seth McMahill", "!Chris Needham", "!James Sakshaug", "!Jeff Storbo",
    "", "", "", "!Dolby and the double-D",
    "!symbol are trademarks of", "!Dolby Laboratories", "", "",
    "", "", "", "",
    "", "", "EXECUTIVE PRODUCER", "!Hiroshi Yamauchi",
    "", "", "", "",
    "", "", "", "",
    "All Rights, including", "the copyrights of Game,", "Scenario, Music and", "Program, reserved",
    "by NINTENDO.", "", "", "",
    "", "", "", "",
    "",
#else
    "WAVERACE BLUESTORM", "", "", "PRODUCER",
    "!Minoru Arakawa", "!Shigeru Miyamoto", "!Shigeki YamashirO", "",
    "ASSOCIATE PRODUCER", "!Tsutomu Koganezawa", "!Kenji Miki", "!Yukimi Shimura",
    "", "GENERAL AFFAIRS", "!Claude Comair", "!Scott Tsumura",
    "", "NINTENDO SOFTWARE", "TECHNOLOGY CORPORATION", "U.S.A.",
    "", "GAME DIRECTOR", "!Shigeki Yamashiro", "",
    "ASSOCIATE", "GAME DIRECTOR", "!Josh Atkins", "",
    "GAME DESIGN", "!Steve Bolender", "!Marc Doyal", "!Bill Giese",
    "!Richard Vorodi", "", "ENGINEERING", "",
    "CHIEF TECHNICAL OFFICER", "!CLAUDE COMAIR", "", "LEAD ENGINEER",
    "!Prasanna Ghali", "", "ENGINEERS", "!Sun Tjen Fam",
    "!Sheldon Baines", "!Scott Bassett", "!Jonathan Johnson", "!Yoonjoon Lee",
    "!Chantal Levert", "!Xin Li", "", "AUDIO",
    "!Rory Johnston", "", "SYSTEM ADMINISTRATOR", "!David Gallarda",
    "", "ART", "", "ART PRODUCTION DIRECTOR",
    "!Raymond Yan", "", "ART DIRECTOR", "!Michael Harrington",
    "", "ART LEADS", "!Trevor Johnson", "!Steve Meahan",
    "!Alain Schneuwly", "!Jun Tsujimoto", "", "ARTISTS",
    "!Matthew Collins", "!Roland dela Cuesta", "!Jodi DeGeorge", "!Ronald Lamont Hall",
    "!Greg Ipp", "!Emerson H. Lavadia", "!Ryan Leeper", "!Michelle Lu",
    "!John Luchak", "!Steven Petofalvi", "!Ryan Rivera", "!Lawrence Ruelos",
    "!Jack O. Snowden", "!Mark Trono", "", "AUDIO",
    "", "AUDIO DIRECTOR", "!Lawrence Schwedler", "",
    "SOUND DESIGN", "!James Phillipsen", "", "MUSIC",
    "!Lawrence Schwedler", "!James Phillipsen", "", "",
    "", "NINTENDO CO.,LTD.", "JAPAN", "",
    "ART", "!Tomoaki Kuroume", "!Takahiro Hamaguchi", "",
    "CHARACTER", "ILLUSTRATION", "!Yusuke Nakano", "",
    "LOGO DESIGN", "!Michiyo Oshio", "", "JAPANESE VOICE",
    "!Risa Hayamizu", "", "Original WAVERACE", "project leads",
    "!Katsuya Eguchi", "!Shinya Takahashi", "!Keizo Ohta", "",
    "", "ADDITIONAL WORK", "!Brett Ballow", "!Nate Bihldorff",
    "!Ken Christiansen", "!Adi Granov", "!Scott Lubker", "!Nathan Hocken",
    "!William Short", "!David Tran", "!Gavin Vaden", "",
    "SPECIAL THANKS", "!Samir Abou Samra", "!Kiyohiko Ando", "!Tim Bechtel",
    "!Howard Cheng", "!Michael Chipman", "!Mike Fukuda", "!Masashi Goto",
    "!Jan Hannaford", "!Takayuki Hashida", "!Thomas Hertzog", "!Kazuki Hirose",
    "!Satoru Iwata", "!Masashi Kawamura", "!Michael Kelbaugh", "!Kouji Kondo",
    "!Eugene Kwon", "!Shane D. Lewis", "!Tian Lim", "!Seth McMahill",
    "!Carl Mueller", "!Akira Otani", "!Nicola Pratt-Barlow", "!Dante Treglia",
    "!Hiro Yamada", "!Mitsunori Yamada", "", "",
    "", "!Dolby and the double-D", "!symbol are trademarks of", "!Dolby Laboratories",
    "", "", "", "",
    "", "", "", "",
    "EXECUTIVE PRODUCER", "!Hiroshi Yamauchi", "", "",
    "", "", "", "",
    "", "", "All Rights, including", "the copyrights of Game,",
    "Scenario, Music and", "Program, reserved", "by NINTENDO.", "",
    "", "", "", "",
    "", "", "",
#endif
    NULL,
};

// Played in turn, looping: the first for CREDITS2_STATE, the second for CREDITS_STATE
CreditsMusic CreditsMusic2[7] = {
    { 1, 36 * FRAMES_PER_SEC },
    { 0x1B, 60 * FRAMES_PER_SEC },
    { 0x2D, 60 * FRAMES_PER_SEC },
    { 0x20, 60 * FRAMES_PER_SEC },
    { 0x25, 60 * FRAMES_PER_SEC },
    { 0x10, 60 * FRAMES_PER_SEC },
    { 0x17, 60 * FRAMES_PER_SEC },
};
CreditsMusic CreditsMusic1[7] = {
    { 0x17, 60 * FRAMES_PER_SEC },
    { 0x10, 60 * FRAMES_PER_SEC },
    { 0x25, 60 * FRAMES_PER_SEC },
    { 0x1B, 60 * FRAMES_PER_SEC },
    { 0x2D, 60 * FRAMES_PER_SEC },
    { 0x20, 60 * FRAMES_PER_SEC },
    { 0x23, 60 * FRAMES_PER_SEC },
};

void CreditsStateInit(void) {
    u32 i;

    CreditsFrameCounter = 0;
    CreditsNextLetterSlot = 0;
    memset(CreditsLetters, 0, sizeof(CreditsLetters));
    WaveBGInit();
    if (NextGameState == CREDITS_STATE) {
        WaveLoadTPL(&CreditsTexPalettePtr, LOADSCR_DIR "/credits.tpl");
    } else {
        WaveLoadTPL(&CreditsTexPalettePtr, LOADSCR_DIR "/credits2.tpl");
    }
    for (i = 0; i < CreditsTexPalettePtr->numDescriptors; i++) {
        CreditsTexPalettePtr->descriptorArray[i].textureHeader->wrapS = GX_CLAMP;
        CreditsTexPalettePtr->descriptorArray[i].textureHeader->wrapT = GX_CLAMP;
    }
    CreditsImagesStartFrame = 435;
    for (CreditsStrIndex = 0; CreditsStrArray[CreditsStrIndex] != NULL; CreditsStrIndex++) {
        if (strstr(CreditsStrArray[CreditsStrIndex], "Hiroshi Yamauchi") != NULL) {
            CreditsImagesEndFrame = CreditsStrIndex * 45 + 495;
        }
    }
    if (NextGameState == CREDITS2_STATE) {
        CreditsMusicTable = CreditsMusic2;
    } else {
        CreditsMusicTable = CreditsMusic1;
    }
    CreditsMusicIndex = 0;
    CreditsMusicTimer = CreditsMusicTable[0].frames;
    LoadSoundStateStack(5, 0);
    PlayMusicStream(CreditsMusicTable[CreditsMusicIndex].track, -1, 0, 1);
}

void CreditsStateEnd(void) {
    WaveBGEnd();
    if (CreditsTexPalettePtr != NULL) {
        TEXReleasePalette(&CreditsTexPalettePtr);
    }
    CreditsTexPalettePtr = NULL;
}

void CreditsStateUpdate(void) {
    s32 count;
    s32 timer;
    s32 x;
    s32 start;
    s32 charIdx;
    s32 i;
    char* str;
    s32 len;
    CreditsLetter* l;
    s32 isName;
    char* line;
    char* p;
    s32 longest;
    s32 j;
    CreditsLetter* other;
    CreditsLetter* letter;
    s32 n;
    s32 tries;
    s32 letterActive;
    s32 total;
    s32 ready;
    s32 dx;
    char c;
    s32 cur;
    s32 next;
    GXTexObj tex;
    GXTexObj tex2;

    WaveBGUpdate();
    if ((ButtonDownBitfield[0] & PAD_BUTTON_B) || CreditsFrameCounter >= 0x40000000 ||
        (NextGameState == CREDITS2_STATE && (ButtonDownBitfield[0] & (PAD_BUTTON_START | PAD_BUTTON_Y | PAD_BUTTON_X | PAD_BUTTON_A | PAD_TRIGGER_Z)))) {
        CreditsFrameCounter = 0x40000000;
        n = 0;
        for (i = 0; i < CREDITS_NUM_LETTERS && n < 3; i++) {
            l = &CreditsLetters[(CreditsNextLetterSlot + i) % CREDITS_NUM_LETTERS];
            if (l->state != 0 && l->state != 5) {
                if (l->state == 1 || l->state == 2) {
                    l->timer = 0x80;
                    l->flags |= 1;
                }
                l->state = 5;
                n++;
            }
        }
    }

    if (CreditsFrameCounter / 45 < CreditsStrIndex) {
        line = CreditsStrArray[CreditsFrameCounter / 45];
    } else {
        line = NULL;
    }
    str = line;
    if (line != NULL && CreditsFrameCounter % 45 == 0) {
        isName = 0;
        if (*line == '!') {
            isName = 1;
            str++;
        }
        len = strlen(str);
        start = 320 - (len - 1) * 24 / 2;
        longest = len > 15 ? len : 15;
        count = longest > len + 8 ? len + 8 : longest;
        for (x = start, p = str, charIdx = 0, timer = 72; charIdx < count; charIdx++, p++) {
            for (tries = 0; tries < CREDITS_NUM_LETTERS; tries++) {
                if ((l = &CreditsLetters[CreditsNextLetterSlot])->state == 0) {
                    break;
                }
                CreditsNextLetterSlot = (CreditsNextLetterSlot + 1) % CREDITS_NUM_LETTERS;
            }
            if (tries == CREDITS_NUM_LETTERS) {
                break;
            }
            if (charIdx < len) {
                l->state = 1;
                l->timer = timer;
                l->targetX = x;
                l->targetY = 522;
                l->x = (RngStateRand() >> 16) % 480 + 80;
                l->y = (RngStateRand() >> 16) % 240 + 120;
                dx = l->targetX - l->x;
                // abs(dx): neither abs() nor the usual xor/subtract gives the original's `clrlwi; add`
                l->timer -= ((dx ^ (dx >> 31)) + ((dx >> 31) & 1)) / 12 / 2;
                l->timer -= (450 - l->y) / 12;
                l->xSpeed = ((RngStateRand() >> 16) & 3) + 2;
                if (l->xSpeed < l->x / l->timer + 1) {
                    l->xSpeed = l->x / l->timer + 1;
                }
                l->x -= l->timer * l->xSpeed;
                l->flags = isName * 4;
                l->lineId = CreditsFrameCounter / 45 + 3;
                if (charIdx == 0) {
                    l->flags |= 0x10;
                } else if (charIdx == len - 1) {
                    l->flags |= 0x20;
                }
                c = *p;
                if (c >= '0' && c <= '9') {
                    l->glyph = c - '0';
                } else if (c >= 'A' && c <= 'Z') {
                    l->glyph = c - 'A' + 10;
                } else if (c >= 'a' && c <= 'z') {
                    l->glyph = c - 'a' + 10;
                } else {
                    if (c == '-') {
                        l->glyph = 0x24;
                    } else if (c == '.') {
                        l->glyph = 0x25;
                    } else if (c == ',') {
                        l->glyph = 0x26;
                    } else {
                        l->glyph = CREDITS_BLANK_GLYPH;
                    }
                }
            } else {
                l->state = 1;
                l->timer = 72;
                l->x = (RngStateRand() >> 16) % 480 + 80;
                l->xSpeed = ((RngStateRand() >> 16) & 3) + 6;
                if (l->xSpeed < l->x / l->timer + 1) {
                    l->xSpeed = l->x / l->timer + 1;
                }
                l->x -= l->timer * l->xSpeed;
                l->y = RngStateRand() % 240 + 120;
                l->targetX = 0;
                l->targetY = 0;
                l->glyph = RngStateRand() % 36;
                l->flags = 1;
                if (((RngStateRand() >> 16) & 0xF) < 2) {
                    l->flags |= 4;
                }
            }
            timer += 3;
            x += 24;
        }
    }

    for (i = letterActive = 0; i < CREDITS_NUM_LETTERS; i++) {
        letter = &CreditsLetters[i];
        if (letter->state == 0) {
            continue;
        }
        letterActive = 1;
        switch (letter->state) {
        case 1:
            if (letter->flags & 1) {
                letter->x += letter->xSpeed;
                if (letter->x > 664) {
                    letter->state = 0;
                }
            } else {
                letter->x += letter->xSpeed;
                letter->timer--;
                letter->targetY--;
                if (letter->timer == 0) {
                    letter->state = 2;
                }
            }
            break;
        case 2:
            letter->targetY--;
            if (letter->y > letter->targetY) {
                if ((letter->y -= 12) < letter->targetY) {
                    letter->y = letter->targetY;
                }
            } else if (letter->y < letter->targetY) {
                if ((letter->y += 12) > letter->targetY) {
                    letter->y = letter->targetY;
                }
            }
            if (letter->y == letter->targetY) {
                if (letter->x > letter->targetX) {
                    if ((letter->x -= 12) < letter->targetX) {
                        letter->x = letter->targetX;
                    }
                } else if (letter->x < letter->targetX) {
                    if ((letter->x += 12) > letter->targetX) {
                        letter->x = letter->targetX;
                    }
                }
                if (letter->x == letter->targetX) {
                    if (letter->targetY <= 360) {
                        letter->timer = 0;
                        letter->state = 3;
                    } else {
                        for (j = total = ready = 0; j < CREDITS_NUM_LETTERS; j++) {
                            other = &CreditsLetters[j];
                            if (j != i && other->lineId == letter->lineId) {
                                total++;
                                if (other->state == 2 && other->x == other->targetX &&
                                    other->y == other->targetY) {
                                    ready++;
                                }
                            }
                        }
                        if (total == ready) {
                            for (j = 0; j < CREDITS_NUM_LETTERS; j++) {
                                other = &CreditsLetters[j];
                                if (other->lineId == letter->lineId) {
                                    other->timer = 0;
                                    other->state = 3;
                                }
                            }
                        }
                    }
                }
            }
            break;
        case 3:
            letter->y--;
            letter->timer += 16;
            if (letter->timer > 0x100) {
                letter->timer = 0x100;
                letter->state = 4;
            }
            break;
        case 4:
            letter->y--;
            if (letter->y == 60) {
                letter->timer = 0xFF;
                letter->state = 5;
            }
            break;
        case 5:
            letter->y--;
            letter->timer -= 10;
            if (CreditsFrameCounter >= CreditsStrIndex * 180) {
                letter->timer -= 30;
            }
            if (letter->timer < 0) {
                letter->timer = 0;
                letter->state = 0;
            }
            break;
        }
    }

    if (!letterActive && CreditsFrameCounter >= 0x40000000) {
        FadeOutMusic(15);
        WaveBGFadingOut = 1;
    }
    if (WaveBGFadingOut == 0 && CreditsMusicIndex < 7) {
        if (CreditsMusicTimer > 0) {
            CreditsMusicTimer--;
            if (CreditsMusicTimer == 0) {
                FadeOutMusic(3 * FRAMES_PER_SEC);
                CreditsMusicTimer = -3 * FRAMES_PER_SEC;
            }
        } else if (CreditsMusicTimer < 0) {
            CreditsMusicTimer++;
            if (CreditsMusicTimer == 0) {
                CreditsMusicIndex++;
                if (CreditsMusicIndex == 7) {
                    CreditsMusicIndex = 0;
                }
                if (CreditsMusicIndex < 7) {
                    CreditsMusicTimer = CreditsMusicTable[CreditsMusicIndex].frames;
                    PlayMusicStream(CreditsMusicTable[CreditsMusicIndex].track, -1, 0, 1);
                }
            }
        }
    }

    if (WaveBGActive == 0) {
        NextGameState = NextGameState == CREDITS_STATE ? MENU_STATE : WAVE_STATE;
    }

    CreditsFrameCounter++;
    if (NextGameState == CREDITS_STATE) {
        if (CreditsFrameCounter == CreditsImagesStartFrame - 75) {
            TEXGetGXTexObjFromPalette(CreditsTexPalettePtr, &tex, 0x32);
            WaveBGCrossfadeBGImage(&tex, 60);
            return;
        }
        if (CreditsFrameCounter == CreditsImagesEndFrame) {
            WaveBGCrossfadeBGImage(NULL, 60);
        }
    } else {
        if (CreditsFrameCounter == CreditsImagesStartFrame - 75) {
            TEXGetGXTexObjFromPalette(CreditsTexPalettePtr, &tex2, 0x32);
            WaveBGCrossfadeBGImage(&tex2, 60);
            return;
        }
        if (CreditsFrameCounter == CreditsImagesEndFrame) {
            WaveBGCrossfadeBGImage(NULL, 60);
            return;
        }
        if (CreditsFrameCounter == CreditsImagesStartFrame) {
            TEXGetGXTexObjFromPalette(CreditsTexPalettePtr, &tex2, 0x33);
            WaveBGCrossfadeBGImage(&tex2, 30);
            return;
        }
        if (CreditsFrameCounter > CreditsImagesStartFrame && CreditsFrameCounter < CreditsImagesEndFrame - 1) {
            cur = (CreditsFrameCounter - CreditsImagesStartFrame) * 14 / (CreditsImagesEndFrame - CreditsImagesStartFrame);
            next = (CreditsFrameCounter + 1 - CreditsImagesStartFrame) * 14 / (CreditsImagesEndFrame - CreditsImagesStartFrame);
            if (cur != next) {
                TEXGetGXTexObjFromPalette(CreditsTexPalettePtr, &tex2, next + 0x33);
                WaveBGCrossfadeBGImage(&tex2, 30);
            }
        }
    }
}

void CreditsStateDraw(void) {
    GXTexObj plateTex[8];
    s16 plateW[8];
    s16 plateH[8];
    GXTexObj tex;
    CreditsLetter* l;
    s32 pass;
    s32 i;
    s32 w;
    s32 h;
    s32 plate;
    s32 bw;
    s32 bh;

    CreditsUnusedCounter = (CreditsUnusedCounter + 0x80) & 0xFFF;
    WaveBGDraw();
    SetupWaveBGPerspective();
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    for (i = 0; i < 8; i++) {
        TEXGetGXTexObjFromPalette(CreditsTexPalettePtr, &plateTex[i], i + 0x2A);
        plateW[i] = GXGetTexObjWidth(&plateTex[i]);
        plateH[i] = GXGetTexObjHeight(&plateTex[i]);
    }
    for (pass = 1; pass < 6; pass++) {
        for (i = 0; i < CREDITS_NUM_LETTERS; i++) {
            l = &CreditsLetters[i];
            if (l->state != pass) {
                continue;
            }
            TEXGetGXTexObjFromPalette(CreditsTexPalettePtr, &tex, l->glyph);
            switch (pass) {
            case 1:
            case 2:
                w = GXGetTexObjWidth(&tex) * 3 / 4;
                h = GXGetTexObjHeight(&tex) * 3 / 4;
                plate = (l->flags & 0xC) ? 4 : 0;
                DrawScreenSpaceWaterTint(&plateTex[plate], l->x - plateW[plate] * 3 / 8, l->y - plateH[plate] * 3 / 8,
                                         plateW[plate] * 3 / 4, plateH[plate] * 3 / 4, 0x40, 0.5f);
                if (l->glyph != CREDITS_BLANK_GLYPH) {
                    DrawScreenSpaceWaterOverlay(&tex, l->x - w / 2, l->y - h / 2, w, h, 0x40, 0.5f);
                }
                if (pass == 2) {
                    WaveBG_AddRippleCircle(l->x, l->y, w / 2, 20);
                }
                break;
            case 3:
                w = (l->timer + 0x300) * GXGetTexObjWidth(&tex) / 1024;
                h = (l->timer + 0x300) * GXGetTexObjHeight(&tex) / 1024;
                plate = (l->flags & 0xC) ? 4 : 0;
                // The position uses plate 0's size for every plate, this is in the original
                DrawScreenSpaceWaterTint(&plateTex[plate], l->x - plateW[0] * 3 / 8, l->y - plateH[0] * 3 / 8,
                                         plateW[plate] * 3 / 4, plateH[plate] * 3 / 4, 0x40 - l->timer / 4,
                                         0.5f - l->timer / 512.0f);
                plate = (l->flags >> 4) & 3;
                plate += (l->flags & 0xC) ? 5 : 1;
                bh = (l->timer + 0x300) * plateH[plate] / 1024;
                bw = (l->timer + 0x300) * plateW[plate] / 1024;
                DrawScreenSpaceWaterTint(&plateTex[plate], l->x - bw / 2, l->y - bh / 2, bw, bh, l->timer * 3 / 4,
                                         0.5f - l->timer / 512.0f);
                if (l->glyph != CREDITS_BLANK_GLYPH) {
                    DrawScreenSpaceWaterOverlay(&tex, l->x - w / 2, l->y - h / 2, w, h,
                                                l->timer * 3 / 4 + 0x3F, 0.5f - l->timer / 512.0f);
                }
                if ((l->flags & 0x30) || NextGameState == CREDITS_STATE) {
                    WaveBG_AddRippleCircle(l->x, l->y, w / 2, (s32)(20.0f + 50.0f * l->timer / 256.0f));
                }
                break;
            case 4:
                w = GXGetTexObjWidth(&tex);
                h = GXGetTexObjHeight(&tex);
                plate = (l->flags >> 4) & 3;
                plate += (l->flags & 0xC) ? 5 : 1;
                DrawScreenSpaceWaterTint(&plateTex[plate], l->x - plateW[plate] / 2, l->y - plateH[plate] / 2, plateW[plate],
                                         plateH[plate], 0xC0, 0.0f);
                if (l->glyph != CREDITS_BLANK_GLYPH) {
                    DrawScreenSpaceWaterOverlay(&tex, l->x - w / 2, l->y - h / 2, w, h, 0xFF, 0.0f);
                }
                if ((l->flags & 0x30) || NextGameState == CREDITS_STATE) {
                    WaveBG_AddRippleCircle(l->x, l->y, w / 2, 0x46);
                }
                break;
            case 5:
                w = (l->timer + 0x300) * GXGetTexObjWidth(&tex) / 1024;
                h = (l->timer + 0x300) * GXGetTexObjHeight(&tex) / 1024;
                if (l->flags & 1) {
                    plate = (l->flags & 0xC) ? 4 : 0;
                } else {
                    plate = (l->flags >> 4) & 3;
                plate += (l->flags & 0xC) ? 5 : 1;
                }
                DrawScreenSpaceWaterTint(&plateTex[plate], l->x - plateW[plate] / 2, l->y - plateH[plate] / 2, plateW[plate],
                                         plateH[plate], l->timer * 3 / 4, 1.0f - l->timer / 256.0f);
                if (l->glyph != CREDITS_BLANK_GLYPH) {
                    DrawScreenSpaceWaterOverlay(&tex, l->x - w / 2, l->y - h / 2, w, h, l->timer,
                                                1.0f - l->timer / 256.0f);
                }
                if ((l->flags & 0x30) || NextGameState == CREDITS_STATE) {
                    WaveBG_AddRippleCircle(l->x, l->y, w / 2, (s32)(20.0f + 50.0f * l->timer / 255.0f));
                }
                break;
            }
        }
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}
