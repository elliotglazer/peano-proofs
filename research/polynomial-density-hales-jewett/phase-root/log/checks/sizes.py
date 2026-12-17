"""Exact, finite diagnostics for the three papers. Run without other arguments."""
from fractions import Fraction as Q
from itertools import product
from math import comb

def check(value):
    if not value:
        raise ValueError('comparison')

def pos(x):
    return max(x,0)

def psi(x,d):
    if not x:
        return Q(0)
    h=(x.denominator//x.numerator).bit_length()-1
    return (1<<(h>>d))*x*x

def tangents():
    count=0
    for d in range(1,9):
        c=Q(1,1<<d)
        a=1-2*c
        for p,r in product(range(-18,19), repeat=2):
            if p*p+r*r>324:
                continue
            count+=1
            x,y=Q(p,18),Q(r,18)
            s=x*x+y*y
            u=(x-c)**2+y*y-(1-c)**2
            D=(s-a*a)*(1-s)
            T=s*((x-2*c)**2+y*y)-a*a
            check(T==D+2*s*u==(a+u)**2-a*a+4*c*c*y*y)
            check((2*c*y)**2==D+2*(s-a)*u-u*u)
            check(u==y*y-(1-x)*(x+a))
            check(pos((2*c*y)**2-4*pos(-u))<=4*pos(u+c*c*y*y))
            if s<=a*a:
                check(u<=0 and (2*c*y)**2+4*u<=0)
            if d>=2:
                if s>=a*a:
                    check(D>=c*min(s-a*a,1-s))
                if u+c*c*y*y>0:
                    check(T>=2*c*c*y*y)
    print('disk points with multiplicity',count)
    K=C=1
    C=64
    for d in range(2,41):
        c=Q(1,2**d)
        M=2**11*K/c**2
        sig=c/(32*M)
        U=2**16/c*K*K*C
        L=16*C/sig**4
        check(2*sig**2*(8+U/C)<=1 and 2000*M**2*sig**4/c**4<=1)
        check(2+4/c+(5*128*K+2*K)/c**2<=M)
        check(12*M*sig+4*sig<=c/2)
        nextC=2**25*C/c**4/sig**4
        check(100*C/(c**4*(sig/8)**4)+2*(U+L)+16*C<=nextC)
        K,C=1/sig,nextC
        check(K==2**sum(16+3*j for j in range(2,d+1)))
    print('constants through degree 40, logarithms',K.numerator.bit_length()-1,C.numerator.bit_length()-1)
    xs=[Q(0)]+[Q(1,2**i) for i in range(36)]+[Q(3,2**i) for i in range(2,36)]
    for d in range(8):
        for x in xs:
            check(x*x<=psi(x,d)<=x)
            for z in xs:
                if x<=z:
                    check(psi(x,d)*z<=2*x*psi(z,d))
                check(psi((x+z)/2,d)<=2*(psi(x,d)+psi(z,d)))
    print('dyadic pair tests',8*len(xs)**2)
    check(1+2*(8+Q(10,3))<24 and Q(9,2)*Q(68,3)+4<=108)

def intervals():
    # Distribution on binary columns. Compute the convolution without Fourier inversion.
    for d in range(2,6):
        order=2**d
        w=[5 if x&1 else 3 for x in range(order)]
        v=[1]+[0]*(order-1)
        sums=Q(0)
        for i in range(1,34):
            v=[sum(v[x]*w[x^j] for x in range(order)) for j in range(order)]
            check(sum(v)==(4*order)**i)
            check(Q(v[0],sum(v))==(1+Q(-1,4)**i)/order)
            if i in (1,2):
                sums+=(order*Q(v[0],sum(v))-1)/2
        check(sums==-Q(3,32) and sums+Q(1,192)<-Q(1,12))
        D=2**(d+10)
        check(Q(3,D)<Q(1,48*2**(d+1)))
    print('biased convolutions',4*33,'first correction',sums)
    # Sampling index, interval and size. The sampler starts at one.
    for J in range(1,6):
        meanQ=Q(0)
        meanH=Q(0)
        for j in range(J):
            v=4**j
            for h in range(v,2*v+1):
                meanQ+=Q(-1,4)**h/((v+1)*J)
                meanH+=Q(h,(v+1)*J)
        check(meanQ<-Q(1,12*J))
        check(meanH<=Q(2*(4**J-1),3*J))
    # Intersection moments of two independent placements, with the earlier set fixed.
    rows=0
    for n in range(3,26):
        for w in range(1,n+1):
            for i in range(1,w+1):
                p=Q(sum(comb(w,t)*comb(n-w,w-t) for t in range(i,w+1)),comb(n,w))
                check(p<=Q(w*w,n)**i)
                rows+=1
    print('intersection tails',rows)
    # Each replacement uses this signed one-bit inequality in the doubled comparison.
    for i in range(-200,201):
        x=Q(i,100)
        check(abs(1+x)<=2*(1+x/4))

def fifths():
    # Recompute the quadratic from the signed projection costs.
    a=Q(151,500); u=1-2*a; m=-u; v=1-u*u
    c=Q(3,40); f=c*c/(Q('.854')-3*c); j=2*c*c/Q('.604')
    check(4*c+4*f<Q('.354'))
    check(c*c*max(4/Q('.577')-4/Q('.604'),2/Q('.554')-2/Q('.604'))<Q('.002'))
    check((c+3*f*(1+m)+c*(1-m))**2<(c-j)*(Q('1.354')-3*f))
    def delta(r):
        return Q('.146')*r+2*c*(1-r)*(2*u-(1+u)*r)-3*f*(1+m)**2*(1-r)-j*v*(1-r)**2
    p=delta(0)
    l=(delta(1)-delta(-1))/2
    h=delta(1)-p-l
    check((p,l,h)==(Q(11738097,125800000),-Q(1108633,7862500),Q(38739,200000)))
    floor=p-l*l/(4*h)
    check(0<-l/(2*h)<1 and floor==Q(207359929624511,3065347339800000)>Q('.0676'))
    count=a*a+a*(1-a)*(Q('.0676')-Q('.5'))
    check(count==Q(34881,625000000)>Q(1,20000))
    print('weighted minimum',floor,'count at rounded floor',count)
    # Exhaust all isotropic ordered pairs of nonzero-coordinate rows and of rows with zeros.
    def form(x,y):
        return (sum(x[i]*y[i] for i in (0,1))-sum(x[i]*y[i] for i in (2,3)))%5
    def linked(x,y,k=1):
        return any(all((i-sign*k*j)%5==0 for i,j in zip(x,y)) for sign in (1,-1))
    rows=[x for x in product(range(5),repeat=4) if not form(x,x)]
    accepted=0
    for x,y in product(rows,repeat=2):
        if form(x,y): continue
        i,j,k,l=zip(x,y)
        if (0,0) in (i,j,k,l): continue
        check((linked(i,k) and linked(j,l)) or (linked(i,l) and linked(j,k))
              or (linked(j,i,2) and linked(l,k,2)))
        accepted+=1
    print('isotropic pairs with nonzero columns',accepted)

def groups():
    # At d=3 use powers of an eighth root represented in the basis 1,i,sqrt(2),i sqrt(2).
    # Here we check the squared radii and real losses using the rational pair a+b sqrt(2).
    def add(x,y): return x[0]+y[0],x[1]+y[1]
    def mul(x,y): return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
    def scale(x,t): return x[0]*t,x[1]*t
    def shift(x,t): return add(x,(t,0))
    zero=(Q(0),Q(0))
    def sign(x):
        a,b=x
        if a<0:return -sign((-a,-b))
        if b>=0:return int(bool(a or b))
        return (a*a>2*b*b)-(a*a<2*b*b)
    c=[(Q(1),Q(0)),(Q(0),Q(1,2)),zero,(Q(0),Q(-1,2))]
    c+= [scale(x,-1) for x in c]
    g=scale((Q(1,2),Q(-1,4)),Q(3,4))
    # All cubics on F2^2: singleton coefficients mod 8, pair mod 4.
    radial=real=constant=0
    for a,b,t in product(range(8),range(8),range(4)):
        z=[0,a,b,(a+b+2*t)%8]
        x=scale(sum_pairs(c[j] for j in z),Q(1,4))
        y=scale(sum_pairs(c[(2-j)%8] for j in z),Q(1,4))
        v=shift(x,-Q(1,8))
        loss=shift(scale(add(mul(v,v),mul(y,y)),-1),Q(49,64))
        rloss=shift(scale(x,-1),1)
        if loss==zero:
            check(a==b==t==0); constant+=1
        else:
            check(sign(add(loss,scale(g,-1)))>=0)
            check(sign(add(rloss,scale(g,-Q(4,3))))>=0)
            radial+=int(loss==g)
            real+=int(rloss==scale(g,Q(4,3)))
    check((constant,radial,real)==(1,6,12))
    print('cubic F2^2 constant / radial / real',constant,radial,real)

def sum_pairs(xs):
    a,b=zip(*xs)
    return sum(a),sum(b)

if __name__=='__main__':
    tangents()
    intervals()
    fifths()
    groups()
