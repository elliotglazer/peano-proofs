"""Exact small checks of the finite inequalities, signs and detector."""
from itertools import product, combinations
from fractions import Fraction as F


def test(ok, name):
    if not ok:
        raise ValueError(name)


def cube(S):
    d=(1,2,4)
    e=t=p=j=0
    for x in range(8):
        if x in S:
            p+=int((x^7) in S)
            j+=sum(x^u in S for u in d)
        else:
            e+=int(sum(x^u in S for u in d)%2==0)
            for v in d:
                if (x^v) not in S:
                    t+=int(any(((x^u) in S)==((x^u^v) in S) for u in d if u!=v))
    return e,t,2*e+t,10*(4-len(S)-p)+13*j


def cubes():
    examples=[((),(8,24,40,40)),((0,),(4,18,26,30)),((0,3),(4,8,16,20)),
              ((0,3,5),(4,0,8,10)),((0,3,5,6),(0,0,0,0)),
              ((0,7),(0,0,0,0)),((0,7,1),(2,4,8,16))]
    for S,data in examples:
        test(cube(S)==data,"table entry")
    equal=0
    for bits in product([False,True],repeat=8):
        e,t,c,b=cube({i for i,v in enumerate(bits) if v})
        test(c<=b,"cube inequality")
        equal+=int(c==b)
    d=F(333,1000)
    test(2871*d*d-931*d-8==F(339319,10**6)>F(18,100),"threshold")
    print("seven table entries and 256 cubes,",equal,"at equality")


def plus(*xs):
    return tuple(sum(c) for c in zip(*xs))


def times(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d,a*d+b*c)


def sign4(j):
    return ((1,0),(0,1),(-1,0),(0,-1))[j%4]


def read():
    # Matrices scaled by 8. In the eligible two by two basis the four
    # phase outcomes have 1 on the diagonal, and two basis outcomes
    # have 4 at exactly one position.
    for h,x,y,i,j in product((2,4),range(2),range(2),range(2),range(2)):
        expected=(8*h*int((i,j)==(x,y)),0)
        phase=plus(*(times(sign4((i-j)*l),sign4((y-x)*l))
                     for l in range(4)))
        weight=2*h if x!=y else 0
        actual=plus(tuple(weight*b for b in phase),(8*h*int(i==j==x==y),0))
        test(actual==expected,"joint read")
        if x!=y and (i,j)==(x,y):
            test(times((h,0),phase)!=expected,"undoubled gain control")
    print("32 matrix units, h=2 and 4")


def detector():
    # Both nondegenerate pairings on F_2^2. Check edge recovery for k=2
    # exactly. Raising k beyond this is analytically handled in the proof.
    def B(a,b,t):
        return ((a&1)*((b>>1) if t else (b&1))+
                (a>>1)*((b&1) if t else (b>>1)))%2
    edges=list(combinations(range(8),2))
    wanted=[B(i//2,j//2,0) for i,j in edges]
    retained=[0,0]
    for t in (0,1):
        for x in product(range(4),repeat=8):
            if all(B(x[i],x[j],t)==b for (i,j),b in zip(edges,wanted)):
                test(all(x[i]==x[i+1] for i in range(0,8,2)),"constant labels")
                test(len(set(x))==4,"exhaustion")
                test(t==0 and all(B(x[2*i],x[2*j],0)==B(i,j,0)
                                  for i in range(4) for j in range(4)),"isometry")
                retained[t]+=1
    # With only one representative the off-diagonal data cannot see
    # diagonal differences. One such failure is a single zero block
    # enlarged by a nonzero label on a second block.
    test(B(1,0,0)==B(0,0,0) and B(1,1,0)!=B(0,0,0),"diagonal control")
    test(retained[0]>0 and not retained[1],"desired type")
    print("anchor arrays",2*4**8,"surviving in two types",retained)


def bound():
    # Spectral cutoff powers and the union bound are not calibrated
    # by numerical search. These are arithmetic comparisons for examples.
    for d,p in product(range(1,10),range(2,10)):
        D=d**(p+1)+1
        test(F(d**p,(D+1)**2)<1,"geometric ratio")
    test(F(4**5,(4+1)**2)>1,"insufficient cutoff at p=5")
    print("72 geometric margins, inadequate cutoff rejected")


if __name__=="__main__":
    cubes()
    read()
    detector()
    bound()
    print("OK illustrative checks")

