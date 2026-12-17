"""Finite effective relation tests over several exponents. Python 3.9+."""
from itertools import product
from math import lcm


def run(moduli, p):
    e = lcm(*moduli)
    tau = e//p
    # Two sites over H0. Identify their direct sum with indices in A.
    A = list(product(*(range(a) for a in moduli*2)))
    N, d = len(A), len(moduli)
    H = range(N)
    def pack(xs):
        return lookup[tuple(x % a for x, a in zip(xs, moduli*2))]
    lookup = {x: i for i,x in enumerate(A)}
    add = [[pack(x+y for x,y in zip(a,b)) for b in A] for a in A]
    neg = [pack(-x for x in a) for a in A]
    E = [pack(a[d:]+a[:d]) for a in A]
    T = [pack(tau*x for x in a) for a in A]
    K = {i for i in H if T[i] == 0}
    F = set(T)
    reps = {T[i]: i for i in H}
    proj2 = [pack((0,)*d+a[d:]) for a in A]
    assert len(F)*len(K) == N
    assert all(i == 0 or any(add[i][j] == 0 for j in F) for i in F)
    B = [[sum((e//m)*x*y for m,x,y in zip(moduli*2, a,b))%e
          for b in A] for a in A]
    Bt = {(i,j): tau*B[reps[i]][reps[j]]%e for i in F for j in F}
    for i in F:
        assert i == 0 or any(Bt[i,j] for j in F)
        assert all(Bt[i,T[j]] == B[i][j] for j in H)
    zero = frozenset((0,))
    groups = {zero}
    todo = [zero]
    while todo:
        G = todo.pop()
        for x in H:
            if x not in G:
                L = set(G)
                y = x
                while y not in G:
                    L.update(add[y][g] for g in G)
                    y = add[y][x]
                L = frozenset(L)
                if L not in groups:
                    groups.add(L)
                    todo.append(L)
    def image(R):
        return {(T[x], T[y]) for x,y in R}
    def compress(R):
        return {(x, add[y][neg[proj2[y]]]) for x,y in R if proj2[x]==0}
    def check(R):
        # R is a full horizontal-vertical relation.
        assert len(R) == N
        dom = {x for x,y in R}
        D = N//len(dom)
        Rf = image(R)
        X = {x for x,y in Rf}
        U = {y for x,y in Rf if x == 0}
        assert len(U) <= len(F)//len(X) <= D
        assert all(Bt[y,u] == Bt[v,x] for x,y in Rf for u,v in Rf)
        L = {x for x,y in R if x in K and y in K}
        assert len(K) <= len(L)*D*D
        # Compression is "zero horizontal in slot two, then forget both."
        early = image(compress(R))
        late = compress(Rf)
        assert early <= late
        enough = {proj2[x] for x in K} == {proj2[x] for x in L}
        if enough:
            assert early == late
        onto_domain = {proj2[x] for x in dom} == set(proj2)
        onto_k = {proj2[x] for x in dom & K} == {proj2[x] for x in K}
        return [1, len(U) < len(F)//len(X), enough, early != late,
                early != late and onto_domain, early != late and onto_domain and onto_k]
    counts = [0]*6
    ann = [0]*5
    shear_wrong = 0
    def record(R):
        counts[:] = [a+b for a,b in zip(counts, check(R))]
    # Take all support subgroups. Include zero, paired, switched, and mixed forms.
    for S in groups:
        dual = {}
        SS = sorted(S)
        for y in H:
            dual.setdefault(tuple(B[y][x] for x in SS), set()).add(y)
        def test_form(b):
            nonlocal shear_wrong
            # Lines here have coefficient support subgroup S.
            R = {(x,y) for x in S for y in dual[tuple(b(x,z)%e for z in SS)]}
            record(R)
            RF = {(y,neg[x]) for x,y in R}
            record(RF)
            # Direct inversion after incrementing the coded bit by +1.
            RC = {(y,neg[x]) for x in S
                  for y in dual[tuple((b(x,z)+B[E[x]][z])%e for z in SS)]}
            assert RC == {(add[x][neg[E[y]]], y) for x,y in RF}
            if RC != {(add[x][E[y]], y) for x,y in RF}:
                shear_wrong += 1
            assert image(RC) == {(add[x][neg[E[y]]], y) for x,y in image(RF)}
            record(RC)
            # Section proof must use only lifts, not arbitrary projected solutions.
            support = {T[s]:s for s in S}
            for v,y in image(RC):
                assert neg[y] in support
                x = support[neg[y]]
                for z,u in support.items():
                    assert (tau*(b(x,u)+B[E[x]][u]))%e == Bt[v,z]
            # cp:ann at t=1 for the first slot, with the second slot reserved.
            onto = {add[x][neg[proj2[x]]] for x in support} == {x for x in F if not proj2[x]}
            sparse = all(any((tau*(b(x,w)+B[E[x]][w]))%e for y,w in support.items()
                             if y == proj2[y]) for z,x in support.items() if z != 0 and not proj2[z])
            if not (onto and sparse):
                return
            ann[0] += 1
            # Test every projected representative and, separately, a fake saturated one.
            proj = image(RC)
            horiz = {v for v,y in proj}
            perp = {w for w in F if all(Bt[v,w] == 0 for v in horiz)}
            if len(horiz)*len(perp) > len(proj):
                ann[1] += 1
            for v,y in proj:
                if not v or proj2[v]:
                    continue
                ann[2] += 1
                assert proj2[y] != 0
                if any(proj2[add[y][w]] == 0 for w in perp):
                    ann[3] += 1
                for w in perp:
                    if (v,add[y][w]) not in proj:
                        ann[4] += 1
        test_form(lambda x,z:0)
        test_form(lambda x,z:B[x][z])
        test_form(lambda x,z:B[E[x]][z])
        test_form(lambda x,z:B[proj2[x]][z]-2*B[E[x]][z])
        if moduli == (4,2) and S == frozenset(i for i in H if A[i][0]%2 == 0):
            # A polar on S, not the pullback of an ambient one.
            filt = lambda i: A[i][0]//2
            b = lambda x,z:2*(filt(x)*A[z][3]+filt(z)*A[x][3])
            R = {(x,y) for x in S for y in dual[tuple(b(x,z)%e for z in SS)]}
            assert check(R)[-1]
            print("  mixed polar surjects on omitted domain and K there, but compressions",
                  len(image(compress(R))), len(compress(image(R))))
            test_form(b)
    print("H0", moduli, "p", p, "tau", tau, "subgroups", len(groups))
    print("  records,strict vertical,adequate deletion,exceptions,onto-domain exceptions,"
          "onto-domain+K exceptions", counts)
    print("  wrong shear sign detected", shear_wrong)
    print("  onto+sparse, strict, effective lifts, failures after saturation, fake lifts", ann)
    if e > 2:
        assert shear_wrong
    if e == p:
        assert not counts[1] and not counts[3]
    if e % (p*p) == 0:
        assert counts[1] and counts[3]


if __name__ == "__main__":
    for group, prime in [((2,),2),((3,),3),((4,),2),((2,2),2),
                         ((4,2),2),((6,),2),((6,),3),((8,),2),((9,),3)]:
        run(group, prime)

