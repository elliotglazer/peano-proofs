"""Maximum direction coverage in a second basis. Run with -I and no -O."""
from collections import Counter, defaultdict
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import argparse
if not __debug__:
    raise RuntimeError("Assertions required")
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--graphs",type=Path,help="directory of three original K21 files")
DIR=parser.parse_args().graphs
FILES = {
    440: (2099, "ec96c3a0a527cbe0ee184fc6b1e7b9b6654f363f0ebb485ba36595beedaa6b52"),
    442: (2100, "4f3b3a55ea559825ddcae760e56bb6ed69889ed2cd86e3596931a6bd3372a379"),
    449: (2198, "58a45c4e653ff63e0218e1dec988e0a532905969dda3fc7bf84a3c83874a3848"),
}
ADDED = {
    440: [
        [3, 2, -5, -3, -4, 3, 3, -4, -3, 2, 2, 3, 1],
        [-5, -2, 4, 4, 4, -1, -3, 6, 7, -2, -3, -6, 2],
        [-1, 0, 3, 4, 0, 1, 0, 1, 2, 0, -4, 2, 0],
        [1, -2, 0, 1, -3, 0, 4, 0, 2, -2, 0, 3, 1],
        [-1, 0, 3, -3, 0, 1, 0, 1, 2, 0, 3, 2, 2],
        [3, -1, -4, -6, 2, 1, 2, 1, -4, -1, 3, 0, 2],
    ],
    442: [
        [3, 2, -5, -3, -4, 3, 3, -4, -3, 2, 2, 3, 0],
        [-5, -2, 4, 4, 4, -1, -3, 6, 7, -2, -3, -6, 0],
        [-1, 0, 3, 4, 0, 1, 0, 1, 2, 0, -4, 2, 0],
        [1, -2, 0, 1, -3, 0, 4, 0, 2, -2, 0, 3, 1],
        [-1, 0, 3, -3, 0, 1, 0, 1, 2, 0, 3, 2, 3],
        [3, -1, -4, -6, 2, 1, 2, 1, -4, -1, 3, 0, 1],
    ],
    449: [
        [-2, 1, 1, 2, -2, -2, -2, -2, 2, 1, 1, -2, 0],
        [1, 5, 0, 1, -3, 0, 4, 0, -5, -2, 0, 3, 1],
        [1, -4, -4, -1, 1, 1, 1, 1, -1, 3, 3, 1, 1],
        [-5, -4, 0, 2, 1, 0, -6, 0, 4, 3, 0, -1, 1],
        [1, 3, 3, -1, 1, 1, 1, 1, -1, -4, -4, 1, 0],
        [-7, -6, 2, 1, 5, -4, -2, 3, 5, 1, 2, -6, 0],
    ],
}
N=343
# Basis (zeta^i * eta^j), eta=omega^(-1), order i=0..5, j=0,1
def red(data):
    def at(i,j): return data.get((i,j),0)
    return tuple(at(i,j)-at(6,j)-at(i,2)+at(6,2) for j in range(2) for i in range(6))
def xi(p):
    return red({((-k)%7,k%3):(-1)**k*x for k,x in enumerate(p)})
def plus(p,q):
    return tuple(a+b for a,b in zip(p,q))
def sub(p,q):
    return tuple(a-b for a,b in zip(p,q))
def scal(n,p):
    return tuple(n*a for a in p)
def prod(p,q,s=1):
    c=defaultdict(int)
    for a,x in enumerate(p):
        if x:
            for b,y in enumerate(q):
                if y:
                    c[(((a%6)+s*(b%6))%7,(a//6+s*(b//6))%3)]+=x*y
    return red(c)
one=xi([1])
def bar(p):
    return prod(one,p,-1)
def unit(p):
    return prod(p,p,-1)==scal(N*N,one)
g=red({(i,0):6-i for i in range(6)})
w7=prod(g,xi([1,0,-1,0,0,1]))
assert prod(w7,w7,-1)==scal(49,one)
def transform(p): # 343*bar(w)*vertex
    return prod(xi(p),w7,-1)
steps={}
for j in range(2):
    for i in range(7):
        u=red({(i,j):N})
        for s in (1,-1):
            steps[scal(s,u)]=(j,i)
assert len(steps)==28 and all(unit(u) for u in steps)
def sites(old):
    result=defaultdict(set)
    for p in old:
        for u,name in steps.items():
            result[plus(p,u)].add(name)
    assert not (set(result)&set(old))
    return {p:frozenset(v) for p,v in result.items()}
def signs(p):
    return max(p,scal(-1,p))

def orbit(a):
    return [signs(prod(a,xi([0]*k+[1]))) for k in range(21)]
U=orbit(scal(49,bar(w7)))
V=orbit(scal(7,prod(bar(w7),bar(w7))))
W=orbit(scal(N,one))
allpairs=set(U+V+W)
assert len(allpairs)==63 and all(map(unit,allpairs))
oldpairs=set(U+V+W[2::3])
assert {signs(u) for u in steps}==allpairs-oldpairs
p7=sub(one,xi([0]*6+[1]))
def read(n,rows):
    assert len(rows)==n
    assert all(len(r)==13 and all(type(k)==int for k in r) and 0<=r[-1]<5 for r in rows)
    assert all(all(x%49==0 for x in prod(xi(r[:-1]),p7)) for r in rows)
    points={transform(p):c for *p,c in rows}
    assert len(points)==n
    return points
def profile(old,extra,n):
    M=sites(old)
    H={p for p in M if len(M[p])>=2}
    T={p for p in H if len(M[p])==3}
    D=H-T
    assert all(len(M[p])==2 for p in D)
    assert len(set.union(set(),*(M[p] for p in T)))<=7
    # Every possible neighbour of a heavy point, including type zero.
    nbr=defaultdict(dict)
    for p in H:
        for step,label in steps.items():
            nbr[plus(p,step)][p]=label
    if len(old)>14:
        assert all(not nbr[p] for p in T)
        near=[x for x,L in nbr.items() if set(L)&T]
        assert len(near)==28*len(T)
        assert all(len(set(nbr[x])&T)==1 for x in near)
        assert all(len(nbr[x])==1 for x in near if x in M)
        print('neighbours of triples by (type, heavy degree)',
              sorted(Counter((len(M.get(x,())),len(nbr[x])) for x in near).items()))
        # Exact heavy components, now reconstructed by their middle vertices.
        assert all(len(nbr[p])<=2 for p in D)
        taken=set()
        paths=[]
        for p in D:
            if len(nbr[p])==2:
                q,r=nbr[p]
                assert q in D and r in D
                assert set(nbr[q])==set(nbr[r])=={p}
                assert not (taken & {p,q,r})
                taken.update((p,q,r))
                paths.append(M[p]|M[q]|M[r]|set(nbr[p].values()))
        assert taken=={p for p in H if nbr[p]} and len(paths)==21
        assert all(len(v)==8 for v in paths)
        sizes=Counter(len(v|M[p]|M[q]) for p,q in combinations(T,2) for v in paths)
        assert max(sizes)<14
        print('paths',len(paths),'isolated',len(H-taken),
              'sizes for pairs of triples plus path',sorted(sizes.items()))
    # Separate finite upper bound via connected components of cost at most two.
    def mask(a): return sum(1<<(7*j+i) for j,i in a)
    def labels(S):
        Q=set().union(*(M.get(x,()) for x in S))
        for p,q in combinations(S,2):
            step=steps.get(sub(p,q))
            if step is not None:
                Q.add(step)
        return Q
    def cost(x): return max(0,2-len(M.get(x,())))
    for p,q in combinations(T,2):
        if n!=449: assert M[p]&M[q]
    con=[set() for _ in range(6)]
    cand={frozenset((p,)) for p in H}
    sizes=[]
    for m in range(1,6):
        sizes.append(len(cand))
        nxt=set()
        for S in cand:
            con[m].add(mask(labels(S)))
            if m==5: continue
            cap=2-sum(map(cost,S))
            for x in S:
                children=(nbr.get(x,{}) if cap==0 else (plus(x,u) for u in steps))
                for y in children:
                    if y not in S and y not in old and cost(y)<=cap:
                        nxt.add(S|{y})
        cand=nxt
    for x in M:
        if len(M[x])==1:
            con[1].add(mask(M[x]))
            for u,t in steps.items():
                y=plus(x,u)
                if y in M and len(M[y])==1:
                    con[2].add(mask(M[x]|M[y]|{t}))
    con[1].add(0) # distinct masks from a lone type zero point
    agg=[{0}]
    for m in range(1,6):
        agg.append({u|v for j in range(1,m+1)
                 for u in con[j] for v in agg[m-j]})
    target=[3,6,8,11,13] if n==449 else [3,5,8,10,12]
    assert [max(x.bit_count() for x in Q) for Q in agg[1:]]==target
    chain=(3,5,1,2,4,6) if n==449 else (6,3,4,1,2,5)
    points=[list(extra)[j-1] for j in chain]
    assert [len(labels(points[:i])) for i in range(1,7)]==target+[14]
    print('connected counts',sizes,[len(Q) for Q in con[1:]])
    print('union counts',[len(Q) for Q in agg[1:]],'tight sizes',target+[14],flush=True)
    return M

def check_four(n,old):
    # Row index (1-based), exponent, sign, colour. The four additions
    # realize exactly the manuscript's nine-pair example in each graph.
    witness={
        440:((72,7,1,1),(213,1,-1,1),(50,0,1,1),(184,9,-1,1)),
        442:((216,13,1,0),(1,1,-1,1),(154,12,1,0),(19,6,1,0)),
        449:((106,9,-1,0),(267,4,1,0),(367,12,-1,1),(249,1,1,0))
    }[n]
    e={plus(list(old)[j-1],scal(s*N,xi([0]*k+[1]))):c for j,k,s,c in witness}
    assert len(e)==4 and set(e).isdisjoint(old)
    assert all(not unit(sub(x,y)) for x,y in combinations(e,2))
    labels=set()
    degrees=[]
    for x,c in e.items():
        assert 0<=c<5
        neighbours=[p for p in old if unit(sub(x,p))]
        assert all(old[p]!=c for p in neighbours)
        degrees.append(len(neighbours))
        labels.update(signs(sub(x,p)) for p in neighbours)
    assert degrees==[3,2,2,2]
    assert labels=={W[k] for k in (0,1,4,6,7,9,12,13,15)}
    print('four-point witness, degrees',degrees,'distinct labels',len(labels))

def check_edges(old,extra):
    assert not (set(extra)&set(old))
    points=old|extra
    bins=[set() for _ in range(3)]
    counts=[0,0,0]
    for p,q in combinations(points,2):
        v=sub(p,q)
        if unit(v):
            assert points[p]!=points[q]
            j=int(p in extra)+int(q in extra)
            counts[j]+=1
            bins[j].add(signs(v))
    assert bins[0]==oldpairs and set.union(*bins)==allpairs
    print('edges (old, between, added)',counts,
          'new labels via old and internal',len(bins[1]-oldpairs),len(bins[2]-oldpairs))
    return sum(counts)
def extra_points(n):
    return read(6,[[7*x for x in r[:-1]]+[r[-1]] for r in ADDED[n]])

for n in (440,449):
    extra=extra_points(n)
    labels=([(24,30),(6,13),(12,36),(4,16),(0,18),(22,28,40)]
            if n!=449 else [(7,31),(4,34),(21,27,15),(1,37),(3,9,39),(22,40)])
    X={plus(p,scal(N,xi([0]*k+[1]))):0
        for p,values in zip(extra,labels,strict=True) for k in values}
    assert len(X)==(13 if n==440 else 14) and set(X).isdisjoint(extra)
    print("Base with",len(X),"points")
    profile(X,extra,n)

for n in ((440,442,449) if DIR else ()):
    raw=(DIR/f"G{n}.k21").read_bytes()
    assert sha256(raw).hexdigest()==FILES[n][1]
    print(n,sha256(raw).hexdigest(),flush=True)
    header,*rows=raw.decode().splitlines()
    assert header==f"K21 42 12 49 {n}"
    old=read(n,[list(map(int,r.split())) for r in rows])
    extra=extra_points(n)
    M=profile(old,extra,n)
    check_four(n,old)
    print('extension types',[len(M.get(p,())) for p in extra])
    assert check_edges(old,extra)=={440:2114,442:2115,449:2214}[n]
