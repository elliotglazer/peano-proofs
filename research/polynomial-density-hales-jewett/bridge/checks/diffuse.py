"""Exact, nonessential small controls of the strict quotient and interpolation."""
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
from math import prod


def expect(criterion, name):
    if not criterion:
        raise ValueError(name)


def add(H, v):
    return H | frozenset(x ^ v for x in H)


@lru_cache(None)
def spaces(H):
    known={frozenset({0})}
    for v in sorted(H):
        known |= {add(S,v) for S in known}
    return tuple(sorted(known,key=lambda J:(len(J),sorted(J))))


def digit(v,i):
    return (v >> (2*i)) & 3


def proj(H,i):
    return frozenset(digit(v,i) for v in H)


def hyper(x,y):
    return (((x>>1)&y)^((y>>1)&x))&1


def polar(x,y):
    return sum(hyper(digit(x,i),digit(y,i)) for i in range(3))%2


def quadratic(x):
    return sum(digit(x,i)==3 for i in range(3))%2


def isotropic():
    known={frozenset({0})}
    for x in range(64):
        known|={add(S,x) for S in known if all(not polar(x,y) for y in S)}
    return sorted(known,key=lambda J:(len(J),sorted(J)))


def score(L,box):
    size=sum(all(digit(x,i) in box[i] for i in range(3)) for x in L)
    volume=prod(map(len,box))
    return F(size**2,volume),volume


def quotient_strict(L,box):
    K=frozenset(x for x in L if all(digit(x,i) in box[i] for i in range(3)))
    for T in spaces(L):
        if T>K:
            sizes=[len({min(x^u for u in box[i]) for x in proj(T,i)}) for i in range(3)]
            if (len(T)//len(K))**2>=prod(sizes):
                return False
    return True


def bl():
    boxes=list(product(spaces(frozenset(range(4))),repeat=3))
    counts=[0]*4
    badties=0
    lagrangians=0
    accepted=0
    for L in isotropic():
        counts[len(L).bit_length()-1]+=1
        counting=all(len(S)**2<=prod(len(proj(S,i)) for i in range(3)) for S in spaces(L))
        lagrangians+=len(L)==8
        accepted+=len(L)==8 and counting and not any(quadratic(x) for x in L)
        values=[score(L,b) for b in boxes]
        ratio,size=max(values)
        expect((ratio==1)==counting,"box detection")
        expect((size==64)==(counting and len(L)==8),"full box branch")
        for b,v in zip(boxes,values):
            if v==(ratio,size):
                expect(quotient_strict(L,b),"strict quotient")
            elif v[0]==ratio and not quotient_strict(L,b):
                badties+=1
    expect(badties>0,"negative-control omitted maximal size")
    L=frozenset(x|(y<<1)|(x<<2)|(z<<3)|(x<<4)|((y^z)<<5)
                for x,y,z in product(range(2),repeat=3))
    expect(len(L)==8 and all(quadratic(x)==0 for x in L),"example q-isotropic")
    expect(score(L,[{0,2}]*3)==(2,8),"defect excluded")
    print("singular subspaces by dimension",counts)
    print("Lagrangian",lagrangians,"admissible",accepted,"non-strict smaller ties",badties)


def interpolation():
    # K=F2 with B(1,1)=1/2. The single nonzero coset has frequency m.
    d0=(2**2+1)*2
    nodes=[F(i,d0+2) for i in range(1,d0+2)]
    weights=[prod((1-y)/(x-y) for y in nodes if y!=x) for x in nodes]
    residual=lambda m:1-sum(w*x**m for x,w in zip(nodes,weights))
    expect(all(not residual(m) for m in range(d0+1)),"annihilate low powers")
    expect(bool(residual(d0+1)),"first missed degree")
    for x in nodes+[F(1)]:
        shift=[(1+x)/2,(1-x)/2]
        expect(sum(shift)==1 and shift[0]-shift[1]==x,"shift multiplier")
        expect((shift[1]>0)==(x<1),"strict support growth")
    # Hyperbolic K=F2^2. The annihilator of any proper span is nontrivial.
    for H in spaces(frozenset(range(4))):
        annihilator={j for j in range(4) if all(not hyper(x,j) for x in H)}
        expect(len(annihilator)*len(H)==4,"annihilator size")
    print("annihilated powers 0..",d0,"first surviving coefficient",residual(d0+1))


def flat():
    # U has the iid product coefficient phase i^(sum a_j) / sqrt(2^n).
    # Maximal projections on j letters have common modulus 2^(-j/2).
    # Replace phases by i^(sum_{j in first block} a_j) only for the
    # extracted u_a. Then M=0 for u_a^2 and M_0=1/2. This violates
    # the conclusion if one assumes symmetry only of the absolutes.
    j,r,n=16,512,2**30
    rhs=F(4,2**(j//2))+F(4*j-1,4*j)**r+F(r*r,n)
    expect(rhs<F(1,50)<F(1,4),"joint complex law control")
    for m in range(2,12):
        t=sum((-1)**sum(bits) for bits in product(range(2),repeat=m))
        t0=sum((-1)**sum(bits) for bits in product(range(2),repeat=m)
               if sum(bits)%2==0)
        expect(t==0 and 2*t0==2**m,"negative-control fiber")
    print("flatness control without complex exchangeability, false bound < 1/50 vs 1/4")


if __name__=="__main__":
    bl()
    interpolation()
    flat()
    print("OK HB05-10 finite controls")

