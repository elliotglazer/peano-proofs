"""Exact dual inequality for the number of unit pairs for n=82."""
from fractions import Fraction as Q
from math import comb


def require(test):
    if not test:
        raise ArithmeticError("certificate failure")


def add(a,b):
    v=[Q(0)]*max(len(a),len(b))
    for p in (a,b):
        for i,z in enumerate(p):
            v[i]+=z
    return v


def times(a,c):
    return [x*c for x in a]


def translate(a,u,v):
    """Return coefficients of p(u+v z)."""
    out=[]
    for c in reversed(a):
        out=add([c]+times(out,v),times(out,u))
    return out


def j(t,n):
    """Maclaurin polynomial in z for J0(t sqrt(z))."""
    f=[Q(1)]
    for k in range(1,n+1):
        f.append(-f[-1]*t*t/(4*k*k))
    return f


def bernstein(p,u,v):
    q=translate(p,u,v-u)
    n=len(q)-1
    return [sum(q[k]*Q(comb(r,k),comb(n,k)) for k in range(r+1))
            for r in range(n+1)]


def positive(p,u,v,depth=0):
    if min(bernstein(p,u,v))>0:
        return 1,depth
    require(depth<24)
    m=(u+v)/2
    a,b=positive(p,u,m,depth+1)
    c,d=positive(p,m,v,depth+1)
    return a+c,max(b,d)


def constants():
    p=j(Q(1),10)
    a,b=sum(p[:-1]),sum(p)
    u,v=(sum((2*k+Q(1,2))*z for k,z in enumerate(p[:r])) for r in (10,11))
    require(0<a<b<1 and u<v<0 and Q(5,4)*b*b+u*u<Q(81,100))
    for t,_,_,lo,hi in terms:
        require(lo<1-sum(j(t,14))<1-sum(j(t,15))<hi)
    require(2-sum(a*l*l*(1+Q(9,10)/d)/(82*lo)
                  for (t,l,a,lo,hi),d in zip(terms,(Q(28,10),Q(54,10))))
            > -Q(33,10))
    require(Q(28,10)**2<8*terms[0][0] and Q(54,10)**2<8*terms[1][0])


terms=((Q(21,20),Q(15,2),Q(9,10),Q(2572,10000),Q(2573,10000)),
       (Q(73,20),Q(16),Q(4,5),Q(13960,10000),Q(13961,10000)))


def polynomial(c,far=False):
    # W_c + 3.3, in z=d^2.
    p=[Q(33,10)+c+2*far]
    for k,b in ((2,Q(1,20)),(3,Q(1,2)),(4,Q(1,30))):
        T=([Q(-1),0,2],[0,-3,0,4],[1,0,-8,0,8])[k-2]
        p=add(p,times(translate(T,Q(1),-Q(1,2)),-b*c))
    for t,l,a,lo,hi in terms:
        coeff=a*(c-l*l/82)
        n=61 if far else (20 if coeff>0 else 21)
        require(t*t*(64 if far else 4)<4*(n+1)**2)
        q=j(t,n)
        q[0]=0
        p=add(p,times(q,-coeff/(hi if coeff>0 else lo)))
        p[0]-=2*c*a
    return p


def controls():
    # Confirm that interval translation and the Bernstein basis give the
    # original values independently at a few points, including endpoints.
    p=[Q(1,7), Q(-1), Q(1)]
    u,v=Q(1,4),Q(3,2)
    b=bernstein(p,u,v)
    for z in (Q(0),Q(1,3),Q(3,4),Q(1)):
        x=u+(v-u)*z
        require(sum(c*x**k for k,c in enumerate(p)) ==
                sum(c*comb(2,k)*z**k*(1-z)**(2-k) for k,c in enumerate(b)))
    # Both endpoints are positive but the interior is negative.
    try:
        positive(p,Q(0),Q(1))
    except ArithmeticError:
        pass
    else:
        raise ArithmeticError("negative interior was accepted")
    # Check the reflected polynomial against independent direct evaluation.
    p=polynomial(2)
    q=translate(p,Q(4),Q(-1))
    for z in (Q(0),Q(13,7),Q(4)):
        require(sum(c*z**k for k,c in enumerate(q)) ==
                sum(c*(4-z)**k for k,c in enumerate(p)))
    print("polynomial controls passed")


if __name__=='__main__':
    controls()
    constants()
    for c in (0,1,2):
        p=polynomial(c)
        if c==2:
            p=add(p,translate(p,Q(4),Q(-1)))
        print('c',c,positive(p,Q(0),Q(4)))
    print('far',positive(polynomial(0,True),Q(4),Q(64)))
    coef=2*sum(a*(l-1) for t,l,a,lo,hi in terms)-Q(7,12)
    lower=coef*451-Q(33,10)*3321
    upper=82*81-4*Q(37*451-155*80,9)
    conference=82*81-4*Q(73*451-305*80,18)
    require(lower>max(upper,conference))
    print('coefficient',coef,'lower',lower,'journal',upper,'conference',conference)
