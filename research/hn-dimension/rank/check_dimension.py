"""Exact arithmetic for the proposed Corollary 18, §§10.1–10.3.

CPython 3.9+ standard library. No graph expansion or floating point arithmetic.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt


def check(test, claim):
    if not test:
        raise ValueError(claim)


def k(d):
    # Largest integer strictly below 6 sqrt((19/14)^(d-2)).
    return isqrt((36 * 19**(d-2) - 1) // 14**(d-2))


def dimension():
    r = F(19, 14)
    check(sum(F(1, factorial(j)) for j in range(6)) > 2*r, "critical comparison")
    check(F(4, 45)*6*r*r < F(63, 64), "even and odd starting comparisons")
    check(F(63, 64*(k(4)-1)) == F(9, 64), "four-dimensional denominator")
    check([k(d)+1 for d in range(2, 7)] == [6, 7, 9, 10, 12], "small ceilings")
    print("H18-N1  chromatic numbers at d=2,...,12", [k(d)+1 for d in range(2, 13)])
    # For B >= 8, r(B+1) < 2B follows by monotonicity of 1+1/B.
    for d in (4, 5):
        b = 2**((d+1)//2+1)
        check(36*r**(d-2) <= (b+1)**2, "ceiling induction base")
    check(9*r < 16, "ceiling induction step")
    m = 3*259025 + 1184
    j = 2**72*m
    check(j + 1400*m + 4 < 4*10**27 < 2**92 < 2*j, "use sharper planar estimate")
    check(96*2**14*512*25 < 2**35, "dimension four size")
    check(7+34+64 < 128 and 35*8 < 3*128, "logarithmic cut at 128")
    print("H18-N2  planar sharper exponent", j+1400*m+4, "and direct exponent", 2*j)
    # Diagnostic at and around the order switch. The proof outside this
    # finite list is the inequality in §10.1, not numerical extrapolation.
    for d in list(range(4, 130)) + [191, 192, 193, 4096]:
        labels = k(d)
        e = (d+1)//2 + 7
        diag = F(63, 64*(labels-1))
        g = (1+diag)/labels - diag
        check(g == F(1, 64*labels) >= F(1, 2**e), "normalized gap")
        if d >= 5:
            ell = (d-1).bit_length()
            check(32*ell < 2**(26+e), "secondary logarithm")
            check(d*2**(27+e) < 2**max(d, 128), "size comparison")
    print("H18-N3  normalized gaps and order controls pass")


def values(n, b):
    # v[j] is c_{n,j} b^(2j), computed by the displayed recurrence.
    v = [F(1)]
    for j in range(1, 8):
        v.append(-v[-1]*b*b/(2*j*(n+2*j-2)))
    return v


def bases():
    for n, L, target in [(4, F(2, 15), F(9, 64)), (5, F(1, 12), F(4, 45))]:
        b = 3 + F(n, 2)
        v, w = values(n, b), values(n+2, b)
        check(b*b < 14*(n+12), "alternating tails from degree 6")
        check(-L < sum(v) < sum(v[:7]) < 0, "function bounds")
        check(0 < sum(w) < sum(w[:7]) < F(3*n, 100)/b, "derivative bounds")
        shifted = [(-1)**i * sum(comb(j, i)*v[j] for j in range(i, 8))
                   for i in range(1, 8)]
        check(min(shifted) > F(1, 1000), "coefficient lower bound")
        check(L**2 + F(3, 100)**2 < target**2, "energy bound")
        if n == 4:
            check(sum(v[:7]) < -F(1, 8), "negative control for too-small M4")
        print("H18-N4  n=%d  P7=%s  min shifted coefficient=%s" %
              (n, sum(v), min(shifted)))


def tetrahedron():
    # All stored coordinate triples are multiplied by sqrt(8).
    vertices = [(F(s), F(t), F(s*t)) for s, t in product([-1, 1], repeat=2)]
    extras = [(F(0),)*3, tuple(F(7, 4)*q for q in vertices[0])]
    dist2 = lambda x, y: sum((a-b)**2 for a, b in zip(x, y))/8
    check(all(dist2(x, y) == 1 for x in vertices for y in vertices if x != y),
          "unit tetrahedron")
    for e, target in zip(extras, [(48,)*4, (27, 251, 251, 251)]):
        check(tuple(128*dist2(e, v) for v in vertices) == target, "anchor radii")
    # The ordered-pair coefficient common factor is w/8.
    local = min(sum((1 if i < 4 and j < 4 else -1)
                    for i in range(5) for j in range(5)
                    if i != j and c[i] == c[j])
                for c in product(range(6), repeat=5))
    check(local == -2, "ordered local test")
    w, v = F(2, 5), F(7, 10)
    D = F(89, 1000)
    a = 1 + 12*(w+v)/8
    g = (D+1+w+v)/6 - D - (w+v)/4
    check(a == F(53, 20) and g == F(1, 1200) and g/a == F(1, 3180), "tetrahedron gap")
    check(1024*3180 <= 2**32 and 14*32 == 448 < 2**92, "Hopflight threshold")
    print("H18-N5  7776 ordered local tests  min=%d  a=%s  g=%s  g/a=%s" %
          (local, a, g, g/a))


def h(p, i, last=63):
    # Exact nested fractions in §10.3. Index last+1 is initialized to 1.
    q = F(1)
    for j in range(last, 0, -1):
        q = 1 - q*(p*i*i)/(2**17*(2*j)*(2*j+1))
    return q


def node(i, last=63):
    return (F(89, 1000) + h(128, i, last) + F(2, 5)*h(48, i, last)
            + F(7, 40)*(h(27, i, last) + 3*h(251, i, last)))


def nodes():
    check(251*960**2 < 2**17*128*129, "alternation")
    vals = [node(i) for i in range(961)]
    check(vals.index(min(vals)) == 549 and int(min(vals)*10**6) == 193 and min(vals)>0,
          "minimum and floor")
    # If D were lowered from 89/1000 to 88/1000, the true multiplier
    # at x=549/32 would be negative by the even Taylor upper bound.
    check(node(549, 64) < F(1, 1000), "lowered constant rejected")
    curv = (1 + F(2, 5)*F(48, 128) + F(7, 40)*F(27+3*251, 128))/3
    check(curv < 1 and F(1, 8*32**2) < F(193, 10**6), "interpolation")
    check(F(48, 128) > F(3, 5)**2 and F(27, 128) > F(9, 20)**2
          and F(251, 128) > F(4, 3)**2, "radii in tail")
    tail = (1+F(2, 3)+F(7, 40)*(F(20, 9)+F(9, 4)))/30
    check(tail < F(89, 1000), "absolute tail")
    print("H18-N6  nodes=%d  argmin=%d  floor(min * 1000000)=%d" %
          (len(vals), vals.index(min(vals)), int(min(vals)*10**6)))
    print("H18-N7  curvature bound=%s  absolute tail bound=%s" % (curv, tail))
    print("H18-N8  negative controls pass: M4=1/8, D3=88/1000")


if __name__ == "__main__":
    dimension()
    bases()
    tetrahedron()
    nodes()
