"""Exact tests for the four-copy estimate, rational centering and rank."""
from collections import Counter
from itertools import combinations, product
from math import prod
from units import (Q, ONE, check, scale, plus, sub, mul, bar, norm, mean,
                   divide, unit, powu, sign, sqerr)
from density import rows, rank


def bits(n):
    return product((0,1),repeat=n)


def value(z, q, x):
    return mul(*(z[i] for i in range(len(x)) if x[i]),
               *(v for (i,j),v in q.items() if x[i] and x[j]))


def cuts(q, n):
    count = Counter()
    for mask in bits(n):
        J = [j for j in range(n) if mask[j]]
        for i in range(n):
            if mask[i]:
                continue
            row = [q[tuple(sorted((i,j)))] for j in J]
            Z = [mul(*(powu(w,2*b) for w,b in zip(row,y))) for y in bits(len(J))]
            # Evaluate S on all 2^{2|J|} pairs. Its moments can be
            # obtained independently by multiplying scalar row moments.
            S = [(1-mul(x,bar(y))[0])/2 for x in Z for y in Z]
            A = prod((w[0]**2 for w in row),start=Q(1))
            B = prod(((1-2*w[1]**2)**2 for w in row),start=Q(1))
            check(sum(S)/len(S)==(1-A)/2)
            check(sum(t*t for t in S)/len(S)==(3-4*A+B)/8)
            check((3-4*A+B)/8<=(1-A)**2)
            count[A>Q(1,2)] += 1
    return count


def perturb(n, r):
    labels = [1,2,3,0,1][:n]
    z = [scale((-1)**bool(a),unit(Q(i-1,r))) for i,a in enumerate(labels)]
    q = {(i,j): scale((-1)**bool(a and b and a!=b), unit(Q(i+j-2,r)))
         for (i,a),(j,b) in combinations(enumerate(labels),2)}
    return z,q


def centering(n, z, q):
    F = {x:value(z,q,x) for x in bits(n)}
    e = sum(sqerr(mul(v,v),ONE) for v in F.values())/(2**n)
    check(e<=Q(1,4096) and norm(mean(F.values()))>=Q(1,9))
    d = {ij:w[1]**2 for ij,w in q.items()}
    check(sum(d.values())<=33*e)
    w = {ij:scale(sign(v),v) for ij,v in q.items()}
    rho = {ij:divide(plus((3,0),v),plus((3,0),bar(v))) for ij,v in w.items()}
    a = {ij:scale(Q(1,2),mul(bar(rho[ij]),plus(ONE,v))) for ij,v in w.items()}
    for ij in q:
        check(norm(rho[ij])==1)
        check(sub(ONE,a[ij])==divide((1-w[ij][0],0),plus((3,0),w[ij])))
        check(sqerr(ONE,a[ij])<=d[ij]**2/49)
    v = [mul(z[i],*(r for ij,r in rho.items() if i in ij)) for i in range(n)]
    G,V,R = {},{},{}
    for x in bits(n):
        G[x]=mul(*(mul(powu(w[ij], x[i]*x[j]),
                          powu(rho[ij], -x[i]-x[j]))
                   for ij in q for i,j in [ij]))
        V[x]=divide(F[x],G[x])
        R[x]=mul(*(scale(sign(v[i]),v[i]) for i in range(n) if x[i]))
        binary = prod(sign(v[i]) for i in range(n) if x[i])
        binary *= prod(sign(q[ij]) for ij in q for i,j in [ij] if x[i] and x[j])
        check(V[x]==scale(binary,R[x]))
    total = Q(0)
    for i in range(n):
        delta = sum(sqerr(G[x],G[x[:i]+(1-x[i],)+x[i+1:]]) for x in bits(n))/(2**n)
        check(delta==2*(1-mul(*(A for ij,A in a.items() if i in ij))[0]))
        total += delta/4
    check(1-norm(mean(G.values())) <= total <= 5*e)
    check(1-norm(mean(mul(t,t) for t in V.values())) <= 30*e)
    check(1-norm(mean(R.values())) <= 8*e)
    check(norm(mean(divide(V[x],R[x]) for x in bits(n)))>Q(1,16))
    negative = sum(int(sign(v)<0)<<i for i,v in enumerate(q.values()))
    check(rank(rows(n,negative))<=2)
    # Exact weighted enumeration of sampled pair masks.
    fail = Q(0)
    for mask in range(1<<len(q)):
        if rank(rows(n,mask))<=2:
            continue
        fail += prod((1+((-1)**((mask>>l)&1))*s[0])/2
                     for l,s in enumerate(q.values()))
    check(fail <= 17*e)
    return int(0 < fail)


def negatives():
    # Two independent real couplings give bias exactly 1/4, rank four.
    # Two nearly imaginary couplings give larger bias and large error.
    for v in [(-Q(1),Q(0)),unit(Q(102,100))]:
        q = {(0,1):v,(2,3):v}
        F = [value([ONE]*4,q,x) for x in bits(4)]
        e = sum(sqerr(mul(f,f),ONE) for f in F)/16
        check(rank(rows(4,1+32))==4 and sign(v)<0)
        if v[1]==0:
            check(e==0 and norm(mean(F))==Q(1,16))
        else:
            check(e>Q(1,4096) and norm(mean(F))>Q(1,9))
    v = unit(Q(1,500))
    check(sqerr(ONE,scale(Q(1,2),plus(ONE,v)))>v[1]**4/49)
    print("negative controls rejected: omitted bias, omitted error, no centering")


if __name__=="__main__":
    counters = Counter()
    for n in (3,4,5):
        for r in (1,2,5,1000):
            counters.update(cuts(perturb(n,r)[1],n))
    check(counters[False] and counters[True])
    print("moment branches at most 1/2, above 1/2", counters[False], counters[True])
    # A preliminary stress case is outside the hypothesis. Keep the
    # rejection explicit instead of treating it as a positive case.
    z,q=perturb(5,2048)
    F=[value(z,q,x) for x in bits(5)]
    check(sum(sqerr(mul(v,v),ONE) for v in F)/32>Q(1,4096))
    print("5-site stress case at 2048 rejected on squared error")
    cases = positive = 0
    for n,r in product((3,4,5),(4096,8192,16384)):
        positive += centering(n,*perturb(n,r))
        cases += 1
    check(positive>0)
    print("full centering cases",cases,"with nonzero rank error",positive)
    negatives()
    t = Q(1,2**12)
    check(32/(1-48*t)<=33 and (1-8*t)**4<=1-30*t)
    check(26*t<Q(1,144))
    e = 4*(Q(320,2**29)+Q(104448,2**37)+Q(5,2**24))
    check(e<Q(1,2**17))
    print("transferred error",e)
