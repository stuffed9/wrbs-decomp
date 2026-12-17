#include <dolphin.h>
#include <wr/jetski.h>
#include <wr/wrjetski.h>
#include <wr/wrRiderJointModes.h>

// fabricated: the file name. This is a TU of its own: the 4 zero bytes before its jump tables in .data
// are the padding at the end of wrAnimData.c's .data (see todo.md).

// the modes of the toe and finger joints and the two blend flags for one range of frames of
// SetRiderJointModesForAnimFrame.
// Only the values that differ from the defaults set at its top make code: the original stores them in this order
// and never stores a default, so the source was probably generated from a table or written with a macro like this.
#define MODES(leftToe, rightToe, leftFingers, rightFingers, blendA, blendB) \
    {                                                                       \
        if ((leftToe) != 4) {                                               \
            joints[JOINT_LEFT_TOE].mode = (leftToe);                        \
        }                                                                   \
        if ((rightToe) != 4) {                                              \
            joints[JOINT_RIGHT_TOE].mode = (rightToe);                      \
        }                                                                   \
        if ((leftFingers) != 2) {                                           \
            joints[JOINT_LEFT_FINGERS].mode = (leftFingers);                \
        }                                                                   \
        if ((rightFingers) != 3) {                                          \
            joints[JOINT_RIGHT_FINGERS].mode = (rightFingers);              \
        }                                                                   \
        if ((blendA) != 1) {                                                \
            *outBlendA = (blendA);                                          \
        }                                                                   \
        if ((blendB) != 1) {                                                \
            *outBlendB = (blendB);                                          \
        }                                                                   \
    }

// Sets the modes of the rider's finger and toe joints and the two arm IK flags of BuildPoseFromAnimWithArmIK,
// per character, animation and frame range.
// Each animation is a ladder of frame ranges, and each range sets all six values with MODES.
// TODO: name the characters (the outer case labels).
void SetRiderJointModesForAnimFrame(s32 playerId, RiderAnim anim, s32 frame, s32* outBlendA, s32* outBlendB) {
    JetSki* jetSki = &JetSkis[playerId];
    RiderJoint* joints = jetSki->riderJoints;

    joints[JOINT_LEFT_TOE].mode = 4;
    joints[JOINT_RIGHT_TOE].mode = 4;
    joints[JOINT_LEFT_FINGERS].mode = 2;
    joints[JOINT_RIGHT_FINGERS].mode = 3;
    *outBlendA = 1;
    *outBlendB = 1;
    switch (jetSki->character) {
    case 0:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(0, 0, 1, 3, 0, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 0, 2, 0, 1);
                return;
            }
            if (frame < 83) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 93) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 114) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 27) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 96) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 116) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 132) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 22) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 65) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 17) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 44) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 77) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 86) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 70) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 35) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 120) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 138) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 100) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 34) {
                MODES(4, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 37) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 128) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 34) {
                MODES(4, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 37) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 103) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 8) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 55) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 72) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 81) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 2) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 7) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 59) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 73) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 5) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 22) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 25) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 6) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(0, 0, 1, 0, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                MODES(4, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(4, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 55) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 81) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 96) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 0, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 57) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            MODES(4, 0, 2, 1, 1, 0);
            return;
        }
        return;
    case 1:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 6) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(4, 4, 1, 0, 0, 1);
                return;
            }
            if (frame < 18) {
                MODES(1, 4, 1, 0, 0, 1);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 3, 2, 1, 1);
                return;
            }
            if (frame < 94) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 104) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 133) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 143) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 95) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 119) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 3, 1, 1);
                return;
            }
            MODES(1, 1, 0, 3, 1, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 62) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 75) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 93) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 101) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 86) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 99) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 116) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 47) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 110) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 45) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 142) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 0, 1, 1, 0);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 45) {
                MODES(4, 4, 0, 1, 1, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 10) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 76) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(0, 0, 1, 3, 0, 1);
                return;
            }
            if (frame < 49) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 66) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 67) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 74) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 86) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 100) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 35) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 14) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 69) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 75) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 3) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 23) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 32) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 100) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 111) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 63) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 87) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 98) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 113) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            MODES(4, 4, 2, 1, 1, 0);
            return;
        }
        return;
    case 2:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 14) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 76) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 85) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 100) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 104) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 114) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 1) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 89) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 134) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 16) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 55) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 62) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 70) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 13) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 72) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 85) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 92) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 97) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 5) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 131) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 145) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 150) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 7) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 12) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 136) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 101) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 22) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 131) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 86) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 13) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 69) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 57) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 93) {
                MODES(4, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 98) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 6) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 17) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 67) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 34) {
                MODES(0, 0, 1, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 69) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 88) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 95) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 22) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 74) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 83) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 38) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 38) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            MODES(4, 4, 1, 1, 0, 0);
            return;
        }
        return;
    case 3:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 0, 0, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 2, 0, 1);
                return;
            }
            if (frame < 84) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 92) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 113) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 111) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 123) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 9) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 54) {
                MODES(1, 4, 0, 3, 0, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 65) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 4) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 9) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 74) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 86) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 94) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 97) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 75) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 84) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 41) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 61) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 73) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 104) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 107) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 132) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 144) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 11) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 68) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 7) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 28) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 73) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 106) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 24) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            MODES(4, 4, 1, 3, 0, 1);
            return;
        }
        return;
    case 4:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 6) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 13) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 18) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 48) {
                MODES(0, 0, 1, 2, 0, 1);
                return;
            }
            if (frame < 85) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 94) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 110) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 113) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 125) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 99) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 121) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 139) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 13) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 49) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 66) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 66) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 75) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 46) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 89) {
                MODES(1, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 101) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 35) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 50) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 125) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 139) {
                MODES(4, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 89) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 83) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 111) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 124) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 6) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(1, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 55) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 71) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 8) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 7) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 72) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 100) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 110) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 3) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 17) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 61) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 78) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 85) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 104) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            MODES(4, 4, 2, 1, 1, 0);
            return;
        }
        return;
    case 5:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 16) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 3, 0, 1, 1);
                return;
            }
            if (frame < 68) {
                MODES(1, 1, 3, 2, 1, 1);
                return;
            }
            if (frame < 69) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 84) {
                MODES(1, 1, 3, 2, 1, 1);
                return;
            }
            if (frame < 91) {
                MODES(1, 1, 1, 2, 0, 1);
                return;
            }
            if (frame < 106) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 114) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 134) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 115) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 129) {
                MODES(1, 1, 0, 1, 1, 0);
                return;
            }
            if (frame < 139) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            MODES(1, 1, 2, 3, 1, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 35) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 78) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 90) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 26) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 42) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 71) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 46) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 101) {
                MODES(0, 1, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 44) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 131) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 1, 0, 0, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 143) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 60) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 86) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 128) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 15) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 61) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 51) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 40) {
                MODES(0, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 64) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 79) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(0, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 20) {
                MODES(1, 4, 0, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 106) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 25) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 41) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 54) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 108) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            MODES(4, 4, 1, 3, 0, 1);
            return;
        }
        return;
    case 6:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 11) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 16) {
                MODES(4, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 23) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 37) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 52) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 67) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 74) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 77) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 90) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 1, 2, 0, 1, 0);
                return;
            }
            if (frame < 103) {
                MODES(4, 4, 2, 0, 1, 0);
                return;
            }
            if (frame < 107) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 30) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 65) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 103) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 113) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 118) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 16) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 52) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 60) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 70) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 3) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 22) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 71) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 82) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 97) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 60) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 26) {
                MODES(4, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 92) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 138) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 104) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 82) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 0, 1, 0);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 25) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 76) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 61) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 20) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 57) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 77) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 94) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 14) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(0, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 50) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 61) {
                MODES(1, 4, 1, 0, 0, 0);
                return;
            }
            if (frame < 65) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 3) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 4) {
                MODES(4, 4, 1, 0, 0, 0);
                return;
            }
            if (frame < 19) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 23) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 27) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 12) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 46) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 58) {
                MODES(1, 0, 0, 1, 0, 0);
                return;
            }
            if (frame < 66) {
                MODES(1, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 75) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 81) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 3) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 26) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 9) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 18) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 49) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 22) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 24) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            MODES(4, 4, 1, 1, 0, 0);
            return;
        }
        return;
    case 7:
        switch (anim) {
        case ANIM_BACKWARDS:
            if (frame < 4) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 15) {
                MODES(4, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 38) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 82) {
                MODES(0, 0, 3, 2, 1, 1);
                return;
            }
            if (frame < 95) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 101) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 107) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 115) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 129) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_JANKY:
            if (frame < 14) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_WAVE_CROWD:
            if (frame < 102) {
                MODES(1, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 119) {
                MODES(1, 1, 0, 0, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            MODES(1, 1, 0, 3, 0, 1);
            return;
        case ANIM_GET_UP_FAST:
            if (frame < 19) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 78) {
                MODES(1, 1, 1, 3, 0, 1);
                return;
            }
            if (frame < 81) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 86) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_GET_UP_STRUGGLE:
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 0, 1, 0, 0);
                return;
            }
            if (frame < 79) {
                MODES(1, 1, 0, 3, 0, 1);
                return;
            }
            if (frame < 86) {
                MODES(0, 0, 0, 3, 0, 1);
                return;
            }
            if (frame < 94) {
                MODES(0, 1, 1, 0, 0, 1);
                return;
            }
            if (frame < 101) {
                MODES(1, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 109) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_IDLE:
            if (frame < 79) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_BIG:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 64) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 67) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 139) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 44) {
                MODES(4, 4, 0, 1, 1, 0);
                return;
            }
            if (frame < 107) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 119) {
                MODES(4, 4, 0, 0, 0, 0);
                return;
            }
            return;
        case ANIM_SAD:
            if (frame < 149) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RETIRE:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 56) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 97) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 111) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 149) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            MODES(1, 1, 1, 1, 0, 0);
            return;
        case ANIM_HANDSTAND:
            if (frame < 8) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 14) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 74) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_STANDING:
            if (frame < 7) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 27) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 36) {
                MODES(0, 0, 2, 3, 1, 1);
                return;
            }
            if (frame < 47) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            if (frame < 58) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 59) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 60) {
                MODES(0, 0, 0, 0, 1, 1);
                return;
            }
            if (frame < 80) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 91) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 95) {
                MODES(1, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(1, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_HEEL_CLICKER:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 31) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_CELEBRATE_SMALL:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 21) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_BULLET:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 10) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 39) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 40) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 53) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 63) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 69) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 80) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_LEFT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_RIGHT_CANCAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 30) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_NACNAC:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 4) {
                MODES(4, 0, 2, 1, 1, 0);
                return;
            }
            if (frame < 20) {
                MODES(4, 1, 1, 0, 0, 0);
                return;
            }
            if (frame < 21) {
                MODES(4, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 24) {
                MODES(4, 1, 2, 1, 1, 0);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_COWBOY:
            if (frame < 5) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 9) {
                MODES(4, 4, 0, 0, 1, 1);
                return;
            }
            if (frame < 15) {
                MODES(1, 1, 0, 0, 1, 1);
                return;
            }
            if (frame < 32) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 45) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 57) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 68) {
                MODES(0, 0, 1, 1, 0, 0);
                return;
            }
            if (frame < 70) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 87) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 99) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            if (frame < 106) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_SUPERMAN:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 33) {
                MODES(1, 1, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_FLIP_SUB:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 19) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 29) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 43) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 56) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 65) {
                MODES(0, 0, 0, 0, 0, 0);
                return;
            }
            if (frame < 83) {
                MODES(1, 1, 1, 1, 0, 0);
                return;
            }
            if (frame < 93) {
                MODES(1, 1, 0, 0, 0, 0);
                return;
            }
            if (frame < 102) {
                MODES(4, 4, 1, 1, 0, 0);
                return;
            }
            if (frame < 112) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 28) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_OVERTAKE_WAVE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 28) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_LEFT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 1, 3, 0, 1);
                return;
            }
            return;
        case ANIM_DODGE_RIGHT:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 29) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            return;
        case ANIM_CELEBRATE_WAVE_CROWD:
            if (frame < 1) {
                MODES(4, 4, 2, 3, 1, 1);
                return;
            }
            if (frame < 54) {
                MODES(4, 4, 2, 1, 1, 0);
                return;
            }
            MODES(4, 4, 2, 1, 1, 0);
            return;
        }
        return;
    }
}
