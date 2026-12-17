"""Exact small checks for Corollary 52.2, including the number of exteriors.

For all v-subsets of [n], enumerate all weakly increasing positive labels
on their active sites. Count completions using size, union, exterior counts.
For n=3 expand every assignment, including mixed cells, as a separate test.
"""
from collections import Counter
from itertools import combinations, product
from math import comb


def require(value):
    if not value:
        raise ValueError('frequency check')


def allocations(n, v, m, K, M):
    for V in combinations(range(n), v):
        for lengths in product(range(M,v+1,M),repeat=m):
            if min(lengths)<K or sum(lengths)>v:
                continue
            for active in combinations(V,sum(lengths)):
                yield V,lengths,active


def cells(S, ordered):
    return ({('y',i) for i in S} |
            {('x',i,j) for i in S for j in S if ordered or i<=j})


def check():
    total = cases = wrong = 0
    for n in range(1,9):
        for v in range(1,n+1):
            for m in range(1,min(4,v)+1):
                for K,M in product((1,2),repeat=2):
                    hist = Counter()
                    perV = Counter()
                    for V,sizes,U in allocations(n,v,m,K,M):
                        perV[V]+=1
                        hist[sizes,U]+=1
                        total += 1
                    if not hist:
                        require(v<m*M*((K+M-1)//M))
                        continue
                    require(len(perV)==comb(n,v) and len(set(perV.values()))==1)
                    require(max(perV.values())<=(m+1)**v)
                    for sizes in {k for k,U in hist}:
                        h = sum(sizes)
                        want = comb(n-h,v-h)
                        require(all(hist[sizes,U]==want for U in combinations(range(n),h)))
                        wrong += int(want!=comb(n,v))
                        for ordered in (False,True):
                            s = lambda size: size*size if ordered else size*(size+1)//2
                            for D in (1,2,3):
                                a = D**(n-h)*2**(s(n)-s(h))
                                b = D**(n-v)*2**(s(n)-s(v))
                                c = D**(v-h)*2**(s(v)-s(h))
                                require(a==b*c and c<=D**v*2**(v*v))
                                cases+=1
    print('allocations',total,'exterior factorizations',cases,'wrong completion factors rejected',wrong)
    require(wrong>0)
    sampled = failures = 0
    for ordered in (False,True):
        for V,sizes,U in allocations(3,2,1,1,1):
            whole, sub, live = (cells(S,ordered) for S in (range(3),V,U))
            first=sorted(whole-sub)
            second=sorted(sub-live)
            outer=sorted(whole-live)
            require(set(first).isdisjoint(second))
            require(set(first+second)==set(outer))
            seen = set()
            for a in product((0,1), repeat=len(first)):
                for b in product((0,1), repeat=len(second)):
                    z = dict(zip(first+second,a+b))
                    seen.add(tuple(z[k] for k in outer))
                    sampled += 1
            require(len(seen)==2**len(outer))
            bad = cells(set(range(3))-set(U),ordered)
            failures += int(bad!=set(outer))
    require(failures==18)
    print('expanded mixed-cell exteriors',sampled,'outside-square-only errors rejected',failures)


if __name__=='__main__':
    check()
