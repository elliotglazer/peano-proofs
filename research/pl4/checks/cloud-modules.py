#!/usr/bin/env python3
"""P4-C06. Coherent module/partition sign tests on finite DG inputs.

A letter of D is a monomial (empty means unit). Atoms 0 and 1 have
those parities and nonzero differentials 3 and 2, respectively.
A block is a nonempty word of D-letters. A letter of U(D) is a path
of blocks, modulo identifying a singleton unit with the empty path
and killing every longer block containing a unit. The tensor
coalgebras still contain unit letters. Test both b maps, the canonical
partition map, and the action on the right regular U(D)-module.
"""

from collections import defaultdict
from itertools import product
from functools import lru_cache


def require(test, reason):
    if not test:
        raise ValueError(reason)


def sign(n):
    return 1 - 2*(n % 2)


def collect(pairs):
    z = defaultdict(int)
    for item, value in pairs:
        z[item] += value
    return {item: value for item, value in z.items() if value}


def apply(f, terms):
    return collect((y, a*b) for x, a in terms.items() for y, b in f(x).items())


def diff_monomial(x):
    return collect((x[:i]+(3-a,)+x[i+1:], sign(sum(x[:i])))
                   for i, a in enumerate(x) if a in (0, 1))


def degree_mono(x):
    return sum(i % 2 for i in x)


def shifted_degree(w):
    return sum(degree_mono(x)-1 for x in w)


def degree_path(p):
    return sum(shifted_degree(u)+1 for u in p)


def bar(w, deg, differential):
    terms = []
    prior = 0
    for i, x in enumerate(w):
        for y, coeff in differential(x).items():
            terms.append((w[:i]+(y,)+w[i+1:], -sign(prior)*coeff))
        prior += deg(x)-1
        if i+1 < len(w):
            terms.append((w[:i]+(x+w[i+1],)+w[i+2:], sign(prior)))
    return collect(terms)


@lru_cache(None)
def bar_d(w):
    return bar(w, degree_mono, diff_monomial)


def block(w):
    require(len(w) > 0, "empty block")
    if () not in w:
        return (w,)
    return () if len(w) == 1 else None


@lru_cache(None)
def diff_block(w):
    terms = []
    for z, coeff in bar_d(w).items():
        if block(z) is not None:
            terms.append((block(z), -coeff))
    for i in range(1, len(w)):
        p, q = block(w[:i]), block(w[i:])
        if p is not None and q is not None:
            terms.append((p+q, sign(shifted_degree(w[:i]))))
    return collect(terms)


@lru_cache(None)
def diff_path(p):
    return collect((p[:i]+q+p[i+1:], coeff*sign(degree_path(p[:i])))
                   for i, w in enumerate(p)
                   for q, coeff in diff_block(w).items())


def bar_u(w):
    return bar(w, degree_path, diff_path)


@lru_cache(None)
def partitions(w):
    if not w:
        return {(): 1}
    return collect(((block(w[:i]),)+q, a)
                   for i in range(1, len(w)+1) if block(w[:i]) is not None
                   for q, a in partitions(w[i:]).items())


def singletons(w):
    return {tuple(block((x,)) for x in w): 1}


def cuts(w):
    return collect(((w[:i], w[i:]), 1) for i in range(len(w)+1))


def after_cut(t):
    left, right = t
    return collect(((p, q), a*b) for p, a in partitions(left).items()
                   for q, b in partitions(right).items())


def action(pair, omit_sign=False):
    p, w = pair
    s = sign(degree_path(p)-1)
    terms = [((q, w), -a) for q, a in diff_path(p).items()]
    terms.extend(((p, z), s*a) for z, a in bar_d(w).items())
    terms.extend(((p+block(w[:i]), w[i:]), 1 if omit_sign else s)
                 for i in range(1, len(w)+1) if block(w[:i]) is not None)
    return collect(terms)


def strict_projection(pair):
    p, w = pair
    if any(len(b) > 1 for b in p):
        return {}
    return {(sum((b[0] for b in p), ()),)+w: 1}


def mod_unit_bar(w):
    # A deliberately mistaken use of the reduced multiplication in Q[C3].
    return collect((w[:i]+((x+w[i+1]) % 3,)+w[i+2:], sign(i+1))
                   for i, x in enumerate(w[:-1]) if (x+w[i+1]) % 3 != 0)


def check():
    words = nontrivial = suppressed = actions = bad_maps = bad_actions = 0
    letters = ((), (0,), (1,), (2,), (3,), (0, 1))
    paths = ((), (((0,),),), (((1,),),), (((0,), (1,)),),
             (((1,), (0,)), ((3,),)), (((0, 1),), ((0,), (3,), (1,))))
    bad = lambda pair: action(pair, omit_sign=True)
    for length in range(5):
        for w in product(letters, repeat=length):
            words += 1
            if length and block(w) is None:
                suppressed += 1
                require(not diff_block(w), "normalization not a dg ideal")
            z = partitions(w)
            nontrivial += int(len(z) > 1)
            require(apply(cuts, z) == apply(after_cut, cuts(w)), "partition cuts")
            require(apply(bar_u, z) == apply(partitions, bar_d(w)), "partition differential")
            bad_maps += int(apply(bar_u, singletons(w)) != apply(singletons, bar_d(w)))
            for p in paths:
                actions += 1
                pair = (p, w)
                a = action(pair)
                require(not apply(action, a), "shifted module square")
                require(apply(strict_projection, a) == apply(bar_d, strict_projection(pair)),
                        "projection to D action")
                bad_actions += int(bool(apply(bad, bad(pair))))
    require(bad_maps > 0 and bad_actions > 0, "negative controls")
    defect = apply(mod_unit_bar, mod_unit_bar((1, 2, 2)))
    require(defect == {(2,): -1}, "naive reduction defect in C3")
    print(f"partition map and cuts | {words} words | {nontrivial} multiple terms")
    print(f"normalized zero blocks | {suppressed} differential checks")
    print(f"right module | {actions} square and strict projection checks")
    print(f"negative | {bad_maps} partition defects using only singletons")
    print(f"negative | {bad_actions} module defects omitting the action sign")
    print(f"negative | bare unit reduction on C3 gives square {defect}")


if __name__ == "__main__":
    check()

