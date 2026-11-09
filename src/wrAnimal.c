#include "types.h"
#include <wr/wrAnimal.h>

f32 Normalize0_360(f32 angle) {
    while (angle >= 360.0f) {
        angle -= 360.0f;
    }
    while (angle < 0.0f) {
        angle += 360.0f;
    }
    return angle;
}
