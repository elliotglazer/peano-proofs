"""Input-side calculation for Ten §2 and TenLocal §1, using no table of extensions.
python -B -X utf8 hs_local.py eights.json words.json
"""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import sys

helper = Path(__file__).with_name("small_images.py")
if sha256(helper.read_bytes()).hexdigest() != "12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1":
    raise ValueError("wrong helper")
import small_images as sm
from small_images import require, reject
require(Path(sm.__file__).resolve() == helper.resolve(), "import path")


def involution_data(first, words):
    global one, mul
    sm.one, sm.mul, gens = sm.operations('HS', first, None)
    one, mul = sm.one, sm.mul
    row = next(x for x in sm.CHOICES if x[1] == 'HS')
    i, name, seed, *choice = row
    require(i == 9 and words[i]['name'] == name, 'wrong index')
    letters = sm.check_tuple(gens, words[i])
    h = sm.evaluate(seed, dict(zip('aAbB', letters)))
    total, data = sm.cover_involutions(sm.power(h, sm.order(h)//2), gens)
    require(total == 44352000 and [len(c) for _,_,c in data] == [7680,2880], 'orders')
    for orbit, cg, c in data:
        roots = sum(mul(g,g) == orbit[0] for g in c)
        threes = sm.odd_check(cg,c)[1]
        for h in threes:
            seen, _ = sm.orbit(h, gens, limit=total//720)
            require(len(seen) > total//720, 'large centralizer of a three')
        print('centralizer', len(c), 'roots', roots, 'threes with centralizer <720', len(threes),
              flush=True)
    bound, info = sm.outer_test(total, data, choice)
    x,y,z,d,keep,orbit = info
    require(d == 1 and bound == 2, 'the two prescribed maps')
    return gens, data[0], info


def action(gens, entry, info):
    # Conditioning on existence of an outer automorphism. After an inner
    # adjustment it fixes x,y and has a forced value on z.
    x,y,z,d,keep,orbit = info
    w, = [e for e in keep if e != z]
    orbit2, _ = sm.orbit(x, (x,y,w))
    require(len(orbit) == len(orbit2) and set(orbit) == set(orbit2), 'involution permutation')
    phi = dict(zip(orbit,orbit2))
    require(phi[x] == x and phi[y] == y and phi[z] == w, 'triple')
    require(all(phi[phi[g]] == g for g in orbit), 'square of outer map')

    def pair(g):
        ig = sm.inv(g)
        return sm.conjugate(g,x,ig), sm.conjugate(g,y,ig)

    cl, jgens, J = entry
    a = cl[0]
    _, tr = sm.orbit(a, gens, transport=True)
    imagepair = tuple(phi[g] for g in pair(a))
    b, = [g for g in cl if pair(g) == imagepair]
    invh,h = tr[b]

    def rho(e):
        return sm.conjugate(h,phi[e],invh)

    keys = {pair(g):g for g in J}
    require(len(keys) == len(J), 'pair not free')
    r = {g:keys[tuple(rho(e) for e in p)] for p,g in keys.items()}
    require(len(set(r.values())) == len(J) and r[a] == a, 'local action')
    for g in J:
        for j in jgens:
            require(r[mul(g,j)] == mul(r[g], r[j]), 'edge transport')
    print('action on J order', len(J), 'edge checks', len(jgens)*len(J), flush=True)
    return r


@lru_cache(maxsize=8192)
def inv(g):
    return sm.inv(g)


def sylow(J,a):
    T = {one,a}
    while len(T) < 512:
        tg = sm.closure(sorted(T))[0]
        for g in sorted(J):
            if g not in T and mul(g,g) in T and all(sm.conjugate(g,h,inv(g)) in T for h in tg):
                T |= {mul(g,h) for h in T}
                break
        else:
            raise ValueError('normalizer growth')
    require(len(T) == 512 and len(J)//len(T) == 15, 'Sylow order')
    return T


def maximal_cliques(edges, R, P, X):
    if not P and not X:
        yield R
        return
    pivot = max(P | X, key=lambda v: (len(P & edges[v]), v))
    for v in sorted(P - edges[pivot]):
        yield from maximal_cliques(edges, R | {v}, P & edges[v], X & edges[v])
        P.remove(v)
        X.add(v)


def candidates(T,a):
    def rep(g):
        return min(g,mul(g,a))
    vs = {rep(g) for g in T if g not in (one,a) and mul(g,g) in (one,a)}
    adj = {u:{v for v in vs-{u} if rep(mul(u,v)) == rep(mul(v,u))} for u in vs}
    large = []
    sizes = Counter()
    for C in maximal_cliques(adj, set(), set(vs), set()):
        B = {one,a} | C | {mul(g,a) for g in C}
        require(set(sm.closure(sorted(B))[1]) == B, 'clique closure')
        sizes[len(B)] += 1
        if len(B) >= 64:
            large.append(B)
    print('quotient graph vertices',len(vs),'preimage sizes',sorted(sizes.items()), flush=True)
    require(sizes == {32:4,64:2}, 'maximal cliques')
    return large


def transport(g,B):
    return frozenset(sm.conjugate(g,b,inv(g)) for b in B)


def normality(entry, large):
    _,jgens,J = entry
    test = [all(transport(g,B) == B for g in jgens) for B in large]
    require(sorted(test) == [False,True], 'unique normal plane')
    D, other = large[test.index(True)], large[test.index(False)]
    family = [frozenset(other)]
    for B in family:
        for g in jgens:
            C = transport(g,B)
            if C not in family:
                family.append(C)
                require(len(family) <= 5, 'five subgroups')
    require(len(family) == 5, 'orbit length')
    perms = [tuple(family.index(transport(g,B)) for B in family) for g in jgens]
    require(all(sorted(g) == list(range(5)) for g in perms), 'permutation')
    generated = [tuple(range(5))]
    for p in generated:
        for g in perms:
            q = tuple(g[j] for j in p)
            if q not in generated:
                generated.append(q)
    require(len(generated) == 120, 'action not full')
    require(all(transport(g,B) == B for g in sm.closure(sorted(D))[0] for B in family),
            'kernel')
    print('conjugate subgroups',len(family),'action',len(generated),'kernel',len(D))
    return D,other


def central_actions(entry, D, r, expected):
    a = entry[0][0]
    J = entry[2]
    bgen = sm.closure(sorted(D))[0]
    center = {x for x in D if all(mul(x,h) == mul(h,x) for h in bgen)}
    require(sorted(sm.order(x) for x in center) == [1,2,4,4], 'centre not cyclic four')
    sizes = []
    for outer in (False,True):
        correction = [(r[b] if outer else b,b,mul(a,b)) for b in bgen]
        candidates = {g for g in J if all(mul(g,d) in (mul(b,g),mul(ab,g))
                                          for d,b,ab in correction)}
        if not outer:
            require(candidates == D, 'inner kernel')
        sizes.append(len(candidates))
    require(sizes == [64,expected], 'outer kernel')
    print('centralizer modulo a, inner and outer', *sizes, flush=True)


def main(paths):
    require(len(paths) == 2, 'two input files')
    first = sm.load(paths[0], sm.DIGESTS[0])
    words = sm.load(paths[1], sm.DIGESTS[2])['rows']
    gens, entry, info = involution_data(first, words)
    a, _, J = entry[0][0], entry[1], entry[2]
    r = action(gens, entry, info)
    T = sylow(J,a)
    large = candidates(T,a)
    D,other = normality(entry,large)
    central_actions(entry,D,r,64)
    central_actions(entry,other,r,0)
    reject(normality,entry,[D,D])
    reject(normality,entry,[other,other])
    reject(central_actions,entry,other,r,64)
    reject(sm.check_tuple,gens,dict(generators=2,words=[[0]]))
    print('PASS 4 negative controls')


if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n')
    main(sys.argv[1:])
