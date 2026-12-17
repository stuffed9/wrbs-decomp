#include <dolphin.h>
#include <dolphin/os/OSFastCast.h>
#include <string.h>
#include <musyx.h>
#include <charPipeline/texPalette.h>
#include <placeholder.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/gamestate.h>
#include <wr/guitext.h>
#include <wr/image.h>
#include <wr/wrMath.h>
#include <wr/particle.h>
#include <wr/quickview.h>
#include <wr/soundstack.h>
#include <wr/waveBG.h>
#include <wr/wrAnimal.h>
#include <wr/wrAnimData.h>
#include <wr/wrBuoy.h>
#include <wr/wrCamera.h>
#include <wr/wrCredits.h>
#include <wr/wrhudmap.h>
#include <wr/wrIntroMovie.h>
#include <wr/wrjetskidraw.h>
#include <wr/wrLighthouse.h>
#include <wr/wrMain.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMemCard.h>
#include <wr/wrMusic.h>
#include <wr/wrNameEntry.h>
#include <wr/wrOpening.h>
#include <wr/wrPad.h>
#include <wr/wrRace.h>
#include <wr/wrReplay.h>
#include <wr/wrReset.h>
#include <wr/wrResult.h>
#include <wr/wrReward.h>
#include <wr/wrRider.h>
#include <wr/wrRumble.h>
#include <wr/wrSound.h>
#include <wr/wrStatus.h>
#include <wr/wrTransition.h>
#include <wr/wrTutorial.h>
#include <wr/wrViewport.h>
#include <wr/wrWeather.h>

// The main loop and the game state table, system and graphics init, the boot loading screen,
// frame begin/end, file loading helpers (DVD to main memory, main memory to ARAM) and the disc error screen.

extern u32 LastRetraceCount;
extern GXColor DiscErrorColors[2]; // disc error screen: background and message colors
extern FileContents AnimalsAllHeader; // the header of Animal/Animals.all, freed once parsed

// .sbss: the globals come out in reverse declaration order
GXRenderModeObj* pRenderMode;
OSHeapHandle MainHeap;
void* XfbB;
void* XfbA;
void* XfbToShow;
s32 DiscErrorSeekInProgress; // a seek issued when DVDCheckDisk fails, cleared by DiscErrorSeekCallback
s32 LoadFileInProgress;
FileContents ResidentFilesHeap; // private heap for light.bin, arrow.bin and HudData.bin, never freed
s32 ResidentFilesHeapUsed; // bytes used in ResidentFilesHeap
FileContents BootFilesHeap; // private heap for the other boot files, freed at the end of the loading screen
s32 BootFilesHeapUsed; // bytes used in BootFilesHeap
u32 GameStateFrameCounter;
s32 NextGameState;
s32 GameStateAfterTransition;
s32 RaceEndGameState;
s32 lbl_80690FE8;
s16 GameKind_80690fe6;
s8 FirstChampionshipRace;
TEXPalettePtr DiscErrorMsgTpl;
char* CurrentGameStateName;
s32 CurrentGameState;
void (*GameStateEndFunc)(void);
void (*GameStateDrawFunc)(void);
void (*GameStateUpdateFunc)(void);
void (*GameStateInitFunc)(void);
s16 PlayerWindowToRender;
s16 CourseDifficulty;
s16 WeatherIndex;
s16 CourseId;

// TPL files embedded in .data
static u8 CourseCharaVideoMaskTexPalette[0xD6A0] ATTRIBUTE_ALIGN(32) = {
#include "assets/CourseCharaVideoMaskTexPalette.inc"
};
static u8 DiscErrorMsgTexPalette[0x40E40] ATTRIBUTE_ALIGN(32) = {
#include "assets/DiscErrorMsgTexPalette.inc"
};
static u8 OpeningTexPalette[0x3E740] ATTRIBUTE_ALIGN(32) = {
#include "assets/OpeningTexPalette.inc"
};
static u8 FontTexPalette[0x4F640] ATTRIBUTE_ALIGN(32) = {
#include "assets/FontTexPalette.inc"
};

static char* MiscFileNames[9] = {
    "Misc/light.bin",   "Misc/arrow.bin",   "Menus/HudData.bin", "Misc/jsrgeous.all", "Misc/jsranim.all",
    "Misc/menuanim.all", "Misc/weather.bin", "Misc/texture.bin",  "Misc/jsrtplus.all",
};

Mtx IdentityMtx = {
    { 1.0f, 0.0f, 0.0f, 0.0f },
    { 0.0f, 1.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 1.0f, -1.0f },
};

// .bss: statics first, then the globals in order of first use.
static u8 lbl_80345DE0[0x38]; // TODO: unknown, no code in this TU uses it
static DVDFileInfo jsrtplusFileInfo;
static GXTexObj DiscErrorMsgTexObjs[6];
PADStatus PadStatus[PAD_MAX_CONTROLLERS];
u32 ButtonPressedBitfield[PAD_MAX_CONTROLLERS];
u32 PreviousButtonBitfield[PAD_MAX_CONTROLLERS];
s32 ButtonDownBitfield[PAD_MAX_CONTROLLERS];
u32 ButtonUpBitfield[PAD_MAX_CONTROLLERS];
DVDFileInfo courseEnvFileInfo[12];
FileContents MiscFileContents[12]; // fabricated name
AramFile TextureBinAramFiles[8];
Mtx44 ScreenOrthoProjMtx; // orthographic projection for the HUD
FileContents courseEnvFileContents[12];
Mtx CurViewMtx;

#define TOTAL_TPL 7

// TODO: in the RACE_STATE and REPLAY_STATE cases, the original reloads NextGameState after the
// GameKind.numPlayers check, where ours keeps the switch's value in a register (8 lines, 4 with
// registers masked; the other 2 are the name of the first .data object). Ours CSEs NextGameState in the IR
// across the if/else join (mwcc_whatif names only these two CSEs). The original did CSE the straight
// cases in the IR: with CSE off (a pragma) or a volatile NextGameState every case reloads it. The IR
// CSE drops an expression only after a call or a store through a pointer (mark_dependent_exprs in
// IroCSE.c), and the asm has neither in the if. Tried: != 1 with swapped branches, ternaries, a
// nested switch, < 2, the End store before or inside the if, u32/enum/s16 types for the two globals,
// defining them in the file, the case body, the if or the test (IsSinglePlayer(), GetNumPlayers())
// as static inlines, and the four function pointers as a struct.
// A store through a pointer anywhere in the case before the use (a probe) gives the original's reload
// (57 lines, 55 masked), so the original's IR saw a kill there; but every store in the case is a
// direct sda21 store to a separate 4-byte .sbss object (symbols.txt), so no struct can share one with
// NextGameState. GC/1.0, 1.1 and 1.2.5n compile it the same as 1.2.5.
// A store to a struct member is charged to the struct (IroVars_GetOperandVarRecord), so even a struct
// of the four pointers only kills expressions of that struct; one that also held NextGameState would
// kill it in the straight cases too. Also tried: the Init store after the if, local update/draw
// pointers chosen in the if. 1080 Avalanche's game loop is a different shape and doesn't help.
// Only a store whose address has a pointer cast gives the kill (*(void**)&GameStateDrawFunc, *(s32*)&...:
// 5 lines, 3 masked, for the RACE case alone); *&x, (&x)[0], a pointer local, an inline helper taking
// the slot's address, do/while(0) and dead code after a goto are folded first and change nothing.
// No struct can hold NextGameState and a stored pointer: .sbss objects are at most 8 bytes and they are
// 0x20 apart.
// The PAL main (GWRP01) reloads NextGameState in every case, and is otherwise the same: this source with
// #pragma opt_common_subs off around main, or with a cast store in every case's first line, gives every
// PAL instruction and register. So PAL had no CSE of it in any case; the change from US is in each case
// (12 more loads), but these two spellings, the only ones known, are compiler tricks. Our US source with
// that pragma, the switch value in a local used by the straight cases and NextGameState in RACE and REPLAY
// matches every US instruction (variants/wrMain/main.py, cseoff_local_straight); without the pragma the
// local changes nothing. CSE off for the whole file breaks WaveRaceHWInit, HandleDiscError and others,
// a volatile NextGameState breaks RunGameState, and no -O level turns CSE off (all from 2 up have it).
// #pragma global_optimizer off (no IR optimizer at all, as melee's lbsnap.c has under MUST_MATCH) with the
// same local also gives every US instruction (globaloptoff_local_straight), so it is no better evidence.
// Both still need the local that only the straight cases read, a fakematch by CLAUDE.md's rules.
// Also tried (2026-12-10), no change: the switch on a u32 or GameState local or on a cast (the IR CSE
// compares trees with is_typesame, and a load keeps its object's type), a block-scope extern
// NextGameState, a cast lvalue (void*)GameStateDrawFunc = (folded like *&x), the Current store in both
// branches (11/5), a one-trip loop around the if, and dead guards around a call before the use (if (0),
// while (0), a static const flag: each IR pass removes unreachable blocks before its CSE, and -O4's
// second pass would redo a CSE that the first missed). if (RaceStateDraw == NULL) is folded by neither
// the IR nor the back end (35/10). The permuter (8 minutes) found only logic changes: RunGameState moved,
// and REPLAY storing a local that is never set.
// Also tried (2026-12-16), no change to the reuse: casts on the RACE and REPLAY read ((u32), (GameState),
// (int), (long)), whose load stays the switch's tree; an OSReport guarded by a local flag, a chain of two
// locals or a flag set before the loop (each guard is removed before the CSE); the if inside for (one trip,
// or two with a break), while (1) or for (;;) with a break. rewrite_search finds nothing.
// Lead tested (2026-12-16), closed: IRO_Optimizer runs no IRO_RemoveUnreachable between the EvaluateConditionals
// just before the CSE and the CSE, so a block made dead there would leave the switch's load unavailable at the
// join. But -O4 runs two IR passes, and the second pass's own fixpoint loop and its RemoveUnreachable come
// before its CSE, so the condition would have to fold only after the second pass's first constant folding.
// A constant chain of locals or a loop-computed flag before the if or in the else folds early (no reload);
// an unrolled loop guarding a call stays in the code. IRO_CommonSubs also skips a use only when it is not a
// candidate (not Reffed, volatile, a call): nothing in the case's plain read can make it so.
// 2026-12-16: with wr/debugprint.h, print_probe (every read at every statement) lowers nothing, and the ledger's
// one print (in a one-trip loop) is far worse stripped (262) than as a call (8): a dead read can't kill the CSE.
// 2026-12-17: the ledger replayed in pairs on today's source finds nothing new: 0 only with the CSE-off or
// global-optimizer-off pragmas, 5/3 only with the cast store (diag_ptrstore, the same trick as voidptr).
// 2026-12-17 (wt3): no other pragma around main changes it (opt_propagation, loop_invariants, lifetimes, dead_code,
// unroll, strength_reduction, side_effects, optimization_level 3/4: 8/4; levels 0-2 and optimize_for_size: hundreds);
// GC/1.1p1 and 1.3 and later give hundreds of lines. The straight cases' Current store is not free to move: first
// in each case it gives 117. One RunGameState after the switch is not duplicated into the cases (424). A pointer local set
// before the if and stored through in both branches does give the reload (the IR folds *p only inside one block),
// but the stores stay li rX, sym@sda21; stw 0(rX) (6/6): only an address cast is folded back after the IR. An inline
// helper taking the slots' addresses (any parameter type) is folded by the inliner first: no change.
// 2026-12-17 (wt1): the back end can't be what reuses the switch's value: its value numbering forgets global loads at
// the bctr, so with the IR CSE off every case reloads (PAL, variants/wrMain/main.GWRP01.c). So the original's IR did
// CSE the straight cases and not RACE and REPLAY. Written as an if/else-if chain, main reloads in RACE and REPLAY like
// the original (the compares retype the load to int, so only the back end shares it, within single-predecessor
// blocks), but keeps no jump table (284). No change: the switch on (int), (u32) or (GameState), an int or GameState
// local switched on, CurrentGameState or NextGameState as int or GameState, RACE's read as + 0, | 0 or a cast, RACE and
// REPLAY as an inline helper taking the state as GameState or int (with or without RunGameState), and a redundant
// else if or second if on numPlayers (10 to 14). Range propagation is per block, so nothing in a case folds on the
// switched value.
// 2026-12-17 (wt2): a fresh rewrite from the asm alone gives today's source, with nothing more in RACE or REPLAY (no
// call, no store through a pointer, no macro); it only stores the default's CurrentGameState after the End store
// like the other cases, which costs 2 lines (10/4), also with the CSE-off spelling (2/0 against 0/0), so that
// order is the original's. <= 1, or > 1 with the branches swapped, is no better (10/6, 17/5).
// 2026-12-17 (wt2, the predecessor-less block lead, read in refs/mwcc): a block has no linear nodes (first == NULL) only
// after the pass-0 loop-invariant motion moves out a block that is one expression statement (IroUtil_MoveExprBefore);
// a reachable empty block passes its predecessors' expressions through, so only a block left with no predecessors
// can stop the CSE, and the last RemoveUnreachable before pass 0's CSE leaves one only if the "Second pass"
// EvaluateConditionals folds its branch. Nothing tried folds there: constant chains of 1 to 5 locals, unrolled loops
// that set a flag (each folds earlier or after the CSE, and each local adds 8 bytes of frame). A branch folded after
// that RemoveUnreachable keeps its code (`b L; bl OSReport` stays, from a one-trip loop with a call, which the unroller
// skips and whose call is the kill), so such a block would also have to hold no code. No change (8/4), in both cases:
// a comma expression in each branch, an empty statement, {} or do {} while (0) after the if, a block or if (1) around
// it, labels (unused, or a goto to the join or to the else), dead code after a goto, an empty else statement,
// stripped prints of constants, an address, a function or NextGameState in the branches or under if (numPlayers > 4);
// worse: the ternary as a statement (258), switch (numPlayers) (29/8), if (!= 1) ; else (14/8).
void main(void) {
    BootInit();
    WaveRaceHWInit();
    while (TRUE) {
        SmthDvdCheckDiskFailed = 0;
        switch (NextGameState) {
        case WAVE_STATE:
            GameStateInitFunc = WaveBGInit;
            GameStateUpdateFunc = WaveBGUpdate;
            GameStateDrawFunc = WaveBGDraw;
            GameStateEndFunc = WaveBGEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "WAVE STATE";
            RunGameState();
            break;
        case MEMORY_CARD_STATE:
            GameStateInitFunc = MemCardInit;
            GameStateUpdateFunc = MemCardUpdate;
            GameStateDrawFunc = MemCardDraw;
            GameStateEndFunc = MemCardEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "MEMORY CARD STATE";
            RunGameState();
            break;
        case INTRO_MOVIE_STATE:
            GameStateInitFunc = IntroMovieInit;
            GameStateUpdateFunc = IntroMovieUpdate;
            GameStateDrawFunc = IntroMovieDraw;
            GameStateEndFunc = IntroMovieEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "INTRO MOVIE STATE";
            RunGameState();
            break;
        case MENU_STATE:
            GameStateInitFunc = InitCourseMenu;
            GameStateUpdateFunc = MenuUpdate;
            GameStateDrawFunc = MenuDraw;
            GameStateEndFunc = CourseMenuEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "MENU STATE";
            RunGameState();
            break;
        case RACE_STATE:
            GameStateInitFunc = RaceStateInit;
            if (GameKind.numPlayers == 1) {
                GameStateUpdateFunc = RaceStateUpdate;
                GameStateDrawFunc = DefaultStateDraw;
            } else {
                GameStateUpdateFunc = DefaultStateUpdate;
                GameStateDrawFunc = RaceStateDraw;
            }
            GameStateEndFunc = DefaultStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "RACE STATE";
            RunGameState();
            break;
        case TUTORIAL_STATE_MAYBE:
            GameStateInitFunc = RaceStateInit;
            GameStateUpdateFunc = RaceStateUpdate;
            GameStateDrawFunc = DefaultStateDraw;
            GameStateEndFunc = DefaultStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "RACE STATE";
            RunGameState();
            break;
        case RESULT_STATE:
            GameStateInitFunc = ResultStateInit;
            GameStateUpdateFunc = ResultStateUpdate;
            GameStateDrawFunc = ResultStateDraw;
            GameStateEndFunc = ResultStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "RESULT STATE";
            RunGameState();
            break;
        case REPLAY_STATE:
            GameStateInitFunc = RaceStateInit;
            if (GameKind.numPlayers == 1) {
                GameStateUpdateFunc = RaceStateUpdate;
                GameStateDrawFunc = DefaultStateDraw;
            } else {
                GameStateUpdateFunc = DefaultStateUpdate;
                GameStateDrawFunc = RaceStateDraw;
            }
            GameStateEndFunc = DefaultStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "REPLAY STATE";
            RunGameState();
            break;
        case OPENING_STATE:
            GameStateInitFunc = OpeningStateInit;
            GameStateUpdateFunc = OpeningStateUpdate;
            GameStateDrawFunc = OpeningStateDraw;
            GameStateEndFunc = OpeningStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "OPENING STATE";
            RunGameState();
            break;
        case DEMO_STATE:
            GameStateInitFunc = RaceStateInit;
            GameStateUpdateFunc = RaceStateUpdate;
            GameStateDrawFunc = DefaultStateDraw;
            GameStateEndFunc = DefaultStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "DEMO STATE";
            RunGameState();
            break;
        case REWARD_STATE:
            GameStateInitFunc = RewardStateInit;
            GameStateUpdateFunc = RewardStateUpdate;
            GameStateDrawFunc = RewardStateDraw;
            GameStateEndFunc = RewardStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "REWARD STATE";
            RunGameState();
            break;
        case CREDITS_STATE:
            GameStateInitFunc = CreditsStateInit;
            GameStateUpdateFunc = CreditsStateUpdate;
            GameStateDrawFunc = CreditsStateDraw;
            GameStateEndFunc = CreditsStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "CREDITS STATE";
            RunGameState();
            break;
        case CREDITS2_STATE:
            GameStateInitFunc = CreditsStateInit;
            GameStateUpdateFunc = CreditsStateUpdate;
            GameStateDrawFunc = CreditsStateDraw;
            GameStateEndFunc = CreditsStateEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "CREDITS2 STATE";
            RunGameState();
            break;
        case PASSWORD_STATE:
            GameStateInitFunc = PasswordEntryInit;
            GameStateUpdateFunc = PasswordEntryUpdate;
            GameStateDrawFunc = PasswordEntryDraw;
            GameStateEndFunc = PasswordEntryEnd;
            CurrentGameState = NextGameState;
            CurrentGameStateName = "PASSWORD STATE";
            RunGameState();
            break;
        default:
            GameStateInitFunc = WaveBGInit;
            CurrentGameState = WAVE_STATE;
            GameStateUpdateFunc = WaveBGUpdate;
            GameStateDrawFunc = WaveBGDraw;
            GameStateEndFunc = WaveBGEnd;
            CurrentGameStateName = "WAVE STATE";
            RunGameState();
            break;
        }
    }
}

void RunGameState(void) {
    s32 i;
    PAD_STACK(8);

    InitRumble();
    if (GameStateInitFunc != NULL) {
        GameStateNonPausedFrameCounter = 0;
        GameStateFrameCounter = 0;
        GameStateInitFunc();
    }
    while (NextGameState == CurrentGameState) {
        CheckResetRequest(0);
        HandleDiscError();
        RecordOrPlaybackReplayInput(0);
        for (i = 0; i < PAD_MAX_CONTROLLERS; i++) {
            // In the tutorial, either button of a pair counts as both
            if ((NextGameState == RACE_STATE || NextGameState == TUTORIAL_STATE_MAYBE) && TutorialPhase != 0 &&
                TransitionStateMaybe == -1) {
                PadStatus[i].button = (PadStatus[i].button & (PAD_BUTTON_Y | PAD_BUTTON_B))
                                          ? PadStatus[i].button | (PAD_BUTTON_Y | PAD_BUTTON_B)
                                          : PadStatus[i].button;
                PadStatus[i].button = (PadStatus[i].button & (PAD_BUTTON_X | PAD_TRIGGER_Z))
                                          ? PadStatus[i].button | (PAD_BUTTON_X | PAD_TRIGGER_Z)
                                          : PadStatus[i].button;
            }
            PreviousButtonBitfield[i] = ButtonPressedBitfield[i];
            ButtonPressedBitfield[i] = PadStatus[i].button;
            ButtonDownBitfield[i] = ButtonPressedBitfield[i] & ~PreviousButtonBitfield[i];
            ButtonUpBitfield[i] = PreviousButtonBitfield[i] & ~ButtonPressedBitfield[i];
        }
        CopyPadsToPlayerInputs(0);
        BeginFrameGX();
        GameStateUpdateFunc();
        UpdateAudio();
        UpdateRumble();
        GameStateDrawFunc();
        RecordOrPlaybackReplayInput(1);
        PollPadsAndMapControllers();
        EndFrameAndPresent();
        GameStateFrameCounter = TransitionStateMaybe == -1 ? GameStateFrameCounter + 1 : GameStateFrameCounter;
        GameStateTimer += 1.0f / 30;
    }
    StopAllRumble();
    RenderEmptyFrame();
    if (GameStateEndFunc != NULL) {
        GameStateEndFunc();
    }
    if ((PrevScreenTransitionFlags & 0x60000000) == 0x60000000) {
        SetNextMenu(ScreenTransitionNextMenu, ScreenTransitionNextMenuUnusedArg);
    }
    PrevScreenTransitionFlags = 0;
    if (EndOfRacePhase == 3 || EndOfRacePhase == 1) {
        SetEndOfRacePhase(0);
    }
}

void RenderEmptyFrame(void) {
    BeginFrameGX();
    EndFrameAndPresent();
}

void BootInit(void) {
    SystemAndGraphicsInit(0);
    MemCardSystemInit();
    ResetGameModeMenuSettings();
}

void WaveRaceHWInit(void) {
    s32 i;
    s32 numFiles;
    u32 aramAddr;
    s32 frames;
    s32 stepsLeft;
    u32 startMs;

    GameStateTimer = 0.0f;
    InitWindowViewportsAndScissors();
    ResetCameraProximities();
    PADRead(PadStatus);
    ResetControllerAssignments();
    PollPadsAndMapControllers();
    CopyPadsToPlayerInputs(0);
    InitSinTable();
    anotherSRand(OSGetTime());
    CountAnimalTypes();
    NextGameState = -1;
    jsrtplusFileEntryNum = DVDConvertPathToEntrynum("Misc/jsrtplus.all");
    DVDFastOpen(jsrtplusFileEntryNum, &jsrtplusFileInfo);
    InitSound();

    // Size the two private heaps
    memset(&ResidentFilesHeap, 0, sizeof(FileContents));
    for (i = 0; i < 3; i++) {
        CheckResetRequest(1);
        DVDOpen(MiscFileNames[i], &courseEnvFileInfo[i]);
        ResidentFilesHeap.length += OSRoundUp32B(courseEnvFileInfo[i].length);
        DVDClose(&courseEnvFileInfo[i]);
    }
    memset(&BootFilesHeap, 0, sizeof(FileContents));
    for (; i < 9; i++) {
        CheckResetRequest(1);
        if (i == 8) {
            BootFilesHeap.length += 0xA0;
        } else {
            DVDOpen(MiscFileNames[i], &courseEnvFileInfo[i]);
            BootFilesHeap.length += OSRoundUp32B(courseEnvFileInfo[i].length);
            DVDClose(&courseEnvFileInfo[i]);
        }
    }
    ResidentFilesHeap.addr = OSAlloc(ResidentFilesHeap.length);
    BootFilesHeap.addr = OSAlloc(BootFilesHeap.length);
    BootFilesHeapUsed = 0;
    ResidentFilesHeapUsed = 0;
    memset(MiscFileContents, 0, 9 * sizeof(FileContents));

    WaveBGInit();
    PlayMusicStream(0, -1, 0, 1);
    LoadFileInProgress = 0;
    for (i = 0; i < 3; i++) {
        CheckResetRequest(1);
        LoadFileAsyncIntoPrivateHeap(MiscFileNames[i], &MiscFileContents[i], &courseEnvFileInfo[i], &ResidentFilesHeap,
                                     &ResidentFilesHeapUsed, LoadFileCallback);
    }
    for (; i < 9; i++) {
        CheckResetRequest(0);
        if (i == 8) {
            LoadFileHeaderAsyncIntoPrivateHeap(MiscFileNames[i], &MiscFileContents[i], &courseEnvFileInfo[i],
                                               &BootFilesHeap, &BootFilesHeapUsed, LoadFileCallback);
        } else {
            LoadFileAsyncIntoPrivateHeap(MiscFileNames[i], &MiscFileContents[i], &courseEnvFileInfo[i], &BootFilesHeap,
                                         &BootFilesHeapUsed, LoadFileCallback);
        }
    }
    LoadAnimalsAllHeaderAsync("Animal/Animals.all", &AnimalsAllHeader, &AnimalsAllHeaderFileInfo, LoadFileCallback);

    // Loading screen: one loading step per frame once the files are in
    frames = 0;
    stepsLeft = 20;
    while (WaveBGActive != 0 || LoadFileInProgress != 0 || stepsLeft > 0) {
        startMs = OSTicksToMilliseconds(OSGetTick());
        CheckResetRequest(0);
        HandleDiscError();
        WaveBGUpdate();
        UpdateMusicStream();
        UpdateMusicStream();
        if (LoadFileInProgress == 0 && stepsLeft > 0) {
            switch (20 - stepsLeft) {
            case 0:
            case 1:
            case 2:
            case 3:
                CopyJsrgeousToARAM(&MiscFileContents[3], 20 - stepsLeft);
                break;
            case 4:
            case 5:
            case 6:
            case 7:
            case 8:
            case 9:
            case 10:
            case 11:
                CopyJsranimToARAM(&MiscFileContents[4], 16 - stepsLeft);
                break;
            case 12:
                CopyMenuanimToARAM(&MiscFileContents[5]);
                break;
            case 13:
                // TODO: WeatherBinARAMAddr is declared as an s32 elsewhere, but this writes an AramFile
                CopyFromSRAMToARAM(&MiscFileContents[6], (AramFile*)&WeatherBinARAMAddr);
                break;
            case 14:
                // texture.bin: a header with the count and the offsets of the TPLs, then the TPLs
                numFiles = *(u32*)MiscFileContents[7].addr;
                if (numFiles != TOTAL_TPL - 1) {
                    OSReport("numFiles: %d | TOTAL_TPL: %d\n", numFiles, TOTAL_TPL);
                    OSPanic(__FILE__, 1460, "WaveRaceHWInit(): error reading texture.bin!!!");
                }
                for (i = 1; i < TOTAL_TPL; i++) {
                    if (i != TOTAL_TPL - 1) {
                        TextureBinAramFiles[i].length = OSRoundUp32B(*(u32*)((u8*)MiscFileContents[7].addr + (i + 1) * 4)) -
                                                 OSRoundUp32B(*(u32*)((u8*)MiscFileContents[7].addr + i * 4));
                    } else {
                        TextureBinAramFiles[i].length =
                            MiscFileContents[7].length - OSRoundUp32B(*(u32*)((u8*)MiscFileContents[7].addr + i * 4));
                    }
                }
                CopyFromSRAMToARAM(&MiscFileContents[7], &TextureBinAramFiles[0]);
                aramAddr = TextureBinAramFiles[0].aramAddr + OSRoundUp32B((numFiles + 1) * 4);
                for (i = 1; i < TOTAL_TPL; i++) {
                    TextureBinAramFiles[i].aramAddr = aramAddr;
                    aramAddr += TextureBinAramFiles[i].length;
                }
                break;
            case 15:
                ParseJsrtplusHeader(&MiscFileContents[8]);
                ParseAnimalsAllHeader(&AnimalsAllHeader);
                OSFreeToHeap(__OSCurrHeap, AnimalsAllHeader.addr);
                memset(&AnimalsAllHeader, 0, sizeof(FileContents));
                OSFreeToHeap(__OSCurrHeap, BootFilesHeap.addr);
                memset(&BootFilesHeap, 0, sizeof(FileContents));
                break;
            case 16:
                LoadSoundStateStack(1, 0);
                break;
            default:
                stepsLeft = 0;
                break;
            }
            stepsLeft--;
            WaveBGUpdate();
            while (OSTicksToMilliseconds(OSGetTick()) - startMs < 17) {
            }
        }
        frames++;
        BeginFrameGX();
        WaveBGDraw();
        VISetBlack(FALSE);
        EndFrameAndPresent();
        if (stepsLeft <= 0 && frames > 600) {
            WaveBGStateFlags |= 1;
        }
    }
    WaveBGEnd();
    LoadSoundStateStack(1, 0);

    InitHudData((u32**)&MiscFileContents[2].addr);
    SetupFonts((TEXPalettePtr)FontTexPalette);
    InitMaskTexture((TEXPalettePtr)CourseCharaVideoMaskTexPalette);
    InitSpriteFromTexPalette(&OpeningSprite, (TEXPalettePtr)OpeningTexPalette, "Opening.tpl");
    InitLighthouse(&MiscFileContents[0]);
    InitArrow(&MiscFileContents[1]);
    InitParticleTextures();
    InitWeatherParticleTextures();
    InitScreenTransitions();
    InitJetSkiSpecTextures();
    InitBuoyArrowTextures();
    InitRankIndicatorTextures();
    InitMiniMapArrowTexture();
}

void SystemAndGraphicsInit(s32 unused) {
    void* arenaHi;
    void* arenaLo;
    u32 fbSize;

    OSInit();
    OSInitFastCast();
    DVDInit();
    DVDChangeDir("WRdata");
    DEMOPadInit();
    VIInit();
    if (OSGetResetCode() == 0x80000000) {
        if (OSGetProgressiveMode() == 1 && VIGetDTVStatus()) {
            pRenderMode = &GXNtsc480Prog;
        } else {
            pRenderMode = &GXNtsc480IntDf;
        }
    } else {
        pRenderMode = &GXNtsc480IntDf;
    }
    VIConfigure(pRenderMode);
    VISetBlack(TRUE);
    VIFlush();
    VIWaitForRetrace();
    VIWaitForRetrace();
    MTXOrtho(ScreenOrthoProjMtx, 0.0f, pRenderMode->xfbHeight, 0.0f, pRenderMode->fbWidth, 0.1f, 10.0f);

    arenaLo = OSGetArenaLo();
    arenaHi = OSGetArenaHi();
    fbSize = ((u16)(pRenderMode->fbWidth + 15) & 0xFFF0) * pRenderMode->xfbHeight * 2;
    XfbB = (void*)OSRoundUp32B(arenaLo);
    XfbToShow = XfbB;
    XfbA = (void*)(((u32)XfbB + fbSize + 0x1F) & 0xFFFFFFE0);
    arenaLo = (void*)(((u32)XfbA + fbSize + 0x1F) & 0xFFFFFFE0);
    OSSetArenaLo(arenaLo);
    arenaLo = OSInitAlloc(arenaLo, arenaHi, 2);
    arenaLo = (void*)OSRoundUp32B(arenaLo);
    OSSetArenaLo(arenaLo);
    arenaHi = (void*)(((u32)arenaHi & 0xFFFFFFE0) - 500 * 1024);
    MainHeap = OSCreateHeap(arenaLo, arenaHi);
    OSSetCurrentHeap(MainHeap);
    OSSetArenaLo(arenaLo = arenaHi);

    GXInit(OSAlloc(0x100000), 0x100000);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
    GXSetDispCopySrc(0, 0, pRenderMode->fbWidth, pRenderMode->efbHeight);
    GXSetDispCopyDst(pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXSetDispCopyYScale((f32)pRenderMode->xfbHeight / (f32)pRenderMode->efbHeight);
    GXSetCopyFilter(pRenderMode->aa, pRenderMode->sample_pattern, GX_TRUE, pRenderMode->vfilter);
    GXSetCopyClear(BlackColor, 0xFFFFFF);
    GXSetPixelFmt(GX_PF_RGB8_Z24, GX_ZC_LINEAR);
    GXSetDispCopyGamma(GX_GM_1_0);
    GXCopyDisp(XfbB, GX_TRUE);
    GXCopyDisp(XfbB, GX_TRUE);
    GXSetDrawDone();
    GXSetDrawSync(0xB000);
    InitDiscErrorMsgTextures();
}

void BeginFrameGX(void) {
    void* readPtr;
    void* writePtr;

    GXFlush();
    GXGetFifoPtrs(GXGetCPUFifo(), &readPtr, &writePtr);
    GXEnableBreakPt(writePtr);
    GXSetDrawSync(0xB001);
    GXInvalidateTexAll();
    GXInvalidateVtxCache();
}

void EndFrameAndPresent(void) {
    u32 retraces;

    if (XfbToShow == XfbB) {
        if (ClearEFBOnCopy == 1) {
            GXCopyDisp(XfbA, GX_TRUE);
        } else {
            GXCopyDisp(XfbA, GX_FALSE);
        }
    } else {
        if (ClearEFBOnCopy == 1) {
            GXCopyDisp(XfbB, GX_TRUE);
        } else {
            GXCopyDisp(XfbB, GX_FALSE);
        }
    }
    GXSetDrawSync(0xB000);
    while (GXReadDrawSync() != 0xB000) {
    }
    retraces = (NextGameState == -1 || NextGameState == WAVE_STATE) ? 1 : 2;
    while (VIGetRetraceCount() - LastRetraceCount < retraces) {
    }
    LastRetraceCount = VIGetRetraceCount();
    VISetNextFrameBuffer(XfbToShow);
    VIFlush();
    VIWaitForRetrace();
    XfbToShow = XfbToShow == XfbB ? XfbA : XfbB;
}

void LoadFileCallback(s32 result, DVDFileInfo* fileInfo) {
    if (result != -1) {
        LoadFileInProgress--;
        DVDClose(fileInfo);
    }
}

void LoadFileAsync(char* filename, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback) {
    if (!DVDOpen(filename, fileInfo)) {
        OSPanic(__FILE__, 2381, "Can't open file!!!");
    }
    dest->length = OSRoundUp32B(fileInfo->length);
    if ((dest->addr = OSAlloc(dest->length)) == NULL) {
        OSPanic(__FILE__, 2389, "Can't allocate memory");
    }
    if (DVDReadAsyncPrio(fileInfo, dest->addr, dest->length, 0, callback, 2) != TRUE) {
        OSPanic(__FILE__, 2395, "READ ERROR - FILE");
    }
    LoadFileInProgress++;
}

void CopyFileFragmentFromDVDToSRAM(FileContents* fragment, FileContents* dest, DVDFileInfo* fileInfo,
                                   DVDCallback callback) {
    dest->length = OSRoundUp32B(fragment->length);
    if ((dest->addr = OSAlloc(dest->length)) == NULL) {
        OSPanic(__FILE__, 2415, "Can't allocate memory");
    }
    // fragment->addr is the offset in the file
    if (DVDReadAsyncPrio(fileInfo, dest->addr, dest->length, (s32)fragment->addr, callback, 2) != TRUE) {
        OSPanic(__FILE__, 2420, "READ ERROR - CopyFileFragmentFromDVDToSRAM");
    }
    LoadFileInProgress++;
}

// TODO: the heap size is compared signed, so the heap may not really be a FileContents
void LoadFileAsyncIntoPrivateHeap(char* filename, FileContents* dest, DVDFileInfo* fileInfo, FileContents* heap,
                                  s32* used, DVDCallback callback) {
    if (!DVDOpen(filename, fileInfo)) {
        OSPanic(__FILE__, 2487, "Can't open file!!!");
    }
    dest->length = OSRoundUp32B(fileInfo->length);
    if (*used >= (s32)heap->length) {
        OSPanic(__FILE__, 2494, "Prasanna's private heap is empty");
    }
    dest->addr = (u8*)heap->addr + *used;
    if (DVDReadAsyncPrio(fileInfo, dest->addr, dest->length, 0, callback, 2) != TRUE) {
        OSPanic(__FILE__, 2502, "READ ERROR - FILE");
    }
    *used += dest->length;
    LoadFileInProgress++;
}

void LoadFileHeaderAsyncIntoPrivateHeap(char* filename, FileContents* dest, DVDFileInfo* fileInfo,
                                        FileContents* heap, s32* used, DVDCallback callback) {
    if (!DVDOpen(filename, fileInfo)) {
        OSPanic(__FILE__, 2524, "Can't open file!!!");
    }
    JsrtplusFileSize = fileInfo->length;
    dest->length = 0xA0;
    if (*used >= (s32)heap->length) {
        OSPanic(__FILE__, 2532, "Prasanna's private heap is empty");
    }
    dest->addr = (u8*)heap->addr + *used;
    if (DVDReadAsyncPrio(fileInfo, dest->addr, dest->length, 0, callback, 2) != TRUE) {
        OSPanic(__FILE__, 2540, "READ ERROR - FILE");
    }
    *used += dest->length;
    LoadFileInProgress++;
}

void LoadAnimalsAllHeaderAsync(char* filename, FileContents* dest, DVDFileInfo* fileInfo, DVDCallback callback) {
    if (!DVDOpen(filename, fileInfo)) {
        OSPanic(__FILE__, 2560, "Can't open file!!!");
    }
    AnimalsAllFileSize = fileInfo->length;
    dest->length = 0x160;
    dest->addr = OSAlloc(dest->length);
    if (dest->addr == NULL) {
        OSPanic(__FILE__, 2577, "Can't allocate memory");
    }
    if (DVDReadAsyncPrio(fileInfo, dest->addr, dest->length, 0, callback, 2) != TRUE) {
        OSPanic(__FILE__, 2584, "READ ERROR - FILE");
    }
    LoadFileInProgress++;
}

void CopyFromSRAMToARAM(FileContents* src, AramFile* dest) {
    DCStoreRange(src->addr, src->length);
    dest->aramAddr = AramAllocCursor;
    dest->length = src->length;
    ARStartDMA(ARAM_DIR_MRAM_TO_ARAM, (u32)src->addr, AramAllocCursor, src->length);
    while (ARGetDMAStatus()) {
    }
    AramAllocCursor += src->length;
    if (AramAllocCursor >= 0x1000000) {
        OSPanic(__FILE__, 2643, "CopyFromSRAMToARAM(): Crossing 16MB ARAM boundary!!!");
    }
}

void CopyToARAMSync(void* src, AramFile* dest) {
    DCStoreRange(src, dest->length);
    ARStartDMA(ARAM_DIR_MRAM_TO_ARAM, (u32)src, dest->aramAddr, dest->length);
    while (ARGetDMAStatus()) {
    }
}

void* CopyARAMToSRAM(u32 aramAddr, u32 length) {
    void* dest = OSAlloc(length);

    if (dest == NULL) {
        OSReport("CopyARAMToSRAM: Can't allocate memory: %d\n", length);
        OSPanic(__FILE__, 2699, "CopyARAMToSRAM: Can't allocate memory");
    }
    DCInvalidateRange(dest, length);
    ARStartDMA(ARAM_DIR_ARAM_TO_MRAM, (u32)dest, aramAddr, length);
    while (ARGetDMAStatus()) {
    }
    return dest;
}

void DiscErrorSeekCallback(s32 result, DVDFileInfo* fileInfo) {
    if (result != -1) {
        DVDClose(fileInfo);
        DiscErrorSeekInProgress--;
    }
}

void HandleDiscError(void) {
    PADStatus pads[PAD_MAX_CONTROLLERS];
    s32 status;
    s32 shownStatus = 0;
    s32 error = FALSE;
    s32 fade = 0;
    s32 paused = FALSE;

    while (TRUE) {
        if (error || !DVDCheckDisk()) {
            PADRead(pads);
            if ((pads[0].button & (PAD_BUTTON_START | PAD_BUTTON_X | PAD_BUTTON_B)) ==
                (PAD_BUTTON_START | PAD_BUTTON_X | PAD_BUTTON_B)) {
                ResetComboStartRetrace = ResetComboStartRetrace == 0 ? VIGetRetraceCount() : ResetComboStartRetrace;
            } else {
                ResetComboStartRetrace = 0;
            }
        }
        CheckResetRequest(0);
        status = DVDGetDriveStatus();
        error = status == DVD_STATE_NO_DISK || status == DVD_STATE_COVER_OPEN || status == DVD_STATE_WRONG_DISK ||
                status == DVD_STATE_RETRY || status == DVD_STATE_FATAL_ERROR;
        if (error == FALSE && fade == 0) {
            if (DVDCheckDisk() != TRUE) {
                if (DiscErrorSeekInProgress == 0) {
                    DiscErrorSeekInProgress = 1;
                    DVDSeekAsyncPrio(&jsrtplusFileInfo, 0, DiscErrorSeekCallback, 2);
                    status = DVDGetDriveStatus();
                    error = status == DVD_STATE_NO_DISK || status == DVD_STATE_COVER_OPEN ||
                            status == DVD_STATE_WRONG_DISK || status == DVD_STATE_RETRY || status == DVD_STATE_FATAL_ERROR;
                }
            } else {
                // fade is always 0 here, so ResumeRumbleAfterPause is never called
                if (fade != 0) {
                    ResumeRumbleAfterPause();
                }
                if (paused) {
                    sndMasterVolume(MusicVolSetting, 0, 1, 0);
                    sndMasterVolume(127, 0, 0, 1);
                }
                if (shownStatus != 0 && NextGameState == INTRO_MOVIE_STATE) {
                    PadStatus[0].button |= PAD_BUTTON_A;
                }
                return;
            }
        }
        PauseGame();
        if (!paused) {
            paused = TRUE;
            sndMasterVolume(0, 0, 1, 1);
        }
        DiscErrorColors[0].r = DiscErrorColors[0].g = DiscErrorColors[0].b = DiscErrorColors[0].a = 255.0f * fade / 60;
        DiscErrorColors[1].r = DiscErrorColors[1].g = DiscErrorColors[1].b = 64.0f * fade / 60;
        DiscErrorColors[1].a = 255.0f * fade / 60;
        if (error == TRUE) {
            fade = fade >= 60 ? 60 : fade + 1;
            shownStatus = status;
        } else {
            fade = fade <= 0 ? 0 : fade - 1;
            status = shownStatus;
        }
        switch (status) {
        case DVD_STATE_NO_DISK:
            DrawDiscErrorScreen(&DiscErrorMsgTexObjs[1], 168, 215);
            break;
        case DVD_STATE_COVER_OPEN:
            DrawDiscErrorScreen(&DiscErrorMsgTexObjs[0], 100, 225);
            break;
        case DVD_STATE_WRONG_DISK:
            DrawDiscErrorScreen(&DiscErrorMsgTexObjs[2], 100, 208);
            break;
        case DVD_STATE_RETRY:
            DrawDiscErrorScreen(&DiscErrorMsgTexObjs[3], 111, 207);
            break;
        case DVD_STATE_FATAL_ERROR:
            DrawDiscErrorScreen(&DiscErrorMsgTexObjs[4], 104, 210);
            break;
        }
    }
}

void InitDiscErrorMsgTextures(void) {
    s32 i;
    TEXDescriptorPtr desc;

    DiscErrorMsgTpl = (TEXPalettePtr)DiscErrorMsgTexPalette;
    UnpackTexPalette(DiscErrorMsgTpl);
    if (DiscErrorMsgTpl->numDescriptors != 6) {
        OSReport("Can't allocate memory for %d GXTexObj!!!\n", DiscErrorMsgTpl->numDescriptors);
        OSPanic(__FILE__, 2926, "Memory allocation failed");
    }
    for (i = 0; i < 6; i++) {
        desc = TEXGet(DiscErrorMsgTpl, i);
        GXInitTexObj(&DiscErrorMsgTexObjs[i], desc->textureHeader->data, desc->textureHeader->width,
                     desc->textureHeader->height, (GXTexFmt)desc->textureHeader->format, GX_CLAMP, GX_CLAMP, GX_FALSE);
        GXInitTexObjLOD(&DiscErrorMsgTexObjs[i], GX_LINEAR, GX_LINEAR, desc->textureHeader->minLOD,
                        desc->textureHeader->maxLOD, desc->textureHeader->LODBias, GX_FALSE,
                        desc->textureHeader->edgeLODEnable, GX_ANISO_1);
    }
}

void DrawDiscErrorScreen(GXTexObj* tex, s32 x, s32 y) {
    GXTexObj* bg;

    BeginFrameGX();
    GXSetProjection(ScreenOrthoProjMtx, GX_ORTHOGRAPHIC);
    GXLoadPosMtxImm(IdentityMtx, GX_PNMTX0);
    GXSetViewport(0.0f, 0.0f, pRenderMode->fbWidth, pRenderMode->xfbHeight, 0.0f, 1.0f);
    GXSetScissor(0, 0, pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXSetScissorBoxOffset(0, 0);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetCopyClear(BlackColor, 0xFFFFFF);

    // Black screen
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(0.0f, 0.0f);
    GXColor4u8(0, 0, 0, 0xFF);
    GXPosition2f32(0.0f, pRenderMode->xfbHeight);
    GXColor4u8(0, 0, 0, 0xFF);
    GXPosition2f32(pRenderMode->fbWidth, pRenderMode->xfbHeight);
    GXColor4u8(0, 0, 0, 0xFF);
    GXPosition2f32(pRenderMode->fbWidth, 0.0f);
    GXColor4u8(0, 0, 0, 0xFF);

    // Background, then the message
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    bg = &DiscErrorMsgTexObjs[5];
    GXLoadTexObj(bg, GX_TEXMAP0);
    GXSetChanMatColor(GX_COLOR0A0, DiscErrorColors[0]);
    DrawTexturedQuad2D(80.0f, 160.0f, GXGetTexObjWidth(bg), GXGetTexObjHeight(bg));
    GXLoadTexObj(tex, GX_TEXMAP0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_ONE, GX_LO_NOOP);
    GXSetChanMatColor(GX_COLOR0A0, DiscErrorColors[1]);
    DrawTexturedQuad2D(x, y, GXGetTexObjWidth(tex), GXGetTexObjHeight(tex));
    VISetBlack(FALSE);
    EndFrameAndPresent();
}

void DrawTexturedQuad2D(f32 x, f32 y, f32 width, f32 height) {
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y);
    GXTexCoord2f32(0.0f, 0.0f);
    GXPosition2f32(x, y + height);
    GXTexCoord2f32(0.0f, 1.0f);
    GXPosition2f32(x + width, y + height);
    GXTexCoord2f32(1.0f, 1.0f);
    GXPosition2f32(x + width, y);
    GXTexCoord2f32(1.0f, 0.0f);
}

void ResetGXDrawState(void) {
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetZCompLoc(GX_TRUE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetNumChans(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
}
