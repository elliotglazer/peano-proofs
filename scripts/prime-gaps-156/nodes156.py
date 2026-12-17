"""Enclose Legendre nodes and the integrals of their Lagrange polynomials.

The default rational check needs only the Python standard library.
--flint generates the raw input balls again using python-flint, before
any affine change of coordinates. The bounds proof is independent of
the algorithm used to produce those balls.
"""
import argparse
from fractions import Fraction as Q
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

DATA=Path(__file__).resolve().parents[2]/"research"/"prime-gaps-156"/"data"
RULES=((112,16),(144,18),(144,24),(160,20),(160,24),
       (184,14),(184,25),(184,28),(184,32))


def fresh():
    from flint import ctx,arb
    def parts(z):
        assert z.is_finite()
        return [int(a) for t in (z.mid(),z.rad()) for a in t.man_exp()]
    for prec,n in RULES:
        ctx.prec=prec
        for k in range(n):
            x,w=arb.legendre_p_root(n,k,weight=True)
            yield (prec,n,k,*parts(x),*parts(w))


def ball(m,e,r,f):
    assert r>=0 and -1024<=e<=128 and -1024<=f<=128
    x=m*Q(2)**e
    y=r*Q(2)**f
    return x-y,x+y


def horner(poly,x):
    """Rational interval Horner evaluation."""
    a=b=0
    for c in reversed(poly):
        ends=[u*v for u in (a,b) for v in x]
        a,b=c+min(ends),c+max(ends)
    return a,b


def sign(poly,x):
    """Sign after clearing the denominator to the polynomial degree."""
    a,b=x.numerator,x.denominator
    v=0
    scale=1
    for c in reversed(poly):
        v=v*a+c*scale
        scale*=b
    return (v>0)-(v<0)


def legendre(n):
    # 2^n P_n, from n differentiations of (x^2-1)^n.
    p=[0]*(n+1)
    for k in range(n//2+1):
        p[n-2*k]=(-1)**k*comb(n,k)*comb(2*n-2*k,n)
    def moment(j):
        return Q(2,j+1) if j%2==0 else Q(0)
    for d in range(n):
        assert sum(c*moment(i+d) for i,c in enumerate(p))==0
    # Integral over [-1,1] in t of (p(t)-p(x))/(t-x).
    j=[sum(p[h]*moment(h-1-i) for h in range(i+1,n+1)) for i in range(n)]
    dp=[i*v for i,v in enumerate(p) if i]
    return p,j,dp


def weight(p,j,dp,x,w):
    a,b=x
    l=sign(p,a)
    r=sign(p,b)
    assert -1<a<=b<1 and (l*r<0 or (a==b and l==r==0))
    for _ in range(96):
        if a==b:
            break
        t=(a+b)/2
        k=sign(p,t)
        if k==0:
            a=b=t
        elif k==l:
            a=t
        else:
            b=t
    numerator=horner(j,(a,b))
    denominator=horner(dp,(a,b))
    assert denominator[0]*denominator[1]>0
    quotients=[u/v for u in numerator for v in denominator]
    assert 0<w[0]<=min(quotients)<=max(quotients)<=w[1]
    return w[0]/2


def analytic():
    """The constants in the unmarked panels, including interpolation."""
    def exp(x):
        assert 0<=x<80 and isinstance(x,Q)
        s=t=Q(1)
        for i in range(1,181):
            t=t*x/i
            s+=t
        return s,s+t*x/(181-x)
    Y=Q(".2866")
    rho=Q(".14825")
    r=Q(".001")
    assert rho*4000==593 and Y*4000==Q("1146.4")
    cuts=set(Y*j/3477 for j in range(3478))
    knots=[Q(599995+21581*j,10**7) for j in range(106)]
    cuts.update(knots)
    cuts.update(t-rho for t in knots if t>rho)
    cuts=sorted(cuts)
    assert len(cuts)==3648 and cuts[0]==0 and cuts[-1]==Y
    eta=max(b-a for a,b in zip(cuts,cuts[1:]))/(2*r)
    assert eta<Q(".0415")
    assert Q("23.681")*exp(Q("12.951")*r/2)[1]/(1-164*r/Y)<60
    t=Q(11,9)
    assert (3*t*t+1)/2<7 and (5*t**3+3*t)/2<7
    assert r/(rho-r)<Q(".007") and (Q(".28675")+r)/rho<exp(Q(".67"))[0]
    assert exp((84+Q(44,7)*2000)*r)[1]<400000
    assert 2*Y*60**2*49*2*400000*Q(8,7)*Q(1,8)**48<Q("1e-29")
    assert 60*7*2*Q(8,7)*Q(1,8)**31<Q("1e-24")
    assert (Y+4*r)*20*60*7*2*Q("1.4")<10**4
    assert 4095*Q("1.08")**34*exp(64*(Y+r)+Q(88,7))[1]/Q("1.024")<10**22
    assert Q("1.01e-21")**2<Q(".0108")*Q("1e-20")**2
    A=169*68*10**8
    gauss=2*A*10**22*eta**36/(1-eta)
    interpolation=Q("1.01e-21")*6*A*eta**18/(1-eta)
    assert gauss+interpolation<Q("1e-15")
    print("Unmarked panels",len(cuts)-1,"nodes",18*(len(cuts)-1),
          "final error per unit length below 1e-15")


def verify(rows):
    k0=0
    for precision,n in RULES:
        p,j,dp=legendre(n)
        lower=Q(2)
        previous=Q(1)
        for i in range(n):
            row=rows[k0]
            assert len(row)==11 and row[:3]==(precision,n,i)
            x=ball(*row[3:7])
            w=ball(*row[7:])
            assert x[1]<previous
            previous=x[0]
            lower=min(lower,weight(p,j,dp,x,w))
            k0+=1
        if n==18:
            assert lower>Q(".0108")
        print("Gauss",precision,n,"min normalized weight lower (1e-12)",lower*10**12//1)
    assert k0==len(rows)
    # A raw point replaced by its image on [0,1] cannot pass as the
    # original interval for the first positive root.
    row=rows[0]
    x=ball(*row[3:7])
    w=ball(*row[7:])
    p,j,dp=legendre(row[1])
    wrong=[(tuple((v+1)/2 for v in x),w),(x,tuple(v/2 for v in w))]
    for pair in wrong:
        try:
            weight(p,j,dp,*pair)
        except AssertionError:
            continue
        raise AssertionError("affine mixup accepted")
    print("Gauss nodes and weights",len(rows),"two affine mixups rejected")
    analytic()


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--flint",action="store_true")
    parser.add_argument("--save",type=Path,help="new TSV file for --flint")
    args=parser.parse_args()
    if args.flint:
        rows=list(fresh())
    else:
        assert args.save is None
        rows=[tuple(map(int,line.split())) for line in (DATA/"gauss.tsv").read_text().splitlines()]
    verify(rows)
    if args.save is not None:
        with args.save.open("xb") as out:
            for row in rows:
                out.write(("\t".join(map(str,row))+"\n").encode("ascii"))
