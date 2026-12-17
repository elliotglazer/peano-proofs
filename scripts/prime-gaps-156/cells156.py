"""Recompute the five signed residual prices from Liu's two coefficient tables.

Only the standard library is used. The archive is data. This implementation
uses subset generating functions for the complementary block count, a bit
set in each cardinality for the admissible bins, and a recurrence for the
volumes of sliced cubes. The article proves the cell majorants.
"""
from collections import Counter
from functools import cache, lru_cache
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, prod, comb, ceil, lcm
from pathlib import Path
import json, sys, zipfile
from check156 import ARCHIVE, sha

SPEC = [
    (86, 44, 56, 1, 4292, 2990, 429146525630551591),
    (87, 42, 53, 1, 5860, 4607, 585952401576009935),
    (88, 40, 51, 1, 7354, 7480, 735325867040511424),
    (90, 37, 40, 2, 10400, 21963, 1039061422299779527),
    (93, 32, 28, 3, 13395, 168233, 1338579640035673761),
]


def cells(A, n):
    """All ordered bin multisets of length n. Bits follow subset cardinality."""
    m = 200-2*A
    assert n <= m and m*n <= 199
    forbidden = [((1 << (m+1-k))-1) << A for k in range(n+1)]
    def visit(b, total, reach):
        k = n-len(b)
        if not k:
            h = 200-total
            assert 0 < h < n
            # A <= v <= total-A would put both sides on the large side.
            # Since total >= 2A the two sides cannot both be small.
            both = ((1 << (total-2*A+1))-1) << A
            if not any(s & both for s in reach):
                yield b, h
            return
        bot = b[-1] if b else m
        if k == 1:
            bot = max(bot, 201-n-total)
        for y in range(bot, (199-total)//k+1):
            out = [1]
            for j, mask in enumerate(reach, 1):
                ymask = mask << y
                if ymask & forbidden[j]:
                    break
                out.append(ymask | (reach[j] if j < len(reach) else 0))
            else:
                yield from visit(b+(y,), total+y, out)
    yield from visit((), 0, [1])


@cache
def euler(n, h):
    """Eulerian number A(n-1,h-1)."""
    if h <= 0 or h >= n:
        return 0
    if n == 2:
        return 1
    return h*euler(n-1, h)+(n-h)*euler(n-1, h-1)


def multiplicity(b):
    return prod(factorial(m) for m in Counter(b).values())


def bound(b, h, A):
    if not b:
        return Q(1)
    n, a = len(b), min(b)
    assert h < a
    main = 1 - (1-Q(h, 2*(a+1)))*Q(h, n)*sum(Q(1, t+1) for t in b)
    assert main > 0
    total = euler(n, h)*main
    if any(i+j == A-1 for i, j in combinations(b, 2)):
        total -= (n-h)*euler(n-1, h-1)*(1-Q(h, a))
    assert total >= 0
    return 200*total/(factorial(n-1)*prod(b)*multiplicity(b))


def cost_function(mix):
    assert len(mix) == 338 and all(w > 0 for _, w in mix)
    mass = sum(w for _, w in mix)
    assert mass == 999999999998
    fixed = (999, 2199, 2760)
    assert [p for p, w in mix[:3]] == ["small", "r2199", "r2760"]
    tab = {}
    for J, w in mix[3:]:
        assert J == sorted(J) and 0 < len(J) <= 4 and min(J) >= 20
        t = min(999, 2760-25*sum(1+j for j in J))
        assert 0 < t and tuple(J) not in tab
        tab[tuple(J)] = t, w*prod(J)*multiplicity(J)
    common = lcm(*fixed, *(t for t, w in tab.values()))
    denominator = 125*10000*mass*common
    baseline = 699*mass*common

    @lru_cache(maxsize=40000)
    def price(b):
        v = 0
        for (key, w), t in zip(mix, fixed):
            lo = hi = t
            for d in (1, 2, 3):
                for J in combinations(b, d):
                    x = t-50*sum(J)
                    if x <= 0:
                        continue
                    y = max(x-50*d, 0)
                    if d == 2:
                        lo, hi = lo+y, hi+x
                    else:
                        lo, hi = lo-x, hi-y
            if t == 2760 and b:
                lo += 50*max(0, 200-sum(b)-sum(u >= 55 for u in b))
            v += w*(common//t)*max(lo, 0, -hi)**2
        allowed = tuple(u for u in b if u >= 20)
        for d in range(1, min(4, len(allowed))+1):
            for J, k in Counter(combinations(allowed, d)).items():
                if J in tab:
                    t, wt = tab[J]
                    floor = max(t-sum(max(t-50*u, 0) for u in b), 0)
                    v += k * wt * (common//t) * floor**2
        return Q(baseline+124*v, denominator)
    assert ceil(10**18/price(())) == 3727180159415918365
    return price


def residual(row):
    A, Z, R, e = [row[k] for k in ("a", "z", "r", "step")]
    short, extra = {int(k): w for k, w in row["short"].items()}, row["extra"]
    marks = {}
    for k, v in row["marks"].items():
        idx = int(k[1:]) if k.startswith(">") else tuple(map(int, k.split(","))) if k else ()
        assert idx not in marks
        marks[idx] = v
    m = 200-2*A
    assert Z < A and R <= 3*m and (R > 2*m or extra == 0)
    assert all(m <= k < min(2*m, R) for k in short)

    @lru_cache(maxsize=150000)
    def splits(seq):
        # Encode coefficients of product (1+x^b) in base 2^16.
        total = sum(seq)
        assert total >= A and len(seq) <= 13
        if total >= 2*A-1:
            return 0
        poly = 1
        for t in seq:
            poly += poly << (16*t)
        n = 2*A-1-total
        chunk = (poly >> (16*(total-A+1))) & ((1 << (16*n))-1)
        s = chunk % 65535
        assert s % 2 == 0
        return s//2

    @lru_cache(maxsize=120000)
    def mark(seq):
        if sum(seq)-max((x for x in seq if x < Z), default=0) >= A:
            return 0
        tag = len(seq) if len(seq)>4 else tuple(x//e for x in seq)
        return marks.get(tag, 0)

    def sq(b, h):
        if not b:
            return (10**12-mark(()))**2
        z = sum(mark(seq) for d in range(min(len(b), (A-1)//m+1)+1)
                for seq in combinations(b, d))
        variable = 0
        for i, x in enumerate(b):
            if x >= R:
                break
            rem = b[:i]+b[i+1:]
            z += splits(rem) * (short.get(x, 0) if x < 2*m else extra)
            if extra:
                for j in range(i+1, len(b)):
                    y = x+b[j]
                    if y >= R:
                        break
                    k = splits(rem[:j-1]+rem[j:])
                    if y <= R-2 or h == 1:
                        z += k*extra
                    elif h != len(b)-1:
                        variable += k*extra
        return max(z*z, (z+variable)**2)
    return sq


def main(p):
    assert sha(p.read_bytes()) == ARCHIVE
    with zipfile.ZipFile(p) as z:
        get = lambda f: json.loads(z.read("verify156/main/full/"+f+".json"))
        d, alt = get("labels"), get("smaller")
        assert d["scale"] == alt["scale"] == 10**12
        rows = d["rows"][:3] + alt["rows"]
        price = cost_function(get("mixture"))
    evaluate(rows, price)


def evaluate(rows, price):
    for n in range(2, 15):
        for h in range(n):
            assert euler(n,h) == sum((-1)**j * comb(n,j) * (h-j)**(n-1) for j in range(h))
    for row, params in zip(rows, SPEC, strict=True):
        A, Z, R, e, cap, count, exact = params
        assert tuple(row[k] for k in ("a","z","r","step","cost_1e4")) == params[:5]
        residual_squared = residual(row)
        def cost(b, h):
            return ceil(10**14 * bound(b, h, A) * residual_squared(b, h)/price(b))
        accum = cost((), 0)
        size = 1
        for n in range(2, 199//(200-2*A)+1):
            for b, h in cells(A, n):
                accum += cost(b, h)
                size += 1
        value = ceil(Q(accum, 10**20))
        print(A, Z, "cells", size, "upper", value, "cap", cap*10**14, flush=True)
        assert size == count and value == exact and value <= cap*10**14
    print("All five residual costs passed")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
