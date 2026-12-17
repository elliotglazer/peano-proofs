"""Exact small tests for LP-08. No package or random inputs."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F

def rank(M,p):
    A = [list(row) for row in M]
    r = 0
    for j in range(len(A[0])):
        i = next((i for i in range(r,len(A)) if A[i][j] % p),None)
        if i is None:
            continue
        A[r],A[i] = A[i],A[r]
        t = pow(A[r][j],-1,p)
        A[r] = [(x*t)%p for x in A[r]]
        for i in range(r+1,len(A)):
            t = A[i][j]
            A[i] = [(x-y*t)%p for x,y in zip(A[i],A[r])]
        r += 1
    return r

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def prod(A,x,p):
    return tuple(dot(a,x)%p for a in A)

def chirps(p,n):
    # Q in the manuscript is the h-coordinate Hessian, equal to
    # the negative inverse relation of the coefficient Hessian R.
    # At p=2 sample alternating R, so no fourth roots are needed.
    vectors = list(product(range(p),repeat=n))
    pairs = list(combinations(range(n),2))
    m = len(pairs) + (n if p>2 else 0)
    E = [[0]*n for _ in range(n)]
    # Match two singleton probe blocks. Remaining sites are untouched.
    E[0][1] = E[1][0] = 1
    counts = Counter()
    for coefs in product(range(p),repeat=m):
        R = [[0]*n for _ in range(n)]
        for (i,j),b in zip(pairs,coefs):
            R[i][j] = R[j][i] = b
        if p>2:
            for i,d in enumerate(coefs[len(pairs):]):
                R[i][i] = (2*d)%p
        def q(a):
            return (sum(a[i]*a[j]*b for (i,j),b in zip(pairs,coefs))
                    +sum(x*x*d for x,d in zip(a,coefs[len(pairs):])))%p
        phi = {x:q(x) for x in vectors}
        for delta in [0,1]:
            H = [[(a+delta*b)%p for a,b in zip(r,s)] for r,s in zip(R,E)]
            supported = []
            for h in vectors:
                coeffs = Counter((phi[x]+delta*x[0]*x[1]+dot(h,x))%p for x in vectors)
                if any(coeffs[j]!=coeffs[0] for j in range(1,p)):
                    supported.append(h)
            D = p**(n-rank(H,p))
            assert len(supported)*D==p**n
            base = supported[0]
            support_direction = {tuple((x-y)%p for x,y in zip(h,base)) for h in supported}
            assert support_direction=={prod(H,x,p) for x in vectors}
            if delta:
                Dprime=D
        # Direct count via (u,v)=(R s,-s), u=E v. The compressed
        # relation only retains v0,v1. It may have smaller vertical.
        sols = [x for x in vectors if all((a+b)%p==0
                          for a,b in zip(prod(R,x,p),prod(E,x,p)))]
        assert len(sols)==Dprime
        tags = {x[:2] for x in sols}
        lost = sum(x[:2]==(0,0) for x in sols)
        assert len(tags)*lost==Dprime
        counts['cases']+=1
        counts['strict']+=int(len(tags)<Dprime)
        minus = [[(a-b)%p for a,b in zip(r,s)] for r,s in zip(R,E)]
        counts['wrong_sign']+=int(p**(n-rank(minus,p)) != Dprime)
    print("chirp",p,n,dict(counts))
    return counts

def fourier(p):
    vectors=list(product([0,1],repeat=2))
    cases=0
    bound = F(1,2) if p==2 else F(3,4)
    for u in product(range(p),repeat=4):
        A = [u[:2],u[2:]]
        k = rank(A,p)
        for t in product(range(p),repeat=4):
            c=Counter((dot(x,prod(A,y,p))+dot(x+y,t))%p
                      for x in vectors for y in vectors)
            # |sum c_i omega^i|² via the primitive root relation.
            N2 = ((c[0]-c[1])**2 if p==2 else
                  sum(x*x for x in c.values())-
                  sum(c[i]*c[j] for i,j in combinations(range(3),2)))
            assert F(N2,16**2) <= bound**k
            cases+=1
    print("Fourier",p,cases)

def condition(n):
    # Prescribe one chosen edge to be zero. Keep zero, one, two
    # sampled ends. Total variation equals half the expected
    # absolute deviation of the conditional density from one.
    pairs=list(combinations(range(n),2))
    edges=len(pairs)
    tv=[F(0)]*3
    for table in product([0,1],repeat=edges):
        tv[0]+=abs(2*F(sum(table),edges)-1)
        tv[1]+=abs(2*F(sum(table[:n-1]),n-1)-1)
        tv[2]+=abs(2*table[0]-1)
    result=[x/(2**(edges+1)) for x in tv]
    assert result[0]<=result[1]<=result[2]==F(1,2)
    print("edge TV",n,*(str(x) for x in result))

if __name__ == "__main__":
    assert chirps(2,3)['strict']>0
    assert chirps(3,2)['wrong_sign']>0
    assert chirps(5,2)['wrong_sign']>0
    for p in (2,3):
        fourier(p)
    for n in (3,4,5,6):
        condition(n)
