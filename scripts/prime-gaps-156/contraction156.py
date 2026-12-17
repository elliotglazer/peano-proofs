"""Quantify the arithmetic in the final contraction, without running ZIP code.

Without --root, use the compact upper bounds and reconstruct the multisets
and interpolation formulas. With --root, use NumPy on every packed kernel,
projection, power and jump input and check the actual coefficient order.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import ceil,comb,factorial
from pathlib import Path
import struct

import check156 as c
import coefficients156 as co
from masks156 import exp_hi
from sites156 import U,gamma

if not __debug__:
    raise RuntimeError("Use assertions")

D=10**20
S=[Q(t,2500) for t in co.TOPS]
S+=[S[i]*S[j] for i,j in co.TAGS]
CODES=((0,8),(0,6,8),(0,4,7,8))
ROUND=c.rounded_binary64


def interpolate():
    def bernstein(a):
        k=len(a)-1
        return max(abs(sum(x*Q(comb(i,j),comb(k,j))
                           for j,x in enumerate(a[:i+1]))) for i in range(k+1))
    for xs,last in zip(CODES,(Q(13,4),Q(2047,378),Q(1373761,161700)),strict=True):
        nodes=sorted({Q(i*s,8) for i in xs for s in (-1,1)})
        n=len(nodes)
        L=[]
        for t in nodes:
            a=[Q(1)]
            for u in nodes:
                if t!=u:
                    a=[(p-u*q)/(t-u) for p,q in zip([0]+a,a+[0],strict=True)]
            assert [sum(x**j*b for j,b in enumerate(a)) for x in nodes]==[int(x==t) for x in nodes]
            assert all(abs(ROUND(x)-x)<=U*abs(x) for x in a)
            L.append(a)
        assert sum(abs(x) for a in L for x in a)<1000
        assert 1+sum(map(bernstein,L))==last
        for k in range(20):
            f=[Q(int(i==k))-sum(t**k*a[i] for t,a in zip(nodes,L) if i<n)
               for i in range(max(n,k+1))]
            assert all(x==0 or (i-k)%2==0 for i,x in enumerate(f))
            if k<n:
                assert not any(f)
            else:
                b=bernstein(f)
                assert b<=last and b>0 and abs(ROUND(b)-b)<=U*b
        print("Cardinal basis checked at",n,"nodes, from degree 20",last)


def account(w):
    # Positive evaluations and binary64 guard room.
    assert max(map(abs,w["c"]))<2**53 and len(w["c"])==52
    C=max(sum(map(abs,w["c"][i:i+4])) for i in range(0,52,4))
    assert C==1360754486406595
    assert (Q(C,10**15)*(1+gamma(8)))**2*(1+Q("2e-9"))<2
    shifts=w["shift_over_1e12"]
    assert len(shifts)==7 and 0<=min(shifts) and max(shifts)<2**53
    assert all(Q(x,10**12)/d<Q("1.66") for x,d in zip(shifts,S))
    assert min(S)>=Q("0.000036")
    assert gamma(10)<Q("1.2e-15")
    assert gamma(24)<Q("3e-15")
    assert gamma(10)+gamma(10)*(1+gamma(10))<Q("3e-15")
    assert gamma(16)<Q("3e-15")
    assert 2*Q("4.43")*(1+2*Q("1.66"))+Q("1.66")**2 < 45
    assert Q(50)/Q(".2")<500
    assert 2*Q(".88")<2
    assert gamma(600)<Q("8e-14")<ROUND("1.2e-13")
    assert (1+gamma(10**8))**4<1+Q("1e-6")
    assert Q("1e-150")*10**11*9**10*10**12*500**10*10**36 < Q("1e-40")
    assert gamma(36)<Q("4.1e-15")
    assert 512*169*3<2**18 and 385*169*3<2**18
    assert (10*30596+48)//48<2**16
    # All complete and folded sums, with actual decimal inputs and block sizes.
    q=(c.DATA/"paired256.txt").read_text(encoding="ascii").splitlines()
    assert len(q)==513
    read=lambda label,h:q[2*h+(1 if label=="low" else 2)].split()
    c.displacements(read,256,q[0])
    for h in range(256):
        for kind,k in (("low",5),("high",8)):
            row=read(kind,h)
            assert all(ROUND(s)==Q(float(s)) for s in row[1:k+1])
    print("Guard inequalities, normalization, projection and 3328 scalar conversions passed")


def prefixes(words):
    # Analyze the same edges as the prefix evaluator for an arbitrary sorted set.
    prev=()
    seen=False
    edge=0
    stack=[()]+[None]*10
    for key in words:
        if not key:
            assert not seen
            edge+=1
        else:
            l=0
            while l<len(prev) and l<len(key) and prev[l]==key[l]:
                l+=1
            assert l<len(key)
            assert stack[l]==key[:l]
            for i in range(l,len(key)):
                stack[i+1]=stack[i]+(key[i],)
                edge+=1
            assert stack[len(key)]==key
        seen=True
        prev=key
    assert edge<=1+10*len(words)
    return edge


def keys(w,root):
    layers=list(co.layers(w))
    degrees=[]
    for j,tag in enumerate(co.NAMES):
        den,z=co.evaluate(layers,j)
        if root:
            import numpy as np
            data=(root/("probes/cert34/coeff"+tag+".dat")).read_bytes()
            assert data==co.packed(den,z)
            a=np.frombuffer(data,dtype=[("key","i1",(10,)),("c","<f8",(3,))],offset=4)["key"]
            rank=np.argsort(-np.bincount(a[a>=0],minlength=35))
            rev=np.argsort(rank)
            p=np.sort(np.r_[rev,35][a],axis=1)
            b=np.where(p==35,-1,p)
            ix=np.lexsort(b[:,::-1].T)
            s=np.r_[rank,-1][p[ix]]
            assert np.array_equal(np.sort(a[ix],axis=1),np.sort(s,axis=1))
            order=list(map(int,rev))
            if tag!="1":
                # Degrees after the actual permutation at every center used for the sum.
                degrees.append(np.sum(s.astype(np.int32)>=0,axis=1))
        else:
            order=list(range(35))
        words=sorted(tuple(sorted(order[x] for x in k)) for k in z)
        if root:
            assert words==[tuple(order[int(v)] for v in row if v>=0) for row in s]
        assert len(set(words))==len(words)
        prefixes(words)
        prefixes(words[::7])
    for bad in [[(0,1),(0,)],[(1,),(1,)]]:
        try:
            prefixes(bad)
        except AssertionError:
            continue
        raise AssertionError("malformed prefix sequence accepted")
    print("Five full prefix lists and pruned sublists passed, duplicate and late prefix rejected")
    return degrees


def live_background(root,w,degrees):
    import numpy as np
    bg=root/"probes/cert34/bg.dat"
    h=json.loads((c.DATA/"receipt.json").read_bytes())["generated_sha256"]
    assert c.sha(bg.read_bytes())==h["probes/cert34/bg.dat"]
    v=np.fromfile(bg,"<c16").reshape(512,4,4)[::2]
    cc=np.array(w["c"],np.int64).reshape(13,4)/1.e15
    cnorm=(np.abs(cc).sum(axis=1).max())**2*1.000000001
    assert Q(cnorm)>Q(1360754486406595,10**15)**2*(1+Q("9e-10")) and cnorm<2
    mags=lambda z:np.sqrt(z.real*z.real+z.imag*z.imag)
    def project(x):
        # Two successive four-term sums, preserving the order within each.
        a=sum(x[:,None,i,:]*cc[None,:,i,None] for i in range(4))
        return sum(a[:,:,None,i]*cc[None,None,:,i] for i in range(4))
    x,y=project(v.real),project(v.imag)
    a=mags(x+1j*y)
    e=cnorm*4.e-15*mags(v).max(axis=(1,2))+1e-20
    assert a.min()>.20001 and a.max()<.99999 and e.max()<1.e-13
    powers=np.arange(23,35,dtype=np.int64)
    top=a.max(axis=(1,2))
    count=0
    # Compare the vectorized powers, with the actual multiplicities and
    # ordering from each file, against enclosing dyadics for the 12 exact
    # values. Neither relative accuracy nor monotonicity of pow is assumed.
    slots=0
    assert len(degrees)==4 and all(len(d)==30596 for d in degrees)
    def inner(z,up):
        v=float(z)
        if (Q(v)<z if up else Q(v)>z):
            v=np.nextafter(v,np.inf if up else -np.inf)
        assert Q(v)>=z if up else Q(v)<=z
        return v
    for t in np.r_[top,top+e]:
        exact=[Q(t)**int(k) for k in powers]
        lo=np.array([inner(z*(1-Q("1e-13")),True) for z in exact])
        hi=np.array([inner(z*(1+Q("1e-13")),False) for z in exact])
        values=t**powers
        assert ((lo<=values)&(values<=hi)).all()
        count+=len(values)
        for d in degrees:
            for a0 in (33,34):
                p=a0-d
                r=t**p
                assert ((lo[p-23]<=r)&(r<=hi[p-23])).all()
                slots+=len(p)
    assert count==6144 and slots==512*4*2*30596
    print("Rechecked",slots,"entries of the positive power vectors")
    print("Verified 43264 background entries and",count,"positive powers")
    return [int(a.min()*10**7),int(a.max()*10**7)+1,ceil(e.max()*10**20)+1]


def jumps(w):
    import numpy as np
    E=[exp_hi(17*Q(599995+j*21581,10**7)) for j in range(106)]
    for name in ("f","u"):
        n=w["n"+name.upper()]+1
        y=np.array(w[name]).reshape(13,n)/1.e15
        delta=21581/1.e7
        x=.0599995+delta*np.arange(n)
        slopes=np.diff(y,axis=1)/delta
        zero=np.zeros((13,1))
        dk=np.diff(slopes,axis=1,prepend=zero,append=zero)
        dj=np.zeros_like(y)
        dj[:,0],dj[:,-1]=-y[:,0],y[:,-1]
        v,t=[np.abs(u)@np.exp(17*x) for u in (dj,dk)]
        for i in range(13):
            a=w[name][i*n:(i+1)*n]
            b=[0]+[q-p for p,q in zip(a,a[1:])]+[0]
            j=[-a[0]]+[0]*(n-2)+[a[-1]]
            k=[q-p for p,q in zip(b,b[1:])]
            for seq,num,den in ((j,v[i],10**15),(k,t[i],21581*10**8)):
                val=sum(abs(g)*e for g,e in zip(seq,E))/den
                assert abs(Q(num)-val)<=Q("1e-10")*val
                assert val<10**12
    for h in range(256):
        got=(2*3.14159/.768)*(1-h*.768/3072)
        assert Q(got)<(1-Q("1e-7"))*2*Q("3.14159265")/Q(".768")*(1-h*Q(".768")/3072)
    print("All 52 jump totals and 256 uniform denominators passed")


def live_packed(root):
    import numpy as np
    path=root/"probes/cert34/q0/packed"
    tops=co.TOPS
    ends=list(tops)+[tops[i]+tops[j] for i,j in co.TAGS]
    point=[-1]*7+[tops[j]-tops[i] for i,j in co.TAGS]
    bounds=[[0]*18 for v in S]
    count=0
    digest=sha256()
    for j in range(0,296,8):
        p=path/(str(j)+".dat")
        with p.open("rb") as f:
            a,b,n,m=struct.unpack("<4i",f.read(16))
            assert (a,b,n)==(j,8,256)
            table=np.fromfile(f,"<f8",count=70).reshape(35,2)
            assert np.all(table>=0) and np.all(np.isfinite(table))
            for i,x in enumerate(table[:,1]):
                bounds[i][17]+=Q(x)
            data=np.fromfile(f,"<c16",count=n*m).reshape(n,m)
            assert not f.read(1)
            assert np.all(np.isfinite(data))
        with p.open("rb") as f:
            while buf:=f.read(1024*1024):
                digest.update(buf)
        count+=n*m
        assert m%16==0
        norms=(abs(data.real)+abs(data.imag)).reshape(256,m//16,16).max(axis=(0,2))
        del data
        at=0
        for t in range(a,a+8):
            for l in range(17):
                for v in range(35):
                    if (point[v]==t if l==0 else t<ends[v]):
                        bounds[v][l]+=Q(norms[at])
                        at+=1
        assert at==m//16
    assert count==295026688
    print("Rebounded",count,"packed entries and all half-line radii")
    # Round up the per-order normalized sums. A margin covers all additions,
    # including those in the original pack and computation of norm arrays.
    return [[ceil((1+Q("1e-11"))*D*x/s) for x in row]
            for s,row in zip(S,bounds,strict=True)],digest.hexdigest()


def majorants(r):
    assert r["count"]==295026688 and len(r["packed"])==64
    x,y,e=r["background"]
    assert x>2000000 and y<10000000 and e<10**7
    vals=[]
    assert len(r["scales"])==35
    for row in r["scales"]:
        assert len(row)==18 and min(row)>=0
        lo=2*sum(row[:17])
        hi=2*row[0]
        rem=0
        for k,w in enumerate(row[1:17]):
            for j in range(k+1):
                t=Q(factorial(k+j),factorial(k-j)*factorial(j))/(4*Q("3.14159"))**(j+1)
                if j<8:
                    hi+=4*t*w
                else:
                    rem+=4*t*w
        vals.append((lo,hi,rem,row[-1]))
    for v,s in zip(zip(*vals),("4.43",".88","2e-7","3e-13"),strict=True):
        assert max(v)<D*Q(s)
    print("L1 scales at 1e-20",*(ceil(max(v)) for v in zip(*vals)))
    print("Background extrema at 1e-7",x,y,"error at 1e-20",e)
    print("All block, interpolation and prefix size bounds passed")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--root",type=Path)
    p.add_argument("--save",type=Path)
    a=p.parse_args()
    assert not a.save or a.root
    w=co.inputs(a.archive)
    account(w)
    interpolate()
    degrees=keys(w,a.root)
    dest=c.DATA/"contraction.json"
    if a.root:
        jumps(w)
        bg=live_background(a.root,w,degrees)
        sums,h=live_packed(a.root)
        r={"count":295026688,"background":bg,"packed":h,"scales":sums}
        if not a.save:
            assert r==json.loads(dest.read_bytes())
    else:
        r=json.loads(dest.read_bytes())
    majorants(r)
    if a.save:
        with a.save.open("x",encoding="ascii",newline="\n") as f:
            f.write(json.dumps(r,sort_keys=True,indent=2)+"\n")


if __name__=="__main__":
    main()
