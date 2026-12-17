"""Exact joint-law checks for the degree-two fourth-power inequalities."""
from fractions import Fraction as F
from itertools import combinations, product
from cubic import spaces, coefficients, fwht, wt, need


def tables(k):
    ss = [x for x in range(1,1 << k) if wt(x) <= 2]
    N = 1 << len(ss)
    def mask(U):
        q = coefficients(k,len(U).bit_length()-1,U)
        return sum(((q >> v)&1) << i for i,v in enumerate(ss))
    planes = {U:mask(U) for U in spaces(k,2)}
    lines = {C:mask(C) for C in spaces(k,1)}
    groups = {0:{0},2:set(),4:set()}
    for U,V in combinations(planes,2):
        j = 2 if len(U & V)==2 else 4
        groups[j].add(planes[U]^planes[V])
    D = set.union(*groups.values())
    need(len(D)==sum(map(len,groups.values())),"group collision")
    need(D.isdisjoint(lines.values()) and D.isdisjoint(planes.values()),"other collision")
    sols = [[-1]*N, [1]*N]
    for C,c in lines.items():
        chi = {planes[U]^c for U in planes if C<=U}
        sols.append([(-1)**(wt(c&x)+int(any(wt(z&x)%2 for z in chi))) for x in range(N)])
    sols.extend([[(-1)**wt(x&q) for x in range(N)] for q in planes.values()])
    sols.extend([[1 if ((i*x+x*x*23+13)%31)<j else -1 for x in range(N)]
                 for i,j in product((1,5,23), (4,9,14,19))])
    if k==2:
        sols.extend(product((-1,1),repeat=N))
    values = []
    for s in sols:
        a = fwht(s)
        h = fwht([a[z] if z in planes.values() else 0 for z in range(N)])
        H = F(sum(y*y for y in h),N**3)
        fourth = F(sum(y**4 for y in h),N**5)
        X = F(sum(b*y*y for b,y in zip(s,h)),N**3)
        residual = F(sum(a[z]**2 for z in lines.values()),N*N)
        for C,c in lines.items():
            family = [0]
            for b in [planes[U]^c for U in planes if C<=U]:
                if b not in family:
                    family.extend([x^b for x in family])
            Y = fwht([a[b^c] for b in family])
            p = a[c]
            need(max(map(abs,Y))<=N and sum(Y)==p*len(Y),"affine mean")
            V = sum(a[b^c]**2 for b in family)-p*p
            cost = sum((x-p)**4 for x in Y)-len(Y)*V**2
            ident = len(Y)*((V+p*p)*N**2-(V-p*p)**2)-sum(
                (N*N-x*x)*(x-2*p)**2 for x in Y)
            need(cost==ident and cost<=len(Y)*(V+p*p)*N*N,"fourth identity")
        sq = fwht([y*y for y in h])
        by_group = [F(sum(sq[b]**2 for b in group),N**6) for group in groups.values()]
        need(sum(by_group)==fourth, "support of square")
        need(by_group[0]==H**2 and by_group[1]<=3*H+residual and by_group[2]<=2*H**2,
             "stratum costs")
        scores = [F(sum(a[z]**2 for z in group),N**2) for group in groups.values()]
        values.append((F(sum(s),N),H,fourth,X,*scores))
    return values


def mixtures():
    sets = [tables(k) for k in (2,3,4)]
    cases = nonempty = 0
    for a in sets[0]:
        for b in sets[1]:
            # Extra chart independently selected by fixed list position.
            c = sets[2][cases % len(sets[2])]
            m,A,T,Y,D0,D2,D4 = [(x+y+z)/3 for x,y,z in zip(a,b,c)]
            D0 -= m*m
            cases += 1
            if m>0 or m==-1:
                continue
            nonempty += 1
            D = D0+D2+D4
            u,v = -m,1-m*m
            B = v-A
            r = B/v
            X = Y-m*A
            need(T<=6*A+B-D and X>=A*(2*u-(1+u)*r),"joint inequalities")
            need(X*X<=D*(T-A*A) and D>=0 and D<=B, "located support")
            need(A*A*max(0,2*u-(1+u)*r)**2<=D*(6*A+B-A*A),"joint Jensen")
            q0,q2,q4 = F(144,100),F(94,100),F(69,100)
            cost = (A-A*A)/q0+(3*A+B-D)/q2+2*A/q4
            need(X*X<=(D0*q0+D2*q2+D4*q4)*cost,"three-way Cauchy")
    print("lists",list(map(len,sets)),"mixtures",cases,"eligible",nonempty)


def constants():
    a = F(81,250)
    u = 1-2*a
    p,q = F(52,1000), F(66,1000)
    need(F(44,100)**2*5<1<F(448,1000)**2*5,"sqrt comparison")
    need(F(11,200)*F(2,5)>=F(22,1000)>F(213,10000),"large branch")
    need((1-u*u)*F(3,5)>F(5,12) and 2*u>(1+u)*F(2,5),"small branch")
    val = 2*u*p/(1+u)-p*p/(4*q*(1+u)**2)
    need(val>F(213,10000),"rational relaxation")
    lower = a*a+a*(1-a)*(F(-1,2)+F(213,10000))
    need(lower==F(1292112,10**10) and lower>F(1,10000),"thinning threshold")
    need(F(1,3)**2+F(1,3)*F(2,3)*F(-1,2)==0,"boundary")
    print("small branch",val,"slack",val-F(213,10000),"endpoint",lower)


if __name__ == '__main__':
    mixtures()
    constants()
