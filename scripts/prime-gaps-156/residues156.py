"""Independent complete check of the residue table via Bernoulli polynomials.

With --root the only extra input is sums1536.bin under the original layout.
The generator in the source archive uses a different formal power series.
"""
import argparse
from fractions import Fraction as Q
import json
from math import comb,factorial,lcm
from pathlib import Path
import struct

import check156 as c
from coefficients156 import inputs
from sites156 import U,gamma

if not __debug__:
    raise RuntimeError("Run without -O")

N,M,J,V=768,1536,48,105
D=10000*N


def polynomials():
    # c_{k,r} are the monomial coefficients, highest first, at common scale.
    b=[Q(1)]
    for k in range(1,J+1):
        b.append(-sum(comb(k+1,j)*x for j,x in enumerate(b))/(k+1))
    assert (b[1],b[2],b[4])==(Q(-1,2),Q(1,6),Q(-1,30))
    assert not any(b[3::2])
    d=lcm(*(x.denominator for x in b))
    p=[]
    for k in range(J+1):
        t=[comb(k,j)*int(b[j]*d)*D**j for j in range(k+1)]
        if k>0:
            assert [(k-j)*x for j,x in enumerate(t[:-1])]==[k*x for x in p[-1]]
        if k>=2:
            assert value(t,D)==value(t,0)
        p.append(t)
    assert all(sum(Q(x,D**j*(k-j+1)) for j,x in enumerate(t))==0
               for k,t in enumerate(p) if k)
    return d,p


def value(row,x):
    y=row[0]
    for v in row[1:]:
        y=y*x+v
    return y


def guards(w):
    assert (w["nF"],w["nU"])==(105,94)
    assert all(len(w[f])==13*(w["n"+f.upper()]+1) for f in ("f","u"))
    assert max(map(abs,w["f"]+w["u"]))<=10**16
    assert 8*10**16<1<<63
    assert J==48 and (J-4-8)//2==18
    # Use the one-norm on complex entries, no lower bound on a cancellation.
    a=Q(1,200)
    assert ((17+Q(22,7)*255)/12000)**2<a
    assert a*(1+Q("1e-7"))<Q(1,20)
    A=Q(1,20)
    e=2*Q("1e-30")
    u=U
    da=8*u*u
    dm=64*u*u
    assert (1+24*u*u)*(1+da)-1<dm
    # Uniform errors of both triangular recurrences for all 24 steps.
    b=t=Q(0)
    for _ in range(24):
        local=(A+e)*7*dm+da*(7+(A+e)*7*(1+dm))+Q("1e-200")
        b=Q(1,2**97)+(A+e)*b+7*e+local
        t=b+(A+e)*t+7*e+local
        assert 6/(1-A)**2+t<7 and b<=t
    assert t<Q("1e-28")
    dot=(1+dm)*(1+da)**319-1
    assert 7*dot+t<Q("1e-26")
    assert 7*(1+dot)*636*2*Q("1e-29")<Q("1e-25")
    assert (1+2*u)*(1+gamma(2000))<1+Q("1e-12")
    assert 6*(20/(1-A)+A/(1-A)**2)<32*20
    assert gamma(24)<Q("1e-10")
    # Coordinate checks of the split into symmetric and alternating weights.
    for parity in (1,-1):
        for ar,ai in ((1,0),(0,1)):
            for br,bi in ((1,0),(0,1)):
                for dr,di in ((1,0),(0,1)):
                    x=complex(ar,ai)
                    y=complex(br,bi)
                    s=complex(dr,di)
                    forward=x*s+parity*y*s.conjugate()
                    reverse=y*s+parity*x*s.conjugate()
                    even,odd=(s.real,1j*s.imag)[::parity]
                    assert forward==(x+y)*even+(x-y)*odd
                    assert reverse==(x+y)*even-(x-y)*odd
    print("Two accumulators, 318 products, 636 weights, signs and remainder passed")


def compare(root,d,p):
    from flint import ctx,acb,arb
    ctx.prec=896
    ctx.threads=1
    rel="main/cert156/dual/sums1536.bin"
    data=(root/rel).read_bytes()
    h=json.loads((c.DATA/"receipt.json").read_bytes())["generated_sha256"]
    assert c.sha(data)==h[rel]
    limit=(N//2+1)*(V+1)*(J-1)
    assert len(data)==16+32*limit
    assert struct.unpack_from("<4i",data)==(N,M,V,J)
    def component(b,v,k):
        return struct.unpack_from("<4d",data,16+32*((b*(V+1)+v)*(J-1)+k-2))
    assert all(abs(x-y)<arb("1e-80") for x,y in
               zip(acb.dft([0,1,0,0]),(1,-1j,-1,1j),strict=True))
    eps=arb(2)**(-97)
    t=acb(0,2*arb.pi())
    factor=[-(t*M)**k/(N*d*D**k*factorial(k)) for k in range(J+1)]
    powers=[[] for k in range(J+1)]
    for m in range(-M+1,M):
        if m==0 or m%N>N//2:
            continue
        ratio=arb(M)/m
        z=ratio
        for k in range(2,J+1):
            z=z*ratio
            powers[k].append((m,z))
    count=0
    for v in range(V+1):
        delta=21581*v
        xx=[(delta+10000*j)%D for j in range(N)]
        w=(t*delta/D).exp()
        phases=[acb(1)]
        for _ in range(1,M):
            phases.append(phases[-1]*w)
        phases.extend([u.conjugate() for u in phases[:0:-1]])
        for k in range(2,J+1):
            row=p[k]
            vals=acb.dft([acb(value(row,x)) for x in xx])
            sums=[s*factor[k] for s in vals[:N//2+1]]
            for m,x in powers[k]:
                sums[m%N]-=phases[m]*x
            for b,s in enumerate(sums):
                a,u,r,f=component(b,v,k)
                assert abs(Q(u))<=2*U*abs(Q(a))+Q("1e-300")
                assert abs(Q(f))<=2*U*abs(Q(r))+Q("1e-300")
                assert abs(s.real-a-u)<eps and abs(s.imag-r-f)<eps,(b,v,k)
                assert abs(s)<=arb("6.001")
                count+=1
        if v%16==0:
            print("Finished displacements through",v,flush=True)
    assert count==limit
    # Change the coefficient for the zero displacement and the zero residue.
    a,u,r,f=component(0,0,2)
    assert Q(a)+Q(u)>2 and abs(Q(r)+Q(f))<Q(1,2**97)
    assert abs(arb(a)+arb(u)-4*(arb.pi()**2/3-2))<eps
    assert abs(arb(a)+arb(u)+1-4*(arb.pi()**2/3-2))>eps
    print("All",count,"complex entries within 2^-97 per component, changed term rejected")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--root",type=Path)
    a=p.parse_args()
    guards(inputs(a.archive))
    d,rows=polynomials()
    print("Checked polynomial derivatives, endpoints and means through",J)
    if a.root:
        compare(a.root,d,rows)


if __name__=="__main__":
    main()
