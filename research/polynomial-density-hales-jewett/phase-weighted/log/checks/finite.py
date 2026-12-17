"""R39 finite diagnostics for Fourier, rounding and size transfers. No floating point."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def walsh(x, a):
    return 1 - 2 * (bin(x & a).count("1") % 2)


def lists():
    n = 8
    masks = range(n)
    chars = [[walsh(x, a) for x in masks] for a in masks]
    tested = 0
    for f in product((-1, 1), repeat=n):
        h = [sum(s * t for s, t in zip(f, row)) for row in chars]
        assert sum(a*a for a in h) == n*n
        for active in range(1, 1 << n):
            inds = [a for a in masks if active >> a & 1]
            p = sum(h[a] ** 2 for a in inds)
            g = [sum(h[a]*chars[a][x] for a in inds) for x in masks]
            assert sum(t*t for t in g) == n*p
            assert sum(t*s for t, s in zip(g, f)) == p
            clip = [max(-n,min(n,2*t)) for t in g]
            assert sum(t*s for t,s in zip(clip, f)) >= p
            tested += 1
    print("PL-C1 projection lists", tested)
    # Actual sine rounding parameter on a 15-bit character family.
    d = 15
    rows = [(2**d-1, 1), (0b11111111111111,-11), (0b1111111111111,17)]
    m = min(j for j in range(20) if 4**j >= len(rows))+11
    assert m == 12
    modulus = 2**m
    failures = 0
    for x in range(2**d):
        full = sum(h*walsh(x,a) for a,h in rows)
        tr = 0
        for a,h in rows:
            k = bin(x & a).count("1")
            tr += h * sum((-2)**j * comb(k,j) for j in range(min(k,m)+1))
        assert (full-tr) % modulus == 0
        failures += ((full-tr) % (modulus-1) != 0)
    assert failures
    print("PL-C1 parity truncation", 2**d, "words, bad denominator failures", failures)


# Gaussian rational pairs.
def times(x,y):
    a,b=x
    c,d=y
    return a*c-b*d, a*d+b*c


def conjugate(x):
    return x[0],-x[1]


def norm(x):
    return x[0]**2+x[1]**2


def div(x,y):
    a,b=times(x,conjugate(y))
    return Q(a,norm(y)),Q(b,norm(y))


def mean(xs):
    return tuple(Q(sum(x),len(x)) for x in zip(*xs))


def mul(xs):
    out=(1,0)
    for x in xs:
        out=times(out,x)
    return out


def delta(x,y):
    return x[0]-y[0],x[1]-y[1]


def sign(x):
    return (-1 if x < 0 else 1),0


def round_test():
    n=4
    edges=list(combinations(range(n),2))
    words=list(product((0,1),repeat=n))
    def run(negative, den):
        base=div((den,1),(den,-1)) if den else (1,0)
        z={e:times(base,(-1,0)) if e in negative else base for e in edges}
        d={e:1-z[e][0]**2 for e in edges}
        sig={e:sign(z[e][0]) for e in edges}
        w={e:times(sig[e],z[e]) for e in edges}
        rho={e:div((3+x,y),(3+x,-y)) for e,(x,y) in w.items()}
        for e in edges:
            u=w[e]
            a=times(conjugate(rho[e]),(Q(1+u[0],2),Q(u[1],2)))
            assert delta((1,0),a)==div((1-u[0],0),(3+u[0],u[1]))
        f=[]
        g=[]
        v=[]
        for x in words:
            on=[(i,j) for i,j in edges if x[i]*x[j]]
            f.append(mul(z[e] for e in on))
            g.append(mul([w[e] for e in on]+
                    [conjugate(rho[i,j]) for i,j in edges for _ in range(x[i]+x[j])]))
            v.append(div(f[-1],g[-1]))
        e=Q(sum(norm(delta(times(t,t),(1,0))) for t in f),len(f))
        assert e<=Q(1,4096)
        assert sum(d.values()) <= 33*e
        assert 1-norm(mean(g)) <=5*e
        assert 1-norm(mean([times(t,t) for t in v])) <=30*e
        assert sum(Q(1-abs(z[e][0]),2) for e in edges)<=17*e
        return e, norm(mean(f))
    for d in (10000, 25000, 50000, 100000):
        e, m2=run({(0,1)},d)
        assert m2>Q(1,9) and e>0
    e,m2=run({(0,1),(2,3)},0)
    # Two independent negative edges have nonsingular alternating matrix.
    assert e==0 and m2==Q(1,16)
    print("PL-C2 four near-real tests, rank-four counterexample at bias 1/4")
    # Bernoulli size coupling and deterministic constants.
    for t in (1,2,4,9,16,27,64):
        p=[sum(Q(comb(l,h),2**l) for l in range(2*t,4*t+1))/(2*t+1)
           for h in range(4*t+1)]
        assert sum(p)==1 and max(p)<=Q(2,2*t+1)
        tv=sum(abs(u-(Q(1,t+1) if t<=h<=2*t else 0)) for h,u in enumerate(p))/2
        assert t*tv**3<=125
    avg=4*(Q(320,2**29)+Q(104448,2**37)+Q(5,2**24))
    assert avg<Q(1,2**17)
    assert Q(26,4096)<Q(1,144)
    assert (Q(49,100)-Q(1,3))*Q(3,2)-Q(1,32)>Q(1,8)
    print("PL-C2 seven coupling checks, squared-error bound",avg)


def chord():
    zs=[(Q(3,5),Q(1,5)), (0,0), (Q(-2,3),Q(-1,3))]
    def law(z):
        x,y=z
        s=Q(2*(1-x),norm(delta(z,(1,0))))
        v=(1+s*(x-1),s*y)
        assert norm(v)==1
        return [((1,0),1-1/s),(v,1/s)]
    test=0
    for bits in product((1,-1),repeat=len(zs)):
        target=prod(Q(1+x*b,2) for (x,_),b in zip(zs,bits))
        total=0
        for atom in product(*(law(z) for z in zs)):
            total+=prod(w*Q(1+x*b,2) for ((x,_),w),b in zip(atom,bits))
        assert total==target
        test+=1
    print("PL-C3 joint chord-law checks",test)


def sizes():
    rows=0
    for k,L,t in ((8,2,1),(12,3,1),(16,2,2)):
        u=k**3
        N=k*u
        A=L*t
        assert 4*A<=k
        masses=[]
        restricted=[]
        for h in range(k+1):
            weights=[comb(s,h)*comb(N-s,k-h) for s in range(N+1)]
            assert sum(weights)==comb(N+1,k+1)
            a=Q(sum(weights[A*u:2*A*u]),A*u*comb(N,k))
            assert a<=Q(1,A)
            masses.append(a)
            indep=Q(comb(k,h)*sum(s**h*(N-s)**(k-h) for s in range(A*u,2*A*u)),A*u*N**k)
            restricted.append(indep)
            rows+=1
        assert sum(masses)==sum(restricted)==1
        base_l1=sum(abs(a-b) for a,b in zip(masses,restricted))
        assert base_l1<=Q(k*(k-1),N)
        error=sum(abs(L*restricted[h]-(Q(1,t+1) if A<=h<=2*A else 0))
                  for h in range(0,k+1,L))
        leak=sum(u for h,u in enumerate(masses) if h<A or h>2*A)
        assert error <= Q(2,t)+2*L*leak+L*base_l1
    # Conditioned even cardinalities can bias a product missed at p=1/2.
    ordinary=sum((-1)**j*comb(10,j) for j in range(11))
    twisted=sum(comb(10,j) for j in range(11))
    assert ordinary==0 and twisted==1024
    print("PL-C4 Vandermonde rows",rows,"ordinary zero vs unit after twist")


if __name__=="__main__":
    lists()
    round_test()
    chord()
    sizes()
