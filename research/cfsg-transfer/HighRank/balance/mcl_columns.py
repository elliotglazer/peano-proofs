"""Degree 22 from the hypotheses in McL.md. Only Python integer arithmetic.
No group model or character table is imported by this check.
"""
from itertools import product, combinations_with_replacement as bags
from collections import defaultdict, Counter
from functools import lru_cache
import sys

N = 898128000
C = 40320
R = N//C


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def reject(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError('bad data accepted')


def candidates():
    # (d,a,k), actual positive degree, involution trace, central scalar.
    # All prime powers in N are allowed. No use of a preliminary class list.
    for b,c,e,h,j in product(range(8),range(7),range(4),range(2),range(2)):
        d = 2**b*3**c*5**e*7**h*11**j
        if d*d>N or d%11 not in (0,1,10,5,6):
            continue
        for a in range(-200,201):
            if (a-d)%16 or R*a%d:
                continue
            if (d==1 and a!=1) or (d>1 and abs(a)>=d):
                continue
            if d%7==0 and a%7:
                continue
            yield d,a,R*a//d


BASE = tuple(candidates())


def orient(row,mod,residue):
    d,a,k = row
    if (d-residue)%mod==0:
        return d,a,k
    if (d+residue)%mod==0:
        return -d,-a,k
    return None


def actual(v):
    d,a,k = v
    return v if d>0 else (-d,-a,k)


def rowsum(rows):
    return (sum(d for d,a,k in rows),sum(a for d,a,k in rows),
            sum(a*k for d,a,k in rows))


def possible(rows):
    return sum(d*d for d,a,k in rows)<=N and sum(a*a for d,a,k in rows)<=C


def index(rows,n):
    out = defaultdict(list)
    for v in bags(rows,n):
        out[rowsum(v)].append(v)
    return out


def seven(sign):
    require(sign in (-1,1),'seven sign')
    lists = [[],[]]
    for v in BASE:
        d,a,k = v
        if (k-sign)%7:
            continue
        for j,residue in enumerate((1,4)):
            z = orient(v,7,residue)
            if z is not None:
                lists[j].append(z)
    A,B = map(sorted,lists)
    pairs = index(A,2)
    for u in ([(1,1,R)] if sign==1 else A):
        for t in B:
            key = tuple(-x for x in rowsum((u,t)))
            for v,w in pairs.get(key,()):
                if sign==-1 and u>v:
                    continue
                if sign==1 and (v[0]==1 or w[0]==1):
                    continue
                block = u,v,w,t
                if possible(block+(t,)):
                    yield block


def repeat_last(V):
    return V+V[-1:]


def join(A,B):
    # The 11 column has five rational rows and one conjugate pair.
    # If its pair overlaps either seven-list, both rows must occur there.
    L = [z for v in BASE if v[0]%7==0 if (z:=orient(v,11,1))]
    U = [z for v in BASE if v[0]%7==0 if (z:=orient(v,11,6))]
    tables = [index(L,n) for n in range(4)]
    for p,q in product(A,B):
        seen = repeat_last(p)+repeat_last(q)
        if not possible(seen):
            continue
        reg = [z for v in seen if (z:=orient(v,11,1))]
        dup = [z for v in seen if (z:=orient(v,11,6))]
        if len(dup)>0:
            if len(dup)!=2 or dup[0]!=dup[1]:
                continue
            # Also allow an 11-pair in a seven-pair here, even though
            # independent power automorphisms would exclude this.
        if len(reg)>5:
            continue
        remaining = 5-len(reg)
        require(0<=remaining<=3,'number of rational fillers')
        for z in (dup[:1] if dup else U):
            key = tuple(-y for y in rowsum(reg+[z]))
            for add in tables[remaining].get(key,()):
                if possible(seen+add+(() if dup else (z,z))):
                    yield p,q,add,(() if dup else (z,))


@lru_cache(None)
def roots(v):
    # Possible (4,8) entries, allowing signed degree and trace.
    d,a,k = v
    V = []
    for x,y in product(range(-9,10),range(-2,3)):
        if ((d+a)//2-x)%4 or N//96*x%d or abs(2*x)>abs(d+a):
            continue
        m = (d+a+2*x)//4
        if (m-y)%4 or N//8*y%d or abs(y)>abs(m):
            continue
        V.append((x,y))
    return V


@lru_cache(None)
def aligned(rows):
    def choices():
        for v in product(*map(roots,rows)):
            if any(map(sum,zip(*v))):
                continue
            if sum(x*x for x,y in repeat_last(v))>96:
                continue
            if sum(y*y for x,y in repeat_last(v))>8:
                continue
            yield v
    return tuple(choices())


def positive(v,w):
    d,a,k = v
    x,y = w
    return (d,a,k,x,y) if d>0 else (-d,-a,k,-x,-y)


def check_join(p,q,add,pair):
    require([d for d,a,k in p]==[1,-4500,-3520,8019],'principal seven')
    require(all(d%11==0 for d,a,k in q) and len(add)==3 and len(pair)==1,
            'overlap pattern')


def extend(joined):
    p,q,add,pair = joined
    check_join(*joined)
    # On the overlap the 11 signs agree at 1 and disagree at -4500.
    z = (p[0],actual(p[1]))+add+pair
    entries = repeat_last(p)+repeat_last(q)+repeat_last(add+pair)
    for a,b,c in product(aligned(p),aligned(q),aligned(z)):
        if a[0]!=c[0] or tuple(-u for u in a[1])!=c[1]:
            continue
        vals = repeat_last(a)+repeat_last(b)+repeat_last(c[2:])
        E = tuple(map(positive,entries,vals))
        if sum(x*x for d,r,k,x,y in E)<=96 and sum(y*y for d,r,k,x,y in E)<=8:
            yield E

def deficit(E):
    # Norms, orthogonality and the three t*t coefficients.
    return (N-sum(d*d for d,a,k,x,y in E),
            C-sum(a*a for d,a,k,x,y in E),
            96-sum(x*x for d,a,k,x,y in E),
            8-sum(y*y for d,a,k,x,y in E),
            -sum(d*a for d,a,k,x,y in E),
            C*210-sum(a*a*k for d,a,k,x,y in E),
            -sum(d*x for d,a,k,x,y in E),
            -sum(a*x for d,a,k,x,y in E),
            C*12-sum(a*x*k for d,a,k,x,y in E),
            -sum(d*y for d,a,k,x,y in E),
            -sum(a*y for d,a,k,x,y in E),
            -sum(x*y for d,a,k,x,y in E),
            -sum(a*y*k for d,a,k,x,y in E))


def feasible(r):
    D,T,X,Y,da,ak,dx,ax,axk,dy,ay,xy,ayk = r
    return (min(D,T,X,Y)>=0 and da*da<=D*T and dx*dx<=D*X and ax*ax<=T*X
            and D%(77**2)==0 and T%49==0 and da%(77*7)==0 and dx%77==0
            and ax%7==0 and ak%49==0 and axk%7==0)


REMAIN = [v+w for v in BASE if v[0]%77==0 for w in roots(v)]


def sums8(U):
    return (sum(d*y for d,a,k,x,y in U),sum(a*y for d,a,k,x,y in U),
            sum(x*y for d,a,k,x,y in U),sum(a*k*y for d,a,k,x,y in U))


def sums4(U):
    return (sum(d*x for d,a,k,x,y in U),sum(a*x for d,a,k,x,y in U),
            sum(a*k*x for d,a,k,x,y in U))


def by_values(pos,first,second,n,m):
    # Each row in first costs one quarter as much squared norm as in second.
    # Split each of the two sorted lists into consecutive halves.
    first,second = sorted(first),sorted(second)
    p,q = n//2,m//2
    def halves(i,j):
        out = defaultdict(list)
        for a in bags(first,i):
            for b in bags(second,j):
                out[pos(a+b)].append((a,b))
        return out
    A = halves(p,q)
    B = halves(n-p,m-q)
    def matching(want):
        for v,lv in A.items():
            key = tuple(w-i for w,i in zip(want,v))
            for (a,b),(c,e) in product(lv,B.get(key,())):
                if a and c and a[-1]>c[0] or b and e and b[-1]>e[0]:
                    continue
                yield a+c+b+e
    return matching


@lru_cache(None)
def entry_sums(col,n,m):
    if col==8:
        first = [v for v in REMAIN if abs(v[4])==1]
        second = [v for v in REMAIN if abs(v[4])==2]
        return by_values(sums8,first,second,n,m)
    first = [v for v in REMAIN if not v[4] and abs(v[3])==2]
    second = [v for v in REMAIN if not v[4] and abs(v[3])==4]
    return by_values(sums4,first,second,n,m)


def step(tables,col):
    for E in tables:
        r = deficit(E)
        if not feasible(r):
            continue
        if col==8:
            cost,want = r[3],r[9:]
            require(cost<=4,'residual 8 budget')
        else:
            require(col==4 and r[2]<36 and r[2]%4==0,'residual 4 budget')
            require(not any(v[3]%2 for v in REMAIN if not v[4]),'even column value')
            cost,want = r[2]//4,r[6:9]
        for m in range(cost//4+1):
            for add in entry_sums(col,cost-4*m,m)(want):
                if feasible(deficit(E+add)):
                    yield E+add


def trace_end(tables):
    rest = [v for v in REMAIN if v[3:]==(0,0) and v[1]]
    require(all(v[1]%56==0 for v in rest),'residual trace divisor')
    for E in tables:
        r = deficit(E)
        require(r[1] in (56**2,2*56**2) and not any(r[6:]),'residual trace budget')
        for add in bags(rest,r[1]//56**2):
            remaining = deficit(E+add)
            if feasible(remaining) and not any(remaining[1:]):
                yield E+add


def conclude(E):
    require([x for x in E if x[0]==22]==[(22,6,6075,2,0)],'degree or trace')
    # The first three coordinates in the secondary seven-list are
    # in their signed-degree order. Degree 22 there has sign plus.
    require(E[7][0]==22,'position in secondary block')
    require(all(v[0]!=22 for v in REMAIN),'no residual degree 22')


def main():
    require(2**7*3**6*5**3*7*11==N and C*R==N,'factorization')
    F = [d for d in range(1,N//128+1,2) if N%d==0]
    D = [d for d in F if N%(42*d)==0 and N//(42*d)%7==1]
    require(D==[1,15,99,225,1485,3375,22275,334125],'Sylow seven')
    require([d for d in D if d%11==0 and (N//(42*d))%11==1]==[1485],'common count')
    print('prime 7 factors',*D)
    for m,expected in ((2,[]),(5,[1,45,243,2025]),(10,[])):
        D = [d for d in F if d%7 and N%(11*m*d)==0 and N//(11*m*d)%11==1]
        require(D==expected,'Sylow eleven')
        print('prime 11 multiplier',m,'factors',*D)
    P,A = tuple(seven(1)),tuple(seven(-1))
    J = tuple(join(P,A))
    print('signed seven lists',len(P),len(A),'eleven completions',len(J))
    X = tuple(v for z in J for v in extend(z))
    Y = tuple(step(X,8))
    Z = tuple(step(Y,4))
    W = tuple(trace_end(Z))
    print('root choices',len(X),'after eight',len(Y),'after four',len(Z),
          'nonzero trace completions',len(W))
    require(W,'no surviving rows')
    for E in W:
        conclude(E)
    print('degree 22, involution 6, four 2, eight 0, seven +1, fourteen -1')
    print('secondary degrees',*(v[0] for v in W[0][5:9]))
    reject(lambda: tuple(seven(2)))
    reject(check_join,J[0][0],J[0][1],(),())
    reject(conclude,W[0]+((22,6,6075,2,0),))
    reject(conclude,tuple(v for v in W[0] if v[0]!=22))
    print('PASS integer constraints and four negative controls')


if __name__=='__main__':
    sys.stdout.reconfigure(newline='\n')
    main()
