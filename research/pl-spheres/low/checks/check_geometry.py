"""Independent integer/rational identities for the low-dimensional argument.

These are diagnostics of formulas and sign conventions on finite samples.
They do not attempt to test existence, regularity or convergence.
"""
from fractions import Fraction as F
from itertools import combinations, product


def eq(x, y):
    if x != y:
        raise ValueError((x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def test_reaction():
    # The 3-dimensional sectional curvature ordering is (K12,K20,K01).
    good = 0
    wrong = [0]*3
    axes = (0, 1, 2)
    for t, x, y in product(range(1, 6), range(6), range(6)):
        lam = [t, t+x, t+x+y]
        R, S = sum(lam), dot(lam, lam)
        sect = [F(R, 2)-e for e in lam]
        # Run the sectional reactions, contract to Ricci, then to scalar.
        dsect = [2*(sect[i]**2 + sect[(i+1)%3]*sect[(i+2)%3]) for i in axes]
        dlam = [sum(dsect)-z for z in dsect]
        eq(2*S, sum(dlam))
        frozen = dlam[0]*R - t*sum(dlam)
        eq(frozen, t*t*(2*x+y)+2*t*y*y+2*x*y*y+y**3)
        U = S-F(R*R, 3)
        eq(3*U, 2*(x*x+x*y+y*y))
        P = S*S - F(R, 2)*dot(lam, dlam)
        eq(P, t*t*(x*x+x*y+y*y) + 4*t*x*y*y + 2*t*y**3
           + 3*x*x*y*y + 3*x*y**3 + y**4)
        a = F(t, R)
        dU = 2*dot(lam, dlam)-F(2*R, 3)*sum(dlam)
        eq(dU*R - (2-a*a)*U*sum(dlam), -4*P + 2*a*a*U*S)
        wrong[0] += int(frozen != dlam[0]*R - 4*t*S)
        wrong[1] += int(P != S*S - R*dot(lam, dlam))
        good += 1
    total = 0
    for n in range(1, 6):
        for b, c in product(range(-n, 12), repeat=2):
            s, p = b+c, b*c
            if 2*s < n:
                continue
            ric = [b+c, b-n, c-n]
            slope = F(2*s, n)-1
            nuprime = -2*(n*n+p)
            lhs = 2*dot(ric, ric)-slope*nuprime
            eq(lhs, 4*s*s+2*n*n+(F(4*s, n)-6)*p)
            eq(lhs > 0, True)
            wrong[2] += int(lhs != 2*dot(ric, ric)+slope*nuprime)
            total += 1
    print("Ricci contact and quotient", good, "Ivey", total,
          "bad scalar/pair/sign detections", *wrong)


def test_harnack():
    # Pair index 0 is time. In all contractions p and q are spatial.
    tested, wrong = 0, 0
    for n in (2, 3):
        V, X = range(n+1), range(1, n+1)
        basis = list(combinations(V, 2))
        for seed in range(1, 15):
            U = []
            for k in range(4):
                u = {(i, i): 0 for i in V}
                for m, (i, j) in enumerate(basis):
                    z = ((m+1)**(k+1) + seed*(k+m+1) + seed**2 + 2*k) % 11-5
                    u[i, j], u[j, i] = z, -z
                U.append(u)
            S = {(i, j, k, l): sum(u[i, j]*u[k, l] for u in U)
                 for i, j, k, l in product(V, repeat=4)}
            B = {(a, b, i, j): sum(U[a][i, p]*U[b][j, p] for p in X)
                 for a, b, i, j in product(range(4), range(4), V, V)}
            A = {(i, j): [B[a, b, i, j]-B[a, b, j, i]
                          for a, b in product(range(4), repeat=2)]
                 for i, j in basis}
            for (i, j), (k, l) in product(basis, repeat=2):
                last = sum(S[i, p, k, q]*S[j, p, l, q] -
                           S[i, p, l, q]*S[j, p, k, q]
                           for p, q in product(X, repeat=2))
                gram = dot(A[i, j], A[k, l])
                eq(gram, 2*last)
                wrong += int(gram != last)
                tested += 1
    print("spacetime Gram entries", tested, "bad factor detections", wrong)


def test_stress():
    good = wrong = 0
    for seed in range(1, 100):
        rows = [[(z*seed + i*(z+1)**2) % 13 - 6 for z in range(3)]
                for i in range(1, 5)]
        X, Y, A, B = rows
        e = F(dot(X, X) + dot(Y, Y), 2)
        # Change of trace and the contraction estimate are independent.
        coeff = [dot(X, A)+dot(Y, B), dot(X, B)-dot(Y, A)]
        eq(dot(coeff, coeff) <= 2*e*(dot(A, A)+dot(B, B)), True)
        G = coeff
        MG = [dot(V, X)*G[0]+dot(V, Y)*G[1] for V in (X, Y)]
        for lag in (F(1, 3), F(2, 5), F(1, 100)):
            for eta in (F(1, 10), F(1, 101)):
                H = [g + lag*m/2 for g, m in zip(G, MG)]
                tension = [-lag*(G[0]*a+G[1]*b) for a, b in zip(X, Y)]
                pull = [dot(V, tension) for V in (X, Y)]
                eq(H, [g-v/2 for g, v in zip(G, pull)])
                hsq = dot(H, H)/(e+eta)
                cost = dot(tension, tension)/2
                slope = lag-1/(e+eta)
                total = hsq-cost+slope*(dot(G,G)-dot(G,pull))
                expected = (lag*dot(G,G)+lag**2*dot(G,MG)/2 +
                            lag**2*dot(MG,MG)/(4*(e+eta)))
                eq(total, expected)
                wrong += int(hsq-cost+slope*(dot(G,G)+dot(G,pull)) != expected)
                good += 1
    print("weighted Bochner entries", good, "bad trace sign detections", wrong)


if __name__ == "__main__":
    test_reaction()
    test_harnack()
    test_stress()
