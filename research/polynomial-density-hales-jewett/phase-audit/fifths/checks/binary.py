"""Integer checks for the binary part of the mixed projection inequality."""
from itertools import combinations, product
from collections import Counter


def check(test):
    if not test:
        raise ValueError("failed binary identity")


def parity(i):
    return bin(i).count("1") & 1


def walsh(f):
    w = list(f)
    m = 1
    while m < len(w):
        for i in range(0, len(w), 2*m):
            for j in range(i, i+m):
                w[j], w[j+m] = w[j]+w[j+m], w[j]-w[j+m]
        m *= 2
    return w


def family(n):
    # Recover the multilinear coefficients by evaluation on singletons and pairs.
    chars = range(1, 1 << n)
    planes = {}
    for a, b in combinations(chars, 2):
        def value(x):
            return parity(a & x) | parity(b & x)
        start = sum(value(1 << i) << i for i in range(n))
        pair = sum((value((1 << i)+(1 << j)) ^ value(1 << i) ^ value(1 << j))
                   << (n+t) for t,(i,j) in enumerate(combinations(range(n), 2)))
        U = frozenset((a,b,a^b))
        check(planes.setdefault(start+pair, U) == U)
    lines = {C:[u for u in planes if C in planes[u]] for C in chars}
    spaces = {C:{C^q for q in U} for C,U in lines.items()}
    joined = set()
    for C, V in spaces.items():
        check(len(V)==(1<<(n-1))-1 and C not in V and not V & joined)
        check(all(x==y or x^y in V for x,y in product(V,repeat=2)))
        joined.update(V)
    transverse = set()
    repeated = Counter()
    for u,w in combinations(planes,2):
        common = planes[u] & planes[w]
        if common:
            C, = common
            check(u^w in spaces[C])
            repeated[u^w]+=1
        else:
            check(u^w not in transverse)
            transverse.add(u^w)
    if n>=3:
        check(set(repeated)==joined)
        check(set(repeated.values())=={(1<<(n-2))-1})
    all_masks = [set(planes), set(chars), joined, transverse, {0}]
    check(not any(a & b for a,b in combinations(all_masks,2)))
    print("sites",n,"planes",len(planes),"affine",len(joined),"transverse",len(transverse))
    return planes, lines, spaces, joined, transverse


def tables(n):
    planes, lines, spaces, joined, transverse = family(n)
    size = 1 << (n*(n+1)//2)
    cases = 0
    signs = set()
    for r in range(1<<size if n==2 else (96 if n==3 else 24)):
        if n==2:
            f = [1-2*((r>>x)&1) for x in range(size)]
        else:
            # Fixed nonrandom sign tables with several different means.
            f = [1-2*int((x*x+17*x+31*r*x+41*r*r) % 257 < (r*47+51)%256)
                 for x in range(size)]
        fh = walsh(f)
        def recover(listing):
            h = [0]*size
            for i in listing:
                h[i] = fh[i]
            return walsh(h)
        h = recover(planes)
        A = sum(fh[i]**2 for i in planes)
        check(sum(y**3 for y in h)==0)
        check(sum(y*y for y in h)==size*A)
        check(sum(a*b for a,b in zip(f,h))==A)
        y2 = [0]*size
        Z2 = 0
        for C,V in spaces.items():
            hc, X = recover(lines[C]),recover(V)
            H = sum(fh[i]**2 for i in lines[C])
            for x in range(size):
                Y = fh[C]+(-1)**parity(C&x)*hc[x]
                check(abs(Y)<=size and abs(Y)<=size+fh[0]+X[x])
                y2[x] += hc[x]**2-H
                Z2 += X[x]*(Y-fh[C])**2
        signs.add((Z2>0)-(Z2<0))
        y4 = [h[x]**2-A-y2[x] for x in range(size)]
        check(all(not c or i in joined for i,c in enumerate(walsh(y2))))
        check(all(not c or i in transverse for i,c in enumerate(walsh(y4))))
        check(sum(x*x for x in y4)<=2*size*A*A)
        check(sum(x*y for x,y in zip(f,y2))*size==Z2)
        # The signed lower bound before taking table expectation at lambda=3/5.
        left = sum((1+f[x])*(5*h[x]-3*size)**2 for x in range(size))
        right = (5*A-3*size*(size+fh[0]))**2
        check(2*size*left>=right)
        cases += 1
    print("tables",cases,"sites",n,"signed Z2 values",sorted(signs))
    return signs


def coherence_control():
    laws = [list(product((-1,1),repeat=4))]
    laws.append([t for t in laws[0] if t[0]*t[1]*t[2]*t[3]==1])
    for i,j in combinations(range(4),2):
        check(all(sum(t[i]*t[j] for t in law)==0 for law in laws))
    check([sum(sum(t)**4 for t in law)//len(law) for law in laws]==[40,64])
    print("identical two-point data allow fourth moments 40 and 64")


if __name__=="__main__":
    z = set()
    for n in (2,3,4):
        z.update(tables(n))
    check(z=={-1,0,1})
    for n in (5,6):
        family(n)
    coherence_control()
