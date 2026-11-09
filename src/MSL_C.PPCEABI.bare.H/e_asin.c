// Only this out-of-line copy of math.h's fabs survived the linker: asin itself is unused (pikmin has the rest).
double fabs__Fd(double x) {
    return __fabs(x);
}
