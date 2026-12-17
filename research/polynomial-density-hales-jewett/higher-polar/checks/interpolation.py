"""HP-T05. Finite interpolation and color-count diagnostics for §60."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod


def check(condition):
    if not condition:
        raise ArithmeticError("interpolation identity")


def growth(q, b, n):
    points = [F(q)**t for t in range(n+1)]
    delta = [prod((1-F(q)**(-i) for i in range(1,j+1)), start=F(1))
             for j in range(n+1)]
    theta = [F(1)]
    for t in range(b, b+n):
        theta = [x-F(q)**(-t)*y for x,y in zip(theta+[0],[0]+theta)]
    for r, coeff in enumerate(theta):
        critical = (-1)**r*F(q)**(-r*(r-1)//2-b*r)/delta[r]
        check(coeff == critical*delta[n]/delta[n-r])
    def evaluate(z, bad_sign=False):
        return sum((abs(c) if bad_sign else c)*z**i for i,c in enumerate(theta))
    for t in range(b,b+n):
        check(evaluate(F(q)**t) == 0)
        check(evaluate(F(q)**t, True) > 0)
    check(evaluate(F(q)**(b-1)) == delta[n])
    denoms = failures = tails = 0
    for m in range(n+1):
        actual = abs(prod(x-points[m] for x in points if x != points[m]))
        stated = q**(n*(n+1)//2 + m*(m-1)//2)*delta[m]*delta[n-m]
        check(actual == stated)
        denoms += 1
        failures += actual != stated*q**m
        for r in range(n+1, n+7):
            xp = F(q)**r
            num = prod(xp-x for x in points if x != points[m])
            ratio = num/actual
            # Delta factors retained, use delta=1 for the improved exponential.
            exponent = -(r-n)*(r-n-1)//2-r
            check(ratio*F(q)**(-r*(r-1)//2-r)*delta[m]*delta[n-m] <= F(q)**exponent)
            tails += 1
    check(failures == n)
    return n, denoms, failures, tails


def colors(n):
    # Two points per color. Use a nonuniform signed weight.
    d = [2,3,-5,-7]
    corrections = wrong = matrices = 0
    for target in combinations_with_replacement(range(4),n):
        # Positive grids, coefficient via first difference in each variable.
        total = 0
        for u in product(range(2), repeat=n):
            a = [1+sum(z for z,i in zip(u,target) if i == j) for j in range(4)]
            plus = a[0]*d[0]+a[1]*d[1]
            minus = -a[2]*d[2]-a[3]*d[3]
            adj = [a[0]*minus,a[1]*minus,a[2]*plus,a[3]*plus]
            check(sum(x*y for x,y in zip(adj,d)) == 0)
            s = prod(adj[i] for i in target)
            m = sum(i<=1 for i in target)
            v = prod(a[i] for i in target)
            check(s == v*minus**m*plus**(n-m))
            wrong += s != v*minus**(n-m)*plus**m
            total += s//(minus**m*plus**(n-m))*(-1)**(n-sum(u))
            corrections += 1
        # Total degree n implies that a term using all n variables is squarefree.
        check(total == prod(factorial(target.count(i)) for i in range(4)))
        matrices += 1
    check(wrong)
    return matrices, corrections, wrong


if __name__ == "__main__":
    print("HP-T05 finite critical polynomials and exchangeable color tests")
    print("q | zero tests, denominators, incorrect m-shift detected, tail inequalities")
    for q in (2,3,4,5,9):
        trials = [growth(q,b,n) for n in range(1,15) for b in range(5)]
        print(q, "|", *(sum(x) for x in zip(*trials)))
    print("n | targets, positive rescalings, wrong multiplicity detected")
    for n in range(1,7):
        print(n,"|",*colors(n))
