"""Integer and rational controls on the lower-cutoff estimates. Python 3.8+."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, factorial

checks = Counter()


def verify(group, ok):
    if not ok:
        raise ArithmeticError(group, checks[group])
    checks[group] += 1


def exp_lower(x, n):
    return sum((x**j/factorial(j) for j in range(n+1)), F(0))


def bounds():
    lo, hi = F('3.14159'), F('3.14160')
    em, ep = F('2.71828'), F('2.71829')
    k, goal = F('.65'), F('.62')
    # Gamma factors in pairs.
    def g(ok):
        verify("paired gamma", ok)
    g(1-F('.2')**2/3 > F('.98'))
    g(2+F('3.92')*F('.6') >= 4)
    g(2*(F('1.57')-F('.6'))*(F('1.57')+F('.576')) > 4)
    g(1-2*k*k > 0)
    g(hi*(k*k+F(1,9))**2 < 4*k*k*goal**2*(1+F(4,9)))
    a = F('.571')
    g(hi/2-1 < a and F('3.14')*(1-a*a/2)*(F(1,2)-a*a/24) > F(5,4))
    g(5*(lo-2)/8 > F('.7'))
    g(2+F(5,4)*(-lo+hi/6) < 0)
    g(F(35,24)*(lo-2) > F('1.66'))
    g(F(5,24)*exp_lower(F('1.66'),4) > 1)
    g(1+F(4,5)*(F(2,3)+F(2,81)) > F('1.55'))
    g(F('1.55')*k > 1)
    g(hi/2*(k*k+F(1,9))**2 < (k*goal*exp_lower(F(31,60),6))**2)
    g(F('.75')**2 < 1-k*k < F('.76')**2)
    g(hi/2*k**4 < 4*k*k*goal**2)
    g(hi/2*F('3.52')**2 < (2*k*goal*exp_lower(F('1.75'),6))**2)

    # Endpoint T >= 2^37, each wave scale t >= 2^36.
    def b(ok):
        verify("arithmetic bounds", ok)
    h = 24
    b((F(1,2)+F(1,h))*F(3,2)*(1+F(1,h)) < 1)
    b(em > F('2.7') and F('1.075')*ep < lo)
    b(F('2.6') < 16*(k*k-F('.25')))
    b(F('.64')*16*2 == F('20.48'))
    b(2+F('3.6')/h+F(23,h*h) < F('2.2'))
    b(2+F(35,h) < F('3.5'))
    v = F(1,3)
    partial = sum(2*v**(2*j+1)/(2*j+1) for j in range(3))
    b(F('.693') < partial <= partial+2*v**7/(7*(1-v**2)) < F('.694'))
    b(36*F('.693') > F('24.9') and 37*F('.693') > 25)
    vmax, m2, m1 = F('1.18'), F('.00189'), F('.000076')
    b((37*F('.694'))**8 < vmax**2*2**37)
    b(vmax/25**2 < m2 and vmax/25**3 < m1)
    b(350000**2 < 2**37)
    b(F('.32')+F('3.5')*F('2.7')/350000+F('2.2')*m1 < F('.321'))
    b(F('20.48')*m1 < F('.0016'))
    for P2, p, out in [(7*(vmax/25)**2, '.125', '.0418'),
                       (F('.3')*vmax, '.60', '.195'),
                       (F('2.7')*vmax, '1.79', '.58')]:
        b(P2 <= F(p)**2)
        b(F('.321')*F(p)+F('.0016') < F(out))
    b(F('20.48')/2**18+6*2*m2/350000 < F('.001'))
    b(1/em**2 < F('.14'))
    b(F('1.001')*(F(1,2)+F('.14')/25) < F('.507'))
    b(F(1,16*25)+1 <= F('1.005'))
    b(F('1.005')**2+F(1,25**2) < F('1.02'))
    b(4*F('1.005')*F('1.02')**2*vmax*m1 < 1)
    b(4*F('1.005')*F('1.02') < F('4.2'))
    b(2*hi < F('6.284'))
    b((2*F('6.284'))**2 < 3*F('2.7')**4)
    b(F('2.7')**2 < 8)
    b(F('.3') > 150*m2 and 150**3 * 25**2 > 200**4)
    b(F('.4')+F('.195') < F('.60') and F('.01')+F('.58') < F('.60'))
    b(F('1.02') < (F('2.02')/2)**4)
    b(F('1.02')+4*hi*F('1.005')*F('2.02')/5 < 7)
    b(7*m2 < F('2.7') and F('1.02')*m2 < 1)
    b(7*m2/350000 < F(1,2))
    b(F('.0418')+2*m1 < F('.042') and F('4.5')*F('.042') < F('.60'))
    total = F('.60')*F('.507') + F('2.5')*F('.042')**3*F('4.2')
    b(total < F('.305'))
    b(2*F('.99')*lo*(1-hi**2/600) > 6 and 1-hi**2/24 > F(1,2))
    b(2*F('.99')*lo*F('.1')/2 > F(1,4))
    b(F('1.02')/864+64*F('1.02')*m1**2 < F('.0012'))
    b(F('2.52')/ep**2-F('.0012') > F('.3398'))
    b(F('1.415')**2>2 and 3*F('.507')*F('1.415')*(1+F('.7')/25)*m2 < F('.0043'))
    b(F('.3398')-F('.305')-F('.0043') > F('.03'))
    b(F('.03')*7*em**2 > 4*F('.7')**3)
    b(F('.3398')-F('.305')-F('.0043') == F('.0305'))
    b(F('.0305')*6*em**2 > 4*F('.694')**3)
    verify("coarse count insufficient", F('.03')*6*ep**2 < 4*F('.694')**3)
    # Negative controls. The envelope cannot hold on a single gamma factor.
    verify("unpaired failure", F('1.01')**2*99 >= 100 and
           lo*(k*k+1)**2 > (2*k*goal*ep/F('.99'))**2)
    verify("two energy budgets too large", total+F('4.5')*F('.042')*F('.507') > F('.3398'))


@lru_cache(None)
def divisors(n):
    return [d for d in range(1,n+1) if not n%d]


@lru_cache(None)
def mu(n):
    if n==1:
        return 1
    return -sum(mu(d) for d in divisors(n)[:-1])


def remainder(a,b):
    a = list(a)
    for j in range(len(a)-len(b),-1,-1):
        top = a[j+len(b)-1]
        for i,c in enumerate(b):
            a[j+i] -= top*c
    return a[:len(b)-1]


@lru_cache(None)
def cyclotomic(n):
    a = [-1]+[0]*(n-1)+[1]
    for d in divisors(n)[:-1]:
        b = cyclotomic(d)
        q = [0]*(len(a)-len(b)+1)
        for j in reversed(range(len(q))):
            q[j] = a[j+len(b)-1]
            for i,c in enumerate(b):
                a[j+i] -= q[j]*c
        if any(a):
            raise ValueError("polynomial division")
        a = q
    return a


@lru_cache(None)
def units(q):
    return [u for u in range(q) if gcd(u,q)==1]


def characters(q):
    # Extend one subgroup generator at a time, retaining all possible roots.
    U = units(q)
    h = len(U)
    res = [{1%q:0}]
    for x in U:
        if x in res[0]:
            continue
        powers = [1%q]
        y = x
        while y not in res[0]:
            powers.append(y)
            y = (y*x)%q
        res = [{(u*v)%q:(a+j*t)%h
                for u,a in f.items() for j,v in enumerate(powers)}
               for f in res for t in range(h) if t*len(powers)%h==f[y]]
    if len(res)!=h or len({tuple(f[u] for u in U) for f in res})!=h:
        raise ArithmeticError("character enumeration")
    return res


def primitive(q,f):
    for d in divisors(q):
        table = {u%d:a for u,a in f.items()}
        if all(a==table[u%d] for u,a in f.items()):
            return d,table
    raise ValueError("no descent")


def character_checks():
    for q in range(1,129):
        U = units(q)
        h = len(U)
        fs = characters(q)
        induced = [primitive(q,f) for f in fs]
        r = {u:sum(d*mu(q//d) for d in divisors(gcd(q,u-1))) for u in U}
        for f,(d,_) in zip(fs,induced):
            # |G|^2=sum_h conjugate(psi(h)) c_q(h-1).
            poly = [0]*h
            for u in U:
                poly[-f[u]%h] += r[u]
            red = remainder(poly,cyclotomic(h))
            verify("Gauss squares", not any(red[1:]) and 0<=red[0]<=q)
            if d==1:
                verify("principal squares",red[0]==mu(q)**2)
        for p in range(2,132):
            if len(divisors(p))!=2:
                continue
            m = q
            while not m%p:
                m //= p
            for j in range(1,5):
                exponents = Counter(a[pow(p,j,d)] for d,a in induced if d%p)
                order = next(i for i in range(1,h+1) if pow(p,i*j,m)==1%m)
                expected = {h*i//order:len(units(m))//order for i in range(order)}
                verify("Euler averages",exponents==expected)
    # The primitive characters of a single modulus need not have positive sum.
    q = 3
    vals = [a[2] for d,a in map(lambda f:primitive(q,f),characters(q)) if d==q]
    verify("primitive subset negative", vals==[1])


def lattice_checks():
    for m in (3,11,79,331):
        for d in range(1,49):
            for p in range(d+1):
                # T=m/2, B=1571m/500; all coordinates scaled by 500d.
                def vector(k,a):
                    return (500*d*k,1571*m*(p*k-a*d))
                def dot(v,w):
                    return v[0]*w[0]+v[1]*w[1]
                def nearest(j,n):
                    return (2*j+n)//(2*n)
                vs = []
                for k in range(1,1571*m//500+1):
                    a = nearest(p*k,d)
                    v = vector(k,a)
                    vs.append((dot(v,v),v,k,a))
                size,v,k,a = min(vs)
                j = -pow(a,-1,k)%k
                w = vector(j,(1+a*j)//k)
                c = nearest(dot(v,w),size)
                w = (w[0]-c*v[0],w[1]-c*v[1])
                verify("rational lattice",gcd(k,a)==1 and abs(2*dot(v,w))<=size
                       and size<=dot(w,w) and size*200<=729*m*(500*d)**2)
    # Lower rational bound for 2pi. At alpha=2/(2k+1), use the basis
    # (k,-s),(k+1,s) to rule out 2.69 sqrt(T) even with arbitrary integer pairs.
    t = F(367556000001,2)
    k = 10**6
    s = F('6.28318')*t/(2*k+1)
    A,B,D = k*k+s*s,(k+1)**2+s*s,k*(k+1)-s*s
    verify("lattice 2.69 fails", 2*abs(D)<=A<=B and A>F('2.69')**2*t)


if __name__=='__main__':
    bounds()
    character_checks()
    lattice_checks()
    for label,n in checks.items():
        print(label,n)
