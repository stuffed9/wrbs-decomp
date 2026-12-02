#ifndef WR_MACROS_H
#define WR_MACROS_H

// fabricated: outside the rider code, which uses `fabsf`, the game takes absolute values with a compare and a
// branch, and often repeats the expression in both arms, as a macro does.
// It works on floats and on integers; the 0 is converted to the operand's type.
// wave.c, waveBG.c and wrMemCard.c have a branchless integer ABS of their own and don't include this.
#define ABS(x) ((x) >= 0 ? (x) : -(x))

#endif // WR_MACROS_H
