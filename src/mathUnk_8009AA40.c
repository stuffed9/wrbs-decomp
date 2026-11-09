#include <dolphin.h>
#include <wr/mathUnk_8009AA40.h>

// MTXLookAt with the eye, target and up vectors passed as floats (gluLookAt order).
void MTXLookAtFromFloats(Mtx m, f32 eyeX, f32 eyeY, f32 eyeZ, f32 targetX, f32 targetY, f32 targetZ, f32 upX,
                         f32 upY, f32 upZ) {
    Point3d eye;
    Point3d target;
    Vec up;

    eye.x = eyeX;
    eye.y = eyeY;
    eye.z = eyeZ;
    target.x = targetX;
    target.y = targetY;
    target.z = targetZ;
    up.x = upX;
    up.y = upY;
    up.z = upZ;
    C_MTXLookAt(m, &eye, &up, &target);
}
