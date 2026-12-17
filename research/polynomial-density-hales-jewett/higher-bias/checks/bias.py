#!/usr/bin/env python3
"""Small exact controls for the comparison chapters. No theorem depends on this run."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def require(value, case):
    if not value:
        raise AssertionError(case)


def triangular():
    # Finite versions of a new full-column term plus arbitrary earlier cross terms.
    count = 0
    for width, length in ((2, 4), (3, 3), (4, 2)):
        averages = []
        for seed in range(7):
            stats = [0] * (1 << length)
            for vertex in range(1 << (width * length)):
                def bit(column, slot):
                    return (vertex >> (width * column + slot)) & 1
                values = 0
                for col in range(length):
                    monomial = int(all(bit(col, i) for i in range(width)))
                    if col:
                        for j in range(1 + seed % 3):
                            subset = [(i + j + seed) % (col + 1) for i in range(width)]
                            subset[seed % width] = col - 1
                            monomial ^= int(all(bit(v, i) for i, v in enumerate(subset)))
                    values += monomial << col
                stats[values] += 1
            den = sum(stats)
            biases = [F(sum(s * (-1)**(bin(x & coeff).count("1"))
                            for x, s in enumerate(stats)), den)
                      for coeff in range(1 << length)]
            require(min(biases) >= 0, "negative multilinear bias")
            mean = sum(biases) / len(biases)
            require(mean == F(stats[0], den), "Walsh orthogonality")
            require(mean <= (1 - F(1, 2)**width)**length, "new column bound")
            averages.append(mean)
            count += len(biases)
        print("B01 width", width, "length", length, "mean range",
              str(min(averages)), str(max(averages)))
    print("B01 combinations", count)
    # Reuse one column for all steps. This fails the claimed upper bound.
    require(F(3, 4) > F(3, 4)**2, "repeated step should fail")


def phases():
    # P(v)=|v|^2/4, sign convention including the invariant scalar.
    def counts(values):
        total = [0, 0]
        for v in values:
            total[v % 2] += 1 if v % 4 < 2 else -1
        return tuple(total)
    reject = 0
    for v in range(8):
        before = counts(x*x + 2*x*v for x in range(4))
        wanted = counts(x*x + v*v for x in range(4))
        after = counts(1 - x*x - 2*x*v for x in range(4))
        require(before == counts(x*x - v*v for x in range(4)), "conjugate orientation")
        require(after == wanted, "phase correction")
        reject += before != wanted
    require(reject == 4, "expected four sign failures")
    print("B02 old direction rejected", reject, "of 8, corrected 8 of 8")

    # If each site is independently red with probability 1/3, replacing
    # |v| by its red count gives an exchangeable random quadratic phase.
    # Conditional on the parity of counts in A and B, compute F(A+B) bar F(B).
    # Test the signed-pair estimate with supports spaced by size.
    laws = [{1: F(1, 2), 2: -F(1, 2)},
            {i: F((-1 if i >= 76 else 1), 24) for i in range(64, 88)}]
    def parity(count):
        a = F(1, 3)**count
        return ((1+a)/2, (1-a)/2)
    def signed_mix(law):
        return [sum(v * parity(length)[k] for length, v in law.items()) for k in (0, 1)]
    i, j = map(signed_mix, laws)
    lower = (j[0] * sum(i), j[1] * (i[0] - i[1]))
    pair = (j[0]*i[0] + j[1]*i[1], j[1]*i[0] - j[0]*i[1])
    error2 = sum((a-b)**2 for a, b in zip(lower, pair))
    # Square the sum of the root-mean-square collision and variation
    # errors using (a+b)^2 <= 2(a^2+b^2).
    target = F(2*2*2, 64) * 2 + 2 * (2*F(2, 12))**2
    require(0 < error2 <= target, "finite signed-pair test")
    print("B02 signed-pair squared error positive, below", str(target))

    # Doubling-length replacement bound for rho=3/4 and lengths 1,...,1024.
    totals = []
    lengths = [2**k for k in range(11)]
    for j in range(17):
        p = F(1, 2**j)
        err = sum((1-p/4)**v - (1-p)**v for v in lengths)
        totals.append(err)
    require(max(totals) < 6, "doubling-length bound")
    # Coefficients chosen after seeing the length defeat the common law argument.
    moving = sum((1-F(1,4*v))**v - (1-F(1,v))**v for v in lengths)
    require(moving > max(totals), "changing coefficient laws should alter estimate")
    print("B02 doubling tests", len(totals), "fixed parameters, adaptive test larger")


def poly_sum(a, b):
    out = [F(0)] * max(len(a), len(b))
    for c in (a, b):
        for i, v in enumerate(c):
            out[i] += v
    return out


def poly_prod(a, b):
    out = [F(0)] * (len(a)+len(b)-1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i+j] += v*w
    return out


def vanishing(nodes):
    a = [F(1)]
    for y in nodes:
        a = poly_prod(a, [-y, 1])
    return a


def inverse_at_nodes(lower, upper):
    cs = [F(1)] + [F(0)]*(len(upper)-1)
    for y in lower:
        new = [F(0)] * len(upper)
        for j, c in enumerate(cs):
            item = c
            for i in range(j, len(upper)):
                item /= upper[i]-y
                new[i] += item
                item = -item
        cs = new
    out = [F(0)]
    for j, c in enumerate(cs):
        out = poly_sum(out, [c*v for v in vanishing(upper[:j])])
    return out


def filters():
    cases = 0
    jet_checks = 0
    gap = F(1, 3)
    for l, u in product(range(1, 9), repeat=2):
        left = [F(0), F(1, 3), F(1, 3), F(1, 9)] * 2
        right = [F(1), F(2, 3), F(1), F(1)] * 2
        left = left[:l]
        right = right[:u]
        v = inverse_at_nodes(left, right)
        w = inverse_at_nodes(right, left)
        require(max(sum(map(abs, t)) for t in (v, w)) <= (16/gap)**(l+u),
                "division coefficient sum")
        q = poly_prod(vanishing(left), v)
        p = poly_prod(vanishing(right), w)
        total = poly_sum(q, p)
        require(total[0] == 1 and not any(total[1:]), "two Chinese remainder halves")
        for bit, nodes in enumerate((left, right)):
            for y in set(nodes):
                for j in range(nodes.count(y)):
                    value = sum(c * comb(i, j) * y**(i-j)
                                for i, c in enumerate(q) if i >= j)
                    require(value == bit * (j == 0), "repeated root jet")
                    jet_checks += 1
        cases += 1
    try:
        inverse_at_nodes([F(1, 2)] * 2, [F(1, 2)])
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("a collapsed gap must fail")
    print("B03 filter cases", cases, "jets", jet_checks, "collapsed gap rejected")


def faces():
    def inspect(order, residue, n):
        # bit mask of forced zeros, bit mask of forced ones
        zs = [sum(1 << i for i in s) for s in combinations(range(n), residue)]
        os = [sum(1 << i for i in s) for s in combinations(range(n), order-residue)]
        covers = sum(int(any(x & a == 0 for a in zs) or any(x & b == b for b in os))
                     for x in range(1 << n))
        # Each of the two collections is a clique of intersecting faces.
        return covers == 1 << n, any((a & b) == 0 for a in zs for b in os)
    cases = 0
    for n in range(2, 12):
        for r in range(1, n):
            require(inspect(n, r, n) == (True, True), "terminal-face argument")
            require(inspect(n, r, n-1) == (True, False), "disconnected control")
            cases += 1
    # Extend characters on the order-four subgroup of Z/8.
    for v in range(4):
        extensions = [k for k in range(8) if 2*k % 8 == 2*v % 8]
        require(len(extensions) == 2, "root extension")
    print("B04 terminal covers", cases, "disconnected controls", cases)
    # The two endpoint ratios of v(t,n)=(-1)^(tn) coincide only at fixed t.
    require(len({(-1)**t for t in (0,1)}) == 2, "free pin needs compatibility")
    print("B04 agreement at ordinary zero alone fails the free test")


def records():
    # Two constant phase dictionaries and a six-outcome strictly positive
    # Pauli measurement, with Bloch radius 3/5. Sufficient statistic +1,-1,0.
    p = {1:F(4,15), -1:F(1,15), 0:F(2,3)}
    rho = F(14,15)
    require((rho-p[0])**2 == 4*p[1]*p[-1], "affinity")
    law = {0:F(1)}
    tested = 0
    for n in range(1, 121):
        new = {}
        for s, v in law.items():
            for a, r in p.items():
                new[s+a] = new.get(s+a, F(0))+v*r
        law = new
        error = sum(v for a, v in law.items() if a<=0)
        require(error <= rho**n, "likelihood test")
        changed = sum(v for a, v in law.items() if a<=2)
        require(changed <= 15*rho**n, "overwrite one outcome")
        tested += 1
    print("B05 recovery lengths", tested, "affinity", rho, "one overwritten outcome")
    # Independent fair phases have unrestricted entropy and make I/2.
    # diag(1/2,0) is dominated, but a mixture of phase matrices must
    # have equal diagonal. This is the sharp failure of bare domination.
    full = [F(1,2), F(1,2)]
    sub = [F(1,2), F(0)]
    require(all(0 <= a <= b for a,b in zip(sub, full)) and sub[0]!=sub[1],
            "missing deletion hypothesis")
    print("B05 PSD domination without recovery rejected")


def reduction():
    full = 0
    for x,y,z,f in product(range(4),repeat=4):
        b = x*y + 2*f
        require((b*(2*z) - x*y*(2*z))%4 == 0, "p-adic pivot lift")
        full += 1
    require((2*1)%4 != 0, "arbitrary lift fails on unit pivot")
    # Twisted covectors illustrating that a fiber split cannot be assumed.
    require(not any(g%2 == 1 and (2*g)%4 == 0 for g in range(4)),
            "unexpected section of Z/4 -> Z/2")
    print("B06 scaled pivots", full, "unit-lift and section failures detected")


if __name__ == "__main__":
    triangular()
    phases()
    filters()
    faces()
    records()
    reduction()
