"""Translation, cancellation and parity in the two-array group arithmetic."""
from mm_pairs import *
from cells import product, units, rotate
from cyclic_proof import total, ident

GT = mathlib.GT
T = mathlib.T
group_args = ["n", "b", "c"]


def rows(xs, body):
    return G(xs, body)


def entries(xs, body):
    for name in reversed(xs.split()):
        body = be(n, name, body)
    return body


def group(k):
    k.keep(app(k, "zeroOne"))
    k.keep(infer(k, "ltTrans", [z, one, n], lt(z, one), lt(one, n)))
    return k


def instance(h, name, *args):
    return h.inst(chain(h.find(GT), invoke(name, *group_args)), *args)


def left_cancel(k, x, y, d, w):
    return apply(instance(k, "groupCancel", x, y, d, w), k.find(con(T(x, y, w), T(x, d, w))))


def right_cancel(k, y, d, x, w):
    return apply(instance(k, "cancelOnRight", y, d, x, w), k.find(con(T(y, x, w), T(d, x, w))))


def right_cancel_proof():
    x, y, d, w = "rightFactor firstEntry secondEntry productLabel".split()
    body = rows("X Y D W", imp(con(T("X", "D", "W"), T("Y", "D", "W")), eq("X", "Y")))
    k = group(Block(GT))
    p = k.all(body, "firstEntry secondEntry rightFactor productLabel")
    k.assume(p[1])
    i = "inverseLabel"
    k.take(right(k.inst(ident, x)), i)
    units(k, y)
    units(k, d)
    f = rotate(k, y, x, i, w, z, y, False)
    g = rotate(k, d, x, i, w, z, d, False)
    lemma("cancelOnRight", "n b c", k.done(equal_entries(f, g)))


def solve_on_left():
    x, y = "leftFactor", "targetLabel"
    k = group(Block(GT))
    claim = rows("X Y", entries("D", T("X", "D", "Y")))
    goal = k.all(claim, "leftFactor targetLabel")
    i, d = "leftInverse", "solution"
    k.take(right(k.inst(ident, x)), i)
    product(k, i, y, d)
    units(k, y)
    result0 = rotate(k, x, i, y, z, d, y)
    lemma("leftTranslationOnto", "n b c", k.done(k.exists(goal, [d], result0)))


def involution_parity():
    t = "swap"
    args = "n b c swap"

    def H(i, j):
        return T(t, i, j)

    even_from_relation("translationMatching", args, H)
    k = group(Block(all_of(GT, lt(t, n), lt(z, t), T(t, t, z))))
    i, j, d = "sourceLabel", "imageLabel", "anotherLabel"
    h = k.subproof()
    goal = h.all(relation(n, n, H), i)
    entry = product(h, t, i, j)
    total_map = h.done(h.exists(goal, [j], entry))
    h = k.subproof()
    q = h.all(reversible(H), "sourceLabel imageLabel")
    h.assume(q[1])
    units(h, i)
    ret = rotate(h, t, t, i, z, j, i)
    a = h.subproof()
    a.assume(eq(i, j))
    a.keep(change_to(a.find(T(t, i, j)), lambda v:T(t, i, v), sym(a.find(eq(i, j)))))
    same = right_cancel(a, z, t, i, i)
    no_loop = a.done(infer(a, "contra", [z, t, false], lt(z, t), same))
    rev = h.done(fork(ret, no_loop))
    h = k.subproof()
    q = h.all(functional(H), "sourceLabel imageLabel anotherLabel")
    h.assume(q[1])
    unique0 = h.done(equal_entries(h.find(H(i, j)), h.find(H(i, d))))
    result0 = infer(k, "translationMatching", [*group_args, t], total_map, rev, unique0)
    lemma("involutionForcesEven", args, result0,
          "Left translation by a nonidentity element of square one pairs every label.")


def extend():
    right_cancel_proof()
    solve_on_left()
    involution_parity()
