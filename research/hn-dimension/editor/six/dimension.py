"""Higher-dimensional arithmetic for the new corollary. No numerical file input."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt, prod
from itertools import product

def check(condition, name):
    if not condition:
        raise ValueError(name)

def ceiling(col, power):
    return isqrt((col*col*19**power-1)//14**power)+1

def previous(d):
    return ceiling(6,d-2)

def new(d):
    return ceiling(9,d-2)-3

def simplex():
    # Every possible equality pattern on six sites occurs with labels in range(6).
    for labels in product(range(6),repeat=6):
        j=labels[1:].count(labels[0])
        pairs=sum(labels[h]==labels[i] for i in range(1,6) for h in range(1,i))
        check(2*(pairs-j)>=-2,'local simplex test in units of 1/50')
    b=Q(1,20)
    a=Q(7,5)
    A=Q(1,25)
    c=Q(7,16)
    w=Q(1,5)
    check(a-20*Q(1,50)==1 and 10*Q(1,50)==w and 2*Q(7,32)==c,'ordered counts')
    g=(b+1+w-c)/9-b-A
    check(g==Q(1,3600) and g/a==Q(1,5040)>Q(1,2**13),'nine-label gap')
    print('Simplex assignments',6**6,'gap',g,'normalized gap',g/a)

N=23
B={5:Q(9,100),6:Q(6,100),7:Q(5,100)}
def poly(n):
    p=[Q(1)]
    for j in range(1,N+1):
        p.append(-p[-1]/(2*j*(n+2*j-2)))
    check(all(x==Q((-1)**j,2**j*factorial(j)*prod(n+2*i for i in range(j)))
              for j,x in enumerate(p)),'series coefficient')
    return p

def profile(n):
    p=poly(n)
    if n==4:
        p=[x*(1+Q(2,5)**j/5-Q(7,16)*Q(9,10)**j) for j,x in enumerate(p)]
        p[0]+=Q(1,20)
    else:
        p[0]+=B[n]
    return p

def horner(p,a,b):
    values=[p[-1]]
    for i in range(1,N+1):
        out=[comb(i,j)*p[N-i] for j in range(i+1)]
        for j,x in enumerate(values):
            out[j]+=a*x
            out[j+1]+=b*x
        values=out
    return values

def direct(p,a,b):
    # Expand (a+bZ)^h (1+Z)^(N-h) termwise.
    return [sum(c*sum(comb(h,u)*a**(h-u)*b**u*comb(N-h,j-u)
                      for u in range(max(0,j+h-N),min(h,j)+1))
                for h,c in enumerate(p)) for j in range(N+1)]

def endpoints():
    check(Q(17**2,2*24*(4+46))*Q(6,5)/Q(9,16)<1,'alternating tail')
    targets=[(4,0,29,242),(4,29,48,20),(4,48,289,1141),
             (5,0,36,2452),(6,0,36,6028),(7,0,49,8822)]
    for n,a,b,m in targets:
        p=profile(n)
        v=horner(p,a,b)
        check(v==direct(p,a,b),'binomial expansion')
        check(min(v)>Q(1,10**5),'coefficient lower bound')
        w=[x/comb(N,j) for j,x in enumerate(v)]
        check(m>0 and m<min(w)*10**6<m+1,'profile')
        print('Row',n,a,b,'least at j',w.index(min(w)),'floor millionths',m)
    def cap(n,x):
        terms=[z*x**(2*j) for j,z in enumerate(poly(n))]
        return max(abs(sum(terms)),abs(sum(terms[:-1])))
    for n,x,u in [(4,10,52),(4,16,26),(5,6,90),(6,6,60),(7,7,50)]:
        bound=cap(n,x)**2+Q(x,n)**2*cap(n+2,x)**2
        check(10**6*bound<u**2,'energy')
        print('Energy',n,x,'floor billionths of upper bound',int(10**9*bound))
    check(17**2*Q(9,10)>16**2 and 17**2*Q(2,5)>10**2,'tail arguments')
    check(Q(23,16)*Q(26,1000)+Q(52,5000)<Q(1,20),'four-dimensional tail')
    # Raising the debit-free coefficient b to its largest feasible value with c=0
    # cannot repair the profile. The even index 22 gives an upper bound.
    def upper(t):
        return sum(v*t**j for j,v in enumerate(poly(4)[:-1]))
    z=Q(27,5)**2
    check(Q(21,200)+upper(z)+upper(Q(2,5)*z)/5<0,'control without second pair')

def general():
    r=Q(19,14)
    check(r*r<2 and sum(Q(1,factorial(i)) for i in range(6))>2*r,'comparison')
    check(B[5]*11<1 and B[6]*9*r**2<1 and B[7]**2*81*r**5<1,'two parity classes')
    check([new(d) for d in range(2,7)]==[6,8,10,12,14],'first counts')
    check((9*r*r+2)**2<81*r**5,'increments from d=6')
    check([previous(d) for d in range(2,13)]==[6,7,9,10,12,13,15,18,21,24,28],'comparison counts')
    check(6*r**5>27 and r>Q(29,27)**2,'comparison growth after d=12')
    check((3*259025+1184)*(2**72+1400)+4<2**92,'planar cap')
    check(96*2**14*2**13*29<2**39 and 7+64+38<128,'size bases')
    for d in range(5,513):
        e=(d+1)//2+11
        k=new(d)-1
        check(k*k<2**e,'exponent')
        check(d*(2**(26+e)+32*(d-1).bit_length())<2**max(128,d),'large sizes')
        check(new(d)>=2*d+2 and new(d)>previous(d),'chromatic counts')
    print('Counts at d=2,...,12',[new(d) for d in range(2,13)])

if __name__=='__main__':
    simplex()
    endpoints()
    general()
    print('Dimension checks passed.')
