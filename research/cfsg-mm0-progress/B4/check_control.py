"""Non-normal prime deletion and conjugate control in a solvable rank-three example."""
from itertools import product

if not __debug__:
    raise RuntimeError("run with assertions enabled")

# H=(C29:C7) x (C7:C3). An embedded A=C2^3 in H semidirect A
# acts on the second translation factor by its first sign.
H = set(product(range(29), range(7), range(7), range(3)))
e = (0,0,0,0)
A = set(range(1,8))
Fours = {frozenset((i,j,i^j)) for i in A for j in A if i!=j}
pows = [pow(16,i,29) for i in range(7)]
assert len(set(pows))==7 and pow(16,7,29)==1


def mul(x,y):
    a,b,c,d = x
    u,v,w,t = y
    return (a+pows[b]*u)%29,(b+v)%7,(c+(1<<d)*w)%7,(d+t)%3


def inv(x):
    a,b,c,d = x
    return -a*pows[-b]%29,-b%7,-c*(1<<(-d%3))%7,-d%3


def conj(x,t):
    return mul(mul(inv(t),x),t)


def product_set(X,Y):
    return {mul(x,y) for x in X for y in Y}


def subgroup(gens):
    out = {e}
    todo = [e]
    for x in todo:
        for y in gens:
            z = mul(x,y)
            if z not in out:
                out.add(z)
                todo.append(z)
    return frozenset(out)


def act(x):
    a,b,c,d = x
    return a,b,-c%7,d


def fixed(X,F):
    return {x for x in X if all(not t%2 or act(x)==x for t in F)}


def main():
    assert len(H)==4263 and all(mul(t,inv(t))==e for t in H)
    gens = [(1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1)]
    assert subgroup(gens)==H
    assert all(act(mul(x,y))==mul(act(x),act(y)) for x in H for y in gens)
    C = fixed(H,A)
    Y = {a:fixed(H,[a]) for a in A}
    assert len(C)==609 and all(fixed(Y[a],[b])<=Y[b] for a,b in product(A,repeat=2))
    B = {t for t in H if t[1]==t[2]==0}
    h = gens[3]
    assert subgroup([gens[0],h])==B and h in C
    assert all(conj(t,y) in B for t in B for y in C)
    # No C-stable 7'-group meets H-B. A nonzero second coordinate
    # maps to C7, while a nonzero third coordinate forces a translation.
    for x in H-B:
        if not x[1]:
            y = mul(inv(x),conj(x,h))
            assert y[0]==y[1]==y[3]==0 and y[2]
    assert any(conj(t,gens[2]) not in B for t in B)
    # The odd complementary cores of H and C follow by testing the
    # largest possible normal subgroup inside B against all generators.
    K = {t for t in B if all(conj(t,g) in B for g in gens)}
    assert K==subgroup(gens[:1])
    core = {a:B if Y[a]==C else K for a in A}

    Z = subgroup(gens[1:3])
    M = {t for t in H if all(conj(x,t) in Z for x in gens[1:3])}
    assert len(Z)==49 and len(M)==147 and len(H)//len(M)==29
    # All Sylows are obtained by C-conjugacy. Every nontrivial
    # compatible 7-group is a Sylow or an invariant line in one.
    controls = {}
    normalizers = {}
    for t in subgroup(gens[:1]):
        assert t in C
        z = frozenset(conj(x,t) for x in Z)
        m = frozenset(conj(x,t) for x in M)
        assert all(act(x) in z for x in z)
        controls[z]=m
        normalizers[z]=m
        for x in z-{e}:
            D = subgroup([x])
            if D not in normalizers and all(act(y) in D for y in D):
                normalizers[D] = frozenset(t for t in H if conj(x,t) in D)
    assert len(controls)==29 and len(normalizers)==59
    assert all(product_set(K,M&U)==U if U==H else U in controls.values()
               for U in normalizers.values())
    # For U<H the 7'-core is trivial. Each such normalizer requires
    # precisely the matching conjugate of M in equation (5).
    for m in controls.values():
        assert h in m  # so the preceding h argument confines its 7'-core to B
        assert not {x for x in m-{e} if x[1]==x[2]==0 and
                    all(conj(x,y) in B for y in m)}
        assert sum(m<=n for n in controls.values())==1
    assert all(product_set(core[a],Y[a]&M)==Y[a] for a in A)
    L = B&M
    strict = 0
    for F in Fours:
        KF = subgroup(set.union(*(core[a] for a in F)))
        assert product_set(KF,L)==B==product_set(L,KF)
        strict += int(KF<B)
        assert all(conj(k,t) in KF for k in KF for t in fixed(M,F))
    assert strict==1 and product_set(B,Z)==product_set(Z,B)==H
    R = subgroup({conj(x,b) for x in gens[1:3] for b in B})
    assert len(R)==29*49 and all(conj(x,y) in R for x in R for y in gens)
    print("order 4263: nonnormal 7'-deletion, 29 Sylows, 59 invariant nontrivial 7-groups, "
          "28 distinct other conjugate controls, one strict K_F")


if __name__=="__main__":
    main()
