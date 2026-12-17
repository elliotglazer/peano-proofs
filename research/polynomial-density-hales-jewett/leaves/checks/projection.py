"""HL-T1. Exact finite laws testing the range and projection identities."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod

def require(test):
    if not test:
        raise ArithmeticError("finite-law identity failed")

def check(m, correction):
    words = tuple(product((-1, 1), repeat=m))
    mask = {d: prod(4 + x for x in d) + correction * prod(d) for d in words}
    require(min(mask.values()) > 0)
    total = 8**m * 2**(m-1)
    conditional = defaultdict(int)
    marg = defaultdict(int)
    joint = defaultdict(int)
    corr = 0
    for z in words:
        if prod(z) != 1:
            continue
        for d, mass in mask.items():
            v = tuple(a*b for a,b in zip(z,d))
            joint[v] += mass
            corr += prod(v)*mass
            for j in range(m):
                pair = (z[j],v[j])
                marginal = (j,z[:j]+z[j+1:],v[:j]+v[j+1:])
                marg[marginal] += mass
                conditional[j,pair,0] += mass
                conditional[j,pair,1] += prod(v[:j]+v[j+1:])*mass
    require(sum(joint.values()) == total)
    require(len(marg) == m * 4**(m-1))
    for (j,z,v), mass in marg.items():
        require(mass == 8*prod(4+a*b for a,b in zip(z,v)))
    c0 = Fraction(corr, total)
    t = Fraction(1,4)
    require(c0 == t**(m-2 if correction else m))
    for v, mass in joint.items():
        require(mass*2**m == total*(1+c0*prod(v)))
    violations = 0
    for j in range(m):
        for v in (-1,1):
            weights = [conditional[j,(z,v),0] for z in (-1,1)]
            require(weights[1]-weights[0] == v*t*sum(weights))
            for z in (-1,1):
                e = Fraction(conditional[j,(z,v),1],conditional[j,(z,v),0])
                violations += (e != c0*v)
    require(violations == (0 if correction else 4*m))
    if correction:
        # Z_j has phase i^j, old basis V_j phase i^(j+1).
        # Equality requires the coefficients below and also equality mod 4.
        require(t*c0 == t**(m-1))
        alpha = tuple(range(1,m+1))
        beta = tuple(range(m))
        a = tuple(y-x for x,y in zip(alpha,beta))
        for j in range(m):
            rhs = -sum(beta) + sum(a)-a[j]
            require((-a[j]-sum(alpha)-rhs)%4 == 0)
            require((a[j]-sum(alpha)-rhs)%4 != 0)
    return c0, violations

def main():
    for m in range(3,7):
        c, good = check(m,15)
        badc, bad = check(m,0)
        print(f"m={m} c={c} range_errors={good} iid_c={badc} iid_range_errors={bad}")
    print("projection=1/4 in both families; all reversed-phase controls rejected")

if __name__ == '__main__':
    main()
