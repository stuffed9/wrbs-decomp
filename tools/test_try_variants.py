#!/usr/bin/env python3
"""Tests of try_variants.py's --permute-block dependence analysis (no compiler needed).

usage: test_try_variants.py
Each case is a block of statements in a small function, with the number of legal orders it must have and orders
that must be refused (as lists of statement indices). Run it after changing the analysis.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import try_variants  # noqa: E402

HEAD = """typedef float f32;
typedef struct Foo { f32 a, b; f32 arr[4]; struct Foo* next; } Foo;
extern f32 g;
void Bar(f32* p);
#define SCALE(x) ((x) * 2.0f)

void Test(Foo* p, Foo* q, f32* out, s32 i, s32 j) {
    f32 a;
    f32 b;
    f32 l;
    f32 l2;
    f32 arr[4];
    Foo v;
    Foo* r;

"""

# (name, statements, legal orders, refused orders, --pure)
CASES = [
    ("a read after its write", ["a = p->a;", "b = a;"], 1, [[1, 0]], ()),
    ("a write after a read", ["b = a;", "a = 1.0f;"], 1, [[1, 0]], ()),
    ("two fields of a local struct", ["v.a = 1.0f;", "b = v.b;"], 2, [], ()),
    ("a field and the whole struct", ["v.a = 1.0f;", "b = v.a + v.b;", "v = *q;"], 1, [[2, 0, 1]], ()),
    ("two fields through one pointer", ["p->a = 1.0f;", "b = p->b;"], 2, [], ()),
    ("one field through two pointers", ["p->a = 1.0f;", "b = q->a;"], 1, [[1, 0]], ()),
    ("constant indices", ["p->arr[0] = 1.0f;", "b = p->arr[1];"], 2, [], ()),
    ("variable indices", ["p->arr[i] = 1.0f;", "b = p->arr[j];"], 1, [[1, 0]], ()),
    ("a deref and the same element", ["*out = 1.0f;", "b = out[0];"], 1, [[1, 0]], ()),
    ("a deref and another element", ["*out = 1.0f;", "b = out[1];"], 2, [], ()),
    ("a deref and a field", ["*out = 1.0f;", "b = ((Foo*)out)->a;"], 1, [[1, 0]], ()),
    ("a store through a pointer and a read of it", ["p->arr[0] = 1.0f;", "r = p->next;", "b = p->arr[i];"], 2,
     [[2, 0, 1], [2, 1, 0]], ()),
    ("a pointer and what it points to", ["r = q;", "b = r->a;"], 1, [[1, 0]], ()),
    ("an increment", ["l++;", "b = l;"], 1, [[1, 0]], ()),
    ("a call and a global", ["Bar(out);", "g = 1.0f;"], 1, [[1, 0]], ()),
    ("a call and a plain local", ["Bar(out);", "l = 1.0f;"], 2, [], ()),
    ("a call and a local whose address is taken", ["Bar(&l2);", "l2 = 1.0f;", "b = l;"], 3, [[1, 0, 2]], ()),
    ("a call and a local array", ["Bar(arr);", "arr[0] = 1.0f;"], 1, [[1, 0]], ()),
    ("two calls", ["Bar(out);", "Bar(out);"], 1, [], ()),
    ("a pure call", ["a = sqrtf(b);", "l = 1.0f;"], 2, [], ()),
    ("a macro is a barrier", ["a = 1.0f;", "b = SCALE(l);", "l2 = 2.0f;"], 1, [[0, 2, 1]], ()),
    ("a macro declared pure", ["a = 1.0f;", "b = SCALE(l);", "l2 = 2.0f;"], 6, [], ("SCALE",)),
    ("an if is a barrier", ["a = 1.0f;", "if (i) {", "    b = 2.0f;", "}", "l = 3.0f;"], 1, [[2, 1, 0]], ()),
    ("a store through a cast is a barrier", ["a = 1.0f;", "*(f32*)out = 2.0f;", "b = 3.0f;"], 1, [[0, 2, 1]], ()),
    ("a product of parenthesized sums", ["a = (b + l2) * (l2 - b);", "l = 1.0f;"], 2, [], ()),
    ("a deref after a cast", ["*out = 1.0f;", "a = (f32)*out;"], 1, [[1, 0]], ()),
    ("three independent statements", ["a = 1.0f;", "b = 2.0f;", "l = 3.0f;"], 6, [], ()),
    ("a statement over two lines", ["a = p->a +", "    p->b;", "b = a;"], 1, [[1, 0]], ()),
]


def run_case(name, stmts, n_orders, refused, pure):
    src = HEAD + "".join("    %s\n" % s for s in stmts) + "    l = l;\n}\n"
    first = HEAD.count("\n") + 1
    try_variants.PURE.clear()
    try_variants.PURE.update({"sqrtf", "sqrt", "fabs", "fabsf", "__fabs", "__fabsf"})
    try_variants._macros = None
    block = try_variants.Block(src, "Test", str(first), str(first + len(stmts)), pure)
    orders = set(block.orders())
    errors = []
    if len(orders) != n_orders or block.count() != n_orders:
        errors.append("%d orders (counted %d), expected %d" % (len(orders), block.count(), n_orders))
    for bad in refused:
        if tuple(bad) in orders:
            errors.append("allows the illegal order %s" % bad)
    # every order the analysis allows is a permutation of the statements that rebuilds a full function
    for o in orders:
        if sorted(o) != list(range(len(block.stmts))):
            errors.append("bad order %s" % (o,))
    return errors, block


def main():
    failed = 0
    for name, stmts, n, refused, pure in CASES:
        errors, block = run_case(name, stmts, n, refused, pure)
        print("%-4s %s" % ("ok" if not errors else "FAIL", name))
        for e in errors:
            print("     " + e)
        if errors:
            print(block.describe())
            failed += 1
    print("%d of %d cases pass" % (len(CASES) - failed, len(CASES)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
