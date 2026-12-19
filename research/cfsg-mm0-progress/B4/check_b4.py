"""Independent finite examples for the two supporting B4 notes. Python 3.10+."""
from itertools import product
from functools import reduce
from operator import mul

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def project():
    # The extraspecial group on the 4-space of even-weight words of length 5.
    # A central bit records the circulant bilinear factor. Rotation has order 5.
    V = [i for i in range(32) if i.bit_count() % 2 == 0]
    L = set(product(V, (0, 1)))

    def rot(a):
        return ((a << 1) | (a >> 4)) & 31

    def m(g, h):
        a, i = g
        b, j = h
        c = ((rot(a) ^ rot(rot(a))) & b).bit_count() % 2
        return (a ^ b, i ^ j ^ c)

    def x(g):
        return rot(g[0]), g[1]

    def chi(y, g):
        return (0, m(y, g)[1] ^ m(g, y)[1])

    assert all(m(m(a,b),c) == m(a,m(b,c)) for a,b,c in product(L,repeat=3))
    assert all(x(m(a,b)) == m(x(a),x(b)) for a,b in product(L,repeat=2))
    assert all(x(x(x(x(x(g))))) == g for g in L)
    z = (0, 1)
    checked = 0
    # Vectors in the group algebra act by left multiplication on its regular
    # representation. This evaluates the three operators without dense matrices.
    for y in L:
        if y[0] == 0:
            continue
        orbit = [y]
        for i in range(4):
            orbit.append(x(orbit[-1]))
        vec = dict(zip(orbit, (1, -3, 3, -1)))
        survivor = y
        for j in (1, 2, 3, 4):
            images = {m(chi(orbit[j],g),chi(y,g)) for g in L}
            assert images == {(0,0),z}
            if j == 4:
                break
            g = next(g for g in L if chi(orbit[j],g) != chi(y,g))
            survivor = m(survivor,chi(y,g))
            nxt = {}
            for u, a in vec.items():
                p = m(u,chi(u,g))
                t = m(u,chi(orbit[j],g))
                nxt[p] = (nxt.get(p,0)+a) % 5
                nxt[t] = (nxt.get(t,0)-a) % 5
            vec = {u:a for u,a in nxt.items() if a}
        assert vec == {survivor:4, m(survivor,z):1}  # (1-z)^3 = 4(1-z)
        checked += 1
    assert checked == 30
    print("commutator projection: 30 noncentral elements, 120 difference images")


def three():
    # Threshold check. A quadratic element in GL2(3) acts nontrivially on Q8.
    def m(u,v):
        a,b,c,d=u
        e,f,g,h=v
        return tuple(k % 3 for k in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))
    I = (1,0,0,1)
    i,j = (0,1,2,0),(1,1,1,2)
    base = {I,i,j,m(i,j)}
    Q = base | {tuple(-a % 3 for a in v) for v in base}
    assert len(Q)==8 and all(m(a,b) in Q for a,b in product(Q,repeat=2))
    x = (1,1,0,1)
    N = (0,1,0,0)
    assert m(N,N)==(0,0,0,0) and m(m(x,x),x)==I
    assert {m(m(m(x,x),v),x) for v in Q}==Q and m(x,i)!=m(i,x)
    print("q=3 negative control: quadratic normalizer of Q8 is not centralizing")


def replacement():
    # B = F_3^3. The acting part is the group 1+aN+bN^2 for a 3-block.
    # A projects onto the full acting part. Every abelian subgroup has order
    # at most 27, by its projection size and the corresponding fixed space.
    P = set(product(range(3),repeat=5))
    e = (0,)*5
    def m(x,y):
        i,j,k,a,b=x
        u,v,w,c,d=y
        return tuple(t%3 for t in (i+u+a*v+b*w, j+v+a*w, k+w, a+c,b+d+a*c))
    inv = {a:next(b for b in P if m(a,b)==e) for a in P}
    def conj(H,x):
        return {m(m(inv[x],a),x) for a in H}
    B={x for x in P if x[3:]==(0,0)}
    A={x for x in P if x[1:3]==(0,0)}
    assert all(m(a,b)==m(b,a) in A for a,b in product(A,repeat=2))
    L={x for x in B if conj(A,x)==A}
    R={m(a,l) for a in A for l in L}
    checked=0
    for x in B-L:
        if conj(R,x)!=R:
            continue
        I=A&conj(A,x)
        C={m(m(inv[x],inv[a]),m(x,a)) for a in A}
        J={e}
        while True:
            K=J | {m(a,b) for a in J for b in I|C}
            if K==J:
                break
            J=K
        assert len(J)==len(A)==27 and not B<=J and J<=R
        assert all(m(a,b)==m(b,a) for a,b in product(J,repeat=2))
        assert L < {t for t in B if conj(J,t)==J}
        checked+=1
    assert len(L)==9 and checked==18
    print("replacement: 18 conjugators in order 243, normalizer increases from 9 to 27")


def span():
    # H = (C11 : C5) x C3^3, acted on by all eight independent sign patterns
    # on the C3 factors. Y_a is the full fixed group of a. D(S)=S for q=5.
    elems=set(product(range(11),range(5),range(3),range(3),range(3)))
    A=set(range(1,8))
    def fixed(P,a):
        return {x for x in P if all(x[2+i]==0 or not (a>>i)&1 for i in range(3))}
    def prod(X,Y):
        return {((x+pow(3,j,11)*u)%11,(j+k)%5,(b+d)%3,(c+f)%3,(e+h)%3)
                for x,j,b,c,e in X for u,k,d,f,h in Y}
    Y={a:fixed(elems,a) for a in A}
    B={x for x in elems if x[1]==0}
    M={x for x in elems if x[0]==0}
    Z={x for x in M if x[2:]==(0,0,0)}
    F={frozenset((a,b,a^b)) for a,b in product(A,repeat=2) if a!=b}
    assert len(F)==7 and all(fixed(Y[a],b)<=Y[b] for a,b in product(A,repeat=2))
    for a in A:
        assert prod(Y[a]&B,Y[a]&M)==Y[a]
    for f in F:
        for T in (elems,B,M,B&M,Z):
            orders=[len(fixed(T,a)) for a in f]
            common=set.intersection(*(fixed(T,a) for a in f))
            assert len(T)*len(common)**2 == reduce(mul,orders,1)
        # For these direct products K_F = B. Verify using the three fixed parts.
        a,b,c=tuple(f)
        assert prod(prod(B&Y[a],B&Y[b]),B&Y[c])==B
    assert prod(Z,B)==prod(B,Z)==elems
    assert all(fixed(elems,a)==prod(fixed(B,a),fixed(Z,a)) for a in A)
    print("odd span: 7 balance rows, 35 order formulas, final order 1485")


if __name__=="__main__":
    project()
    three()
    replacement()
    span()
