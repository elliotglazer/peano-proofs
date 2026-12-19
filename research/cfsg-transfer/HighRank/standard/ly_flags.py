"""Local rank-five flag and triangle check. Run with Python + NumPy."""
from pathlib import Path
from itertools import product, combinations
from collections import Counter
import sys
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'HighRank/balance'))
import small_images as sm
from small_images import require
rec = sm.load(ROOT/'B6/rank-data.json',sm.DIGESTS[1])
I,mul,G = sm.operations('McL',None,rec)
sm.one,sm.mul=I,mul
t,rgen=G
def inv(x):
    return np.frombuffer(x,dtype='<i2').argsort().astype('<i2').tobytes()
def conj(g,x):
    return mul(mul(g,x),inv(g))
def row(x):
    return np.frombuffer(x,dtype='<i2')

def twist(picks):
    """Intertwine (12i) with its inverse, looking one orbit at a time."""
    r=[row(v) for v in picks]
    ir=[row(inv(v)) for v in picks]
    chunks=[]
    un=set(range(275))
    while un:
        a=min(un)
        q=[a]
        un.remove(a)
        for i in q:
            for g in r:
                j=int(g[i])
                if j in un:
                    q.append(j)
                    un.remove(j)
        opts=[]
        for b in range(275):
            m={a:b}
            for i in q:
                for g,ig in zip(r,ir):
                    j=int(g[i]); k=int(ig[m[i]])
                    if m.setdefault(j,k)!=k: break
                else: continue
                break
            else:
                if len(m)==len(set(m.values())):opts.append(m)
        chunks.append(opts)
    print('outer seeds',list(map(len,chunks)))
    for parts in product(*chunks):
        x={i:j for d in parts for i,j in d.items()}
        if len(set(x.values()))==275:
            yield np.array([x[j] for j in range(275)],dtype='<i2').tobytes()

def local():
    orbit,tr=sm.orbit(t,G,True)
    H=sorted(sm.closure((mul(mul(tr[conj(g,x)][1],g),v) for x,(v,w) in tr.items() for g in G))[1])
    require((len(orbit),len(H))==(22275,40320),'McL involution data')
    pivots=[H[j] for j in (268,25090,29357,2967,38330,20121)]
    require(len(sm.closure(pivots)[1])==40320 and all(sm.order(v)==3 for v in pivots)
            and all(sm.power(mul(x,y),2)==t for x,y in combinations(pivots,2)), 'pivots')
    Hset=set(H)
    def inside(x):
        v=tr.get(conj(x,t))
        return v is not None and mul(v[1],x) in Hset
    outer=next(v for v in twist(pivots) if all(inside(conj(v,g)) for g in G))
    require(not inside(outer) and mul(outer,outer) in Hset
            and all(conj(outer,x)==inv(x) for x in pivots),'outer')
    print('outer order',sm.order(outer))
    require(set(orbit)==set(tr) and len(orbit)==22275,"orbit")
    return H, pivots, outer, orbit
H,pivots,outer,T=local()

def lines(x):
    return min(x,inv(x))
def lam():
    orbit,_=sm.orbit(pivots[0],G)
    L=[x for x in orbit if x==lines(x)]
    require(len(L)==15400,'line count')
    return L,{k:i for i,x in enumerate(L) for k in (x,inv(x))}
L,lno=lam()
def perm(x):
    h=inv(x)
    return np.array([lno[mul(mul(x,z),h)] for z in L],dtype=np.int32)

def kernels():
    b=pivots[0]; f=H[173]
    f5=[x for x in T if mul(x,f)==mul(f,x)]
    b3=[x for x in T if mul(x,b)==mul(b,x)]
    require(sm.order(f)==5 and len(f5)==25 and len(b3)==81,'involutions at 3,5')
    U,P=sm.closure([mul(x,t) for x in f5])
    Q,R=sm.closure([mul(x,t) for x in b3])
    require(len(P)==125 and f in P and len(R)==243 and b in R,'odd cores')
    J=H+[mul(outer,x) for x in H]
    HC=[x for x in J if conj(x,b) in (b,sm.power(b,2))]
    require(len(HC)==1440,'three line')
    D=Q+sm.closure(HC)[0]
    D2=pivots[:5]+[outer]
    D3=pivots[:4]+[outer,conj(mul(*pivots[4:]),outer)]
    IF=inv(f)
    d=next(x for x in J[len(H):] if mul(x,x)==I and conj(x,f)==IF)
    h=next(x for x in H if mul(x,f)==mul(f,x) and sm.order(x)==3)
    D4=U+[d,h]
    for j,A in enumerate((D2,D3,D4)):
        require(len(sm.closure(A)[1])==[10080,2880,750][j],'other stabilizers')
    return [list(G)+[outer],D,D2,D3,D4]
K=kernels()
print('generators',list(map(len,K)))
def orbits(gens,pts):
    m={}
    for p in pts:
        if p not in m:
            q=[p];m[p]=p
            for i in q:
                for g in gens:
                    v=int(g[i])
                    if v not in m:
                        q.append(v);m[v]=p
    return m
permdata={g:perm(g) for A in K for g in A}
Lgens=[[permdata[x] for x in A] for A in K]
for i,A in enumerate(Lgens):
    orb=orbits(A,range(len(L)))
    widths=sorted(Counter(orb.values()).values())
    require(len(widths)==[1,5,8,16,38][i],'point pair counts')
    if i==1: require(widths==[1,90,1215,2430,11664],'local ranks')
    if i>=2: require(widths.count([0,0,35,20,25][i])==1,'common size')
    print('orbits',i,len(widths),widths)

mat=np.asarray([row(z) for z in L],dtype='<i2')
def neighbourhoods():
    # Coordinate i around g(0) is g(i) for a fixed transporter g.
    around=np.empty((len(L),90),dtype=np.int32)
    h=row(L[0])
    around[0]=np.nonzero(np.all(h[mat]==mat[:,h],axis=1))[0][1:]
    require(len(set(around[0]))==90 and 0 not in around[0],'90-set')
    queue=[0]
    seen={0}
    for i in queue:
        for g in Lgens[0]:
            k=int(g[i])
            if k not in seen:
                queue.append(k);seen.add(k)
                around[k]=g[around[i]]
    require(len(seen)==len(L),'transitive')
    return around
around=neighbourhoods()
Kord=[5388768000,349920,10080,2880,750]
class State:
    pass
states=[]
for j,A in enumerate(Lgens):
    parts=orbits(A,range(len(L)))
    tags={}
    for p,n in sorted(Counter(parts.values()).items(),key=lambda item:(item[1],item[0])):
        s=State()
        s.j,s.p,s.n=j,p,n
        s.i=len(states)
        s.size=Kord[j]//n
        s.near=j<=1 or (j>=2 and n==[None,None,35,20,25][j])
        states.append(s)
        tags[p]=s
    for s in tags.values():
        s.common=around[s.p]
        require(len(s.common)==90,'common neighbours')
require(len(states)==68 and [s.i for s in states if s.near]==[0,1,2,3,4,5,7,15,30],'anchor types')

def smallperm(row):
    return bytes(np.asarray(row,dtype=np.uint8))
def smallgens(perms,limit):
    I=bytes(range(90))
    A,R,U=[],[I],{I}
    for p in perms:
        if p in U: continue
        A.append(p)
        # Iterating the growing list closes under all the accepted generators.
        for x in R:
            for g in A:
                z=x.translate(g+bytes(166))
                if z not in U:
                    R.append(z); U.add(z)
                    require(len(U)<=limit,'group overflow')
        if len(R)==limit:break
    return A,R

def flagtable():
    allflags=[]
    for j,gens in enumerate(Lgens):
        labels=np.empty(len(L),dtype=np.int32)
        R=np.empty_like(around)
        for s in states:
            if s.j!=j:continue
            R[s.p]=s.common
            pts=[s.p]; seen={s.p}
            for b in pts:
                for g in gens:
                    y=int(g[b])
                    if y not in seen:
                        R[y]=g[R[b]]
                        pts.append(y);seen.add(y)
            require(len(pts)==s.n,'transversal')
            labels[pts]=s.i
            if j==0:
                # H_0 fixes the observer, so all common neighbours fuse.
                reg={v:0 for v in range(90)}
            else:
                def perms():
                    for g in gens:
                        head=g[R[pts]]
                        tail=R[g[pts]]
                        col=np.argsort(head,axis=1)
                        col2=np.argsort(tail,axis=1)
                        mat=np.take_along_axis(col2,np.argsort(col,axis=1),axis=1)
                        require(np.array_equal(np.take_along_axis(tail,mat,axis=1),head),'edge')
                        for x in mat:
                            yield smallperm(x)
                gs,grp=smallgens(perms(),s.size)
                s.gs=gs
                reg=orbits(gs,range(90))
            s.reg=np.array(list(range(90)),dtype=np.int32)
            s.tset=[]
            for i in sorted(set(reg.values())):
                s.reg[[v for v in reg if reg[v]==i]]=len(allflags)
                s.tset.append(len(allflags))
                allflags.append((s.i,i))
        for s in states:
            if s.j!=j:continue
            s.flip=np.array([states[labels[c]].reg[np.nonzero(R[c]==s.p)[0][0]] for c in s.common])
    head=np.array([k for k,i in allflags])
    flip=np.array([states[k].flip[i] for k,i in allflags])
    require(all(np.array_equal(flip[s.reg],s.flip) for s in states),'orbital well-defined')
    require(np.array_equal(flip[flip],np.arange(len(flip))),'orbital reversal')
    return head,flip
head,flip=flagtable()
print('triangles',len(head),'parts',[len(s.tset) for s in states])
def dgroup():
    b=lno[pivots[0]]
    require(b==0,'base')
    B=list(around[b])
    def small(g):
        return bytes(B.index(g[i]) for i in B)
    A=[small(g) for g in Lgens[1]]
    gens,D=smallgens(A,38880)
    require(len(D)==38880,'induced order')
    return gens,D
dgens,Dgroup=dgroup()
print('common group',len(Dgroup))

def commuting(A):
    """All permutations commuting with A on 90 points and fixing the first class of blocks."""
    q=orbits(A,range(90))
    blocks=[sorted(v for v in q if q[v]==i) for i in sorted(set(q.values()))]
    require(sorted(map(len,blocks))==[10,40,40],'three orbits of the five-letter cover')
    print('centralizer orbit lengths',list(map(len,blocks)))
    choices=[]
    for block in blocks:
        seed=block[0]
        if len(block)==10:
            choices.append([dict(zip(block,block))])
            continue
        vals=[]
        for y in range(90):
            tx={seed:y}
            queue=[seed]
            good=True
            for w in queue:
                for g in A:
                    u,v=g[w],g[tx[w]]
                    if u not in tx:
                        tx[u]=v;queue.append(u)
                    elif tx[u]!=v:
                        good=False;break
                if not good:break
            if good and len(set(tx.values()))==len(tx):vals.append(tx)
        choices.append(vals)
    for opts in product(*choices):
        h={i:j for part in opts for i,j in part.items()}
        if len(set(h.values()))==90:
            yield bytes(h[i] for i in range(90))

def find_swap():
    B=list(around[0])
    b=pivots[0]
    cent=sm.closure([v for v in H if mul(v,b)==mul(b,v)])[0]
    small=[bytes(B.index(line[i]) for i in B) for line in (perm(z) for z in cent)]
    sets=set(Dgroup)
    J=[]
    for g in commuting(small):
        if g in sets:continue
        ig=smallperm(np.frombuffer(g,dtype=np.uint8).argsort())
        if all(ig.translate(z+bytes(166)).translate(g+bytes(166)) in sets for z in dgens):
            J.append(g)
    print('outside normalizers',len(J))
    require(len(J)==4,'swap representatives')
    require(all(g.translate(smallperm(np.frombuffer(J[0],dtype=np.uint8).argsort())+bytes(166)) in sets for g in J),'unique coset')
    dom=J[0]+bytes(166)
    return np.frombuffer(b''.join(g.translate(dom) for g in Dgroup),dtype=np.uint8).reshape(-1,90)
swaps=find_swap()
