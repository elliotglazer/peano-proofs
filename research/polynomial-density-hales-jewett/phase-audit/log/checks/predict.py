"""Exact measurement, weight, sampling variance and interpolation tests."""
from itertools import combinations, product
from math import comb, prod
from units import (Q, ONE, I, check, scale, plus, sub, mul, bar, norm, mean,
                   divide, unit, powu, sign, sqerr)


def frame():
    zero=(Q(0),Q(0))
    count=0
    for z in [ONE,I,zero,(Q(-1,3),Q(1,7)),unit(Q(2,7))]:
        for s in (1,-1):
            for u in [ONE,I,unit(Q(1,2))]:
                lam=scale(s,bar(u))
                v=[ONE,scale(s,u)]
                B=[[ONE,lam],[bar(lam),ONE]]
                check(all(mul(v[i],bar(v[j]))==B[i][j] for i,j in product((0,1),repeat=2)))
                p=(1+mul(lam,z)[0])/2
                if s>0:
                    check(p==1-(sqerr(z,u)+1-norm(z))/4)
                count+=1
    # Using the opposite conjugate reverses the deterministic result.
    check(mul(I,I)[0]==-1 and mul(bar(I),I)[0]==1)
    print("frame signs",count,"opposite conjugation rejected")


def observations(z):
    for xi,s in product((ONE,bar(I)),(1,-1)):
        p=(1+Q(s,2)*mul(xi,z)[0])/4
        yield p, scale(4*s,bar(xi))


def tree():
    zs=[unit(Q(1,5)),(Q(1,3),Q(-1,2)),(Q(-1),Q(0))]
    candidates=[[ONE,I,bar(I)],[I,ONE,scale(-1,ONE)],[unit(Q(1,5)),bar(I),ONE]]
    cases=0
    def visit(step,weights):
        nonlocal cases
        check(sum(weights)==1 and min(weights)>0)
        if step==len(zs):
            return
        z=zs[step]
        vs=[a[step] for a in candidates]
        m=plus(*(scale(p,v) for p,v in zip(weights,vs)))
        check(norm(m)<=1)
        # The current mean is held fixed over the four continuations.
        check(sum(p for p,W in observations(z))==1)
        check(plus(*(scale(p,W) for p,W in observations(z)))==z)
        for v in vs:
            gap=sum(p*(sqerr(W,m)-sqerr(W,v)) for p,W in observations(z))
            check(gap==sqerr(z,m)-sqerr(z,v))
        for p,W in observations(z):
            new=[]
            for w,v in zip(weights,vs):
                x=Q(1,100)*mul(sub(v,m),bar(sub(W,m)))[0]
                check(abs(x)<=Q(1,10))
                check(400*x**2<=sqerr(v,m))
                check(200*x==sqerr(W,m)-sqerr(W,v)+sqerr(v,m))
                new.append(w*(1+x))
                cases+=1
            visit(step+1,new)
    visit(0,[Q(1,3)]*3)
    print("unbiased updating checks",cases)


def orders():
    cases=0
    for d in (2,3):
        n=7
        a=3
        # For uniform anchors given their union with a fresh d-set,
        # that test d-set is uniform and no other d-set is hidden.
        counts={}
        for H in combinations(range(n),a):
            for e in combinations([i for i in range(n) if i not in H],d):
                S=frozenset(H+e)
                check([f for f in combinations(sorted(S),d) if not set(f)&set(H)]==[e])
                table=counts.setdefault(S,{})
                table[e]=table.get(e,0)+1
                cases+=1
        check(all(len(t)==comb(a+d,d) and min(t.values())==max(t.values())
                  for t in counts.values()))
    print("leave-one-support counts",cases)


def hypergraph():
    cases=0
    negative=False
    for n,d,l in [(5,2,3),(6,2,4),(5,3,4)]:
        edges=list(combinations(range(n),d))
        perms=[sum((set(e)<=set(x))<<i for i,e in enumerate(edges))
               for x in combinations(range(n),l)]
        for mask in range(1<<len(edges)):
            xs=[bin(mask&t).count("1") for t in perms]
            EX=Q(sum(xs),len(xs))
            var=Q(sum(x*x for x in xs),len(xs))-EX*EX
            check(EX==Q(bin(mask).count("1")*comb(l,d),comb(n,d)))
            check(var<=(1+d*comb(l-1,d-1))*EX)
            if var>EX:
                negative=True
            cases+=1
    # A star with one high-degree vertex defeats a variance bound EX.
    n,l=20,6
    Xmax=l-1
    p=Q(l,n)
    check(Xmax**2*p*(1-p)>Xmax*p)
    print("all small hypergraphs",cases,"unit variance coefficient rejected by star")


def interpolate(a,b,u):
    out=[(Q(0),Q(0))]*(b-a+1)
    for r in range(a,b+1):
        row=[Q(1)]
        for j in range(a,b+1):
            if j==r:
                continue
            nextrow=[Q(0)]*(len(row)+1)
            for i,p in enumerate(row):
                nextrow[i]-=p*Q(j,r-j)
                nextrow[i+1]+=p/Q(r-j)
            row=nextrow
        out=[plus(v,scale(c,powu(u,r))) for c,v in zip(row,out)]
    return out


def window():
    qs=[unit(Q(t,7)) for t in (1,-2,5)]
    intervals=[(2,6),(0,3),(3,4)]
    polys=[interpolate(a,b,u) for (a,b),u in zip(intervals,qs)]
    count=0
    for values in product(*(range(a,b+1) for a,b in intervals)):
        got=mul(*(plus(*(scale(x**t,w) for t,w in enumerate(P)))
                   for x,P in zip(values,polys)))
        check(got==mul(*(powu(u,x) for x,u in zip(values,qs))))
        count+=1
    check(sum(len(p)-1 for p in polys)==sum(b-a for a,b in intervals))
    for X,q in product(range(1,200),range(1,20)):
        check(q*(2*X//(3*q))<=2*X//3)
    print("simultaneous interpolation cases",count,"integer floor tests",199*19)


if __name__=="__main__":
    frame()
    tree()
    orders()
    hypergraph()
    window()
