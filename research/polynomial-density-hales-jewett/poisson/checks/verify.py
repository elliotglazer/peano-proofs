"""Independent diagnostics for the Poisson alignment argument.

Use exact fractions for the projection, balance and taper checks. Use
a bounded Taylor remainder for the scalar Poisson affinity controls.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
from collections import defaultdict


def require(flag, message):
    if not flag:
        raise ValueError(message)


def projection():
    # Four independent Poisson(1) cells, each conditioned at most two.
    # The energy inequality does not rely on the law being Poisson.
    states = list(product(range(3), repeat=4))
    masses = []
    for row in states:
        p = F(1)
        for c in row:
            p *= F(2, 5*factorial(c))
        masses.append(p)
    require(sum(masses) == 1, 'normalization')
    values = [[int(x[2] == 0) for x in states],
              [int(x[0] == x[1]) for x in states],
              [int(x[3] > 0 and x[0] == 0) for x in states]]
    masks = list(range(1, 16))

    def count(x, mask):
        return sum(c for i,c in enumerate(x) if (mask >> i) & 1)

    queries = [(m, r, [k for k,x in enumerate(states) if count(x,m) == r])
               for m in masks for r in range(9)]
    def residual(retained):
        fibers = defaultdict(list)
        for j, x in enumerate(states):
            codes = [tuple((mask >> i) & 1 for mask in retained) for i in range(4)]
            totals = defaultdict(int)
            for i, code in enumerate(codes):
                if any(code):
                    totals[code] += x[i]
            fibers[tuple(sorted(totals.items()))].append(j)
        ds = [[F(0) for _ in states] for _ in values]
        energy = F(0)
        for js in fibers.values():
            p = sum(masses[j] for j in js)
            for i, f in enumerate(values):
                c = sum(masses[j]*f[j] for j in js) / p
                energy += p*c*c
                for j in js:
                    ds[i][j] = masses[j]*(f[j]-c)
        worst, i, m, r = max((abs(sum(res[j] for j in js)), i, m, r)
                             for m,r,js in queries for i,res in enumerate(ds))
        return energy, worst, i, m, r, ds
    kept = [3]  # the indicator v
    energy, worst, i, m, r, ds = residual(kept)
    # A response sees an additional mark on the carrier v=0.
    hidden = sum(ds[0][j] for j,x in enumerate(states) if x[2] == 0)
    require(hidden == F(6,25), 'unmarked nuisance count was lost')
    steps = []
    while worst:
        kept.append(m)
        nxt, score, i1, m1, r1, ds = residual(kept)
        require(nxt-energy >= worst*worst > 0, 'bad increment')
        require(nxt <= len(values) and len(kept) <= 5, 'failure of termination')
        steps.append((m,r,str(worst),str(nxt-energy)))
        energy,worst,i,m,r = nxt,score,i1,m1,r1
    require(len(steps) > 0 and worst == 0, 'negative control')
    print('projection hidden',str(hidden),'increments',steps,'final residual 0')


def hierarchy():
    # For each color, two alternating levels of a 3-slot construction
    # contribute equal mass at every given visible code.
    for depth in range(1,26):
        old, new = defaultdict(int), defaultdict(int)
        oldG, newG = F(0), F(0)
        for n in range(depth+1):
            mu = 1 << max(n-1, 0)
            mp = 0 if n%2 else 2*mu
            for j in range(3):
                row = [0 if w == j else None for w in range(3)] if not n else [
                    n-1 if w == j else n for w in range(3)]
                val = F(0)
                for w,s in enumerate(row):
                    if s is None:
                        continue
                    old[w,s] += mu
                    new[w,s] += mp
                    val += F(-1,2)**s
                require(val == int(n == 0), 'joint sum mismatch')
                oldG += val*mu
                newG += val*mp
        for j in range(3):
            for s in range(depth):
                require(old[j,s] == new[j,s] == 2**(1+s), 'interior marginal')
            sq = sum(old[j,s]*F(1,4)**s for s in range(depth))
            ab = sum(old[j,s]*F(1,2)**s for s in range(depth))
            require(sq < 4 and ab == 2*depth, 'integrability check')
        require((oldG,newG)==(3,6), 'expected negative control absent')
    print('three-slot negative control through level 25, integrals',oldG,newG)


def taper():
    # Unit-mass rows (j,j) and (j,j+1) for j in the integers.
    def norm(t,n):
        return sum((t(j)-t(j-1))**2/F(2) for j in range(-n-2,n+3))
    for n in range(1,101):
        abrupt = lambda j: int(abs(j)<n)
        linear = lambda j: max(F(0),1-F(abs(j),n))
        require(norm(abrupt,n)==1,'abrupt mass loss')
        require(norm(linear,n)==F(1,n),'gradient norm')
        for j in range(-n-1,n+2):
            require(1+linear(j)>=0 and 1-linear(j)>=0,'negative intensity')
    print('taper squared norms through width 100, abrupt 1, linear 1/100')


def series():
    # Cumulative and omitted portions of exp(x), nonnegative rational argument.
    def ex(x):
        require(0 <= x <= 12,'Taylor domain')
        terms = [x**j/F(factorial(j)) for j in range(101)]
        return sum(terms[:-1]), sum(terms[:-1]) + 2*terms[-1]
    def prob0(x):
        lo,hi = ex(x)
        return 1/hi,1/lo
    steps=0
    for lam in [F(1,10),F(1,2),F(1),F(3)]:
        for root in [F(0),F(1,3),F(1),F(4,3),F(2)]:
            # New intensity is u*lam where u = root^2. The cell-count
            # affinity sum is e^{-lam(1+u)/2} sum (lam*root)^k/k!.
            u=root**2
            z,y=prob0(lam*(1+u)/2)
            lo,hi = ex(lam*root)
            p,q = prob0(lam*(1-root)**2/2)
            require(max(z*lo,p)<=min(y*hi,q),'affinity mismatch')
            require(min(y*hi,q)-max(z*lo,p)<F(1,10**40),'coarse interval')
            require(q>=1-lam*(1-u)**2/2,'norm inequality')
            # For u=0 the tilted atom is supported on old count zero.
            if u==0:
                require(lo==1,'zero multiplier convention')
            steps+=1
    s,_=prob0(F(1))
    _,t=prob0(F(1))
    require(s>F(1,3) and t<F(1,2),'hidden-atom negative control')
    print('Poisson affinity interval checks',steps,'hidden test between 1/3 and 1/2')


if __name__=='__main__':
    projection()
    hierarchy()
    taper()
    series()
    print('all controls passed')
