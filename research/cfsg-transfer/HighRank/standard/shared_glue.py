"""J2, the 315 involutions of the first type. Run with -B -X utf8."""
from collections import Counter, defaultdict
from itertools import product
from math import lcm
from pathlib import Path
import sys

from shared_sylow import m as fm, mul as field_mul, op as field_op, P as triples
root = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root / 'HighRank' / 'balance'))
import small_images as sm
from small_images import require, reject

F=range(4)
N=315
I=tuple(range(N))


def read_image():
    record=sm.load(root/'B5'/'eights.json',sm.DIGESTS[0])
    row=sm.load(root/'Shared'/'catalogue_data'/'words.json',sm.DIGESTS[2])['rows'][6]
    require(row['name']=='J2','name')
    sm.one,sm.mul,gens=sm.operations('J2',record,None)
    letters=sm.check_tuple(gens,row)
    h=sm.evaluate(sm.CHOICES[6][2],dict(zip('aAbB',letters)))
    size,result=sm.cover_involutions(sm.power(h,sm.order(h)//2),gens)
    require(size==604800 and sorted(len(cl) for cl,_,_ in result)==[315,2520],'class sizes')
    ((A,_,_),(_,b,B))=sorted(result,key=lambda p:len(p[0]))
    A=sorted(A)
    lookup={x:i for i,x in enumerate(A)}
    one,mul=sm.one,sm.mul
    def words(*args):
        y=one
        for x in args:
            y=mul(y,x)
        return y
    def eq(x,y):
        return mul(x,y)==mul(y,x)
    def central(C,D):
        return {x for x in C if all(eq(x,y) for y in D)}
    def act(x,y):
        return sm.conjugate(x,y,sm.inv(x))
    def perm(x):
        ix=sm.inv(x)
        return tuple(lookup[sm.conjugate(x,y,ix)] for y in A)

    U=central(B,b)
    l,L=sm.closure(x for x in sorted(B) if sm.order(x)==3)
    v=min(L&lookup.keys())
    _,h,H=sm.centralizer(v,gens)
    V=central(L,[v])
    M=central(H,V)
    C=central(H,l)
    require([len(p) for p in [U,L,V,M,C,H]]==[4,60,4,192,12,1920],'frame orders')
    c=min(x for x in L if sm.order(x)==3 and act(x,v) in V-{v})
    e=min(U-{one})
    z=act(c,v)
    choices=[]
    for d in sorted(C):
        if sm.order(d)!=3 or act(d,e) not in U-{e}:continue
        for rho in sorted((H&lookup.keys())-M):
            if not eq(rho,d) or words(rho,c,rho,c,d)!=one:continue
            choices.append((d,rho))
    require(len(choices)==4,'frame choices')
    print('frame choices',len(choices))
    d,rho=choices[0]
    VV=[one,v,z,mul(v,z)]
    UU=[one,e,act(d,e),mul(e,act(d,e))]
    require(set(VV)==V and set(UU)==U,'labels')
    coords={(u,r,w):words(UU[u],rho,UU[fm(r,r)],rho,VV[w]) for u,r,w in triples}
    elems=set(coords.values())
    require(len(elems)==64 and elems<=M,'coordinates')
    for a in triples:
        x=coords[a]
        u,r,w=a
        for g,im in ((rho,field_op(a,3)),(c,(u,fm(2,r),fm(2,w))),
                     (d,(fm(2,u),fm(3,r),w))):
            require(mul(g,x)==mul(coords[im],g),'action')
        for a1 in triples:
            require(mul(x,coords[a1])==coords[field_mul(a,a1)],'multiplication')
    Q0={coords[(u,fm(u,u),w)] for u,w in product(F,repeat=2)}
    Q=Q0|{mul(x,rho) for x in Q0}
    require(len(Q)==32 and all(act(g,y) in Q for g in h for y in Q),'normal Q')
    roots=[z]+[act(x,rho) for x in UU]
    rootid={x:i for i,y in enumerate(roots) for x in (y,mul(y,v))}
    require(len(rootid)==10,'root lines')
    require(all(eq(x,v) for x in H),'center')
    def on_Q(x):
        return tuple(rootid[act(x,y)] for y in roots)
    perms={on_Q(x) for x in H}
    require(len(perms)==60 and all(sum(p[i]>p[j] for i in range(5)
            for j in range(i+1,5))%2==0 for p in perms),'A5 action')
    require(sm.closure([e,d])[1]==C and sm.closure(list(elems)+[d])[1]==M,'generators')
    require({x for x in H if act(x,z) in {z,mul(z,v)}}==M|{mul(x,rho)for x in M},
            'V normalizer')
    # Build H on the class by its generators, keeping the matrix labels.
    h=sm.closure(sorted(H))[0]
    rec={one:I}
    queue=[one]
    hp=[perm(g) for g in h]
    for x in queue:
        for g,p in zip(h,hp):
            y=mul(g,x)
            f=compose(p,rec[x])
            if y not in rec:
                queue.append(y)
                rec[y]=f
            require(rec[y]==f,'action')
    require(len(set(rec.values()))==1920,'H faithful')
    m=[e,act(d,e),v,z,act(rho,e),act(rho,act(d,e)),d]
    require(sm.closure(m)[1]==M,'M generators')
    v0=lookup[v]
    pairs=Counter()
    orbs=orbits(hp)
    for orb in orbs:
        k=len(orb)
        if k==1:require(orb==[v0],'marked point')
        if k==10:require(set(orb)==set(map(lookup.get,rootid)),'neighbors')
        if k==80:
            w=act(c,rho)
            K0={act(c,x) for x in M if eq(x,rho)}
            require(lookup[w] in orb and {x for x in H if rec[x][lookup[w]]==lookup[w]}==K0,
                    'fourth order stabilizer')
        if k==160:
            require(any({x for x in H if rec[x][y]==y}==C for y in orb),'A4 stabilizer')
        if k==32:
            require(all(rec[x][orb[0]]!=orb[0] for x in Q-{one}),'A5 stabilizer')
        pairs[k]+=1
    require(sorted(pairs.elements())==[1,10,32,32,80,160],'H orbits')
    c0=perm(c)
    print('H orbits', sorted(pairs.elements()))
    return (hp, [rec[x] for x in m],rec[rho],rec[d],c0, v0,lookup[z],lookup[mul(z,v)],
            tuple(perm(g) for g in gens))


def compose(x,y):
    return tuple(x[i] for i in y)


def inverse(x):
    r=[None]*len(x)
    for i,y in enumerate(x):
        r[y]=i
    require(None not in r,'permutation')
    return tuple(r)


def orbits(gens):
    rest=set(range(N))
    spans=[]
    while rest:
        i=min(rest)
        orbit=[i]
        rest.remove(i)
        for x in orbit:
            for g in gens:
                y=g[x]
                if y in rest:
                    rest.remove(y)
                    orbit.append(y)
        spans.append(orbit)
    return spans

def map_lists(gens,hgens,orbs):
    # Rows indexed by source orbit, each entry a pair of destination and map.
    def attempt(x,y):
        m={x:y}
        queue=[x]
        for a in queue:
            b=m[a]
            for p,q in zip(gens,hgens):
                i,j=p[a],q[b]
                if i not in m:
                    m[i]=j
                    queue.append(i)
                if m[i]!=j:return None
        require(len(set(m.values()))==len(m),'bijective')
        return m
    out=[]
    for orb in orbs:
        row=[]
        for j,dest in enumerate(orbs):
            if len(dest)!=len(orb):continue
            for x in dest:
                m=attempt(orb[0],x)
                if m is not None:row.append((j,m))
        out.append(row)
    return out


def partial(ok,remaining,current):
    if not remaining:
        yield current
        return
    i=min(remaining)
    for used,move in ok[i]:
        if used<=remaining:
            yield from partial(ok,remaining-used,current|move)


def intertwiners(m,rho,d,c0,cycle):
    orbs=orbits(m)
    require(sorted(map(len,orbs))==[1]*3+[8]*3+[16]*6+[64]*3,'M orbit lengths')
    print("M orbits",sorted(map(len,orbs)))
    ci=inverse(c0)
    theta=[compose(c0,compose(g,ci)) for g in m]
    rows=map_lists(m,theta,orbs)
    # The sets here are sets of M-orbit indices.
    plans=[]
    for i,row in enumerate(rows):
        choices=[]
        for j,f in row:
            if j==i:
                if all(f[f[f[x]]]==x for x in f):
                    choices.append(({i},f))
                continue
            for k,g in rows[j]:
                if k in (i,j):continue
                h={g[y]:x for x,y in f.items()}
                require(any(ell==i and q==h for ell,q in rows[k]),'induced third map')
                choices.append(({i,j,k},f|g|h))
        plans.append(choices)
    pools=[]
    for size in sorted(set(map(len,orbs))):
        idx={i for i,orb in enumerate(orbs)if len(orb)==size}
        base=set.union(*(set(orbs[i])for i in idx))
        require(all(rho[x] in base for x in base),'normalizing involution')
        before=0
        options=[]
        for c in partial(plans,idx,{}):
            before+=1
            if size==1 and any(c[x]!=y for x,y in cycle.items()):continue
            if any(c[rho[c[rho[d[x]]]]]!=x for x in c):continue
            options.append(c)
        require(any(all(c0[i]==j for i,j in c.items()) for c in options),'reference map')
        require((before,len(options))=={1:(3,1),8:(4,2),16:(9216,96),64:(96,16)}[size],
                'piece counts')
        pools.append(options)
        print('support',size,'before',before,'after',len(options))
    for parts in product(*pools):
        row=[None]*N
        for piece in parts:
            for x,y in piece.items():row[x]=y
        yield tuple(row)


def relabelings(hp):
    lists=orbits(hp)
    rows=map_lists(hp,hp,lists)
    def visit(i,used,c):
        if i==len(rows):
            yield tuple(c[x]for x in I)
            return
        for j,p in rows[i]:
            if j in used:continue
            if len(p)==10 and any(x!=y for x,y in p.items()):continue
            yield from visit(i+1,used|{j},c|p)
    yield from visit(0,set(),{})


def order(x):
    seen=set()
    k=1
    for v in I:
        if v in seen:continue
        w=v
        a=0
        while w not in seen:
            seen.add(w)
            a+=1
            w=x[w]
        require(w==v,'cycle')
        k=lcm(k,a)
        if 604800%k:return 0
    return k


def compare(trials,allowed):
    require(set(trials)==allowed,'survivor set')


def run():
    hp,m,rho,d,c0,v,z,vz,gens=read_image()
    require(len(hp)==3 and len(orbits(hp+[c0]))==1,'indexed action')
    require(len(orbits(gens))==1,'generator orbit')
    cycles={v:z,z:vz,vz:v}
    rows=list(intertwiners(m,rho,d,c0,cycles))
    require(len(rows)==len(set(rows))==3072,'candidate count')
    for c in rows:
        require(sorted(c)==list(I) and compose(c,compose(c,c))==I,'candidate order')
        require(compose(rho,compose(c,rho))==compose(inverse(c),inverse(d)),'candidate relation')
    equivs={compose(h,compose(c0,inverse(h)))for h in relabelings(hp)}
    require(len(equivs)==64 and equivs<=set(rows),'equivalent models')
    print('candidate maps',len(rows),'reference relabels',len(equivs))
    reject(compare,rows,equivs)
    for h in hp:
        rows=[r for r in rows if order(compose(r,h))]
        print('intersection',len(rows))
    compare(rows,equivs)
    reject(compare,rows[1:],equivs)
    reject(inverse,(0,0))
    bad=tuple(list(range(1,11))+[0]+list(range(11,N)))
    require(not order(bad),'order eleven accepted')
    print('PASS exact survivor set and four negative controls')


if __name__=='__main__':run()
