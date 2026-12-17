"""Small exact audits for the planar sampler. No graph is constructed here.

The cube checks use i-valued character tables on a finite source. This
tests the unconditional positive-operator identities including nontrivial
dyadic tags and sampled main laws without reflection symmetry.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def cols(l):
    d = l**4-2*l*l+9
    return d, (-l**4+4*l*l-3, -4*l, 2*l*(l*l-1), 6-2*l*l)


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * x * det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]))


def cramer():
    # Four coordinate units in reduced and determinant-scaled systems.
    good = set()
    for inds in combinations(range(1, 14), 4):
        denominators, matrix = zip(*(cols(l) for l in inds))
        d = abs(det(matrix))
        if not d:
            continue
        good.add(inds)
        B = 10*(max(inds)+1)**4
        assert d <= 24*B**4
        for i in range(4):
            rhs = [(1 if k == i else 0) for k in range(4)]
            coeff = [F(denominators[j]*det(matrix[:j]+(rhs,)+matrix[j+1:]),
                       det(matrix)) for j in range(4)]
            assert all(d % c.denominator == 0 and abs(c) <= 6*B**4 for c in coeff)
            assert all(sum(coeff[j]*matrix[j][k]/denominators[j]
                           for j in range(4)) == rhs[k] for k in range(4))
    assert all(any(idx in good for idx in combinations(large, 4))
               for large in combinations(range(1, 14), 5))
    for l in range(1, 50):
        d, (a,b,c,e) = cols(l)
        assert a*a+2*b*b+c*c+2*e*e == d*d and a*b+c*e == 0
    return len(good)


# Ordinary cyclic side 3. The full tag has order 8 and the chosen main,
# doubled and next subgroups have orders 4, 2 and 8 respectively.
GROUP = tuple(product(range(3), range(8)))
SUB = {m: tuple(range(0, 8, 8//m)) for m in [2, 4, 8]}


def plus(x, u):
    return (x[0]+u[0]) % 3, (x[1]+u[1]) % 8


def times(k, u):
    return k*u[0] % 3, k*u[1] % 8


def norm2(z):
    return z[0]*z[0]+z[1]*z[1]


def main_and_cubes(words):
    # Keep weights as unnormalised integer multiplicities.
    K = [(x, a) for x in words for a in SUB[4]]
    p = Counter(plus(v, times(-1,w)) for v in K for w in K)
    d = Counter()
    for r, weight in p.items():
        d[times(2,r)] += weight
    J = p + d + Counter({(0, a): len(K)**2 // 2 for a in SUB[2]})
    assert sum(J.values()) == 3*len(K)**2
    for b in [-2,-1,1,2]:
        actual = Counter()
        cond = {r: Counter() for r in p}
        for v in K:
            for w in K:
                r = plus(v, times(-1,w))
                actual[times(b,r)] += 1
                cond[r][times(b,w)] += 1
        assert all(actual[z] <= J[z] for z in GROUP)
        for r in p:
            assert sum(cond[r].values()) == p[r]
            # Conditional pushforward is invariant by the doubled tag subgroup.
            assert all(cond[r][plus(z,(0,4))] == cond[r][z] for z in GROUP)
    return K, J


def operator_checks(J):
    mass = sum(J.values())
    # J at (x,a) has uniform tag on the two cosets of SUB[2] inside SUB[4].
    for x in range(3):
        assert J[x,0] == J[x,4] and J[x,2] == J[x,6]
        assert all(J[x,a] == 0 for a in range(1,8,2))
    assert all(J[z] == J[times(-1,z)] for z in GROUP)

    def j(k):
        t, u = k
        if u % 2:
            return F(0)
        # Third roots have real part -1/2 away from the identity.
        return sum(F(n,mass)*(1 if x*t % 3 == 0 else -F(1,2))
                   * (-1)**((u*a//4) % 2) for (x,a),n in J.items())

    spectrum = {k:j(k) for k in GROUP}
    for k, l in product(GROUP, repeat=2):
        if k[1] % 2:
            assert spectrum[k] == 0
        else:
            assert F(1,3) <= spectrum[k] <= 1
        assert 3*spectrum[plus(k,l)] >= spectrum[k]*spectrum[l]

    # A second ordinary coordinate enters at the next scale. Test (K9)
    # exactly. The multiplier of one lazy step is 5/8 off the DC mode.
    def walk(indices, length):
        return F(5,8)**(sum(t % 3 != 0 for t in indices)*length)

    for a, b, u in product(range(3), range(3), range(8)):
        old = walk([2*a], 2)*(u % 4 == 0)
        old2 = walk([4*a], 2)*(u % 2 == 0)
        H = walk([2*a,2*b], 3)*(u % 4 == 0)
        new = walk([a,b], 3+4*2)*(u % 8 == 0)
        new2 = walk([2*a,2*b], 3+4*2)*(u % 4 == 0)
        assert new2 <= H*old2 <= old2
        assert (u % 4 == 0) + new**2 + new2**2 <= (u % 2 == 0)+old**2+old2**2


# Characters of Z/4 at each root are recorded by their phases mod 4.
I = ((1,0), (0,1), (-1,0), (0,-1))


def face(x, directions):
    if not directions:
        return [(x,1)]
    y = face(x, directions[1:])
    return y + [(plus(z,directions[0]),-s) for z,s in y]


def cube_checks(K, J):
    phase = {x:(x[0]**2 + x[1]//2 + x[0]*x[1]) % 4 for x in GROUP}
    mass = sum(J.values())
    full = frozenset(GROUP)
    layer = frozenset(x for x in GROUP if x[0] != 2 and x[1] % 2 == 0)
    checks = 0
    for C in (full, layer):
        M = {}
        for s in range(1,4):
            m = [[0,0] for _ in range(4)]
            diag = [[[0,0] for _ in range(4)] for _ in range(4)]
            for dirs in product(J, repeat=s):
                weight = 1
                for u in dirs:
                    weight *= J[u]
                rows = [[0,0] for _ in range(4)]
                for x in C:
                    vertices = face(x, dirs)
                    if all(z in C for z,_ in vertices):
                        value = sum(phase[z]*sign for z,sign in vertices)
                        for i in range(4):
                            a,b = I[i*value % 4]
                            rows[i][0] += a
                            rows[i][1] += b
                for i,(a,b) in enumerate(rows):
                    m[i][0] += weight*a
                    m[i][1] += weight*b
                    for k,(c,d) in enumerate(rows):
                        diag[i][k][0] += weight*(a*c+b*d)
                        diag[i][k][1] += weight*(b*c-a*d)
            denom = len(C)*mass**s
            for i,(a,b) in enumerate(m):
                assert b == 0 and 0 <= a <= denom
                M[s,i] = F(a,denom)
                for k,(c,d) in enumerate(m):
                    lhs, imag = diag[i][k]
                    assert imag == d == 0 and lhs*(3*mass)**s >= a*c
                    checks += 1
            # (P11), including the initial step, with the actual exit cost.
            exit_prob = F(sum(J[v] for x in C for v in J if plus(x,v) not in C),
                          len(C)*mass)
            for i in range(4):
                if s == 1:
                    initial = [I[i*phase[x] % 4] for x in C]
                    old2 = F(norm2(tuple(map(sum, zip(*initial)))), len(C)**2)
                else:
                    old2 = M[s-1,i]**2
                # old <= sqrt(M[s,i])+exit_prob, with no numerical square roots.
                residual = old2 - M[s,i] - exit_prob**2
                assert residual <= 0 or residual**2 <= 4*exit_prob**2 * M[s,i]
        if C != full:
            continue
        # In this case all root shift errors vanish. Check the strong
        # three-term inequality directly on the sampled main probability.
        for coeff in product(range(4), repeat=3):
            total = [0,0]
            for x,v in product(C,K):
                t = sum(coeff[l]*phase[plus(x,times(l,v))] for l in range(3))
                total[0] += I[t % 4][0]
                total[1] += I[t % 4][1]
            value4 = F(norm2(total)**2, (len(C)*len(K))**4)
            for i in coeff:
                assert value4 <= 9*M[2,i]
                checks += 1
    return checks


def line_and_budgets():
    # Tail, geometric sum, tag and failed-cell budgets, with pi < 4.
    assert F(32,4096)+F(2,1024) < F(1,32)
    assert F(1,64)+F(1,1024)+F(1,16)+6*F(1,2**60) < F(7,8)
    assert F(1,2)+F(2,16)+F(8,3*16) < 1
    assert 2*F(1,2**24)+512*F(1,2**24) < F(3,8)
    # One possible root-independent subset of the divided thresholds
    # for (D12)-(D13), after using a*rho <= 1.
    assert 4*(2*F(1,2**20)+2*F(1,2**24))+8*F(1,2**48) < F(1,1024)
    # The gate precision and register estimates at all L >= 16 use the
    # following linear and polynomial comparisons.
    assert F(2)+F(8,5)*(8+F(15,16))+F(1,16) < 20
    assert 300+F(4+32,16)+32*(6+F(3,16)) < 1024
    assert 5*1024*341*F(17,16) < 2**21
    assert 2*16*8*2000 + 4*32 < 2**16 * 2**16


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run the checks without -O")
    bases = cramer()
    n = 0
    for words in [(0,), (0,1), (1,1,0), (0,1,2,2)]:
        K, J = main_and_cubes(words)
        operator_checks(J)
        n += cube_checks(K, J)
    line_and_budgets()
    print(f"Planar checks passed on {bases} bases and {n} cube and three-term tests.")
