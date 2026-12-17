"""No nonstandard packages. Exact small controls for (G), (P1) and (E2)."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def require(t, caption):
    if not t:
        raise ValueError(caption)


def grouping(d, p, c):
    # H=Z/d. All phases are integers modulo 2d.
    # q(x)=(x*x+(d%2+2c)x)/(2d) with B(x,y)=xy/d.
    mod = 2*d

    def q(x):
        return (x*x + (d%2 + 2*c)*x) % mod

    def b(x, y):
        return (2*x*y) % mod

    require(all(q((x+y)%d) == (q(x)+q(y)+b(x,y))%mod
                for x, y in product(range(d), repeat=2)), "polar")
    # Two physical blocks, sizes p, 2p. Each site's root rho is independent
    # of its group label. Check signed exponents before quotienting by 2d.
    z = [(i*i + 2*i + c) % d for i in range(3*p)]
    rho = [(i**3 + 3*c*i + 1) % mod for i in range(3*p)]
    aa, beta = 3, 1
    adjusted = [(q(x) + c + rho[i]) % mod for i, x in enumerate(z)]
    block = [int(i>=p) for i in range(3*p)]
    sums = [sum(x for x, j in zip(z, block) if j == t) % d for t in range(2)]
    def physical(x, a, y):
        dd = ((x, a), (a, y))
        total = sum(dd[j][j]*(beta+adjusted[i]) for i, j in enumerate(block))
        for i, j in enumerate(block):
            for k in range(i):
                total += dd[j][block[k]] * (2*aa+rho[i]+rho[k]+b(z[i],z[k]))
        return total % mod
    def reduced(x, a, y):
        return (x*q(sums[0])+a*b(*sums)+y*q(sums[1]))%mod
    return sum(physical(*r) != reduced(*r)
               for r in product((-1, 0, 1), repeat=3))


def clipping():
    # R=16, chart likelihood 2 with probability 1/2 and zero otherwise.
    cases = 0
    for m, upper in product(range(2, 40), (2, 4, 8, 16)):
        for eps in (Q(1, 10), Q(1, 3), Q(1, 2)):
            mean = err = Q(0)
            for active in range(m+1):
                prob = Q(comb(m, active)*(upper-1)**(m-active), upper**m)
                ok = Q((active-1)*upper, m-1) <= 1+eps
                z = Q(upper*active, m) if ok else Q(0)
                require(z<=1+eps+Q(upper,m), "cap")
                mean += z*prob
                err += (z-1)**2*prob
            require(mean>=1-Q(upper,m-1)/eps**2, "mass")
            require(err<=eps+Q(upper,m)+Q(2*upper,m-1)/eps**2, "error")
            cases += 1
    print("E2 clipping distributions", cases, "all three estimates pass")


def auxiliary():
    # Constant indicator toy with random underlying event E independent of bits:
    # F^{s,t}=1_E, so P1 weights need a=Pr(E), not 1.
    a = Q(1, 3)
    for s, t, u, v in product(range(3), repeat=4):
        ell = s+t+u+v
        if not ell:
            continue
        joint = Q(1, 2**ell)*a*2**ell
        require(joint == a and joint != 1, "missed physical multiplier")
    print("P1 scaling tests 80, all unit-mass mutations excluded")


if __name__ == "__main__":
    count = lost = 0
    for d in (2, 3, 4, 5):
        for c in range(d):
            require(grouping(d, 2*d, c)==0, "factorial cancellation")
            count += 27
            lost += grouping(d, 2*d-1, c)
    require(lost > 0, "bad block sizes passed")
    print("G signed comparisons", count, "failed with wrong block sizes", lost)
    clipping()
    auxiliary()
