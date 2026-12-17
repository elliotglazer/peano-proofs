"""Rational checks for the terminal bilinear and one-smooth estimates.

One unit below is 10^-6 of a power of x.  No grid in a real parameter
is used. The endpoints are justified by monotonicity in Appendices B-C.
"""
from fractions import Fraction as F
from math import ceil
from check156 import C, S, H

X = 10**6


def parameters():
    yield "P", 525858, 399999, None
    for i, a in enumerate(S, 1):
        yield f"S{i}", ceil((6379 + i) * H * X), a, F(a, 2)
    aa = (430000, 435000, 440000, 450000, 465000)
    zz = (220000, 210000, 200000, 185000, 160000)
    for i, (t, a, z) in enumerate(zip(C, aa, zz, strict=True), 1):
        yield f"C{i}", t, a, z


def period_margin(t, a0):
    # Sixth line of the table, evaluated BEFORE simplifying.
    z, y = t + 2 - 525000, a0 - 400000
    e = 5 * (4*t - 1700000 - a0) + 68
    b1 = 99988 - ceil(F(2*e, 5))
    b2 = 99988 - ceil(F(7*e, 5))
    m = b1 + b2 - 4 - 8*z - 2*y - 12 - 8*e
    assert m > 0, f"no strict margin at {t}, {a0}"
    return m


def bilinear(rows):
    margins, first, second, short = {}, [], [], []
    for label, t, a, _ in rows:
        assert 525858 <= t <= t+2 <= 541222 and 399999 <= a <= 500000
        # Capacities in the simultaneous choice of r, d, v.
        d, b = a + 2*X - 4*(t+2) - 17, 4*t - 2*X - 1
        assert d >= 296501 and b >= 103431
        assert max(100000, 2*(347500-d)) < b
        assert 2*148250 <= d and (379800-d) <= 83299
        assert (t-379800) >= 3*48686
        assert F(t-148250-200000, 3) > 148250+200000-d
        assert 179800//2+200000 < d and 379800-2*48686 < d
        assert F(500000-60, 1)-F(2*179800, 3) > 379800
        if label.startswith("C"):
            assert b >= 131551 > max(179800-48686, F(2*179800, 3))
        assert 2*(t+2) - a + 8 < 690000
        if label in ("C4", "C5"):
            d0 = 4*(t+2) - 1700000 - a
            assert d0 == -112 and 5*d0+28 == -532
            short.append(label)
            continue
        a0 = a-2 if label.startswith("C") else a
        A = 4*t - 1700000 - a0
        if label == "P":
            assert A == 3433
        elif label.startswith("S"):
            assert A == min(3474, (8599275-16*t)//47)
        else:
            assert A == {"C1":1554, "C2":1162, "C3":770}[label]
        z, y = t+2-525000, a0-400000
        e, h = 5*A+68, 2*t-X
        yp = y + ceil(F(e+1, 5))
        xi = ceil(F(2*(e+1), 5))
        g = ceil(F(2*(e+1), 3))
        q = 400000 + 8*(z-2) - 2*yp - xi - g
        u = 99998 - ceil(F(g, 10))
        b1 = 99988 - ceil(F(2*e, 5))
        b2 = 99988 - ceil(F(7*e, 5))
        jm, jp = t-400000-yp, t-a0+4
        up = min(83299, max(F(179800, 3), 179800-(2*h-1)))
        assert g == 46 + ceil(F(10*A, 3))
        assert q == 399898-2*A-ceil(F(10*A, 3))
        assert (b1, b2, jm) == (99960-2*A, 99892-7*A, 1699986-3*t)
        m = period_margin(t, a0)
        assert m == 8599276-16*t-47*A
        margins[label] = (100000-2*(A+8)-12, q-(200000+8*z+12),
                          min(5*(99999-b1)-2*e, 5*(99999-b2)-7*e),
                          u-4*e, q-b1-b2-8*e, m)
        if label.startswith("C"):
            second.extend((b1-h-9, h+jm-4-b1, b2-jp-h-11+b1,
                           2*jm+h-b1-4-b2))
        else:
            first.extend((b1-up-3, jm-3-b1, b2-h-9, jm-up+h-4-b2))
    assert (len(margins), len(first), len(second)) == (85, 328, 12)
    assert short == ["C4", "C5"]
    bounds = tuple(map(min, zip(*margins.values()))) + (min(first), min(second))
    assert all(got >= need for got, need in zip(
        bounds, (93024,114227,59,29083,73280,1,5966,17185), strict=True)), bounds
    assert [name for name, v in margins.items() if v[-1] == 1] == ["S18","S79"]
    assert [margins[n][-1] for n in ("P","C1","C2","C3")] == [24197,30,22,14]
    print("Bilinear minima", *bounds, "short margins 532 532")
    # A relaxation of a by one millionth fails before any rounding of losses.
    for name, t, a, _ in rows:
        if name in ("S18", "S79"):
            try:
                period_margin(t, a-1)
            except AssertionError:
                continue
            raise AssertionError("accepted a failed period test")
    print("Rejected both one-unit relaxations of a")

def losses(eps):
    # Before taking the outer Cauchy inequalities. Units of 10^6 eps.
    er = 12
    eh = 1+er
    ed, ev = 2*eh+20, eh+5
    eq = er+ed+ev
    ez = ej = eh+ev+ed
    eu = eq+ed
    second = F(eq,2)+2*eh+ej
    third = F(3*eq,2)+2*eh+ej+ed
    assert (er,eh,ed,ev,eq,ez,ej,eu,second,third)==(12,13,46,18,76,77,77,122,141,263)
    costs = (second,eq+ez,eu+third,eu+2*third,eu+4*third,eq+8*third,
             eq+2*ez+8*third, 2*er+ev)
    assert max(costs)==2334
    # Reserve half the smallest margin for the vanishing errors. Include
    # x^eps from W and a second such power for the combined subpower costs.
    limits = (93024,114227,F(59,5),F(59,5),29083,73280,1,5966)
    u=eps*X
    assert (max(costs)+16)*u<F(1,2)
    for threshold,cost in zip(limits,costs,strict=True):
        assert (cost+16)*u < threshold/2
    assert 2*u<20*u and (263+2)*u<F(1,2)
    return F(1,8)-(F(max(costs),8)+2)*u


def projected():
    assert losses(F(1,10**15))>F(1,16)
    try:
        losses(F(1,10**9))
    except AssertionError:
        return
    raise AssertionError("accepted an inadequate error allowance")


def smooth(rows):
    minima, caps = [], []
    for name, level, a, zeta in rows[1:]:
        t = level+2
        I = X-a-zeta
        h = 2*t-X
        assert 2*level-379800 > 660000
        assert I >= 350000 and I-3*t >= -1248670
        assert 2*t-659000 <= 423444 < 424000
        assert I-h-17 >= 267539 and level-424000-1 >= 101857
        assert X-t-18 >= 458760 > F(6*379800,5)
        assert 458760-149000 > 2*148250
        assert 1304965+I-3*t > 0
        d = max(I-h-17, X-t-18-179800)
        assert d >= 286899
        assert d-F(3*379800,4) >= 2049 and d+2*48686-379800 >= 4471
        # At fixed t, increasing n decreases the two entry bounds.
        # At fixed n, increasing t increases both of them.
        r1 = 5*X + 4*(I-3*t) - 9*8
        r2 = I-3*h-4*8
        assert r1 >= 5248 and r2 >= 102636
        minima.append((r1, r2))
        if name.startswith("C"):
            caps.append((I-3*t, d))
    assert caps == [(-1248670,287292),(-1247126,286899),(-1245582,289595),
                    (-1247416,290039),(-1248666,292539)]
    print("Smooth L actual entry minima", *map(min, zip(*minima)))
    # Short O has a rectangular parameter domain in (t, e1, e2).
    assert 2*573204-402200 > 660000
    assert 400000+2*68000 < 573200
    assert 286600 - F(3*57000, 2) == 201100
    assert 286600 - F(3*68000, 2) < 200000 < 3*68000
    norms = []
    f, j = 149050, 125400
    for t in [573204,573210]:
        D = t-f-j
        assert D >= 298754 > 200000 and f > 149000 and j > 100000
        h = 2*t-X
        for e1 in [0,2]:
            for e2 in [0,2]:
                b = D-e1
                r = b+f-e2
                c = 2*t-r-b
                assert r <= 447810 and r-b-h >= 2628 and 448000-r >= 190
                assert 399850 <= c <= 399856
                norms.append((r-h-F(c,2), r+b-h-F(3*c,2)))
    assert tuple(map(min, zip(*norms))) == (101458,360)
    print("Smooth O norm minima", *map(min, zip(*norms)))


if __name__ == "__main__":
    rr = list(parameters())
    assert len(rr) == 87 and len({r[0] for r in rr}) == 87
    bilinear(rr)
    projected()
    smooth(rr)
