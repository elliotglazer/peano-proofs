#!/usr/bin/env python3
"""PC-X03. Finite support identities independent of asymptotic choices."""
from fractions import Fraction as R
from itertools import combinations, product
from math import comb


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def wt(x):
    return bin(x).count("1")


def submasks(x):
    s = x
    while True:
        yield s
        if not s:
            return
        s = (s-1) & x


def sites(n,d):
    return [s for s in range(1,2**n) if wt(s)<=d]


def interior(masks, B):
    return sum(1<<j for j, u in enumerate(masks) if B&u == u)


def walsh(n, d):
    masks = sites(n,d)
    a = len(masks)
    counts = [0]*(2**n)
    number = uncentered = 0
    for rows in product(range(2**n),repeat=d):
        image = {sum(((wt(r&x)%2)<<j) for j,r in enumerate(rows))
                 for x in range(2**n)}
        if len(image) != 2**d:
            continue
        number += 1
        values = [int(any(wt(r&x)%2 for r in rows)) for x in range(2**n)]
        # Boolean Mobius inversion with characteristic two coefficients.
        coefficients = [sum(values[s] for s in submasks(x))%2 for x in range(2**n)]
        require(not coefficients[0], "constant coefficient")
        require(all(not coefficients[s] for s in range(2**n) if wt(s)>d),
                "excess degree")
        mask = sum(coefficients[s]<<i for i,s in enumerate(masks))
        for B in range(1,2**n):
            bit = wt(mask&interior(masks,B))%2
            require(bit == values[B], "orientation")
            counts[B] += 1-bit
            uncentered += int((1-bit) != values[B])
    target = R(2**(n-d)-1,2**n-1)
    require(all(R(x,number)==target for x in counts[1:]), "fiber count")
    require(uncentered, "constant term negative control")
    print("label n,d", n,d, "coordinates",a,"surjections", number, "kernel",target)


def endpoints(n, d):
    masks = sites(n,d)
    a = len(masks)
    rows = {B:interior(masks,B) for B in range(1,2**n)}
    total = (1<<a)-1
    maxima = [0]*(1<<a)
    ties = [0]*(1<<a)
    for x in range(1<<a):
        mono = [wt(B) for B,c in rows.items() if x&c in (0,c)]
        maxima[x] = max(mono)
        ties[x] = mono.count(maxima[x])
    thresholds = [1<<j for j in range(n+1) if 1<<j<=n]
    eq = neq = separation = largest = 0
    for B,c in rows.items():
        b = wt(B)
        for x in submasks(total^c):
            y = x|c
            lo, hi = sorted((maxima[x],maxima[y]))
            require(b<=lo and hi<=lo+b, "deletion bound")
            require(sum(lo<t<=hi for t in thresholds)<=1, "half-open thresholds")
            separation += int(sum(lo<=t<=hi for t in thresholds)>1)
            eq += int(lo==hi)
            neq += int(lo!=hi)
            if lo==hi==b and ties[x]==ties[y]==1:
                largest += 1
    require(neq and separation and largest, "threshold controls")
    print("endpoints n,d", n,d,"equal",eq,"unequal",neq,
          "unique both",largest,"closed-interval failures",separation)


def selector():
    # Toy placement of two disjoint three-bit votes and four two-bit data
    # blocks. A support touches at most two votes and at most two blocks.
    L, k, T = 3, 2, 2
    p = (1<<(L*k))-1
    tried = unstable = 0
    for votes in (0,1,3,9):
        for touched in ({0},{1,3}):
            counts = [0]*4
            ambiguous = bad = 0
            for outside in submasks(p^votes):
                readings = set()
                for fill in submasks(votes):
                    x = outside|fill
                    selected = sum(int(wt((x>>(j*L))&7)>L//2)<<j for j in range(k))
                    readings.add(selected)
                if len(readings)>1:
                    ambiguous += 1
                    continue
                block = readings.pop()
                counts[block] += 1
                if block in touched:
                    bad += 1
                    continue
                for r in range(1<<T):
                    require(sorted(i^r for i in range(1<<T))==list(range(1<<T)),
                            "translated seed bijection")
            M = 1<<wt(p^votes)
            require(max(counts)*4<=M, "selector mass")
            require(4*bad<=M*len(touched), "unstable blocks")
            # Exact maximum atom union bound, one summand per affected vote.
            bound = R(0)
            for j in range(k):
                h = wt((votes>>(j*L))&7)
                bound += R(h*comb(L-h,(L-h)//2),2**(L-h))
            require(ambiguous<=M*bound, "swing mass")
            unstable += ambiguous
            tried += M
    require(unstable>0, "swing negative control")
    print("selector exteriors",tried,"swing cases",unstable)


def rebalance():
    # Without-replacement correction excludes every protected index.
    eligible, protected, take = tuple(range(9)), {9,10}, 3
    flips = tuple(set(s) for s in combinations(eligible, take))
    pairtest = {0,1,2,3,9,10}
    vals = [R(len(pairtest & f),len(pairtest)) for f in flips]
    mean = sum(vals)/len(vals)
    variance = sum((w-mean)**2 for w in vals)/len(vals)
    require(all(not f&protected for f in flips), "protected endpoint")
    require(variance<=R(1,len(pairtest)), "variance")
    require(len([f for f in flips if 0 in f and 1 in f])*len(eligible)**2
            < len(flips)*take**2, "nonpositive covariance")
    print("sample corrections",len(flips),"mean",mean,"variance",variance)


if __name__ == "__main__":
    for d in (2,3):
        walsh(4,d)
        endpoints(4,d)
    selector()
    rebalance()
    print("PASS  negative controls: constant term, closed intervals, mutable votes")
