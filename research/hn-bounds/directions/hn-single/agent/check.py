"""Finite smoke tests for nearby.tex. The proof does not depend on this program."""
from fractions import Fraction
from itertools import product
from math import prod, gcd, factorial
import sys

def verify(test, message):
    if not test:
        raise AssertionError(message)

def check_cube():
    m = 7
    n = 1 << m
    f = [(17 * x * x + x.bit_count() * 5 + 2) % 31 for x in range(n)]
    def walsh(a):
        return [sum((-1)**((x & h).bit_count()) * a[x] for x in range(n))
                for h in range(n)]
    def gen(a):
        return [Fraction(t, n) for t in walsh(
            [j.bit_count()*t for j, t in enumerate(walsh(a))])]
    g = gen(f)
    h = gen([x*x for x in f])
    for x in range(n):
        lhs = sum((f[x] - f[x ^ (1 << i)])**2 for i in range(m))
        verify(lhs == 4*f[x]*g[x] - 2*h[x], "carré du champ")
    rate = Fraction(1, 4)
    a = walsh(f)
    actual = sum((f[x] - f[y])**2 * (rate/2)**((x^y).bit_count()) *
                 (1-rate/2)**(m - (x^y).bit_count()) for x in range(n) for y in range(n))
    theory = Fraction(2, n) * sum(t*t*(1-(1-rate)**j.bit_count())
                                 for j, t in enumerate(a))
    verify(actual == theory, "resampling identity")
    print("PASS Walsh gradient and resampling, all 128 cube points")

def check_constants():
    for e in [21, 23, 256, 259025]:
        verify(Fraction(99,100) - Fraction(65,256) > Fraction(7,10), "spectral margin")
        verify((Fraction(1,4)-Fraction(3,2048) - Fraction(1,1<<100))/3 >
               Fraction(1,13), "local obstruction margin")
        verify(2**204 * 65 * e**6 < 2**359 * e**16, "noise bound")
        verify((1 << (11*e-1)) > 5**(4*e) * (1 << e), "weighted mass")
        verify(4*(2**16*e)**2 < 2**40*e**2 // 10, "Chebyshev cutoff")
    print("PASS selected constants including e = 259025")

def check_subgroups():
    for q in [2, 3, 5, 7]:
        grid = list(product(range(q), repeat=2))
        lines = [(a,b) for a in range(q) for b in range(q) if (a,b) != (0,0)]
        for (a,b),(c,d) in product(lines,repeat=2):
            both = sum((a*x+b*y)%q!=0 and (c*x+d*y)%q!=0 for x,y in grid)
            verify(4*both >= q*q, "two active branches")
    print("PASS pairs of quotient subgroups for q = 2, 3, 5, 7")

# Order basis 1, rho1, rho2, rho1*rho2, with rho1**2 = -23, rho2**2 = -551.
d1,d2 = 23,551
def mul(x,y):
    a,b,c,d=x
    u,v,w,t=y
    return (a*u-d1*b*v-d2*c*w+d1*d2*d*t,
            a*v+b*u-d2*(c*t+d*w),a*w+c*u-d1*(b*t+d*v),
            a*t+d*u+b*w+c*v)
def bar(x):
    a,b,c,d=x
    return (a,-b,-c,d)
def other(x):
    a,b,c,d=x
    return (a,b,-c,-d)
def quotient(x):
    xx=mul(x,bar(x))
    n=mul(xx,other(xx))
    verify(n[1:] == (0,0,0) and n[0]>0, "positive norm")
    y=mul(mul(x,x),other(xx))
    return tuple(Fraction(t,n[0]) for t in y)
def evaluate(z,r,s):
    return z[0]+r*z[1]+s*z[2]+r*s*z[3]
def sig(x,p,m):
    if x==0:
        return None
    k=0
    while x.numerator%p==0:
        x/=p
        k+=1
    while x.denominator%p==0:
        x*=p
        k-=1
    return k,x.numerator*pow(x.denominator,-1,p**m)%(p**m)
def check_lift():
    n,M,L=14,6,3
    rs=[]
    for p in [2,3]:
        v = p**n
        root = lambda d: next(t for t in range(v) if (t*t+d)%v==0)
        r,s=root(d1),root(d2)
        target=[(2,5),(-3,7)]
        data=[]
        for eps,(t,u) in zip([1,-1],target):
            data.extend([(r,eps*s,4*p**max(t,0)*u),(-r,-eps*s,4*p**max(-t,0))])
        coeffs=[]
        for j in range(4):
            coeffs.append(sum((val//4)*pow((1,x,y,x*y)[j],-1,v)
                              for x,y,val in data)%v)
        rs.append((p,v,r,s,coeffs))
    R=prod(g[1] for g in rs)
    z=tuple(sum(a[j]*(R//v)*pow(R//v,-1,v) for p,v,r,s,a in rs)%R
            for j in range(4))
    y=quotient(z)
    verify(mul(y,bar(y))==(1,0,0,0),"exact norm-one identity")
    for p,v,r,s,a in rs:
        for eps,(t,u) in zip([1,-1],target):
            verify(sig(evaluate(y,r,eps*s),p,M)==(t,u),"forward signature")
            verify(sig(evaluate(y,-r,-eps*s),p,M)==(-t,pow(u,-1,p**M)),
                   "reciprocal signature")
    verify(mul(z,bar(z))!=(1,0,0,0),"negative control must fail")
    print("PASS exact CRT lift at 2 and 3 with reciprocal valuations and units")
    print("PASS rejected the unnormalized numerator as a unit")

def check_conics():
    for q in [3,5,7,11,13,17,19,23,29,31]:
        for a in [1,2,3,d1,d2]:
            if gcd(q,a)!=1:
                continue
            cone=[(x,y) for x in range(q) for y in range(q) if (x*x+a*y*y)%q==1]
            verify(len(cone) in (q-1,q+1),"conic order")
            coll={}
            for (x,y),(u,v) in product(cone,repeat=2):
                h=(x-u)%q,(y-v)%q
                coll[h]=coll.get(h,0)+1
            verify(max(n for h,n in coll.items() if h!=(0,0))<=2, "difference fibres")
            verify(sum(v*v for v in coll.values())<=3*len(cone)**2,"energy")
    print("PASS split and nonsplit conic orders, differences and fourth moments")

def check_last_characters():
    partial = sum(Fraction(-9,4)**j/factorial(j)**2 for j in range(5))
    verify(partial < -Fraction(256,1000), "Bessel alternating upper bound")
    verify(partial + Fraction(3,2048) + Fraction(1,4096) < -Fraction(1,4),
           "Bessel margin after angular and lifting errors")
    verify(Fraction(1,16) - Fraction(15,16*4) < -Fraction(1,8),
           "diagonal pair margin")
    verify(Fraction(5**4,8**8)*Fraction(4,3)<1, "dual covering tail")
    size = 8
    law = [[((x ^ y)*3 + x.bit_count() + 2*y) % size for y in range(size)]
           for x in range(size)]
    counts=[sum((x ^ y)==h for x,y in product(range(size),repeat=2))
            for h in range(size)]
    verify(counts == [size]*size, "uniform difference")
    for base in range(size):
        values = [sum((-1)**((base & law[x][x^h]).bit_count()) for x in range(size))
                  for h in range(size)]
        lifts = [sum((-1)**((w&h).bit_count())*values[h] for h in range(size))
                 for w in range(size)]
        verify(sum(t*t for t in lifts)==size*sum(t*t for t in values)<=size**4,
               "fibre Parseval")
    print("PASS terminal Bessel and covering margins, fibre Parseval on 8 by 8 grid")

def check_old():
    for p in (2,3,5,7):
        A=4*3*5*7
        modulus=p**5
        root=next(t for t in range(modulus) if (t*t+A*A-1)%modulus==0)
        vals = sorted(sig(Fraction(1+eps*root,A),p,1)[0] for eps in (-1,1))
        verify(vals==[-1,1], "stride one")
    for b in (1,2,8,64):
        verify(Fraction(3,5)**(2*b+30) < Fraction(1,2**(b+15)),
               "convolution margin")
    verify(Fraction(1,72)-Fraction(1,4096)-Fraction(4,2**16)-Fraction(1,2**15)
           > Fraction(1,100), "agreement margin")
    # A model of the exact conditional responses on an elementary 2-group.
    size=16
    rows=[[10 if ((x & (j%15+1)).bit_count()%2==0) else (-1)**((3*x+j)%3)
           for x in range(size)] for j in range(12)]
    def walsh(a):
        return [sum((-1)**((x & h).bit_count())*a[x] for x in range(size))
                for h in range(size)]
    for row in rows:
        verify(max(map(abs,walsh(row)[1:]))<=6*size, "nonconstant multiplier")
    coords = rows[0]
    for row in rows[1:]:
        coords = [sum(coords[i]*row[x^i] for i in range(size)) for x in range(size)]
    par = prod(sum(row) for row in rows)
    for y in coords:
        verify(Fraction(abs(size*y-par),(size*10)**len(rows)) <=
               Fraction(3,5)**(len(rows)-2), "conditional convolution")
    # A common deterministic encoded sign violates the per-factor bound.
    sign=[(-1)**(x%2) for x in range(size)]
    verify(max(map(abs,walsh(sign)[1:]))==size, "sign negative control")
    print("PASS simultaneous stride, conditional convolution, sign negative control")

def check_order():
    for n in [16,32,64,128]:
        for p in [2,3,5,7,11,13,17,19]:
            for j in range(1,4):
                verify(sum((x*x+d2)%(p**j)==0 for x in range(p**j))<=4,
                       "quadratic root multiplicity")
        logn=n.bit_length()-1
        verify(16*n**128*logn+4*n*(3+256*logn) < 256*n**128*logn,
               "split prime size inequality")
    for b,K in [(1,1),(4,3),(16,20)]:
        j=64*(b+K+20)
        verify(2**(5*K+2*b+40)*51**j<100**j, "multiplicative mixing union bound")
    # O/pO has basis 1, rho1, rho2, rho1*rho2. Test the two opposite poles.
    p=next(q for q in [31,37,41,43,47,53,59,61,67,71,73,79]
           if d1*d2%q and any((a*a+d2)%q==0 for a in range(q)))
    a=next(a for a in range(1,p*p) if (a*a+d2)%p==0 and (a*a+d2)%(p*p))
    num=(a,0,1,0)
    u=mul(num,num)
    v=mul(bar(num),bar(num))
    verify(all(z%p==0 for z in mul(u,v)), "opposite poles multiply to zero")
    verify(gcd((u[0]+v[0])%p,p)==1 and all((x+y)%p==0 for x,y in zip(u[1:],v[1:])),
           "sum of pole images spans full ring")
    # Random subproducts on F_5^x x F_7^x. Powers of 2 and 3 give exponent
    # coordinates mod 4 and 6. A missing component marks a nonunit and the
    # entire corresponding bit is removed from that test.
    table=[(1,2),(2,1),(None,1),(3,None),(1,3),(2,5)]
    for chosen in [(0,),(1,),(0,1)]:
        moduli=[(4,6)[k] for k in chosen]
        admissible=[row for row in table if all(row[k] is not None for k in chosen)]
        dist={}
        for choice in product([0,1],repeat=len(admissible)):
            out=tuple(sum(v[k]*bit for v,bit in zip(admissible,choice))%m
                      for k,m in zip(chosen,moduli))
            dist[out]=dist.get(out,0)+1
        size=prod(moduli)
        mass=2**len(admissible)
        tv=Fraction(sum(abs(size*dist.get(g,0)-mass)
                        for g in product(*(range(m) for m in moduli))),2*size*mass)
        energy=Fraction(size*sum(a*a for a in dist.values()),mass*mass)-1
        verify(4*tv*tv<=energy, "density Parseval conversion")
    print("PASS split prime, two pole ideals, independent subproducts and conductor margins")

def check_canonical():
    # X = (1/(2q)) Z / T Z, sigma(x) = 2x mod 8, tau(x) = qx mod q.
    q,T=11,8
    size=2*q*T
    def index(k,i,j):
        return (k+(size//8)*i*pow(q,-1,8)+(size//q)*j*pow(2,-1,q))%size
    reps=[(k,i,j) for k in range(-T//2,T//2) for i in range(8) for j in range(q)]
    canonical=[(k,i,j) for k,i,j in reps if 2*i%8==0]
    verify(len(canonical)==size and {index(*t) for t in canonical}==set(range(size)),
           "canonical representations")
    verify(all(index(*t)%T==t[0]%T for t in canonical), "ordinary restriction")
    verify(len(reps)>size and len({index(*t) for t in reps})==size,
           "redundant unrestricted eta control")
    print("PASS canonical eta restriction, all 176 characters, unrestricted negative control")

if __name__=="__main__":
    print("Python",sys.version.split()[0])
    check_cube()
    check_constants()
    check_subgroups()
    check_lift()
    check_conics()
    check_last_characters()
    check_old()
    check_order()
    check_canonical()
