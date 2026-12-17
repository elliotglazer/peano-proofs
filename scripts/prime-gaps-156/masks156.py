"""Rational cross-checks for the five deletion estimates of Appendix H.

With just the ZIP, reconstruct the recursions and verify the analytic
constants and the saved maxima. With --root, check the actual dyadic
mesh, prices, omission weights, spectral norms and high-frequency maxima
in a completed verification. No program from the ZIP is run or imported.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement as pairs
import json
from math import ceil, isqrt
from pathlib import Path
import struct
from zipfile import ZipFile

import check156 as c

if not __debug__:
    raise RuntimeError("Run without -O")

BASE = "radical/mask34/tight/"
D = 1 << 104
R = 10**15
N = 1148
Y = c.Y
P = Q(".64")
F = Q("1.37")
EPS = Q(1,D)
B = sorted(set(range(0,2801,10)) | set(range(2800,3189,4)) | set(range(3189,3478,3)))


def exp_hi(x):
    assert 0<=x<16
    s=t=Q(1)
    for i in range(1,101):
        t=t*x/i
        s+=t
    return s+t*x/(101-x)


def pi_bounds():
    def a(n,m):
        return sum(Q((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(m+1))
    # tan(4 atan(1/5)) = 120/119, and tan(4 atan(1/5)-atan(1/239)) = 1.
    l,r=16*a(5,19)-4*a(239,18),16*a(5,18)-4*a(239,19)
    assert Q("3.14159") < l < r < Q("3.14160")
    return l,r


def inputs(z):
    def get(name):
        return z.read("verify156/"+name)
    w=get("main/full/witness.json")
    assert w==get("probes/cert34/witness.json") and c.sha(w)==c.WITNESS
    w=json.loads(w)
    assert [w[k] for k in ("k","nc","nF","nU","root_den")]==[34,13,105,94,R]
    assert [w[k] for k in ("s0_over_1e7","step_over_1e7")]==[599995,21581]
    for k,r in (("c",4),("f",106),("u",95)):
        t=w[k]
        assert len(t)==13*r and all(type(x) is int and abs(x)<9*R for x in t)
        rows=[t[j:j+r] for j in range(0,len(t),r)]
        if k=="c":
            C=rows
            assert max(sum(map(abs,u)) for u in rows)<F*R
        else:
            assert max(abs(a-b) for u in rows for a,b in zip(u,u[1:]))*10**7<1300*21581*R
    p=get("main/full/prices.json")
    assert p==get("main/cert156/prices.json") and c.sha(p)==c.PRICES
    p=json.loads(p)
    assert p["den"]==10**18
    prices=[x for row in zip(p["p"],p["q"],strict=True) for x in row]
    assert len(prices)==6954 and all(type(x) is int and 0<=x<=500*p["den"] for x in prices)
    for tag in ("real-m","real-n","real-j","virt-F","virt-U"):
        matrix=[list(map(int,u.split())) for u in get(BASE+"ell-"+tag+".txt").splitlines()]
        assert len(matrix)==13
        c.check_positive(matrix)
    return C,prices


def variation(C):
    """Upper bounds at left edges. Positivity and decrease are in check156."""
    def upper(j):
        x=Q(j,4000)
        t=(x-Q(".01"))/(x+Q(".01"))
        base=(1,t,(3*t*t-1)/2,t*(5*t*t-3)/2)
        w=max(abs(sum(u*v for u,v in zip(b,base))) for b in C)/R
        g=Q("23.680632001327476")*(Q(".982")/(1+164*x/Y)+Q(".018")/(1+x/(10*Y)))
        a=Q("12.950966720631120")*x
        s=Q(1)
        for i in range(12,0,-1):
            s=1+s*a/i
        return ceil(R*(g*w)**2/s)
    return [upper(j) for j in range(N)]


def thresholds(l):
    v=Q(7,1000)+Q(15,10000)*l
    return [int(2000*max(Q(a),min(Q(b)-3*v/2,Q(c0)-3*v))) for a,b,c0 in
            ((".1798",".25292",".325858"),(".2",".272938",".346058"))]


def mesh(l,V):
    """Use cumulative sums rather than numerator slices."""
    b=28+6*l
    u=[D]*(b+1)
    sums=[D*j for j in range(b+2)]
    m=[0]*(b+1)
    mass=[0]*(b+2)
    for j in range(b+1,N+1):
        v=sums[j]-sums[j-b]+sums[j]-sums[j-b+1]
        u.append(min(u[-1],-((-v)//(2*j-1))))
        sums.append(sums[-1]+u[-1])
        v=max(ceil(Q(D*(j<=593)+mass[i-b+1]-mass[max(0,i-592)],i)) for i in (j-1,j))
        m.append(v)
        mass.append(mass[-1]+v)
    h=[D if j<=b else (u[j]+u[j+1]+1)//2 for j in range(N)]
    assert all(u[j]>=u[j+1] for j in range(N))
    assert min(u+h+m)>=0 and max(m)<D
    T,L=Q(sum(h),D),1+Q(sum(m),D)
    assert T<400 and L<20 and T*L<1100
    tail=sum(v*t for v,t in zip(V,m[1:],strict=True))
    for a,limit in ((0,1550),(28,125)):
        assert 2*(D*V[a]+tail)<limit*D*R
    E0=2*7000+2*28*N*5+2*N
    E1=E0+4095*11
    E2=T*E1+2*4095*(2*T+7)+7+12*(2*T+7)
    E3=(L-1)*E2+E0+3*(2*N+1)+1023*(4*L+7)
    assert E0<340000 and 2*E0*EPS<Q("1e-22")
    assert F**2*E3+10*(2*L+4)<4*10**9
    windows=[x for a,b0 in zip(thresholds(l+1),thresholds(l) if l else (1023,1023))
             for x in (a+1,b0)]
    assert all(0<=a<=b0<1024 for a,b0 in zip(windows[::2],windows[1::2]))
    return u+h+m+windows


def analytic():
    assert len(B)==475 and B[-1]==3477 and Q(41,40)**331>3500
    omega=pi_bounds()[1]*25/8
    assert 700*omega<6873 and 219*omega<2151
    for radius,g,z in ((Q(".0005"),34,Q("5.1")),(Q(".0011875"),76,8)):
        assert Q("23.681")*exp_hi(Q("6.476")*radius)/(1-164*radius/Y)<g
        t=(Q(".01")+radius)/(Q(".01")-radius)
        assert (5*t**3+3*t)/2<z
    assert Q(".982")**2*Y/164 < Q(".042")**2 and Q(".287")<Q(".536")**2
    assert 576*(Q(".042")+Q(".018")*Q(".536"))**2<2
    A=34**2*Q("5.1")**2
    assert 3*A*exp_hi(Q(".000625")*6873+Q(".009"))<10**7
    assert 2*Q(".00025")*10**7*Q(5,4)/5**56<EPS
    assert exp_hi(9*Q(".2875"))<15 and A*15*197<10**11
    assert 2*Y*10**11*Q(5,4)/5**50<Q("1e-20")
    assert 1+sum(Q(1,j) for j in range(1,513))<9
    assert Q("1.041")**34<4 and Q(".181")**33<10**10*EPS
    assert 34*Q("1.041")**33*4*10**9+10**10<7*10**11
    assert 28*(9*7*10**11+10**8)*EPS<Q("1e-17")
    assert 28*20*(9*7*10**11+10**8)*EPS<Q("2e-16")
    assert (Y+Q(".004"))*11*60*7*2*F*501 < 10**7
    assert Y*10/3477<Q(".000825")
    assert 15*Q(20,19)*10**7/20**14+14*Q("1e-18")<Q("1e-10")
    assert 76*8*2<3*10**4
    assert Q(".287")*3*10**4*Q(20,19)/20**24+5000*EPS<Q("1e-27")
    assert 106*2620*F*2*Q("1e-27")*501+10**9*EPS<Q("1e-18")
    assert exp_hi(18*Q(".2875")+2151*Q(".000825"))<2000
    assert 2*Y*Q(20,19)*4*10**17/20**28<Q("1e-19")
    assert (exp_hi(18*Y)-1)/18<10
    for i,j in zip(B,B[1:]):
        # Q121 accumulation in a signed 128-bit word.
        assert 451*(j-i)*c.H*exp_hi(18*j*c.H)<63
    n=3647*14
    assert 2*575*Q(1,2**64)+Q("2e-16")<Q("2.7e-16")
    assert Q(".107")*Q("2.7e-16")+2*EPS<Q("3e-17")
    e=Q(2,2**68)+2000*EPS
    v=Q(1,2**53)+Q("1e-16")
    assert Q("1e-19")+n*e*451+11*v+2*474*EPS<Q("2e-13")
    assert 2*34/P*474*220*91*4*EPS<Q("1e-20")
    assert 13*13*(Q("1e-19")+11*Q("1e-16")+n*451*EPS+5*n*EPS)<Q("1e-7")


def words(v):
    assert len(v)%16==0
    return [a+(b<<64) for a,b in struct.iter_unpack("<Qq",v)]


def weights(buf):
    # All breakpoints in units 1/(3477*10^4). Each numerator n has scale 2^57.
    y,x,lo=3477*2866,3189*2866,3477*2133
    pos=0
    nz=0
    for i,k in zip(B,B[1:]):
        l,h=i*2866,k*2866
        for p,t,a in ((y,x,lo),(y,y,x),(x,x,lo)):
            for j in range(575):
                n=struct.unpack_from("<q",buf,pos)[0]
                pos+=8
                u=max(j-1,0)*5*3477
                if l+u>=t:
                    assert n==0
                    continue
                s=max(l,min(h,a-u))
                assert s+u<t and 0<1000*n<107*(1<<57)
                num,den=p-s+33*(t-s),p-s+33*max(u,a-s)
                assert num>den>0
                # Round down at every step to certify exp(33*n/2^57) >= num/den.
                total=term=1<<96
                v=33*n
                for d in range(1,51):
                    term=(term*v)//(d<<57)
                    total+=term
                assert total*den>=num<<96
                nz+=1
    assert pos==len(buf)==474*3*575*8
    return nz


def maxima(high,C):
    """Ceilings for the first 28 panels, before adding quadrature and variation."""
    idx=list(pairs(range(4),2))
    mat=[[p[i]*q[j]+(p[j]*q[i] if i!=j else 0) for i,j in idx]
         for p,q in pairs(C,2)]
    assert len(high)==481*20
    res=[]
    for k in range(481):
        a=high[k*20:(k+1)*20:2]
        b=high[k*20+1:(k+1)*20:2]
        def dot(x,y):
            return sum(i*j for i,j in zip(x,y,strict=True))
        val=max(dot(a,row)**2+dot(b,row)**2 for row in mat)
        denom=R*R*D
        u=isqrt(val*10**48)//denom+1
        assert ((u-1)*denom)**2<=val*10**48<(u*denom)**2
        res.append(u)
    return res


def charge(data,erased,coeffs,paid):
    # Compare shell and jump indexing with exact breakpoint arithmetic.
    # The stored coefficients are compared with the ideal charge on the
    # stored erased values. Each target is allowed a single product error.
    prefix=(2+201*27+52+2293*8*26)*16
    assert words(data[:32])==[3647,474]
    assert len(data)==prefix+3647*58*16+474*3*575*8
    nodes=words(data[prefix:prefix+3647*58*16])
    knots=[Q(599995+21581*j,10**7) for j in range(106)]
    ed=sorted(set(j*c.H for j in range(3478)) | set(knots)
              | {t-Q(".14825") for t in knots if t>Q(".14825")})
    assert len(ed)==3648 and len(coeffs)==len(erased)==3647*14*26
    assert max(map(abs,coeffs))<15*D
    totals=[0,0]
    i=k=0
    for j,(l,r) in enumerate(zip(ed,ed[1:])):
        s=l//c.H
        if s==B[k+1]:
            k+=1
        assert nodes[58*j:58*j+2]==[s,k] and r<=(s+1)*c.H
        p,q=paid[2*s:2*s+2]
        for m in range(14):
            t,w=nodes[58*j+2+4*m:58*j+4+4*m]
            assert l*D<t<r*D and 0<w<D//32
            for a in range(13):
                f,u=erased[i+a],erased[i+13+a]
                v0,v1=coeffs[i+a],coeffs[i+13+a]
                assert 0<=(v0-u)*D+q*f<2*D
                if s>=3189:
                    assert v1==0
                else:
                    assert 0<=(v1-f)*D+p*u<2*D
                totals[0]+=13*v0*v0*w
                totals[1]+=13*v1*v1*w
            i+=26
    assert k==473
    return totals


def fresh(root,C,prices,panels):
    hashes={}
    def get(name):
        v=(root/BASE/(name+".bin")).read_bytes()
        hashes[name]=c.sha(v)
        return v
    buf=get("prep")
    l=16*(8192+910)
    assert words(buf[l:l+16*len(panels)])==panels
    assert len(buf)==l+16*(len(panels)+N*28*22)
    data=get("nodes")
    nz=weights(data[-474*3*575*8:])
    print("Correct omission weights",474*3*575,"including",nz,"positive")
    paid=words(get("paid"))
    assert all(abs(q*10**18-p*D)<10**18 for p,q in zip(prices,paid,strict=True))
    caps=words(get("caps"))
    tot=charge(data,words(get("erased")),words(get("vcoeff")),paid)
    assert all(0<=x-y*D*D<10**9*D*D for x,y in zip(tot,caps,strict=True))
    print("Mesh integers, prices, charged values and caps verified")
    assert len(get("recheck"))==220*2*91*32
    peaks=maxima(words(get("highcheck")),C)
    norms=[0,0]
    mx=0
    digest=sha256()
    with (root/BASE/"virt.bin").open("rb") as f:
        for j in range(220*182):
            v=f.read(575*32)
            digest.update(v)
            assert len(v)==575*32
            t=words(v)
            assert min(t)>-D//2 and max(t)<D//2
            r=sum(map(abs,t))
            mx=max(r,mx)
            norms[(j//91)%2]+=r
        assert f.read(1)==b""
    hashes["virt"]=digest.hexdigest()
    print("Inspected all",220*182*575,"complex entries of the erased spectra")
    return dict(nonzero=nz,peaks24=peaks,norms104=norms,row104=mx,
                caps104=caps,virtual104=words(get("virtual")),sha256=hashes)


def evaluate(v):
    assert 0<v["nonzero"]<=474*3*575
    assert 0<v["row104"]<2*D and len(v["norms104"])==2
    assert all(0<x<600*D for x in v["norms104"])
    omega=pi_bounds()[0]*25/8
    dec=10**24
    assert len(v["peaks24"])==481 and min(v["peaks24"])>0
    b=[x+100+ceil(125*dec/(j*omega)) for j,x in enumerate(v["peaks24"],220)]
    assert max(b)<Q(".334242")*dec
    tau={k:Q(sum(x**k for x in b),dec**k)+(1550/(700*omega))**k*Q(700,k-1)
         for k in (33,34)}
    assert tau[33]<Q("1.673197e-15") and tau[34]<Q("5.45184e-16")
    print("Tail ceilings at 1e-22",*[ceil(tau[i]*10**22) for i in (33,34)])
    assert len(v["caps104"])==2 and len(v["virtual104"])==3
    out=[]
    for i,z in enumerate(v["virtual104"]):
        cap=v["caps104"][int(i==2)]*EPS+Q("1e-7")
        assert 0<cap<1800
        tail=28*20*Q(".107")*tau[33]*cap
        spec=220*Q("3e-17")*cap
        rad=Q(".107")*601*Q("2e-13")
        out.append((34/P*(z*EPS+2*(tail+spec+rad))+Q("1e-20"))*10**6)
    lim=[Q(".325186125"),Q(".769669437"),Q(".080248452")]
    assert all(0<a<b0 for a,b0 in zip(out,lim,strict=True))
    print("Erased large-cut ceilings at 1e-15",*[ceil(x*10**9) for x in out])
    # Outward ceilings of direct rows and small-cut bounds in Table H.
    fi,ui,ji,fo=[sum(map(Q,row)) for row in (
        (".746519935",".000000770",".000074349"),
        (".971594625",".000001129",".000146504"),
        (".298784102",".000000920",".000073750"),
        ("1.984768458",".000002475",".000241774"))]
    small=list(map(Q,(".000461407",".000573882",".000565436",".006887967",".003057660")))
    total=[x+y for x,y in zip((fi+fo,ui,ji+fo,lim[0]+lim[1],lim[2]),small,strict=True)]
    assert [ceil(a*10**5) for a in total]==[273207,97232,228444,110175,8331]
    print("Five ceilings at 1e-11",*[ceil(a*10**5) for a in total])
    return [ceil(a*10**5) for a in total]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("zip",type=Path)
    parser.add_argument("--root",type=Path,help="regenerated verify156 directory")
    parser.add_argument("--save",type=Path,help="new output path, requires --root")
    a=parser.parse_args()
    assert not a.save or a.root
    assert c.sha(a.zip.read_bytes())==c.ARCHIVE
    with ZipFile(a.zip) as z:
        C,prices=inputs(z)
    analytic()
    V=variation(C)
    panels=[x for l in range(28) for x in mesh(l,V)]
    assert len(panels)==28*(3*N+6)
    print("28 cuts, 5 positive forms, variation and analytic bounds passed")
    path=c.DATA/"masks.json"
    v=fresh(a.root,C,prices,panels) if a.root else json.loads(path.read_bytes())
    evaluate(v)
    neg=json.loads(json.dumps(v))
    neg["peaks24"][134]=10**24
    try:
        evaluate(neg)
    except AssertionError:
        pass
    else:
        raise AssertionError("accepted a corrupted Fourier maximum")
    try:
        weights(bytes(474*3*575*8))
    except AssertionError:
        pass
    else:
        raise AssertionError("accepted zero omitted weights")
    print("Rejected 2 invalid inputs")
    if a.save:
        with a.save.open("x",encoding="ascii",newline="\n") as f:
            f.write(json.dumps(v,indent=2,sort_keys=True)+"\n")
    elif a.root:
        assert json.loads(path.read_bytes())==v


if __name__=="__main__":
    main()
