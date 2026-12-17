"""Finite controls for HB01-04. No non-standard packages and no numerical floats."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def expect(success, name):
    if not success:
        raise ValueError(name)


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def vec(i):
    return tuple((i >> j) & 1 for j in range(3))


def plus(u, v):
    return tuple(a+b for a,b in zip(u,v))


def scale(k, u):
    return tuple(k*a for a in u)


def outer(u):
    return tuple(u[i]*u[j] for i in range(3) for j in range(i,3))


def determinant(u, v, w):
    return (u[0]*(v[1]*w[2]-v[2]*w[1])
            +u[1]*(v[2]*w[0]-v[0]*w[2])
            +u[2]*(v[0]*w[1]-v[1]*w[0]))


def step(r, linear):
    e,u = r
    return scale(e, outer(u)+(u if linear else ()))


def packet(a,b,c,sign=1):
    expect(abs(determinant(a,b,c))==1,"unimodular packet")
    result = [(sign,a),(sign,b),(sign,c),(-sign,plus(a,b)),
              (-sign,plus(a,c)),(-sign,plus(b,c)),(sign,plus(a,plus(b,c)))]
    for linear in (True,False):
        expect(not any(map(sum,zip(*(step(r,linear) for r in result)))),"closure")
    for _,u in result:
        expect(gcd(*u)==1,"primitive integer column")
        for m in [2,3,4,6,8,9,12,15]:
            expect(gcd(*u,m)==1,"primitive residue column")
    return result


def other_walk(p,r):
    eps,t=p
    eta,u=r
    w=next(vec(1<<i) for i in range(3) if abs(determinant(t,u,vec(1<<i)))==1)
    edges=packet(t,u if -eps==eta else plus(u,scale(-1,t)),w,-eps)
    edges.remove((-eps,t))
    edges.remove(r)
    expect(len(edges)==5,"additional test count")
    return edges


def walks():
    initial=packet(vec(1),vec(2),vec(4))
    pairs=0
    for p,r in product(initial,repeat=2):
        if p!=r:
            other_walk(p,r)
            pairs+=1
    for linear in (True,False):
        all_edges=[]
        path=initial[:]
        def traverse(origin,steps):
            here=origin
            for edge in steps:
                end=plus(here,step(edge,linear))
                all_edges.append((here,end))
                here=end
            return here
        origin=(0,)*(9 if linear else 6)
        expect(traverse(origin,path)==origin,"old closed walk")
        x=origin
        for a in range(4):
            p,r=path[a:a+2]
            z=plus(x,step(p,linear))
            y=plus(x,step(r,linear))
            expect(traverse(x,[r,p])==plus(z,step(r,linear)),"swapped corner")
            expect(traverse(y,other_walk(p,r))==z,"closure of extra walk")
            path[a:a+2]=[r,p]
            x=y
        expect(len(all_edges)==35,"35 edges")
    expect(sum((-1)**(sum(vec(i))+1)*int(i==7) for i in range(1,8))!=0,"cubic control")
    print("packets",pairs,"ordered distinct pairs,",len(all_edges),"edges in each convention")


def orthogonal(labels):
    return all(n%2==0 for n in map(sum,zip(*(outer(vec(i)) for i in labels))))


def closures():
    counts=[]
    for length in (1,3,4,5,7):
        good=[]
        for labels in combinations_with_replacement(range(1,8),length):
            if orthogonal(labels):
                good.append(labels)
                if length==4:
                    expect(all(n%2==0 for n in Counter(labels).values()),"paired square")
                else:
                    expect(labels==tuple(range(1,8)),"seven labels")
                    expect(list(map(sum,zip(*(vec(i) for i in labels))))==[4,4,4],"row balance")
                    for p in labels:
                        expect(sum(not(p&r) for r in labels)<4,"four swaps")
        counts.append(len(good))
    controls=0
    for x,p,r in product(range(8),range(1,8),range(1,8)):
        if p==r:
            continue
        constant=lambda z,v:(z&v) in (0,v)
        all_good=(constant(x,p) and constant(x^r,p) and
                  constant(x,r) and constant(x^p,r))
        expect(not all_good or not (p&r),"diagonal sign")
        if p&r and constant(x,p) and constant(x,r) and not all_good:
            controls+=1
    expect(controls>0,"counterexample when ignoring opposite signs")
    print("closure multiset counts at lengths 1,3,4,5,7",counts)
    print("overlapping initial supports rejected by opposite sign",controls)


def gauss(D,modulus):
    n=3
    phases=[]
    for x in product(range(2 if modulus==4 else 3),repeat=n):
        phases.append(dot(x,[dot(row,x) for row in D])%modulus)
    c=Counter(phases)
    if modulus==4:
        a,b=c[0]-c[2],c[1]-c[3]
        return (a*a-b*b)**2-4*a*a*b*b,4*a*b*(a*a-b*b),len(phases)**4
    a,b=c[0]-c[2],c[1]-c[2]
    return a*a-b*b,2*a*b-b*b,len(phases)**2


def rank(D,p):
    b=len({tuple(dot(row,x)%p for row in D) for x in product(range(p),repeat=3)})
    return [p**i for i in range(4)].index(b)


def phases():
    counts=Counter()
    for entries in product((-1,0,1),repeat=6):
        x,b,c,y,d,z=entries
        D=[[x,b,c],[b,y,d],[c,d,z]]
        diagonal={v for v in (x,y,z) if v}
        good=rank(D,2)==1 and len(diagonal)==1
        u,v,w=gauss(D,4)
        expect((4*u==-w and v==0) if good else 16*u>=-w,"fourth power bound")
        counts['good']+=good
        u,v,w=gauss(D,3)
        r=rank(D,3)
        expect(v==0 and (-3)**r*u==w,"third power roots")
        expect(r!=1 or good,"rank three to parity")
        expect((27*u>=-w) if not good else (3*u>=-w),"third power bound")
        counts[r]+=1
    expect(gauss([[1,1,0],[1,-1,0],[0,0,0]],4)[:2]==(0,0),"mixed-sign control")
    for s in range(4):
        pairs=sum(t in (0,1) and (t+s)%4 in (0,1) for t in range(4))
        expect(pairs==[2,1,0,1][s],"Boolean pair")
    print("729 ternary-valued symmetric matrices of size three, good",counts["good"],
          "rank mod 3",[counts[i] for i in range(4)])


if __name__=="__main__":
    walks()
    closures()
    phases()
    print("OK HB01-04 finite controls")

