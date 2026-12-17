"""HP-T02. Counts of forms, planes and states in §§59–60."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path
from runpy import run_path

frames = run_path(str(Path(__file__).with_name("frames.py")))
K = frames["K"]
check = frames["check"]


def rr(k, rows):
    # Reduced rows and signed determinant (only the square case uses the latter).
    if not rows:
        return (), 1
    m = [list(row) for row in rows]
    n, z = len(m), len(m[0])
    h, det = 0, 1
    add, mul, neg = k.add, k.mul, k.neg
    for j in range(z):
        if h == n:
            break
        if m[h][j] == 0:
            i = next((i for i in range(h+1, n) if m[i][j]), n)
            if i == n:
                continue
            m[i], m[h] = m[h], m[i]
            det = neg[det]
        a = m[h][j]
        det = mul[det][a]
        m[h] = [mul[k.inv[a]][b] for b in m[h]]
        for i in range(n):
            if i != h and m[i][j]:
                c = neg[m[i][j]]
                m[i] = [add[b][mul[c][d]] for b, d in zip(m[i], m[h])]
        h += 1
    return tuple(tuple(row) for row in m[:h]), (det if h == n else 0)


def forms(k, n):
    pairs = list(combinations(range(n), 2))
    diag = [0] if k.binary else k.fixed
    for off in product(k.elements, repeat=len(pairs)):
        m = [[0]*n for _ in range(n)]
        for (i, j), a in zip(pairs, off):
            m[i][j] = a
            m[j][i] = k.star[a]
        for digits in product(diag, repeat=n):
            for i, a in enumerate(digits):
                m[i][i] = a
            yield m


def qhalf(k, j):
    if j % 2 == 1:
        check(k.hermitian)
        return Fraction(k.p)**j
    return Fraction(k.q)**(j//2)


def delta(k, s):
    return prod((1-Fraction(1, k.q**i) for i in range(1, s+1)), start=Fraction(1))


def number(k, n, e):
    return qhalf(k, n*(n+e))


def matrices(k, e, peak):
    a = [Fraction(1)]
    b = [Fraction(1)]
    q = k.q
    count, bad = 0, 0
    for n in range(1, peak+1):
        corank, sign = Counter(), 0
        for m in forms(k, n):
            m0, det = rr(k, m)
            corank[n-len(m0)] += 1
            if e == 1:
                sign += k.chi(det)
        total = sum(corank.values())
        count += total
        check(total == number(k, n, e))
        if k.binary:
            value = Fraction(0) if n % 2 else a[-2]*(1-Fraction(1, q**(n-1)))
        else:
            z = qhalf(k, -1-e)
            v = 1-Fraction(1, q**(n-1))
            value = (1-z)*a[-1] + (z*v*a[-2] if n > 1 else 0)
        if e == 1:
            expect = k.chi(k.neg[1])*z*v*b[-2] if n > 1 else Fraction(0)
            check(expect == Fraction(sign, total))
            b.append(expect)
            bad += sign != 0
        a.append(value)
        for s in range(n+1):
            prediction = (qhalf(k, -s*(s+e))*delta(k, n)*a[n-s]
                          / (delta(k, s)*delta(k, n-s)))
            check(prediction * total == corank[s])
    return count, bad


def inner(k, v, w):
    a = 0
    for x, y in zip(v, w):
        a = k.add[a][k.mul[k.star[x]][y]]
    return a


def pair(k, u, v):
    return k.add[inner(k, u[:2], v[2:])][k.neg[inner(k, u[2:], v[:2])]]


def line(k, v):
    e = k.inv[next(x for x in v if x)]
    return tuple(k.mul[e][x] for x in v)


def planes(k):
    # Enumerate all two-row reduced echelon arrays on a four-space.
    # Count the nonsingular binary candidates discarded by the extra test.
    eligible = {}
    reject = 0
    for i, j in combinations(range(4), 2):
        slots = ([(0,h) for h in range(i+1,4) if h != j]
                 + [(1,h) for h in range(j+1,4)])
        for entries in product(k.elements, repeat=len(slots)):
            m = [[0]*4 for _ in range(2)]
            m[0][i] = m[1][j] = 1
            for (z,h), x in zip(slots, entries):
                m[z][h] = x
            u, v = m
            if pair(k, u, v) or pair(k, u, u) or pair(k, v, v):
                continue
            if k.binary and any(inner(k, t[:2], t[2:]) for t in m):
                reject += 1
                continue
            # Intersection with vertical has dimension 2-rank of projected rows.
            trans, _ = rr(k, [t[:2] for t in m])
            points = [line(k, v)] + [line(k, [k.add[a][k.mul[z][b]]
                                               for a,b in zip(u,v)]) for z in k.elements]
            check(len(set(points)) == k.q+1)
            eligible[len(eligible)] = (trans, points)
    return eligible, reject


def incidences(k, e):
    P, nonsing = planes(k)
    check(bool(nonsing) == k.binary)
    plane_count = Counter(t for t, _ in P.values())
    indices = defaultdict(list)
    for j, (t, points) in P.items():
        for z in points:
            indices[z].append(j)
    vertical = {j:2-len(t) for j,(t,_) in P.items()}
    neighbors = {j:set() for j in P}
    mult = {1:k.q, -1:1, 0:k.p}[e]
    for fiber in indices.values():
        check(len(fiber) == mult+1)
        for i in fiber:
            neighbors[i].update(fiber)
            if k.binary:
                check(sum((-1)**vertical[j] for j in fiber) == 0)
            else:
                check(sum(-mult if i == j else 1 for j in fiber) == 0)
    seen, stack = {0}, [0]
    while stack:
        j = stack.pop()
        stack.extend(neighbors[j] - seen)
        seen.update(neighbors[j])
    check(len(seen) == len(P))

    count, bad_parity = 0, 0
    # Compute every kernel in dimension 2, with target dimension s <= 2.
    for s in range(3):
        kernels = Counter()
        for a in product(k.elements, repeat=2*s):
            m = [a[2*j:2*j+2] for j in range(s)]
            good = [v for v in product(k.elements, repeat=2)
                    if all(inner(k, [k.star[c] for c in w], v) == 0 for w in m)]
            t, _ = rr(k, good)
            kernels[t] += 1
            count += 1
        for t, card in plane_count.items():
            j0 = 2-len(t)
            check(card == number(k, len(t), e))
            if j0 > s:
                check(not kernels[t])
                continue
            r = s-j0
            w = qhalf(k, -s*(s+e))/delta(k,s)
            got = w*Fraction(kernels[t], k.q**(2*s))/card
            predicted = (qhalf(k, -2*(2+e)-r*(r+e)-4*r)/delta(k,r))
            check(got == predicted)
            if k.binary:
                bad_parity += (r-s) % 2 != 0
    return count, len(P), len(indices), nonsing, bad_parity


def main():
    print("HP-T02 exact corank and determinant, 2-spaces, kernels and color incidence")
    print("format forms, gamma, planes, lines, controls (exact sign bias, singularity, parity)")
    for p, f, h, peak in [(2,0,0,6),(2,1,0,4),(3,0,0,4),(5,0,0,3),
                          (3,1,0,2),(2,1,1,4),(3,1,1,3)]:
        k = K(p, bool(f), bool(h))
        e = 0 if h else (-1 if p == 2 else 1)
        n, b = matrices(k, e, peak)
        t, l, i, r, w = incidences(k, e)
        print("q=%d e=%+d peak=%d %d %d %d %d controls %s" %
              (k.q, e, peak, n, t, l, i, (b,r,w)))


if __name__ == "__main__":
    main()
