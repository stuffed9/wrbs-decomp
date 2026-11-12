#ifndef WR_GAMESTATE_H
#define WR_GAMESTATE_H

// The game states that main switches between (NextGameState, CurrentGameState).
// The names come from the strings in main's state table ("WAVE STATE", "MEMORY CARD STATE"...).
typedef enum GameState {
    WAVE_STATE = 0,
    INTRO_MOVIE_STATE = 1,
    DEMO_STATE = 2,
    MEMORY_CARD_STATE = 3,
    MENU_STATE = 4,
    RACE_STATE = 5,
    RESULT_STATE = 6,
    STATE_7 = 7, // main handles it like an unknown state
    REPLAY_STATE = 8,
    OPENING_STATE = 9,
    REWARD_STATE = 10,
    CREDITS_STATE = 11,
    CREDITS2_STATE = 12,
    PASSWORD_STATE = 13,
    TUTORIAL_STATE_MAYBE = 14, // runs the race functions, named "RACE STATE"
    NO_PENDING_STATE_MAYBE = 15
} GameState;

#endif // WR_GAMESTATE_H
