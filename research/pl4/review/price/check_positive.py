#!/usr/bin/env python3
"""Independent finite controls for PR-V01–PR-V09. Python 3.9+, standard library.

The script takes the leg pairings, the signed Euler sums and the unparametrized
Artin conventions as inputs. It checks a bounded selection of implications and
deliberate changes to the premises. The note gives the unbounded arguments.
"""

from itertools import product


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


# Path order, with letters 1=p, 2=q, 3=y. Reduction in the three-generator
# free group, before any identifications in the filled geometry.
def mul(*words):
    result = []
    for word in words:
        for x in word:
            if result and result[-1] == -x:
                result.pop()
            else:
                result.append(x)
    return tuple(result)


def inv(word):
    return tuple(-x for x in reversed(word))


def sub(mapping, word):
    return mul(*(mapping[x-1] if x > 0 else inv(mapping[-x-1]) for x in word))


def compose(*maps):
    letters = ((1,), (2,), (3,))
    for f in reversed(maps):
        letters = tuple(sub(f, word) for word in letters)
    return letters


def check_paths():
    first = ((1, 2, -1), (1,), (3,))
    second = ((1,), (2, 3, -2), (2,))
    unsecond = ((1,), (3,), (-3, 2, 3))
    require(compose(second, unsecond) == compose(), "inverse exchange")
    for f in (first, second, unsecond):
        require(sub(f, (1, 2, 3)) == (1, 2, 3), "outer word")
    require(compose(second, first, second) == compose(first, second, first),
            "triple braid")
    require(compose(second, first, second, second, unsecond)
            == compose(second, first, second), "conjugation")
    permutation = [tuple(v.count(i)-v.count(-i) for i in (1, 2, 3))
                   for v in compose(first, second, second)]
    require(permutation == [(0, 1, 0), (1, 0, 0), (0, 0, 1)], "third cuff")
    for half, inside in ((first, (1, 2)), (second, (2, 3))):
        twice = compose(half, half)
        for i in inside:
            require(sub(twice, (i,)) == mul(inside, (i,), inv(inside)),
                    "full-twist conjugation")

    def commutes(f, shift):
        return all(mul(inv(shift), sub(f, (x,)), shift) == (x,) for x in (2, 3))

    require(commutes(compose(second, second), (2, 3)), "C transport")
    require(not commutes(compose(unsecond, unsecond), (2, 3)), "negative twist")
    require(not commutes(compose(second, second), (3, 2)), "reordered inner legs")
    require(not commutes(compose(second, second), (-3, -2)), "opposite angle")
    print("Artin actions and node C pass. Reversed twist, order, angular sign fail.")


# Column matrices always use (fiber, chosen positive leg) on each end.
# No swapping of the two input vectors at the beginning of a match.
def dot(m, n):
    a, b, c, d = m
    p, q, r, s = n
    return a*p+b*r, a*q+b*s, c*p+d*r, c*q+d*s


def det(m):
    a, b, c, d = m
    return a*d-b*c


ID = 1, 0, 0, 1
SWAP = 0, 1, 1, 0
HALF = -1, 0, 2, 1
ORDER = ((0, 3), (3, 8), (1, 4), (2, 4))


def seams(triples, signs, half=HALF, drift=False):
    # The first two entries of a product triple are the two self twists.
    # The exceptional match in the cable has twist 1, already included.
    # Use self, self, external order, which on 1 and 2 differs
    # from the order used to compute the Euler sums.
    one, two = ((8, 4, 7), (9, 4, 5)) if drift else ((4, 7, 8), (4, 5, 9))
    legs = ((3, 6, 5), one, two, (8, 9, 0),
            (1, 6, 2), (0, 7, 2), (0, 4, 10), (5, 1, 11))
    euler = (3, 1, 1, 1, 2, 1, 1, 2)
    h, m, s = {}, {}, {}
    for i, row in enumerate(legs):
        for r in row:
            if r < 8:
                s[i, r] = ((r, i), SWAP)
            elif r in (8, 9):
                s[i, r] = ((r-4-i, r), half)  # 8 gives 1+3, 9 gives 2+3.
    for n, (i, j) in enumerate(((0, 3), (1, 2), (4, 5), (6, 7))):
        a, b, c = triples[n]
        require(a+b+c == euler[i]+euler[j], "Euler sum")
        if n < 3:
            for seam, value in ((i, a), (j, b)):
                h[seam] = (0, value, euler[seam]-value)
            pairs = ((i, 0, i, 1, 1), (j, 0, j, 1, 1), (i, 2, j, 2, signs[n]))
        else:
            h[i], h[j] = (0, 0, 1), (a, b, c-1)
            pairs = tuple((i, t, j, t, signs[n]) for t in range(3))
        for (l, e, r, f, sign), k in zip(pairs, triples[n]):
            require(h[l][e]+h[r][f] == k, "match heights")
            # Change frame to product section, cross, change back.
            cross = dot((sign, 0, 0, -sign), (1, h[l][e], 0, 1))
            mat = dot((1, -h[r][f], 0, 1), cross)
            require(det(mat) == -1 and dot(mat, mat) == ID, "end orientations")
            if n == 3 and e == 2:
                u, v, w, x = mat
                require((-u+2*v, -w+2*x) == (sign, -2*sign), "filled meridian")
                continue
            L, R = (l, legs[l][e]), (r, legs[r][f])
            m[L], m[R] = (R, mat), (L, mat)
    require(set(s) == set(m) and len(s) == 22, "slot and match coverage")
    require(all(sum(h[i]) == x for i, x in enumerate(euler)), "heights")
    return m, s


def route(start, tables):
    m, s = tables
    at, a, order, sizes, word = start, ID, [], [], []
    for _ in range(22):
        i, r = at
        (j, t), b = m[at]
        if i != j:
            word.append((1 if i < j else -1)*(1+min(i, j)))
        sizes.append(b[1]//b[0])
        order.append(at)
        at, c = s[j, t]
        a = dot(c, dot(b, a))
        if at == start:
            return a, order, sizes, word
    raise ValueError("route failed to close")


def split_sum(n):
    return [(a, b, n-a-b) for a in range(n+1) for b in range(n+1-a)]


def check_returns():
    for slot in (HALF, SWAP):
        require(det(slot) == -1 and dot(slot, slot) == ID, "slot orientation")
    tests = 0
    solutions = []
    for triples in product(split_sum(4), split_sum(2), split_sum(3),
                           ((0, 2, 1), (1, 1, 1), (2, 0, 1))):
        for signs in product((-1, 1), repeat=4):
            tests += 1
            tables = seams(triples, signs)
            if all(route(at, tables)[0] == ID for at in ORDER):
                solutions.append((triples, signs))
    require(solutions == [(((2, 1, 1), (1, 0, 1), (1, 2, 0), (1, 1, 1)),
                            (1, -1, -1, -1))], "bounded search")
    tables = seams(*solutions[0])
    m, s = tables
    require(all(route(at, tables)[0] == ID for at in s), "orientation or base change")
    routes = [route(at, tables)[1] for at in ORDER]
    require([len(path) for path in routes] == [4, 2, 3, 2], "circuit lengths")
    visits = [end for path in routes for at in path for end in (at, m[at][0])]
    require(len(visits) == len(s) and set(visits) == set(s), "complete coverage")
    # In this script letters 1,2,5,7 mean 03,12,45,67.
    words = [tuple(route(at, tables)[3]) for at in ORDER]
    require(words == [(7, 1), (-2,), (-7,), (-5,)], "polygon words")
    require([mul(words[2], words[0]), inv(words[1]), inv(words[3]), inv(words[2])]
            == [(1,), (2,), (5,), (7,)], "normal generation")
    require(route(ORDER[1], seams(*solutions[0], half=SWAP))[0] != ID,
            "omitted midpoint accepted")
    # Keep all endpoint determinants and external signs, group the two
    # twist-2 entries of polygon 0 consecutively instead of alternately.
    val = ID
    for index in (0, 2, 1, 3):
        at = route(ORDER[0], tables)[1][index]
        val = dot(SWAP, dot(m[at][1], val))
    require(val != ID and det(val) == 1, "permutation control")
    shifted = seams(*solutions[0], drift=True)
    require(all(route(at, shifted)[0] == ID for at in s), "rotated labels")
    cycles = {frozenset(route(at, shifted)[1]) for at in s}
    require(len(cycles) == 4, "directed route control")
    print("Height search", tests, "tables. Unique solution", solutions[0])
    print("22 based returns pass. Omitted midpoint fails. Regrouped return", val)
    print("Misassigning legs on 12 retains identity but leaves", len(cycles)//2, "circuits.")
    print("Oriented words on 1=03 2=12 5=45 7=67", words)


# Exact normal forms r^i p^j c^k d^l. The automorphism of C3 by p
# is inversion. The integer coordinates have no finite truncation.
class G(tuple):
    def __new__(cls, i=0, j=0, k=0, l=0):
        return tuple.__new__(cls, (i % 3, j, k, l))

    def __mul__(self, other):
        i, j, k, l = self
        a, b, c, d = other
        return G(i+(-a if j % 2 else a), j+b, k+c, l+d)

    def __invert__(self):
        i, j, k, l = self
        return G(i if j % 2 else -i, -j, -k, -l)

    def __pow__(self, n):
        result = G()
        for _ in range(abs(n)):
            result = result*(self if n >= 0 else ~self)
        return result


def to_seven(v):
    i, j, k, l = v
    require(k == 0, "domain of cable")
    return G(-i, -j+2*l, -j+l, 0)


def to_six(v):
    i, j, k, l = v
    require(l == 0, "codomain of cable")
    return G(-i, j-2*k, 0, j-k)


def check_group():
    r, p, c, d = G(1), G(0, 1), G(0, 0, 1), G(0, 0, 0, 1)
    q, b, y = r*r*p, r*d, r*r*c
    x5, z = ~(q**3*y), ~(p*q*y)
    x6, x7 = b**2*p*q, x5*q*y
    x10, x11 = b*p, x7*q
    require(~b*q*b == p and ~b*p*b == p*q*~p and b*y == y*b, "B")
    require(x7 == q**-2 and x7*y == y*x7 and x5*p == p*x5, "C")
    require(x10**2 == x6 and x11**2 == x7, "exceptional relations")
    require(b*p*x10 == x6 and y*x5*x11 == x7**2, "oriented leg products")
    require(to_seven(x6) == ~x7 and to_seven(p) == x5*~x7, "first match")
    require(to_seven(b) == y*~x7 and to_seven(x10) == x11*~x7, "other matches")
    count = 0
    for i, j, l in product(range(3), range(-6, 7), range(-6, 7)):
        v = G(i, j, 0, l)
        require(to_six(to_seven(v)) == v and to_seven(to_six(G(i, j, l))) == G(i, j, l),
                "cable inverse")
        for w in (r, p, d, ~r, ~p, ~d):
            require(to_seven(v*w) == to_seven(v)*to_seven(w), "cable equivariance")
            count += 1
    require(p != q and b*p != p*b, "noncommutativity")
    require(x5*p == z and x5*p == p*x5, "seam 5 basing")
    other = x5**2*~x7
    require(other == x5**2*p**2 and other != p and x5*other != z, "outer leg")
    print("Cable slopes and", count, "products pass. Weak 45 transport moves z.")
    print("In r,p,c,d order. Source", tuple(p), "target", tuple(other))


if __name__ == "__main__":
    check_paths()
    check_returns()
    check_group()

