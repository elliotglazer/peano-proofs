"""Check the sparse-incidence and probe inequalities of cp:ann. Python 3.9+."""
from itertools import combinations, product


def rank(p, rows):
    basis = {}
    for row in rows:
        x = [i % p for i in row]
        while any(x):
            j = next(j for j,a in enumerate(x) if a)
            if j in basis:
                v = basis[j]
                x = [(y - x[j]*b) % p for y,b in zip(x,v)]
            else:
                c = pow(x[j], -1, p)
                basis[j] = [(c*a) % p for a in x]
                break
    return len(basis)


def independent(p, span):
    rows = []
    for v in span:
        if rank(p, rows+[v]) > len(rows):
            rows.append(v)
    return rows


def all_spaces(p,n):
    """RREF bases."""
    for r in range(n+1):
        for piv in combinations(range(n),r):
            free = [(i,j) for i,x in enumerate(piv) for j in range(x+1,n) if j not in piv]
            for z in product(range(p),repeat=len(free)):
                M = [[int(x==j) for j in range(n)] for x in piv]
                for (i,j),a in zip(free,z):
                    M[i][j] = a
                yield [tuple(x) for x in M]


def run(p):
    n, slots = 4, 2
    bits = list(product(range(2),repeat=6))
    edges = list(combinations(range(n),2))
    probes = [[(1,0)],[(0,1)],[(1,1)],[(1,0),(0,1)]]
    counts = dict(spaces=0, tests=0, verified=0, without_onto=0,
                  without_sparse=0, missing_independence=0, pivot_estimates=0)
    for S in all_spaces(p,n):
        counts["spaces"] += 1
        span = [tuple(sum(a[i]*S[i][k] for i in range(len(S))) % p for k in range(n))
                for a in product(range(p),repeat=len(S))]
        D = [s for s in span if not any(s[slots:]) and any(s)]
        U = independent(p, [s for s in span if not any(s[:slots])])
        BD = independent(p, D)
        # x -> [J lambda,x] on a basis of S, over all chosen J.
        Jfuncs = [[tuple((a*v[0]+b*v[1])%p for v in S) for a,b in J]
                  for J in probes]
        # One thinned group on first two sites. Exactly four coin patterns.
        zprob = sum(rank(p, J)==0 for J in [Jfuncs[0],Jfuncs[1],Jfuncs[2],[]])
        assert zprob * 2**rank(p,Jfuncs[-1]) <= 4
        for fixed in (0,1):
            bad = {s:0 for s in D}
            for coins in bits:
                M = [[fixed*int(i==j) for j in range(n)] for i in range(n)]
                for (i,j),b in zip(edges, coins):
                    M[i][j]=M[j][i]=b
                def pairing(v,w):
                    return sum(w[j]*(v[0]*M[0][j]+v[1]*M[1][j]) for j in range(n))%p
                sparse = True
                for s in D:
                    if not any(pairing(s,w) for w in U):
                        bad[s] += 1
                        sparse = False
                # Detect any nonzero lambda and s supported in D having equal
                # character on S. This tests every possible polar lift.
                A = [[pairing(s,w) for w in S] for s in BD]
                for J in Jfuncs:
                    counts["tests"] += 1
                    onto = rank(p,J) == len(J)
                    fake_kernel = rank(p,A+J) < rank(p,A)+len(J)
                    if onto and sparse:
                        assert not fake_kernel
                        counts["verified"] += 1
                    elif sparse and fake_kernel:
                        counts["without_onto"] += 1
                    elif onto and fake_kernel:
                        counts["without_sparse"] += 1
                if len(S)==n and not any(M[i][j] for i in (0,1) for j in (2,3)):
                    assert not sparse
                    counts["missing_independence"] += 1
            for s, num in bad.items():
                counts["pivot_estimates"] += 1
                assert num*2**len(U) <= len(bits), (p,S,s,num)
    assert all(counts.values())
    print("p",p,counts)


if __name__=="__main__":
    run(2)
    run(3)

