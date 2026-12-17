"""Exact finite controls for po5. No random inputs or floating point."""
from itertools import product, combinations, combinations_with_replacement
from fractions import Fraction as F
from math import comb


def verify(ok, why):
    if not ok:
        raise ArithmeticError(why)


def wt(v):
    return sum(a != 0 for a in v)


def prod5(t, z):
    return tuple(t*x%5 for x in z)


def lin(x,u,c):
    return tuple((a+c*b)%5 for a,b in zip(x,u))


def beta(x,y):
    return sum(a*b*c for a,b,c in zip(x,y,(1,1,-1,-1))) % 5


def geometry():
    # All projective points, all maximal isotropic planes.
    pts = list(product(range(5), repeat=4))
    lines = {z for z in pts if any(z) and beta(z,z)==0
             and next(a for a in z if a)==1}
    good = set()
    neg = set()
    for p in lines:
        if wt(p)<4:
            neg.add(p)
            continue
        coeff = [(x*x*s)%5 for x,s in zip(p,(1,1,-1,-1))]
        verify(sorted(coeff)==[1,1,4,4],"bad normalized signs")
        perm = sorted(range(4),key=lambda i: coeff[i])
        def convert(z):
            return tuple(z[i]*pow(p[i],-1,5)%5 for i in perm)
        orth = {z for z in pts if not beta(z,p)}
        box = {(x,(x+u+v)%5,(x+u)%5,(x+v)%5)
               for x,u,v in product(range(5),repeat=3)}
        verify(set(map(convert,orth))==box,"not a rectangle")
        good.add(p)
    verify(neg,"missing unsupported lines")
    for x,y in product(box, repeat=2):
        u,v = x[2]-x[0],x[3]-x[0]
        a,b = y[2]-y[0],y[3]-y[0]
        verify(beta(x,y)==(u*b+v*a)%5,"cross pairing")
    planes = set()
    for x,y in combinations(lines,2):
        if not beta(x,y):
            planes.add(frozenset(lin(prod5(a,x),y,b)
                         for a,b in product(range(5),repeat=2)))
    losses = 0
    for L in planes:
        verify(len(L)==25 and all(beta(x,y)==0 for x,y in product(L,repeat=2)),
               "isotropy")
        count = 0
        for a,b in combinations(range(4),2):
            c,d = sorted(set(range(4))-{a,b})
            s = len({(z[a],z[b]) for z in L})
            t = len({(z[c],z[d]) for z in L})
            verify((s==25)==(t==25),"pair complement")
            count += (s==25)
            losses += (s!=25)
        verify(count,"no independent coordinate pair")
    verify(losses,"blind pairing should fail")
    print("lines",len(lines),"usable",len(good),"unsupported",len(neg),
          "planes",len(planes),"dependent pair choices",losses)


def count():
    # Symmetry under simultaneous permutations of positions. All vectors to length 6.
    types = list(product(range(5),repeat=2))
    interaction = [[(u*b+v*a)%5 != 0 for a,b in types] for u,v in types]
    cases = equal = 0
    least = None
    for word in combinations_with_replacement(range(25),6):
        t = sum(i>=5 for i in word)
        d = sum(i%5 != 0 for i in word)
        if not d*t:
            continue
        n = sum(interaction[i][j] for i,j in combinations_with_replacement(word,2))
        verify(4*n>=d*t,"support lower bound")
        equal += 4*n==d*t
        least = min(least or F(1),F(n,d*t))
        cases += 1
    verify(not equal and least==F(1,3),"incorrect finite extremum")
    # A pair of equally sized opposite classes gives h^2/4+h/2 nonzero
    # entries counting diagonals, and h^2/4-h/2 without diagonals.
    for h in range(2,1025,2):
        n = (h//2)*(h//2+1)
        verify(4*n==h*h+2*h,"opposite classes")
    # Removing diagonals fails on two opposite ratios.
    verify(not interaction[6][9] and interaction[6][6] and interaction[9][9],
           "diagonal control")
    print("support multisets",cases,"finite equality cases",equal,"least",least)


def matching():
    # Enumerate detected and undetected directions in the Cauchy matching.
    for s in range(1,4):
        vectors = list(product(range(5),repeat=s))
        rows = 0
        for t in range(s+1):
            count = {}
            other = {}
            bad = {}
            for u in vectors:
                if wt(u)!=t:
                    continue
                for z in vectors:
                    first = z,lin(z,u,1)
                    for v in vectors:
                        if any(not a and b for a,b in zip(u,v)):
                            continue
                        b = lin(z,v,1)
                        last = b,lin(b,u,1)
                        count[first]=count.get(first,0)+1
                        other[last]=other.get(last,0)+1
                        wrong = z,b
                        bad[wrong]=bad.get(wrong,0)+1
                        rows+=1
            verify(set(count.values())==set(other.values())=={5**t},"completion count")
            if s>=2 and t==1:
                verify(max(bad.values())>5**t,"undetected matching")
        print("matching slots",s,"allowed triples",rows)


def constants():
    verify(F(5,6)**4 < F(1,2) and F(7,3)**2 > 5, "coefficient base")
    verify(2**40 > 1250*40000*41 and (1<<36)>32*10**8, "initial scale")
    verify(4*10**8*4*10 < (1<<36), "quadratic exponent")
    # 5^(4k) <= 2^(10k) and k^2/(8*10^8) >= 10k
    verify(5**4 < 2**10 and (1<<36)>80*10**8, "nonisotropic")
    checks=0
    for t in range(1,101):
        for d in range(t,201):
            # Compare [15(1+d/t)]^t 2^(-td/16) with the dyadic bounds.
            power = (144*32-d if t<=16 else 160*t-2*t*t-2*(d-t))
            num = (15*(t+d))**(32*t)
            den = t**(32*t)
            e = power+2*t*d
            verify(num*(1<<max(0,-e))<=den*(1<<max(0,e)),"dyadic bound")
            # Test split probability for all support sizes, worst at disjoint.
            verify(3**t*d**d >= (t+d)**d,"split cost")
            checks+=1
    verify(1+2*(625**2+625*2**157)<2**170,"synthesis total")
    verify(2*(1+2**154+2**113)<2**157,"rectangle total")
    print("constant pairs",checks,"floor k",2**36,"synthesis exponent",170)


if __name__=='__main__':
    geometry()
    count()
    matching()
    constants()
