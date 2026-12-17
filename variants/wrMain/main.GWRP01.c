// main as the PAL build (GWRP01, 80006780) has it, for version_diff.py --against and mwcc_whatif.py --against-version.
// The same source as GWRE01's but for the const of main's NextGameState declaration. PAL loads NextGameState again
// in every case (12 more words), where GWRE01 does only in RACE and REPLAY: the IR optimizer shares no load in either
// build (the switch's load is an int, the cases' reads a GameState), and the backend's value numbering keeps a load
// across the bctr only for a const object (invalidate_object_indices, ValueNumbering.c).
// This text gives every PAL instruction and register. GWRJ01 and WR0925KUS have the same code as GWRE01.
void main(void) {
    extern GameState NextGameState;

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
