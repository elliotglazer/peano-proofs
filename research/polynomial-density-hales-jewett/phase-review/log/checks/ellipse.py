#!/usr/bin/env python3
"""PC-X02. Exact quadratic budget diagnostics."""
from collections import defaultdict
from fractions import Fraction as R
from itertools import product
from math import comb


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def interval(value, start):
    index = 0
    while 2*value <= start:
        start /= 2
        index += 1
    require(start/2 < value <= start, "dyadic boundary")
    return index


def grid(D):
    # The triangle with sides 1,p,ell includes every disk geometry.
    groups = defaultdict(list)
    for a in range(D+1):
        for b in range(D-a,D+a+1):
            if b*b <= 3*(D*D-a*a):
                continue
            p, v = R(a,D), R(b,D)
            u = (v*v-3*(1-p*p))/4
            require(R(1,2)<p<=1 and 0<u<=1, "violating range")
            if p <= R(4,5):
                x = p-R(1,2)
                P = p+v-2
                scale = v+R(3,2)-x
                require(4*u==4*x*x+P*scale and 2<=scale<=3, "near minus identity")
                require(P>=-2*x*x and u<=x*x+3*max(P,0)/4, "near minus bounds")
                key = (0, interval(x,R(3,10)))
            elif v >= R(4,5):
                key = (1,0)
            else:
                require(p>=R(7,8) and 1-p<=R(8,45)*v*v, "near plus bound")
                key = (2, interval(v,R(4,5)))
            groups[key].append((p,v,u))

    missed = [0,0,0]
    for (family, _), rows in groups.items():
        # The LHS is monotone in p_j, so the minimum tests all pairs.
        pj = min(row[0] for row in rows)
        vj = max(row[1] for row in rows)
        for p, v, u in rows:
            surplus = pj*(p+v)-1
            if family == 0:
                lower = (p-R(1,2))*R(3,5)
            elif family == 1:
                lower = v*v/4
            else:
                lower = 2*v/5
                require(v*v+vj*vj<=R(12,5)*v, "two scales")
            require(surplus>=lower, "ellipse budget")
            missed[family] += int((R(1,2)+R(1,D))*(p+v)-1<lower)
    require(all(missed), "class-free negative control")
    E = R(68,3)
    total = 1+3*E/2+R(3,5)*(5*E/3+R(3,10))
    total += E+1+R(8,5)*(5*E/2+R(4,5))/4
    require(total<=9*E/2+4<=108, "summed constants")
    print("geometry", D, "points", sum(map(len,groups.values())),
          "classes", len(groups), "class-free failures", missed,
          "sum bound", total)


def means(a, b, t, exponents):
    # Two populations, real signs. Pure signs suffice here to test
    # the sampling and complement formulas with exact fractions.
    ca, cb, aa, ab, bb = exponents
    total = R(0)
    for s in range(t,2*t+1):
        num = 0
        for i in range(max(0,s-b),min(a,s)+1):
            j = s-i
            e = ca*i+cb*j+aa*comb(i,2)+ab*i*j+bb*comb(j,2)
            num += (-1)**e*comb(a,i)*comb(b,j)
        total += R(num,comb(a+b,s))
    return total/(t+1)


def phases():
    t = (1,4,16)
    number = actual = 0
    for a in (1,6,22,31):
        b = 64-a
        for coeff in product((0,1),repeat=5):
            c1,c2,aa,ab,bb = coeff
            q = [means(a,b,r,coeff) for r in t]
            for j in (1,2):
                for i in range(j):
                    raw = projected = cost = R(0)
                    for h in range(t[j],2*t[j]+1):
                        for r in range(max(0,h-b),min(h,a)+1):
                            s = h-r
                            wt = R(comb(a,r)*comb(b,s),comb(64,h)*(t[j]+1))
                            e = c1*r+c2*s+aa*comb(r,2)+ab*r*s+bb*comb(s,2)
                            v = means(a-r,b-s,t[i],(r*aa+s*ab,r*ab+s*bb,0,0,0))
                            gate = int(2*v>1)
                            raw += wt*(-1)**e*v
                            projected += wt*(-1)**e*gate
                            cost += wt*abs(v-gate)
                    eta = R(2,2**(j-i))+R(4,4**(j-i))
                    require(abs(q[j]*q[i]-raw)<=eta, "shift")
                    require(abs(projected)+abs(q[j]-projected)<=1, "complement")
                    require(abs(q[j])*(abs(q[i])+abs(1-q[i]))-1
                            <= 2*(eta+cost), "ellipse")
                    actual += int(raw!=q[j]*q[i])
                    number += 1
    require(actual>0, "independence negative control")
    print("exact ordered pairs", number, "factorization discrepancies", actual)


if __name__ == "__main__":
    grid(240)
    phases()
    print("PASS  negative controls: omitted grouping and independence without shift")
