"""Central-extension and common fixed-group checks, literal inputs 0,1,3,6."""
import signed as s
from signed import (orbit,closure,classes,require,reject,inv,conjugate,order,load,
                    root,DIGESTS,adjusted,automorphism)


def simple(D):
    cg,C=closure(sorted(D))
    require(C==set(D) and len(D)==60,"order")
    for x in sorted(D):
        if x!=one:
            require(closure(orbit(x,cg)[0])[1]==C,"normal closure")


def local():
    j=1 if s.name=='M12' else 0
    cl,cg,c=entry[j]
    t=cl[0]
    dg,D=cgens[j][0]
    simple(D)
    reject(simple,sorted(D)[1:])
    E={x for x in c if all(mul(x,y)==mul(y,x) for y in dg)}
    require(len(E)==(2 if j==1 else 4) and t in E,'centralizer of D')
    require(all(mul(x,x)==one for x in E),'elementary')
    if s.name=='J2':
        require(all(mul(x,y)==mul(y,x) for x in E for y in cg),'central four')
    Z={x for x in c if lookup.get(x)==1-j}
    require({x for x in D if x in lookup}==Z and len(Z)==15,'classes')
    require(all(lookup.get(mul(t,x))==j for x in Z),'product class')
    count=0
    if s.out>1:
        fn=automorphism()
        beta=adjusted(fn,cgens[j][1][fn(t)][1])
        require(beta(t)==t,'adjustment')
        for b in sorted(c):
            gamma=adjusted(beta,b)
            if all(gamma(k)==k for k in dg):
                require(all(gamma(gamma(k))==k for k in s.gens),'square')
                count+=1
    require(count==(2 if j==1 else 0),'outer centralizer')
    print('  D simple',len(D),'centralizer in C',len(E),'outer centralizer',count,
          'complementary involutions',len(Z))

def rank(rows):
    basis={}
    for r in rows:
        while r:
            i=r.bit_length()
            if i in basis:
                r^=basis[i]
            else:
                basis[i]=r
                break
    return len(basis)

def schur():
    order2=total&-total
    c=next(c for cl,cg,c in entry if len(c)%order2==0)
    p={one}
    while len(p)<order2:
        for x in sorted(c-p):
            if mul(x,x) in p and {mul(x,a) for a in p}=={mul(a,x) for a in p}:
                p|={mul(a,x) for a in p}
                break
        else:
            raise ValueError("Sylow")
    X=closure(sorted(p))[0]
    for g in X.copy():
        if closure(h for h in X if h!=g)[1]==p:
            X.remove(g)
    n=len(p)
    G=sorted(p-{one})
    o={h:i for i,h in enumerate(G)}
    d=len(X)
    col={(g,x):(1<<(d*j+i)) for j,g in enumerate(G) for i,x in enumerate(X)}
    pair={(g,one):0 for g in p}
    for x in X:
        col[one,x]=0
    queue=[one]
    for h in queue:
        for x in X:
            z=mul(h,x)
            if (one,z) not in pair:
                queue.append(z)
                for g in p:
                    pair[g,z]=pair[g,h]^col[mul(g,h),x]^col[h,x]
    require(set(queue)==p,'generators')
    def rows():
        for g in G:
            for h in G:
                gh=mul(g,h)
                for x in X:
                    yield pair[g,h]^col[gh,x]^pair[g,mul(h,x)]^col[h,x]
            if mul(g,g)==one:
                yield pair[g,g]
    dim=d*(n-1)-rank(rows())
    coord={one:0,**{g:1<<o[g] for g in G}}
    cb=rank(coord[g]^coord[x]^coord[mul(g,x)] for g in G for x in X)
    print('   Sylow',n,'generators',d,'variables',d*(n-1),'zero-square cocycles',dim,'coboundaries',cb)

    def fusion():
        for i,(cl,cg,C) in enumerate(entry):
            z=cl[0]
            T=[g for g in G if lookup.get(g)==i]
            if not T:
                continue
            def adjust(x,y):
                a,b=cgens[i][1][x]
                c,d=cgens[i][1][y]
                return mul(c,b),mul(a,d)
            y=max(T,key=lambda t:sum(mul(g,t)==mul(t,g) for g in p))
            # Choose a fixed target in the Sylow group.
            m,j=adjust(z,y)
            group=sorted(conjugate(m,g,j) for g in C)
            B={g for g in p if mul(g,y)==mul(y,g)}
            cos=set()
            reps=[]
            for k in group:
                if k not in cos:
                    cos.update(mul(b,k) for b in B)
                    reps.append(k)
            print("     fusion class",i,"transports",len(T),"cosets",len(reps))
            for t in T:
                r,s=adjust(t,y)
                Q=[a for a in G if mul(a,t)==mul(t,a)]
                for k in reps:
                    x,ix=mul(k,r),mul(s,inv(k))
                    tr={a:conjugate(x,a,ix) for a in Q}
                    q=[a for a in Q if tr[a] in p]
                    basis={}
                    for a in q:
                        for b in q:
                            left=coord[a]^coord[b]^coord[mul(a,b)]
                            right=pair[a,b]^pair[tr[a],tr[b]]
                            while left:
                                h0=left.bit_length()
                                if h0 not in basis:
                                    basis[h0]=(left,right)
                                    break
                                ll,rr=basis[h0]
                                left^=ll
                                right^=rr
                            if not left:
                                yield right
    def constrained():
        yield from rows()
        yield from fusion()
    stable=d*(n-1)-rank(constrained())
    print("     stable dim",stable,"target",cb)
    require(stable==cb,"stable central extension")


def check(idx,data):
    global total,one,mul,entry,cgens,lookup
    s.setup(idx,data)
    total,one,mul=s.total,s.one,s.mul
    entry,cgens,lookup=s.entry,s.cgens,s.lookup
    if idx in (1,6):
        local()
    schur()


if __name__=='__main__':
    s.sys.stdout.reconfigure(newline='\n')
    files=('B5/eights.json','B6/rank-data.json','Shared/catalogue_data/words.json')
    data=[load(root/f,d) for f,d in zip(files,DIGESTS)]
    require(rank([0,1,2,3,3,0,6])==3,'rank control')
    for idx in (0,1,3,6):
        check(idx,data)
