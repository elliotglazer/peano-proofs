"""Rational local quadrature checks and a direct moment test of all phase data.

The optional --root path points to the verify156 directory of a completed
run. It uses python-flint for the elementary complex exponentials, and
compares the original binary table with integrals of monomials.
"""
import argparse
from fractions import Fraction as Q
import json
from math import comb,factorial
from pathlib import Path
import struct
from zipfile import ZipFile

import check156 as c
import nodes156 as g
from coefficients156 import TAGS,TOPS
from masks156 import exp_hi

if not __debug__:
    raise RuntimeError("Run without -O")

U=Q(1,2**53)
RD=c.rounded_binary64


def gamma(n):
    return n*U/(1-n*U)


def rules(z):
    for n in (24,28):
        rows=z.read("verify156/probes/cert34/gl%d.txt"%n).decode("ascii").splitlines()
        quadrature(n,[list(map(RD,s.split())) for s in rows])


def quadrature(n,rows):
    p=g.legendre(n)
    assert len(rows)==n
    previous=1
    for a,b,w,e in rows:
        assert abs(b)<=U*abs(a) and abs(e)<=U*w
        def box(x):
            return tuple(x+j*Q("1e-30") for j in (-1,1))
        y=box(a+b)
        assert y[1]<previous and max(map(abs,y))<Q(".997")
        previous=y[0]
        g.weight(*p,y,box(w+e))
    assert RD("1e-30")>=Q("1e-30")
    print("Double-double Gauss roots and weights",n,"passed")


def elementary():
    def s(q,n):
        return sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    pi=RD("3.141592653589793")+RD("1.2246467991473532e-16")
    assert pi-RD("5e-32")<16*s(5,64)-4*s(239,65)
    assert 16*s(5,65)-4*s(239,64)<pi+RD("5e-32")
    assert exp_hi(Q(1,2))/(2**28*factorial(28))<RD("2e-37")
    assert 2*Q(".34")**75/(75*(1-Q(".34")**2))<RD("5e-36")
    assert 24*U**2<RD("2e-30") and (1+2*U)**2*(1+gamma(20))<RD("1.00000000000002")
    assert (1+gamma(6010))*(1+Q("6e-15"))<RD("1.000000000002")
    assert 512*(Q("1e-23")*(1+Q("6e-21"))+Q("1e-28"))<Q("6e-21")
    assert gamma(42)+Q("6e-21")<Q("4.7e-15")
    assert 2*(gamma(28)+Q("3.3e-16"))**2<Q("5.5e-15")**2
    assert gamma(400)+28*Q("5.5e-15")<Q("2e-13")
    assert 2*gamma(24)<Q("6e-15") and gamma(180)<Q("2.1e-14")
    assert (1+gamma(2000))<Q("1.000000000001")


def ellipses():
    def shape(S,l):
        return l*(S+1/S-2)/4,l*(S-1/S)/4
    def err(B,S,n):
        return 4*B/S**n/(1-1/S)
    P=Q(355,113)
    rho=Q(".14825")
    s=Q("4.8")
    for t,h in ((".002",".001505"),(".003",".00226"),(".00501",".00377")):
        a,b=shape(s,Q(t))
        assert a<Q(h) and b<Q(".00576")
    a,b=shape(Q(8),Q(".001"))
    assert a<Q(".001532") and b<Q(".001969")
    for e,m,n in ((".001505",190,9),(".001532",210,9),(".000766",45,6)):
        u=Q(e)
        assert 24/(1-164*u/c.Y)<m
        t=(Q(".01")+u)/(Q(".01")-u)
        assert (5*t**3+3*t)/2<n
    assert 1/(1-164*Q(".000766")/c.Y)<2 and 1/(1-164*Q(".001532")/c.Y)<9
    assert exp_hi(47*Q(".001505")+511*P*Q(".00576"))<12000
    assert exp_hi(47*Q(".000766")+511*P*Q(".000985"))<6
    assert Q(".144")/rho*(1+Q(".04"))>1 and Q(".301")/rho<1+1+Q(".5")
    assert Q(".006")/Q(".144")<Q(".05") and (Q("1.04")**2+Q(".05")**2)<Q("1.1")**2
    x=Q(".301")
    assert x*Q("1.1")+Q(".16")<Q(".71")
    assert x*x*Q("1.1")+2*x*Q(".16")+(x*x+rho*rho)/2<Q(".31")
    assert 3*190**2*81*12000<2*10**11
    assert 2*24**2*(c.Y/164+Q(".018")**2*rho)<Q("2.2")
    assert 3*Q(".15")*6*6*9*2*9*Q("2.2")/rho<40000
    assert Q(".0015")*45**2*6**2<110
    et=Q(".294")*err(2*10**11,s,48)
    eq=err(10**5,Q(8),28)
    assert Q(".592")*(eq+et)+2*et<Q("2e-20")
    # In a fixed q cell the moving endpoints have slopes -1/2.
    # For actual quadrature nodes the distance to every cell edge is >1.5e-6.
    assert Q(".001")*(1-Q(".997"))/2==Q("1.5e-6")
    assert Q("7.5e-7")/60*Q(".0015")>Q("1e-11")
    print("Analytic L1 ceiling at 1e-24",-(-(Q(".592")*(eq+et)+2*et)*10**24//1))


def labels():
    # Numbers in units of .00025. Use exact affine endpoints on each cell.
    top=[4*x for x in TOPS]
    atoms=[top[j]-top[i] for i,j in TAGS]
    ends=top+[top[j]+top[i] for i,j in TAGS]
    assert 593==Q(".14825")*4000 and 1173==Q(".29325")*4000
    assert len(atoms)==28 and sum(v==0 for v in atoms)==7
    assert sum(v//4 for v in ends)==4500 and max(ends)==296*4
    for cell in range(296):
        moving=set()
        for a in top:
            if a>4*cell:
                moving.add(a)
        for i,j in TAGS:
            A,B=top[j],top[i]
            for u in (A-B,A+B):
                if u>4*cell:
                    moving.add(u)
        # Each endpoint is r/2-q/2 or fixed. The starts at height zero
        # and their translates are included separately.
        for p in moving:
            assert 2<=p//2<=592 and p%4==0
            for offset in (0,593):
                for fixed in (0,8,20,44,593,1173):
                    q=p+2*(offset-fixed)
                    assert not 4*cell<q<4*(cell+1)
    print("296 cells, 4500 positive-half densities, 28 atoms, 7 at zero")


def phases(root):
    """Re-evaluate p_k integrals via I_j = (j I_{j-1}-exp(-z))/z."""
    from flint import acb,arb,ctx
    ctx.prec=384
    ctx.threads=1
    buf=(root/"probes/cert34/phases.dat").read_bytes()
    h=json.loads((c.DATA/"receipt.json").read_bytes())["generated_sha256"]
    assert c.sha(buf)==h["probes/cert34/phases.dat"] and len(buf)==25600*16
    def get(i):
        a,b=struct.unpack_from("<2d",buf,16*i)
        return acb(arb(a),arb(b))
    r=arb("1.5e-16")
    c0=acb(0,arb.pi()*2)/768
    for i in range(768):
        assert abs(get(i)-(-c0*i).exp())<r
    polys=[[(-1)**(k-j)*comb(k,j)*comb(k+j,j) for j in range(k+1)] for k in range(16)]
    for m in range(1536):
        if m==0:
            I=[acb(1)/j for j in range(1,17)]
        else:
            z=c0*m
            w=(-z).exp()
            I=[(1-w)/z]
            for j in range(1,16):
                I.append((j*I[-1]-w)/z)
        for k,p in enumerate(polys):
            v=sum(t*I[j] for j,t in enumerate(p))
            assert abs(v-get(768+16*m+k))<r/arb(2*k+1).sqrt()
    for k,p in enumerate(polys):
        for j in range(16):
            val=get(768+16*1536+k*16+j)
            x=sum(t*comb(l,j) for l,t in enumerate(p) if l>=j)*factorial(j)
            if j>k:
                assert x==0 and val==0
            else:
                assert x*factorial(k-j)*factorial(j)==factorial(k+j)
                u=x/(c0*1536)**(j+1)
                assert abs(u-val)<r*abs(u)
    print("Checked 768 phases, 24576 Fourier moments and 256 endpoint factors")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--root",type=Path)
    a=p.parse_args()
    assert c.sha(a.archive.read_bytes())==c.ARCHIVE
    with ZipFile(a.archive) as z:
        rules(z)
    elementary()
    ellipses()
    labels()
    if a.root:
        phases(a.root)


if __name__=="__main__":
    main()
