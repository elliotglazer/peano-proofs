"""Exact count identities, moment controls and common compensators, §§81–83."""
from fractions import Fraction as F
from math import comb
from itertools import product


def require(test, name):
    if not test:
        raise RuntimeError(name)


def stirling(n):
    S = [[0]*(n+1) for _ in range(n+1)]
    S[0][0] = 1
    for h in range(1,n+1):
        for r in range(1,h+1):
            S[h][r] = S[h-1][r-1] + r*S[h-1][r]
    return S


def moments(n, rate):
    # Raw moments from factorial moments, and inverse verification.
    S = stirling(n)
    values = [sum(a*rate**r for r,a in enumerate(row)) for row in S]
    falling = [1]
    for k in range(1,n+1):
        falling = [(falling[i-1] if i else 0) -
                   ((k-1)*falling[i] if i < k else 0) for i in range(k+1)]
        require(sum(x*y for x,y in zip(falling,values)) == rate**k, "factorial inversion")
    return values


def combine(x,y):
    return [sum(comb(n,j)*x[j]*y[n-j] for j in range(n+1)) for n in range(len(x))]


def check_moments():
    n = 12
    tested = no_center = 0
    for rates in [(F(1,3),F(1,2)), (F(1,7),F(3,4)), (F(3,2),F(2,3))]:
        mx,my = [moments(n,r) for r in rates]
        for a,b in product([F(-1),F(1,2),F(1,4),F(0)],repeat=2):
            raw = combine([a**k*mx[k] for k in range(n+1)],
                          [b**k*my[k] for k in range(n+1)])
            centered = combine(raw,[(-raw[1])**k for k in range(n+1)])
            # Direct labeled partition recursion by the block containing 1.
            ans = [F(1),F(0)]
            weights = [a**k*rates[0]+b**k*rates[1] for k in range(n+1)]
            for k in range(2,n+1):
                ans.append(sum(comb(k-1,j-1)*weights[j]*ans[k-j] for j in range(2,k+1)))
                require(ans[k] == centered[k], "partition versus independent factorial laws")
                if not k%2:
                    B = 2
                    require(0 <= ans[k] <= (k*B)**k, "even bound")
                    no_center += ans[k] != raw[k]
                    tested += 1
            require(ans[2] == a*a*rates[0]+b*b*rates[1], "compensated isometry")
    require(no_center, "omitted centering not detected")
    print("even-moment comparisons to order",n,":",tested,"omitted-centering failures",no_center)


def small_marks():
    # A discrete intensity with infinite mass and infinite absolute
    # first moment, but sum v^2 finite. At j, rate 2^j and weight
    # (-1)^j/2^j. Its squared tail beyond j=k is 2^-k.
    for k in range(1,21):
        tr = sum(F(1,2**j) for j in range(k+1,41))
        require(tr + F(1,2**40)==F(1,2**k), "small tail")
        require(sum(2**j*F(1,2**j) for j in range(1,k+1))==k, "absolute first moment")
    print("small signed example, absolute first moment through 20:",20,
          "squared tail:",F(1,2**20))


def common_compensator():
    # Neutral atoms have v0+v1+v2=0.  One extra bad atom carries
    # nonzero tag and is excluded from the common finite carrier.
    atoms = [((2,-1,-1),F(1,3),True), ((-1,0,1),F(1,5),True), ((1,3,0),F(1,7),False)]
    all_good = wrong = 0
    for numbers in product(range(5),repeat=len(atoms)):
        signed = [sum((n-r)*v[i] for n,(v,r,ok) in zip(numbers,atoms) if ok)
                  for i in range(3)]
        require(sum(signed) == 0, "neutral span")
        all_good += 1
        bad = [sum(((n if ok else 0)-r)*v[i] for n,(v,r,ok) in zip(numbers,atoms))
               for i in range(3)]
        wrong += sum(bad)!=0
    require(wrong==all_good, "bad compensator not found")
    print("common neutral constraints",all_good,"wrong-carrier failures",wrong)


if __name__ == "__main__":
    check_moments()
    small_marks()
    common_compensator()
