"""Exact scalar, four-edge and merger checks for (GN1)-(GN17)."""
from fractions import Fraction as F
from itertools import product
from hn_compass import Tower


def p(i):
    return F(2)**i


def margins():
    # Work relative to rho, taking delta <= 2^-466.
    assert 300+166 == 466 and 80 == 64+16
    assert 1000*p(-1600) < p(-160-4*166)
    assert 8*p(166-1024) + p(-79-466) < p(-220)
    assert 21*p(-1700) < p(-1600)
    assert 2*16*p(-300)*2*p(132) < F(1, 2)
    assert 4*p(-220) < 2*p(-22-8)
    # (GN6)-(GN9). All small arguments are bounded by 5 lambda.
    lam = p(-474)
    assert (1-25*lam**2)**3 > F(1, 4)
    assert 5*p(-16) < (1-p(-16))/128
    assert F(1, 2)/(1+p(-16)) > F(1, 3)
    assert 2/(1-p(-16)) < 3
    assert 4*p(-8) + p(-80) < F(1, 32)
    assert F(1, 2)+10*p(-466) < F(3, 5)
    assert (1-F(9, 25)) > (F(3, 4)*(1+2*p(-466))/(1-2*p(-466)))**2
    assert 2*(4*lam+16*p(-300))/(1-2*p(-466)) < F(1, 16)
    assert F(3, 4)-F(1, 16)-6*lam > F(1, 2)
    assert 20*p(8-220) < 1
    assert 2*p(-64) < p(-16)
    assert 53 < 1000
    assert p(-64)+p(-21) < p(-16)
    assert p(-64)+8*p(-22)*(p(-64)+2*p(-22)) < p(-16)
    assert p(1024)-1 > p(1023)
    assert 4*2*p(-1024) < p(-336)
    assert 500*5+500*4+250*8+1000 < 10000
    assert 12+2*10000 == 20012 < 32768
    assert 22 < 32 < 42 and 42 < p(32768)
    assert p(-10) + (13+2*37)*p(-11) < F(1, 2)
    assert 6+1+1+4 == 12 and 6+1+1+3 == 11


def unit(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def walk(lam, a, b, i, j):
    # Choose rational first and second edges. The other two are
    # intersections of two circles. Use a quadratic tower for their signs.
    a1, s = unit(a*lam/16)
    a2, v = unit((a-b)*lam/16)
    y = s-v
    assert -lam <= s <= lam and lam <= y <= 2*lam
    x, z = i*p(-17)*lam**2, j*p(-17)*lam
    dx, dy = x-(a1-a2), z-y
    q = dx*dx+dy*dy
    assert 0 < q < 4
    field = Tower(1)
    h = field.sqrt(1/q-F(1, 4))
    c = field.sub(x-dx/2, field.mul(dy, h))
    t = field.add(z-dy/2, field.mul(dx, h))
    assert field.sign(field.sub(t, s-lam/128)) > 0
    assert field.sign(field.sub(t, s+lam/128)) < 0
    assert field.sign(field.sub(c, x)) > 0
    assert field.sign(field.sub(c, a1-a2)) > 0
    row = [(F(0), F(0)), (a1, s), (a1-a2, y), (c, t), (x, z)]
    for start, end in zip(row, row[1:]):
        d = field.squared_distance(start, end)
        assert field.sign(field.sub(d, F(1))) == 0
    field.sign.cache_clear()


def trees():
    # Possible nontrivial predecessor weights after the single large
    # predecessor case has been excluded, using a finite subset recurrence.
    limit = 64
    nontrivial = set(range(1, limit+1))
    for i in range(1, 9):
        pairs = {a+b for a, b in product(nontrivial, repeat=2) if a+b <= limit}
        nontrivial = {k for k in range(1, limit+1)
                      if any(a*2 <= k for a in nontrivial) or any(s <= k for s in pairs)}
        assert nontrivial == set(range(2**i, limit+1))
    for n in range(1, 10001):
        ell = (2*n-1).bit_length()
        assert 2*n <= 2**ell < 4*n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    margins()
    trees()
    count = 0
    for args in product([p(-474), p(-640)], [-8, -2, 0, 5, 8],
                        [9, 12, 15], [-2, 0, 2], [-2, -1, 0, 1, 2]):
        walk(*args)
        count += 1
    print("GN1-GN17 scalar comparisons and merger induction through weight 64")
    print(count, "exact four-edge paths, including the displacement endpoints of GN6")
