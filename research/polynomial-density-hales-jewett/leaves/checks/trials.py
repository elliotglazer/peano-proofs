"""HL-T3. Doubling addresses and why monomial tests retain the mark sets."""
from fractions import Fraction as Q
from itertools import product
from math import prod

def need(test):
    if not test:
        raise ArithmeticError("projection or mark control failed")

def double(t,good):
    rows = [()]
    for k in range(t):
        rows = [r+p for r in rows for p in ((1,0),(0,1) if good else (1,0))]
    return set(rows)

def main():
    for t in range(8):
        need(len(double(t,True)) == 2**t)
        if t:
            need(len(double(t,False)) == 1)
    print("0..7 doublings keep every address distinct; all repeated-placement controls fail")
    for n in (1,2,5,8):
        p = Q(1,8*n)
        var = sum(prod(p if y else 1-p for y in x)*(Q(sum(x),n)-p)**2
                  for x in product((0,1), repeat=n))
        need(var == p*(1-p)/n)
        need((1-p)**n >= Q(7,8))
    print("trial variance=p(1-p)/n; no uniform fixed-trial lower bound from positivity")
    # Sign-conditioned orthogonal families, each with constant triple product.
    base = tuple(product((-1,1),repeat=2))
    def expectation(k,omega):
        return sum(Q(prod(x**a for x,a in zip((u,v,omega*u*v),k)),4)
                   for u,v in base)
    for k in product(range(2),repeat=3):
        u,v = (expectation(k,s) for s in (1,-1))
        need(abs(u) in (0,1) and abs(v) in (0,1))
        average = (3*u+v)/4
        need(average==(1 if sum(k)==0 else Q(1,2) if sum(k)==3 else 0))
    print("all pair-subset marks legal; mixed triple has mean 1/2 and is nonconstant")

if __name__=='__main__':
    main()
