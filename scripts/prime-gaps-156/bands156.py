"""Absolute tails for the signed integral at period one.

Use the full 256 available frequencies. The only power tables used in
the standard-library calculation are 33 radial moments per band. To
reconstruct them pass --flint. --root checks the low-frequency background
coefficients against those of the completed independent computation.
"""
import argparse
from fractions import Fraction as Q
from itertools import accumulate,combinations_with_replacement
import json
from math import ceil,isqrt,prod
from pathlib import Path
import struct

import check156 as c
import coefficients156 as co
from masks156 import pi_bounds

if not __debug__:
    raise RuntimeError("Run without -O")

S=10**12
SCALE=10**60
GRID=100000
TMAX=29325
CUT=256
LAST=880
TILT=34
PI=pi_bounds()[0]
ALPHA=tuple(k*100 for k in co.TOPS)
SIGNS=("alias","tail")
FREQ=(0,CUT)
TAGS=list(combinations_with_replacement(range(4),2))
PAIRS=list(combinations_with_replacement(range(13),2))


def up(a,b):
    return -((-a)//b)


def exp_bounds(x):
    assert 0<=x<=34
    s=v=Q(1)
    for i in range(1,121):
        v=v*x/i
        s+=v
    return s,s+v*x/(121-x)


def sqrt_up(x):
    return Q(isqrt((x.numerator*S*S)//x.denominator)+1,S)


def norms(w,tilt):
    """Weighted L2, derivative L2, jumps, derivative jumps, sup and derivative sup."""
    cut=[Q(599995+21581*j,10**7) for j in range(106)]
    h=cut[1]-cut[0]
    wt=[Q(ceil(S*exp_bounds(t*tilt/2)[1]),S) for t in cut]
    def one(a,difference):
        left=der=0
        square=slope2=jump=djump=mx=dx=0
        for j in range(105):
            def at(i):
                u=w["u"][95*a+i] if difference and j<94 else 0
                return Q(w["f"][106*a+i]-u,10**15)
            x,y=at(j),at(j+1)
            weight=wt[j+1]
            slope=(y-x)/h
            square+=weight**2*h*(x*x+x*y+y*y)/3
            slope2+=weight**2*h*slope**2
            jump+=wt[j]*abs(x-left)
            djump+=wt[j]*abs(slope-der)
            mx=max(mx,weight*abs(x),weight*abs(y))
            dx=max(dx,weight*abs(slope))
            left,der=y,slope
        return sqrt_up(square),sqrt_up(slope2),jump+wt[-1]*abs(left),djump+wt[-1]*abs(der),mx,dx
    return [(one(a,False),one(a,True)) for a in range(13)]


def radial(w,tilt,n,mode=2):
    def bound(a,b):
        J,K,U,V,M,H=a
        j,k,u,v,m,h=b
        if mode==0 or not n:
            return J*j
        t=2*n*PI
        c0=U*m+u*M
        c1=V*m+v*M+U*h+u*H
        return min([J*j,(c0+K*j+k*J)/t,c0/t+(c1+2*K*k)/t**2][:mode+1])
    v=norms(w,tilt)
    table=[]
    for a,b in PAIRS:
        f,r=v[a]
        g,s=v[b]
        table.append([ceil(S*(1+(a!=b))*x) for x in
                      (bound(f,g),(bound(f,s)+bound(r,g))/2,bound(r,s))])
    return table


def grid(w,tilt):
    """Upper grid from exact polynomials, using exp(-x)<=1/sum_{j<=48} x^j/j!."""
    # Rounding downward in the positive Taylor sum only increases the final bound.
    R=10**15
    coeff=[w["c"][j:j+4] for j in range(0,52,4)]
    assert all(len(v)==4 for v in coeff)
    rows=[]
    for j in range(60000):
        m,p=j-1000,j+1000
        b=(2*p**3,2*m*p*p,(3*m*m-p*p)*p,(5*m*m-3*p*p)*m)
        numer=max(a*x+d*y+e*z+f*t for a,d,e,f in coeff for x,y,z,t in (b,))
        assert numer>0
        # z1,z2 are the denominators of 1+164*t/Y and 1+t/(10Y).
        z1=28660+164*j
        z2=286600+j
        num=23680632001327476*numer*(982*28660*z2+18*286600*z1)
        den=R*R*2*p**3*1000*z1*z2
        a=j*(12950966720631120+tilt*R)
        q=2*R*GRID
        step=total=1<<76
        for t in range(1,49):
            step=step*a//(q*t)
            if not step:
                break
            total+=step
        rows.append(up(S*num*(1<<76),den*total))
    assert all(x>=y>0 for x,y in zip(rows,rows[1:]))
    return rows


def area(g,n):
    """Sum positive reflected areas, using prefix sums on each affine q interval."""
    G=GRID
    m=ceil(G/(PI*n)) if n else TMAX
    assert m<=TMAX
    h=[0]+list(accumulate(g))
    k=[0]+list(accumulate(i*x for i,x in enumerate(g)))
    totals=[0]*35
    for j in range(m):
        def segment(a,b,p,q=0):
            if a>=b:
                return 0
            # Sum g[j+t]*(p+qt) over a <= t < b.
            return (p-j*q)*(h[j+b]-h[j+a])+q*(k[j+b]-k[j+a])
        for i,A in enumerate(ALPHA):
            totals[i]+=g[j]*8*G*(segment(0,A,1)+segment(0,A-2*j,1))
        for l,(i,r) in enumerate(co.TAGS,7):
            A,B=max(ALPHA[i],ALPHA[r]),min(ALPHA[i],ALPHA[r])
            u,v=A-B,A+B
            a=max(0,u-2*j)
            b=max(0,min(u,v-2*j))
            d=max(u,v-2*j)
            value=(segment(0,a,16*B)+segment(a,b,16*B+3*(u-2*j),-3)+segment(b,u,8*B)
                   +segment(u,d,8*(v-j),-8)+segment(d,v,3*v,-3))
            totals[l]+=g[j]*value
    return [Q(t,8*G**3*S**2) for t in totals]


def site_bounds(g,tilt,n):
    G=GRID
    assert Q(TMAX,14825)<exp_bounds(Q(".69"))[0] and Q(".69")<Q(3,4)
    extra=Q(".69")/exp_bounds(Q(tilt*14825,G))[0]
    weights=[Q(k,2500) for k in co.TOPS]
    cost=area(g,n)
    out=[]
    for u,z in enumerate(cost):
        t=z*(1+extra) if n else z
        if u<7:
            divisor=weights[u]
        else:
            i,j=co.TAGS[u-7]
            divisor=weights[i]*weights[j]
            A,B=max(ALPHA[i],ALPHA[j]),min(ALPHA[i],ALPHA[j])
            d,p=A-B,A+B
            pos=sum(min(j0+1,B)**2*g[j0]*g[j0+d] for j0 in range(TMAX))
            neg=sum(min(p-q,2*B)**2*g[(p-q-1)//2]*g[(p+q)//2] for q in range(p))
            t+=(Q(pos,4)+(1+extra)*Q(neg,32))/(G**3*S**2)
        out.append(ceil(t*S/divisor))
    return out


def powers(poly,u):
    d,terms=poly
    sums=[[0,0,0] for _ in range(11)]
    for k,x in terms.items():
        y=prod(u[i] for i in k)
        for j,a in enumerate(x):
            sums[len(k)][j]+=abs(a)*y
    return [[up(a*S*S,d*S**i) for a in row] for i,row in enumerate(sums)]


def background(w,tilt,root):
    """One-site Fourier grid by length-4000 transforms. Return majorants for 91 pairs."""
    from flint import ctx,acb,arb
    ctx.prec=160
    ctx.threads=1
    def ball(m,e,r,f):
        return arb((m,e),(r,f))
    rule=[]
    for line in (c.DATA/"gauss.tsv").read_text(encoding="ascii").splitlines():
        prec,n,j,*v=map(int,line.split())
        if (prec,n)==(144,24):
            assert j==len(rule)
            rule.append((ball(*v[:4]),ball(*v[4:])))
    assert len(rule)==24
    # Sign of the forward transform, including the zero frequency.
    assert all(abs(x-y)<arb("1e-40") for x,y in
               zip(acb.dft([0,1,0,0]),(1,-1j,-1,1j),strict=True))
    g0=arb(23680632001327476)/10**15
    b0=arb(12950966720631120)/10**15
    Y=arb(2866)/10000
    rho=arb(14825)/100000
    C=[arb(x)/10**15 for x in w["c"]]
    def vector(t,wt,large):
        base=wt*g0**2*((arb(982)/(1+164*t/Y)+arb(18)/(1+t/(10*Y)))/1000)**2
        base*=(-(tilt+b0)*t).exp()
        if large:
            base*=1-(t/rho).log()
        u=(100*t-1)/(100*t+1)
        v=1,u,(3*u*u-1)/2,u*(5*u*u-3)/2
        return [base*v[a]*v[b] for a,b in TAGS]
    assert Q(8,7)*2*c.Y*60**2*49*2*400000/8**48<Q("1e-29")
    assert LAST<2000 and tilt<=84 and 593==Q(".14825")*4000
    L=4000
    H=[[acb(0) for j in range(LAST)] for k in TAGS]
    for x,wt in rule:
        u=(x+1)/2
        block=[vector((j+u)/L,wt/(2*L),j>=593) for j in range(1146)]
        end=vector((2865+u)/10000,wt/20000,True)
        z=[(acb(0,-2*u*j/L)*arb.pi()).exp() for j in range(LAST)]
        q=[(acb(0,-2*(2865+u)*j/10000)*arb.pi()).exp() for j in range(LAST)]
        for k,row in enumerate(zip(*block,strict=True)):
            buf=acb.dft(list(row)+[0]*(L-1146))
            H[k]=[v+buf[j]*z[j]+end[k]*q[j] for j,v in enumerate(H[k])]
    if root and tilt==TILT:
        bg=(root/"probes/cert34/bg.dat").read_bytes()
        assert len(bg)==512*32*8
        for j in range(CUT):
            for k,(a,b) in enumerate(TAGS):
                for t,l in ((a,b),(b,a)):
                    h=struct.unpack_from("<2d",bg,(2*j*16+4*t+l)*16)
                    for z,r in zip((H[k][j].real,H[k][j].imag),h,strict=True):
                        assert abs(z-r)+arb("1e-29")<abs(arb(r))*arb("1.12e-16")+arb("1e-21")
        print("Checked",CUT*16,"background entries including reflections")
    table=[]
    for p,q in PAIRS:
        row=[]
        coeff=[C[4*p+i]*C[4*q+j]+(C[4*p+j]*C[4*q+i] if i!=j else 0) for i,j in TAGS]
        assert sum(map(abs,coeff))<2
        for j in range(LAST):
            val=sum(u*a[j] for u,a in zip(coeff,H,strict=True))
            y=(S*(abs(val)+arb("2e-29"))).upper().ceil()
            row.append(int(y.unique_fmpz()))
        table.append(row)
    return table


def moments(table,price,lo):
    m=[[0]*3 for j in range(11)]
    assert len(table)==len(PAIRS)
    for row,r in zip(table,price,strict=True):
        assert len(row)==LAST and min(row)>0
        p=[0]*11
        for j in range(lo,LAST):
            u=row[j]
            v=(1+(j!=0))*u**24
            for l in range(10,-1,-1):
                p[l]+=v
                v*=u
        for l,z in enumerate(p):
            for i,x in enumerate(r):
                m[l][i]+=z*x
    return [[up(v*SCALE,S**(35-l)) for v in row] for l,row in enumerate(m)]


def contribution(w,g,tilt,n,poly,m,mode=2):
    assert len(m)==11 and all(len(row)==3 and min(row)>0 for row in m)
    rad=radial(w,tilt,n,mode)
    u=site_bounds(g,tilt,n)
    price=powers(poly,u)
    v=sum(a*b for p,r in zip(price,m,strict=True) for a,b in zip(p,r,strict=True))
    finite=Q(v,S**2*SCALE)
    # Every pair has the same variation majorant. The power is 34-l.
    c0=Q(g[0],S)**2/PI
    tail=0
    for l,p in enumerate(price):
        t=34-l
        z=sum(a*b for a,row in zip(p,zip(*rad,strict=True),strict=True) for b in row)
        tail+=Q(z,S**3)*2*c0**t/((t-1)*(LAST-1)**(t-1))
    factor=exp_bounds(Q(34))[0] if tilt==0 else 1
    print("Tilt",tilt,"first mode",n,"finite and infinite at 1e-12",
          ceil(S*finite/factor),ceil(S*tail/factor))
    return ceil(S*(finite+tail)/factor)


def signed(alias,tail,simple):
    """Conditional use of the finite-frequency error estimates."""
    buf=(c.DATA/"paired256.txt").read_bytes()
    assert c.sha(buf)=="70a40efd6959babb8fab35445b37cba072c219e745eae1835043e4c3dafd21a8"
    v=buf.decode("ascii").splitlines()
    assert len(v)==513
    def row(label,h):
        return v[1+2*h+(label=="high")].split()
    (l,r),_=c.displacements(row,CUT,v[0])
    s=sum(l[1:])+sum(r[1:])
    print("Separate low and high centers at 1e-18",ceil(c.T*l[0]),ceil(c.T*r[0]))
    print("Low errors at 1e-18",*[ceil(c.T*a) for a in l[1:]])
    print("High errors at 1e-18",*[ceil(c.T*a) for a in r[1:]])
    e=ceil(c.T*(Q("1.1")*s+511*Q("1e-12")))
    print("Error including slack at 1e-18",e)
    for v0 in (tail,simple):
        d0=999999664309128360+ceil(c.T*l[0])+ceil(c.T*r[0])+e+10**6*(alias+v0)
        gap=955507995706169844-19679649802718-135521313791279-302887000899400-d0
        print("D0 and gap with finite-frequency inequalities at 1e-18",d0,gap)
        assert gap>7*10**13


def main():
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--flint",action="store_true")
    p.add_argument("--survey",action="store_true")
    p.add_argument("--root",type=Path)
    p.add_argument("--save",type=Path)
    a=p.parse_args()
    assert a.flint or not (a.root or a.save)
    w=co.inputs(a.archive)
    poly=co.evaluate(list(co.layers(w)),0)
    print("Uncentered signed polynomial",len(poly[1]))
    name=c.DATA/"bands.json"
    m={} if a.flint else json.loads(name.read_bytes())
    costs=[]
    for key,tilt,n in zip(SIGNS,(0,TILT),FREQ,strict=True):
        g=grid(w,tilt)
        if a.flint:
            table=background(w,tilt,a.root)
            m[key]=moments(table,radial(w,tilt,n),n)
            if n==CUT:
                m["cauchy"]=moments(table,radial(w,tilt,0),CUT)
        costs.append(contribution(w,g,tilt,n,poly,m[key]))
    print("Alias and absolute tail at 1e-12",*costs,"combined",sum(costs))
    assert costs==[679091,243767]
    naive=contribution(w,g,34,CUT,poly,m["cauchy"],mode=0)
    assert naive==2055516
    print("With Cauchy alone at 1e-12",costs[0]+naive)
    if a.survey:
        assert a.flint
        for mode in (0,1,2):
            for n in (256,224,192):
                rad=radial(w,34,n,mode)
                b=moments(table,rad,n)
                val=contribution(w,g,34,n,poly,b,mode=mode)
                print("Derivative steps",mode,"cutoff",n,"upper at 1e-12",val)
    if a.save:
        with a.save.open("x",encoding="ascii",newline="\n") as f:
            f.write(json.dumps(m,sort_keys=True,indent=2)+"\n")
    elif a.flint:
        assert m==json.loads(name.read_bytes())
    shifted={k:[row[:] for row in r] for k,r in m.items()}
    shifted["tail"][5][1]=-1
    try:
        contribution(w,g,34,CUT,poly,shifted["tail"])
    except AssertionError:
        pass
    else:
        raise AssertionError("negative moment accepted")
    print("Negative moment rejected")
    signed(costs[0],costs[1],naive)


if __name__=="__main__":
    main()
