"""Sparsity search in the ANF coordinate basis at n=5."""
from collections import Counter
from itertools import combinations
import sys
n=5
edges=list(combinations(range(n),2))
bits=(1<<n)-1
allg=1<<len(edges)
u0=19
g0=7
a=1<<n
def sub(mask):
    u=mask
    while u:
        yield u
        u=(u-1)&mask
def edgeidx(u):return sum(1<<k for k,(i,j) in enumerate(edges) if u&(1<<i) and u&(1<<j))
def project(g,s):
    return g*a+s
def row(g,u,z):
    return {project(g,z|u)}|{project(g|edgeidx(u),z+t) for t in sub(u)}
def target():
    return {project(g0,u0),project(g0,u0|4)}
def weight(x):
    g,s=divmod(x,a)
    return (bin(s).count('1'),-bin(g).count('1'),x)
def find(graphs,nouns,upper=99):
    basis={}
    orders=[weight(x) for x in range(allg*a)]
    sorting=[None]*(allg*a)
    for g in graphs:
        for u in nouns:
            if not edgeidx(u) or g&edgeidx(u) or (g|edgeidx(u)) not in graphs:continue
            for s in [0]+list(sub(bits^u)):
                out=row(g,u,s)
                k=max(out,key=orders.__getitem__)
                if sorting[k] is None:sorting[k]=[]
                sorting[k].append((out,(g,u,s)))
    seen=0
    records=[]
    for key in sorted(range(len(sorting)),key=orders.__getitem__):
        if sorting[key] is None:continue
        for v,t in sorting[key]:
            seen+=1
            past=[]
            while v:
                e=max(v,key=orders.__getitem__)
                if e in basis:
                    r,pos=basis[e]
                    past.append(pos)
                    v ^= r
                else:
                    if len(v)<=upper:
                        basis[e]=(v,len(records))
                        records.append((t,past))
                    break
    v=target(); out=set()
    while v:
        e=max(v,key=orders.__getitem__)
        if e not in basis:return None
        r,pos=basis[e]; out.symmetric_difference_update({pos});v ^= r
    rows=[]
    for k in range(len(records)-1,-1,-1):
        if k not in out: continue
        t,past=records[k];rows.append(t)
        for q in past:out.symmetric_difference_update({q})
    return rows
if __name__=='__main__':
    for maxu in [2,3,4,5]:
        for radius in range(2,11):
            graphs={x for x in range(allg) if bin(x^g0).count('1')<=radius}
            st=find(graphs,[u for u in range(a) if bin(u).count('1')<=maxu],16)
            print(maxu,radius,len(graphs),len(st or ()),flush=True)
            if st is not None:
                print(st);quit()
