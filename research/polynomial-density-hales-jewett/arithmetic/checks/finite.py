"""Exact diagnostic examples for the additive reduction. Python 3."""
from itertools import product
from math import gcd
from fractions import Fraction


def require(ok, name):
    if not ok:
        raise ValueError(name)


def parity(a):
    return bin(a).count("1") % 2


def sign(a):
    return 1 - 2 * (a % 2)


def power(x, n):
    return product(x, repeat=n)


def paired(e):
    # Character table of T_2(e), tested at every primitive or imprimitive t.
    # Store roots of unity as integer multiples of 1,z, z^2 = s*z-1.
    if e == 2:
        roots, s = ((1, 0), (-1, 0)), 0
    else:
        s = {3: -1, 4: 0, 6: 1}[e]
        x, y = 1, 0
        roots = []
        for _ in range(e):
            roots.append((x, y))
            x, y = -y, x+s*y
        require((x, y) == (1, 0) and len(set(roots)) == e, "root order")
    g = gcd(e, 2)
    R = range(e)
    V = list(power(R, 2))
    count = pure = nonhomogeneous = split_tests = has_wrong_sign = 0
    for c, d, a, b, m in product(R, R, range(0, e, g), range(0, e, g), R):
        count += 1
        # c,d dual to (Eii,ei). a,b dual to (2Eii,0). m off-diagonal.
        q = {(x,y): (c*x+d*y+a*(x*(x-1)//2)+b*(y*(y-1)//2)+m*x*y) % e
             for x,y in V}
        pol = {(x,y): ((a*x+m*y) % e, (b*y+m*x) % e) for x,y in V}
        order = len(set(pol.values()))
        ker = [v for v in V if pol[v] == (0,0)]
        require(order * len(ker) == e*e, "kernel index")
        descending = all(q[v] == 0 for v in ker)
        u = sum(roots[r][0] for r in q.values())
        v = sum(roots[r][1] for r in q.values())
        require((u*u+s*u*v+v*v)*order == (e**4 if descending else 0),
                "squared multiplier")
        if not descending:
            continue
        pure += 1
        rho = ((2*c-a) % e, (2*d-b) % e)
        nonhomogeneous += rho != (0,0)
        possible = [z for z in V if tuple((2*x) % e for x in pol[z]) == rho]
        require(possible, "discrepancy has no half")
        l, t = pol[min(possible)]
        A, B = (c-l) % e, (d-t) % e
        require((2*A-a) % e == 0 and (2*B-b) % e == 0, "homogeneous polar")
        for x,y in V:
            split_tests += 1
            f = A*x*x+B*y*y+m*x*y
            r = l*x+t*y
            require((f+r) % e == q[x,y], "refinement split")
            has_wrong_sign += (f-r) % e != q[x,y]
        # Change N=2,m=1 basis along a unimodular column and compare polar.
        for x,y in V:
            if gcd(x, y, e) != 1:
                continue
            p = (a*x*x+2*m*x*y+b*y*y) % e
            require(e // gcd(p, e) <= order, "restricted pairing order")
    require(count == e**3*(e//g)**2, "character count")
    require(has_wrong_sign or e == 2, "negative sign control")
    print("T2", e, "characters", count, "descending", pure,
          "nonhomogeneous", nonhomogeneous, "split tests", split_tests,
          "wrong sign rejected", has_wrong_sign)


def orbit():
    # Sym_3(F_2), independent coordinates 11,22,33,12,13,23.
    T = range(64)
    cols = [i for i in range(1,8)]
    edge = [i+8*((i & 3) == 3)+16*((i & 5) == 5)+32*((i & 6) == 6)
            for i in cols]
    A = set()
    for i in T:
        x = (37*i+11) % 64
        if not any(x ^ y in A for y in edge):
            A.add(x)
    require(not any(x ^ y in A for x in A for y in edge), "avoiding")
    F = [int(x in A) for x in T]
    # Lower order (<4) is precisely all functions of the diagonal.
    P = [Fraction(sum(F[x ^ j] for j in range(0,64,8)), 8) for x in T]
    R = [f-v for f,v in zip(F,P)]
    energy = sum(v*v for v in P)/64
    # On J=(e1,e2), J'=(e1,e3), use complementary two-point weights.
    patches = [(0,1,3),(0,2,4)]

    def compare(flag):
        lhs = rhs = gain = 0
        for i,(a,b,c) in enumerate(patches):
            table = [j*(1<<a)+k*(1<<b)+l*(1<<c) for j,k,l in power(range(2),3)]
            for x in T:
                w = int(((x >> flag) & 1) == i)
                g = [Fraction(F[x ^ j]+F[x ^ j ^ (1<<c)], 2) for j in table]
                h = [(R[x ^ j]+R[x ^ j ^ (1<<c)])/2 for j in table]
                lhs += w*sum(v*v for v in g)
                rhs += w*sum(F[x ^ j]-R[x ^ j]**2 for j in table)
                gain += w*sum(v*v for v in h)
        require(lhs == rhs+gain, "pointwise projection")
        return lhs/(64*8), rhs/(64*8), gain/(64*8)
    good = compare(5)
    require(good[1] == energy and good[2] > 0, "weighted energy")
    # These weights still have marginal one but lose invariance.
    bad = [flag for flag in range(1,5) if compare(flag)[1] != energy]
    require(bad, "negative balance control")
    print("Sym3", "size", len(A), "energy", energy,
          "restriction", good[0], "gain", good[2], "bad bits", bad)


if __name__ == "__main__":
    for modulus in (2,3,4,6):
        paired(modulus)
    require(gcd(2,3,6) == 1 and gcd(2,6) != 1 and gcd(3,6) != 1,
            "unimodular need not contain a unit")
    orbit()

