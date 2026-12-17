"""Independent exact checks of the field reduction. Standard library only."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import lcm, prod


def check(flag, context):
    if not flag:
        raise ArithmeticError(context)


def group_tests():
    # Orthogonal products of primitive cyclic pairings, including mixed heights.
    groups=trials=0
    survivors=Counter()
    wrong=0
    for r in range(1,4):
        for dims in combinations_with_replacement(range(2,25),r):
            if prod(dims)>48:continue
            V=list(product(*(range(k) for k in dims)))
            e=lcm(*dims)
            def mul(t,x):
                return tuple(a*t%k for a,k in zip(x,dims))
            def pair(x,y):
                return sum(a*b*(e//k) for a,b,k in zip(x,y,dims))%e
            zero=(0,)*r
            groups+=1
            allowed=True
            for t in range(1,e+1):
                trials+=1
                A=[x for x in V if mul(t,x)==zero]
                F={mul(t,x) for x in V}
                check(len(A)*len(F)==len(V),'kernel-image')
                ann={x for x in V if all(pair(x,a)==0 for a in A)}
                check(ann==F,'annihilator')
                refs={mul(t,x):x for x in V}
                # Test B_t on arbitrary canonical representatives against all lifts.
                for x in V:
                    a=refs[mul(t,x)]
                    for y in refs.values():
                        check((pair(x,y)-pair(a,y))*t%e==0,'nonconstant B_t')
                rows={tuple(t*pair(x,y)%e for y in refs.values()) for x in refs.values()}
                check(len(rows)==len(F),'singular B_t')
                if len(F)>1:
                    allowed &= set(A)<=F
                    if any(all(pair(x,y)==0 for y in F) for x in F if x!=zero):
                        wrong+=1
            if allowed:
                primes=[p for p in range(2,e+1) if e%p==0 and all(p%a for a in range(2,p))]
                p=primes[0]
                check(e in (p,p*p),'exponent rigidity')
                check(len(primes)==1,'mixed exponent retained')
                if e==p*p:
                    K={x for x in V if mul(p,x)==zero}
                    im={mul(p,x) for x in V}
                    check(K==im and len(K)**2==len(V),'hyperbolic dimensions')
                    # No additive section of p:V->im can map a nonzero point to a p-torsion lift.
                    check({mul(p,x) for x in K}=={zero},'false additive lift')
                survivors['square' if e==p*p else 'prime']+=1
    check(wrong>0,'wrong restricted pairing was never detected')
    print('FR-T1 groups',groups,'multipliers',trials,'survivors',dict(survivors),
          'singular unscaled restrictions',wrong)


def isotropic_tests():
    # For F2^k, enumerate subspaces of slots by all binary generating tuples.
    # A cyclic projection over an arbitrary D is an average of the projected
    # translations from one order-two line, including arbitrary dependent data.
    cases=0
    for k in range(1,5):
        V=list(range(1<<k))
        sign=lambda x: (-1)**(bin(x).count('1'))
        f=[(v*v+3*v+2)%11-5 for v in V]
        for d in V[1:]:
            D=[0,d]
            for z in V:
                for w in V:
                    full=sum(sign(y&w)*f[z^y] for y in V)
                    split=sum(sign(y&w)*sign(x&w)*f[z^y^x] for y in V for x in D)
                    check(split==len(D)*full,'cyclic projection')
                    cases+=1
    print('FR-T2 two-stage projection tests',cases)


def transport():
    # Pure full-support ternary input f(x)=e((x^T A x/2 + b^T x)/3).
    # Compute its edge transform by the exact finite Fourier formula.
    p=3
    V=list(product(range(3),repeat=2))
    dot=lambda x,y: sum(a*b for a,b in zip(x,y))%p
    cv=lambda a: (a[1],a[0])
    add=lambda x,y: tuple((a+b)%p for a,b in zip(x,y))
    sub=lambda x,y: tuple((a-b)%p for a,b in zip(x,y))
    # Evaluate in Z[z]/(1+z+z²) with integer pairs, using projective functions.
    def fold(phases):
        hist=Counter(t%p for t in phases)
        return hist[0]-hist[2],hist[1]-hist[2]
    def twist(v,t):
        a,b=v
        return [(a,b),(-b,a-b),(b-a,-a)][t%3]
    wrong=trials=edits=0
    for a,b,c in product(range(3),repeat=3):
        A=lambda x: ((a*x[0]+b*x[1])%3,(b*x[0]+c*x[1])%3)
        phi=lambda x: 2*dot(x,A(x))+dot((1,2),x)
        for s in [-1,1]:
            edits+=1
            F={x:fold(phi(y)+dot(w,sub(x,y))+s*w[0]*w[1]
                      for y,w in product(V,repeat=2)) for x in V}
            check(any(z!=(0,0) for z in F.values()),'edge transform vanished')
            R={(u,w) for u,w in product(V,repeat=2)
               if any(all(F[add(x,u)]==twist(F[x],k+dot(w,x)) for x in V)
                      for k in range(3))}
            predicted={(sub(u,cv(A(u))) if s==1 else add(u,cv(A(u))),A(u)) for u in V}
            check(R==predicted,'wrong sign in edge relation')
            reverse={(add(u,cv(A(u))) if s==1 else sub(u,cv(A(u))),A(u)) for u in V}
            wrong+=int(reverse!=R)
            trials+=len(V)**2
    check(wrong>0,'opposite shear was never rejected')
    print('FR-T3 edits',edits,'relation memberships',trials,'wrong signs rejected',wrong)


if __name__=='__main__':
    group_tests()
    isotropic_tests()
    transport()
