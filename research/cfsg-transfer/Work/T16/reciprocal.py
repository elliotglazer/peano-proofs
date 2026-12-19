"""Reciprocal crossing tests for indices 0 through 6,9,10."""
import signed as s
from signed import (require, reject, inv, conjugate, closure, orbit, classes, load,
                    oddgens, pass_pair, order, DIGESTS, root, transport, centralizer_at,
                    innerautomorphism, samples, odd, adjusted, automorphism)


def roots(t):
    if t not in cache:
        c=centralizer_at(t)
        cache[t]=c,[h for h in c if mul(h,h)==t]
    return cache[t]


def central(a,b):
    # Only the subgroup centralizing an initial list of conjugates is needed.
    C,R=roots(a)
    moves=closure([a,b]+oddgens(a)+R)[0]
    V=C
    for y in orbit(b,moves)[0]:
        V=[k for k in V if mul(k,y)==mul(y,k)]
        if len(V)&(len(V)-1)==0:
            return len(V)
    raise ValueError('centralizer has odd divisor')


def differences(X,fn):
    # Least subgroup containing all differences on the listed generators
    # and invariant under their conjugations.
    A=closure(sorted(set(mul(g,inv(fn(g))) for g in X)))
    while True:
        more={conjugate(x,k,inv(x)) for x in X for k in A[0]}
        if more<=A[1]:
            return A[1]
        A=closure(A[0]+sorted(more))


def inner_difference(t,fn):
    C,R=roots(t)
    X=closure(oddgens(t)+R)[0]
    return differences(X,fn)


def pair(A):
    V=sorted(x for x in A if x in lookup)
    for a in V:
        for b in V:
            if a<b and mul(a,b)==mul(b,a) and pass_pair(a,b):
                return (a,b)
    return None


def m22(E):
    require(len(E)==8 and all(mul(x,x)==one for x in E),'outer eight')
    for f in sorted(E-{one}):
        C,R=roots(f)
        J=closure(sorted(E)+oddgens(f)+R)[1]
        for w in C:
            if w in E or w not in lookup or w not in J:
                continue
            x,z=transport(f,w)
            T={conjugate(x,v,z) for v in E}
            if not T<=J:
                continue
            bad=[y for y in T if any(order(mul(e,y))%4==0 for e in E)]
            if len(bad)>4 and pass_pair(f,w):
                return ('partner',len(E),len(J),len(bad),central(f,w))
    raise ValueError('M22 partner')


def inner():
    for j,(cl,cg,C) in enumerate(entry):
        t=cl[0]
        for orb in classes(sorted(y for y in C if y!=t and y in lookup),cg):
            u=orb[0]
            v=mul(t,u)
            if j>min(lookup[u],lookup[v]):
                continue
            passed=pass_pair(t,u)
            if not passed and idx!=2:
                continue
            flags=[]
            selected=None
            for a,b in ((t,u),(u,t),(v,t)):
                D=inner_difference(a,innerautomorphism(b))
                flags.append(a in D)
                if a not in D and selected is None:
                    selected=pair(D)
            if idx==2:
                require(all(flags),'M22 internal action')
            tag='own'
            if all(flags):
                selected=t,u
            else:
                tag='difference'
            require(selected is not None,'inner four')
            result=central(*selected) if passed else '-'
            print('  inner',j,lookup[u],lookup[v],len(orb),tag,result,flush=True)


def outer_test(t,h):
    D=inner_difference(t,h)
    selected=pair(D)
    if selected:
        return 'inner differences',len(D),central(*selected)
    for gamma in (h,adjusted(h,t)):
        X=closure(odd(samples(gamma)))[0]
        D=differences(X,innerautomorphism(t))
        selected=pair(D)
        if selected:
            return 'outer differences',len(D),central(*selected)
        if idx==2 and len(D)==8:
            return m22(D)
    raise ValueError('outer four')


def outer():
    if s.out==1:
        return
    fn=automorphism()
    for j,(cl,cg,c) in enumerate(entry):
        t=cl[0]
        beta=adjusted(fn,cgens[j][1][fn(t)][1])
        require(beta(t)==t,'adjustment')
        moves=[(k,inv(beta(k))) for k in cg]
        seen=set()
        for b in sorted(c):
            if b in seen:
                continue
            orb=[b]
            seen.add(b)
            for y in orb:
                for g,v in moves:
                    z=conjugate(g,y,v)
                    if z not in seen:
                        seen.add(z)
                        orb.append(z)
            h=adjusted(beta,b)
            if any(h(h(a))!=a for a in s.gens):
                continue
            if idx==1 and j==1 and len(orb)==2:
                continue
            print('  outer',j,len(orb),outer_test(t,h),flush=True)
        require(seen==c,'coset coverage')


def opposite(t,j):
    D=cgens[j][0][1]
    A=closure([t]+cgens[j][0][0])[1]
    V=sorted(x for x in D if x in lookup)
    W=sorted(x for x in A if x in lookup)
    for x in V:
        for y in V:
            if x>=y or mul(x,y)!=mul(y,x):
                continue
            if not pass_pair(x,y):
                continue
            for w in W:
                if w in (x,y,mul(x,y)):
                    continue
                if mul(w,x)==mul(x,w) and mul(w,y)==mul(y,w):
                    print('  opposite',j,len(D),len(A),'classes',lookup[x],lookup[y],lookup[w],flush=True)
                    return
    raise ValueError('opposite triple')


def check(i,data):
    global one,mul,entry,cgens,lookup,cache,idx
    s.setup(i,data)
    idx=i
    one,mul=s.one,s.mul
    entry,cgens,lookup=s.entry,s.cgens,s.lookup
    cache={}
    require(not differences([],lambda x:x)-{one},'empty differences')
    require(pair({one,entry[0][0][0]}) is None,'cyclic control')
    if idx==2:
        reject(m22,{one})
    inner()
    outer()
    if i:
        for j,(cl,cg,c) in enumerate(entry):
            opposite(cl[0],j)


if __name__=='__main__':
    s.sys.stdout.reconfigure(newline='\n')
    files=('B5/eights.json','B6/rank-data.json','Shared/catalogue_data/words.json')
    data=[load(root/f,d) for f,d in zip(files,DIGESTS)]
    for i in (list(map(int,s.sys.argv[1:])) or [r[0] for r in s.CHOICES]):
        check(i,data)
