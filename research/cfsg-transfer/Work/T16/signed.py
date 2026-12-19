"""Four and fixed involution tests on literal simple presentation inputs."""
import sys
from pathlib import Path
from hashlib import sha256

root = Path.cwd()
base = root / 'HighRank' / 'balance'
sys.path.insert(0, str(base))
if sha256((base/'small_images.py').read_bytes()).hexdigest() != '12e61adcc25baec8ab9fc668cd6154d1f6c72c3357b26e12ceed09657169f4c1':
    raise ValueError("small_images.py digest")
import small_images as si
from small_images import (require, inv, power, order, evaluate, conjugate, closure,
                          outer_test, check_tuple, cover_involutions,
                          orbit, classes, reject, load, CHOICES, DIGESTS, operations)


def setup(idx, data):
    global mul, one, total, gens, pairs, entry, name, pmin, out, cgens, lookup
    first, second, raw = data
    rec = next(rec for rec in CHOICES if rec[0] == idx)
    _, name, seed, *choice = rec
    row = raw['rows'][idx]
    require(name == row['name'], 'row label')
    one, mul, gens = operations(name,first,second)
    si.one, si.mul = one,mul
    letters = check_tuple(gens,row)
    h = evaluate(seed,dict(zip('aAbB',letters)))
    total,entry=cover_involutions(power(h,order(h)//2),gens)
    print(name,idx,'total',total, flush=True)
    out,pairs=outer_test(total,entry,choice)
    pmin=max(x for x in range(2,32) if all(x%p for p in range(2,x)) and total%x==0)
    lookup={t:i for i,(cl,cg,c) in enumerate(entry) for t in cl}
    cgens=[]
    for j,(cl,cg,c) in enumerate(entry):
        D = closure(g for g in sorted(c) if order(g)%2)
        cgens.append((D, orbit(cl[0],gens,transport=True)[1]))
        print('  centralizer',j,len(c),'odd-gen',len(D[1]),'Q8',hasQ(c),flush=True)


def hasQ(C):
    seen={}
    for x in sorted(C):
        y=mul(x,x)
        if y!=one and mul(y,y)==one:
            same=seen.setdefault(y,[])
            for b in same:
                xy=mul(x,b)
                if mul(xy,xy)==y:
                    return True
            same.append(x)
    return False


def oddgens(x):
    j=lookup[x]
    ((cg,C),tr)=cgens[j]
    t,u=tr[x]
    return [conjugate(t,h,u) for h in cg]


def sufficient(t,extra):
    j=lookup[t]
    d,c=cgens[j][0]
    gens1=list(d)+[g for g in extra if g not in c]
    cap=total//(pmin*len(c))
    o,_=orbit(t,gens1,limit=cap)
    return len(o)>cap,len(o),cap


def transport(t,y):
    j=lookup[t]
    a,b=cgens[j][1][t]
    d,e=cgens[j][1][y]
    return mul(d,b),mul(a,e)


def pass_pair(a,b):
    require(a!=b and mul(a,b)==mul(b,a),'four')
    return sufficient(a,oddgens(b)+oddgens(mul(a,b)))[0]


def centralizer_at(f):
    x,y=cgens[lookup[f]][1][f]
    return sorted(conjugate(x,u,y) for u in entry[lookup[f]][2])


def spread(t,u):
    # Orbit differences in one fixed group.
    B=orbit(u,oddgens(t))[0]
    A=closure(mul(u,k) for k in B)[1]
    require(t in A,'missing central difference')
    E=closure([t]+B)[1]
    require(len(E) in (8,16) and all(mul(g,g)==one for g in E),'not elementary')
    return E


def partner(E):
    # An adjacent pair certified to generate, with a four fixing f on a lift.
    V=sorted(E-{one})
    for f in V:
        C=centralizer_at(f)
        L=closure(sorted(E)+oddgens(f)+[g for g in C if mul(g,g)==f])[1]
        for y in C:
            if y in E or lookup.get(y)!=lookup[f] or y not in L:
                continue
            if not any(order(mul(e,y))%4==0 for e in V):
                continue
            x,z=transport(f,y)
            B={conjugate(x,e,z) for e in E}
            if len(B&L)>=4 and pass_pair(f,y):
                print('    spread',len(E),'lifted',len(L),'fixed',len(B&L))
                return
    raise ValueError('no partner')


def narrow(t,u):
    # The other orbit on row 4.
    C=centralizer_at(t)
    V={one,t,u,mul(t,u)}
    swaps=[h for h in C if mul(h,h)==t and mul(h,u)!=mul(u,h)]
    require(swaps and all(conjugate(h,u,inv(h))==mul(t,u) for h in swaps),'swap')
    require(closure(oddgens(t)+swaps)[1]==set(C),'square-root coverage')
    W=[]
    for y in C:
        if y in V or lookup.get(y)!=lookup[t]:
            continue
        x,z=transport(t,y)
        b=conjugate(x,u,z)
        if mul(b,t)==mul(t,b) and pass_pair(t,y):
            W.append(y)
    D=closure(W)[1]
    require(V<=D,'missing narrow four')
    print('    narrow',len(swaps),'neighbors',len(W),'generated',len(D))


def inner():
    for j,(cl,cg,c) in enumerate(entry):
        t=cl[0]
        for orb in classes(sorted(y for y in c if y!=t and y in lookup),cg):
            u=orb[0]
            tu=mul(t,u)
            if j>min(lookup[u],lookup[tu]):
                continue
            ok,n,b=sufficient(t,oddgens(u)+oddgens(tu))
            print('  inner',[j,lookup[u],lookup[tu]],len(orb),ok,n,b,flush=True)
            if ok:
                continue
            require(j==lookup[u]==lookup[tu],'mixed failure')
            if name=='J2':
                require(j==0 and len(orb)==1,'J2 shape')
                require(all(mul(u,h)==mul(h,u) for h in c),'not central')
            elif name=='M24' and j==1:
                require(len(orb)==2 and tu in orb,'narrow shape')
                for a,d in ((t,u),(u,t),(tu,t)):
                    narrow(a,d)
            else:
                require(name in ('M22','M23','M24') and j==0,'unexpected failure')
                for a,d in ((t,u),(u,t),(tu,t)):
                    partner(spread(a,d))


def fixed_quaternion(C, fn):
    # A stabilized quaternion sign.
    seen={}
    for a in sorted(C):
        t=mul(a,a)
        if t==one or mul(t,t)!=one or fn(t)!=t:
            continue
        b=fn(a)
        if b in (a,mul(t,a)):
            same=seen.setdefault(t,[])
            for d in same:
                v=mul(a,d)
                if mul(v,v)==t:
                    return True
            same.append(a)
        else:
            require(mul(b,b)==t and fn(b)==a,"action")
            v=mul(a,b)
            if mul(v,v)==t:
                return True
    return False


def innerautomorphism(h):
    ih=inv(h)
    return lambda v: conjugate(h,v,ih)


def automorphism():
    x,y,z,d,keep,source=pairs
    c=entry[lookup[x]][2]
    inner={conjugate(h,z,inv(h)) for h in c if mul(h,y)==mul(y,h)}
    require(len(inner)==d and inner<=set(keep),"pair stabilizer")
    w=next(a for a in keep if a not in inner)
    trans={x:(one,one,one,one)}
    image={one:one}
    pgens=[]
    q=[x]
    for r in q:
        u,iu,v,iv=trans[r]
        for a,b in zip((x,y,z),(x,y,w)):
            s=conjugate(a,r,a)
            if s not in trans:
                trans[s]=(mul(a,u),mul(iu,a),mul(b,v),mul(iv,b))
                q.append(s)
            else:
                _,ti,_,ti1=trans[s]
                g=mul(mul(ti,a),u)
                if g in image:
                    continue
                pgens.append((g,mul(mul(ti1,b),v)))
                queue=list(image)
                for m in queue:
                    for h,h1 in pgens:
                        k=mul(m,h)
                        if k not in image:
                            image[k]=mul(image[m],h1)
                            queue.append(k)
                            require(len(queue)<=len(c),"centralizer width")
    require(q==source and set(image)==c,"outer domain")
    def fn(h):
        r=conjugate(h,x,inv(h))
        _,i,j,_=trans[r]
        return mul(j,image[mul(i,h)])
    require(tuple(map(fn,(x,y,z)))==(x,y,w),"outer triple")
    return fn


def adjusted(fn,k):
    f=innerautomorphism(k)
    return lambda h:f(fn(h))


def samples(gamma,n=160):
    # Deterministic words, each checked directly.
    elements=[]
    g=one
    state=3141592
    for i in range(n):
        for _ in range(7):
            state=(1664525*state+1013904223)%2**32
            g=mul(g,gens[state>>31])
        a=mul(inv(g),gamma(g))
        m=order(a)
        h=mul(g,power(a,(m+1)//2)) if m%2 else power(a,m//2)
        require(gamma(h)==h,"fixed sample")
        elements.append(h)
    return elements


def odd(samples):
    for s in samples:
        e=order(s)
        if e>1 and e%2:
            yield s
    for x,y in zip(samples,samples[1:]):
        a=mul(x,y)
        e=order(a)
        if e>1 and e%2:
            yield a


def fixedtest(fn,t,j):
    c=entry[j][2]
    if fixed_quaternion(c,fn):
        return "Q"
    for y in sorted(c):
        if y in lookup and y!=t and fn(y)==y:
            h,hi=cgens[lookup[y]][1][y]
            if fixed_quaternion(entry[lookup[y]][2],lambda a: conjugate(hi,fn(conjugate(h,a,hi)),h)):
                return "Q"
    return "-"


def twelve(t,h,j):
    C=entry[j][2]
    Y=[]
    for y,iy in cgens[j][1].values():
        for a in sorted(C):
            v=mul(y,a)
            if h(v)==v:
                Y.append(v)
    require(len(Y)==120 and any(order(mul(a,b))==5 for a in Y if order(a)==2
                                for b in Y if order(b)==3),'fixed perfect pair')
    return set(Y)


def negative(idx,row):
    reject(check_tuple,(one,one),row)
    reject(check_tuple,gens,dict(generators=2,words=[[0]]))
    reject(cover_involutions,one,gens)
    reject(pass_pair,entry[0][0][0],entry[0][0][0])
    require(not sufficient(entry[0][0][0],[])[0],'empty generation')
    if idx==2:
        reject(spread,entry[0][0][0],entry[0][0][0])
    print('  controls OK')


def outer():
    for j,(cl,cg,c) in enumerate(entry):
        t=cl[0]
        if name=='J1':
            require(all(mul(h,h)!=one or h==one or h in lookup for h in c),'J1 involutions')
            require(all(order(h)!=4 for h in c),'J1 Sylow')
            si.odd_check(cg,c)
            print('  elementary Sylow, trivial odd core')
        else:
            require(fixedtest(innerautomorphism(t),t,j)=='Q','inner invariant Q')
    if out==1:
        return
    fn=automorphism()
    for j,(cl,cg,c) in enumerate(entry):
        t=cl[0]
        r=cgens[j][1][fn(t)][1]
        f=adjusted(fn,r)
        require(f(t)==t,'outer adjustment')
        seen=set()
        moves=[(k,inv(f(k))) for k in cg]
        squares=0
        classes2=[]
        for b in sorted(c):
            if b in seen:
                continue
            orb=[b]
            seen.add(b)
            for a in orb:
                for u,v in moves:
                    e=conjugate(u,a,v)
                    if e not in seen:
                        orb.append(e)
                        seen.add(e)
            h=adjusted(f,b)
            sq=tuple(h(h(a)) for a in gens)
            if sq==tuple(conjugate(t,a,t) for a in gens):
                squares+=len(orb)
            if sq!=tuple(gens):
                continue
            m=adjusted(h,t)
            extra=list(odd(samples(h)))+list(odd(samples(m)))
            ok,n,cap=sufficient(t,extra)
            q=fixedtest(h,t,j)
            if name=='M12':
                Y=twelve(t,h,j)
                if not ok:
                    require(j==1 and len(orb)==2 and Y==twelve(t,m,j) and Y<=c,'M12 form')
                    print('    M12 bad |C|',len(Y),'fixed D',len(cgens[j][0][1]&Y))
                q="P"
            else:
                require(ok and q=='Q','outer action')
            classes2.append((len(orb),int(ok),n,q))
        require(seen==c,"coset coverage")
        print('  outer',j,'square roots',squares,'involutions',classes2,flush=True)


def main(args):
    files=('B5/eights.json','B6/rank-data.json','Shared/catalogue_data/words.json')
    data=[load(root/f,d) for f,d in zip(files,DIGESTS)]
    for i in (list(map(int,args)) or [r[0] for r in CHOICES]):
        setup(i,data)
        negative(i,data[2]['rows'][i])
        inner()
        outer()

if __name__=="__main__":
    sys.stdout.reconfigure(newline='\n')
    main(sys.argv[1:])
