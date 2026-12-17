"""The marked polynomial from a derivation that removes one mark at a time.

The sole outside input is the JSON witness in the pinned archive. Without
--root, reconstruct all five binary files in memory and compare their hashes.
With --root also compare all bytes with a completed run of the original code.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
import json
from math import lcm,perm
from pathlib import Path
import struct
from zipfile import ZipFile

import check156 as c

if not __debug__:
    raise RuntimeError("Run without -O")

TAGS = [(i,i) for i in range(7)]+list(combinations(range(7),2))
CODE = {p:i+7 for i,p in enumerate(TAGS)}
ZERO = (0,0,0)
NAMES = ("0","quarter","half","three","1")
TOPS = (15,29,45,63,87,113,148)
COUNTS = (1,35,533,3413,8805,9722,5622,1974,434,54,3)


def inputs(z):
    assert c.sha(z.read_bytes())==c.ARCHIVE
    with ZipFile(z) as f:
        b=f.read("verify156/main/full/witness.json")
        assert c.sha(b)==c.WITNESS and f.read("verify156/probes/cert34/witness.json")==b
    w=json.loads(b)
    assert tuple(w["tops_over_1000"])==TOPS
    assert w["matrix_den"]==10**14 and w["root_den"]==10**15
    assert w["k"]==34 and len(w["tuples"])==48 and not w["tuples"][0]
    assert len(w["exponents"])==48 and w["exponents"][0]==0
    assert w["sqrt_over_1e15"][0]==10**15 and len(w["sqrt_over_1e15"])==6
    assert max(map(len,w["tuples"]))==5 and min(w["exponents"])>=0
    assert max(sum(TOPS[a] for a in p) for p in w["tuples"])==213
    assert all(p==sorted(p) and all(0<=x<7 for x in p) for p in w["tuples"])
    return w


@cache
def overlaps(a,b):
    """Counts before assigning the occupied sites."""
    if not a:
        return {b:1}
    i=a[0]
    entries=Counter()
    # Treat every slot, even for a repeated mark.
    for r in range(-1,len(b)):
        q=b if r<0 else b[:r]+b[r+1:]
        u=i if r<0 else CODE[tuple(sorted((i,b[r])))]
        for key,n in overlaps(a[1:],q).items():
            entries[tuple(sorted((u,)+key))]+=n
    assert sum(n*perm(34,len(k)) for k,n in entries.items())==perm(34,len(a))*perm(34,len(b))
    return dict(entries)


def add(poly,k,v,scale):
    x=poly.get(k,ZERO)
    poly[k]=(x[0]+v[0]*scale,x[1]+v[1]*scale,x[2]+v[2]*scale)


def degree(k):
    return len(k)+sum(j>=7 for j in k)


def layers(w):
    P=w["P"]
    assert len(P)==98 and list(map(list,zip(*P)))==P
    rows=list(map(tuple,w["tuples"]))
    v=[(1<<e)*w["sqrt_over_1e15"][len(a)] for a,e in zip(rows,w["exponents"],strict=True)]
    scale=lcm(*v)
    d=scale*scale*w["matrix_den"]
    full={():(-d,0,0)}
    for i,a in enumerate(rows):
        for j,b in enumerate(rows):
            vec=P[i][j],P[i+48][j]+P[i][j+48],P[i+48][j+48]
            factor=10**30*(scale//v[i])*(scale//v[j])
            for key,m in overlaps(a,b).items():
                add(full,key,vec,m*perm(34,len(key))*factor)
    assert len(full)==19219 and max(map(degree,full))==10
    # D(x_i)=r_i, D(x_ij)=r_i*x_j+r_j*x_i, with unmarked site implicit.
    b=[Q(v*2500,4*10**12*u) for v,u in zip(w["shift_over_1e12"],TOPS,strict=True)]
    L=lcm(*(v.denominator for v in b))
    r=[int(v*L) for v in b]
    yield d,L,full
    for n in range(1,11):
        mid={}
        for k,x in full.items():
            for j,u in enumerate(k):
                rest=k[:j]+k[j+1:]
                if u<7:
                    add(mid,rest,x,r[u])
                else:
                    i,h=TAGS[u-7]
                    add(mid,tuple(sorted(rest+(i,))),x,r[h])
                    add(mid,tuple(sorted(rest+(h,))),x,r[i])
        assert all(a%n==0 for x in mid.values() for a in x)
        full={k:tuple(a//n for a in x) for k,x in mid.items() if any(x)}
        assert max(map(degree,full))<=10-n
        yield d,L,full


def evaluate(layers,j):
    """Return the common denominator and the nonzero coefficients for theta=j/4."""
    out={}
    for n,(d,L,terms) in enumerate(layers):
        factor=(j-4)**n*L**(10-n)
        if factor:
            for k,x in terms.items():
                add(out,k,x,factor)
    den=d*L**10
    out={k:x for k,x in out.items() if any(x)}
    if j==0:
        ct=Counter(map(len,out))
        assert tuple(ct[i] for i in range(11))==COUNTS
    assert max(abs(v) for x in out.values() for v in x)<700*den
    assert sum(abs(v) for x in out.values() for v in x)<80000*den
    for key in out:
        assert sum(TOPS[u] if u<7 else sum(TOPS[l] for l in TAGS[u-7]) for u in key)<=426
    return den,out


def binary(n,d):
    """Nearest normal binary64 from integers. Check all significands exactly."""
    sign=int(n<0)
    n=abs(n)
    if n==0:
        return 0
    e=n.bit_length()-d.bit_length()
    if (n<<max(-e,0))<(d<<max(e,0)):
        e-=1
    assert -1022<=e<=10
    b,r=divmod(n<<(52-e),d)
    b+=int(2*r>d or (2*r==d and b%2==1))
    if b==1<<53:
        b>>=1
        e+=1
    assert 2**52<=b<2**53
    assert abs((n<<(52-e))-b*d)*10**18<=112*b*d
    return (sign<<63)+((e+1022)<<52)+b


def packed(den,terms):
    blob=bytearray(struct.pack("<i",len(terms)))
    for k,x in sorted(terms.items(),key=lambda t:(len(t[0]),t[0])):
        blob+=struct.pack("<10b3Q",*k,*([-1]*(10-len(k))),*(binary(a,den) for a in x))
    return bytes(blob)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("--root",type=Path)
    a=p.parse_args()
    data=list(layers(inputs(a.archive)))
    hashes=json.loads((c.DATA/"receipt.json").read_bytes())["generated_sha256"]
    for j,label in enumerate(NAMES):
        d,z=evaluate(data,j)
        buf=packed(d,z)
        name="probes/cert34/coeff"+label+".dat"
        assert hashes[name]==c.sha(buf)
        if a.root:
            assert (a.root/name).read_bytes()==buf
        # A repeated ordered-slot count or a missing subtraction must be detected.
        if j==0:
            print("Site counts",*COUNTS)
            assert (-d<z[()][1]<0 and z[()][0]>0)
            changed=dict(z)
            add(changed,(),(1,0,0),d)
            assert c.sha(packed(d,changed))!=hashes[name]
            assert overlaps((1,),(1,1))[(1,CODE[1,1])]==2
        print("Center",str(j)+"/4","vectors",len(z),"L1 ceiling at 1e-2",
              -((-sum(abs(y)*100 for x in z.values() for y in x))//d))
    print("Five coefficient files recovered exactly, missing subtraction rejected")


if __name__=="__main__":
    main()
