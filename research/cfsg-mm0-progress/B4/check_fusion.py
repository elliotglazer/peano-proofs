"""Diagnostics for the two-group and fusion steps in OddCores.md. Python 3.10+."""
from itertools import product, permutations, combinations

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def binary(d, poly):
    n = 1 << d
    def mult(x, y):
        r = 0
        while y:
            if y & 1:
                r ^= x
            x <<= 1
            if x & n:
                x ^= poly
            y >>= 1
        return r
    M = [[mult(x,y) for y in range(n)] for x in range(n)]
    assert all(set(row)==set(range(n)) for row in M[1:])
    return M


def isolated():
    # S=UT3(F4) extended by the graph-field involution.
    # Elements are (a,b,c,i), the 12,23,13 entries and the automorphism bit.
    m = binary(2, 0b111)
    def alpha(x):
        a,b,c = x
        return m[b][b],m[a][a],m[c][c]^m[m[a][a]][m[b][b]]
    def op(x,y):
        a,b,c,i = x
        d,e,f = alpha(y[:3]) if i else y[:3]
        return a^d,b^e,c^f^m[a][e],i^y[3]
    S = set(product(range(4),range(4),range(4),range(2)))
    T = {x for x in S if not x[3]}
    U = {x for x in T if x[:2]==(0,0)}
    e,z,v = (0,0,0,0),(0,0,1,0),(0,0,0,1)
    assert all(alpha(alpha(x[:3]))==x[:3] for x in T)
    assert all(op(v,op(op(x,y),v))==op(op(v,op(x,v)),op(v,op(y,v))) for x,y in product(T,repeat=2))
    I = {x for x in S if op(x,x)==e}
    def cent(D):
        return {x for x in S if all(op(x,y)==op(y,x) for y in D)}
    assert cent(U)==T and cent(S)=={e,z}
    assert U<=I and len(U)==4 and all(op(x,u) in {op(y,x) for y in U} for x,u in product(S,U))
    E = {x for x in T if not x[1]}
    assert len(E)==16 and E<=I and E<=cent(E)
    fours = {frozenset((e,x,y,op(x,y))) for x,y in combinations(I-{e},2) if op(x,y)==op(y,x)}
    isolated = [V for V in fours if cent(V)&I==V]
    assert frozenset((e,z,v,op(z,v))) in isolated
    for V in isolated:
        assert z in V and V&T=={e,z}
        for x in V-T:
            D = cent({x})
            R = D&T
            assert D==cent(V)==R|{op(x,t) for t in R}
            assert len(R)==8 and R&I=={e,z}
            assert {op(t,t) for t in D}&I=={e,z}
            fixed_cosets = {frozenset(op(t,u) for u in U) for t in T-U if
                            op(x,op(t,x)) in {op(t,u) for u in U}}
            assert fixed_cosets and all(r&R for r in fixed_cosets)
    inverses = {x:next(y for y in S if op(x,y)==e) for x in S}
    # An isolated four need not become extendible without the transfer hypothesis.
    assert all(frozenset(op(op(inverses[x],a),x) for a in V) in isolated for V,x in product(isolated,S))
    print(f"order {len(S)}: {len(fours)} fours, {len(isolated)} isolated, unique square and coset tests passed")


def generate(gens, op, e):
    H = {e}
    queue = [e]
    for x in queue:
        for g in gens:
            y = op(x,g)
            if y not in H:
                H.add(y)
                queue.append(y)
    return frozenset(H)


def subgroups(S, op, e):
    found = {frozenset([e]):frozenset()}
    queue = list(found)
    for D in queue:
        for a in S-D:
            gens = found[D]|{a}
            E = generate(gens,op,e)
            if E not in found:
                queue.append(E)
                found[E] = gens
    return found


def fusion(name, G, S, op, e, expected_M):
    H = subgroups(S,op,e)
    inv = {x:next(y for y in G if op(x,y)==e) for x in G}
    conj = {x:{a:op(op(inv[x],a),x) for a in S} for x in G}
    def image(D,x):
        return frozenset(conj[x][a] for a in D)
    def central(D):
        return frozenset(x for x in S if all(conj[x][a]==a for a in H[D]))
    images = {D:{x:image(D,x) for x in G if all(conj[x][a] in S for a in H[D])} for D in H}
    N = {D:frozenset(x for x in images[D] if images[D][x]==D) for D in H}
    centric = {D for D in H if central(D)<=D}
    M = generate(set.union(*(set(N[D]) for D in centric)),op,e)
    assert S<=M<G and len(M)==expected_M
    total = exterior = different = 0
    for D in H:
        target = max(images[D].values(),key=lambda B:len(N[B]&S))
        assert len(N[target])//len(N[target]&S)%2==1
        if D!=S:
            assert D<N[D]&S
        # Every endpoint can be adjusted to send its Sylow normalizer inside S.
        for B in set(images[D].values()):
            assert any(Y==target and image(N[B]&S,x)<=N[target]&S for x,Y in images[B].items())
        if central(target)-target:
            # Each normalizer automorphism extends to a larger subgroup of S.
            E = {op(a,b) for a in target for b in central(target)}
            assert target<E<=S
            restrictions = {tuple(conj[x][a] for a in H[target]) for x in N[target]
                            if image(central(target),x)==central(target)}
            assert all(tuple(conj[x][a] for a in H[target]) in restrictions for x in N[target])
        maps = {tuple(conj[x][a] for a in D) for x in images[D] if x in M}
        for x in images[D]:
            assert tuple(conj[x][a] for a in D) in maps
            total += 1
            if x not in M:
                exterior += 1
                different += int(any(conj[x][a]!=a for a in D))
    # Under fusion control, strong embedding agrees with the centralizer test.
    I = {a for a in M if a!=e and op(a,a)==e}
    centralizers = all(op(a,x)!=op(x,a) for a,x in product(I,G-M))
    strong = all(op(op(inv[x],a),x) not in M for a,x in product(I,G-M))
    assert centralizers==strong
    print(f"{name}: {len(H)} subgroups, {len(centric)} centric, |M|={len(M)}, "
          f"{total} restrictions, {exterior} external, {different} external nonidentity, "
          f"strong embedding={strong}")
    return strong,different


def symmetric():
    identity = tuple(range(5))
    e = identity,0
    G = set(product(permutations(identity),range(2)))
    def op(x,y):
        a,i = x
        b,j = y
        return tuple(a[b[t]] for t in identity),i^j
    S = generate([((1,2,3,0,4),0),((0,3,2,1,4),0),(identity,1)],op,e)
    assert len(S)==16 and len(G)==240
    strong,different = fusion("S5 x C2",G,S,op,e,48)
    assert not strong and different


def linear():
    m = binary(3,0b1011)
    e = (1,0,0,1)
    G = {(a,b,c,d) for a,b,c,d in product(range(8),repeat=4) if m[a][d]^m[b][c]==1}
    S = frozenset((1,b,0,1) for b in range(8))
    def op(x,y):
        a,b,c,d = x
        u,v,w,z = y
        return m[a][u]^m[b][w],m[a][v]^m[b][z],m[c][u]^m[d][w],m[c][v]^m[d][z]
    assert len(G)==504 and len(S)==8
    strong,different = fusion("SL2(8)",G,S,op,e,56)
    assert strong and not different


if __name__=="__main__":
    isolated()
    symmetric()
    linear()
