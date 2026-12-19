"""MM0 proofs of signed integer row identities, preserving the individual letters.

Represent a signed quantity by the difference of two independent naturals.
A letter 2*j uses v(2*j) on the left and v(2*j+1) on the right. Invert a
letter by toggling the low bit. No subtraction or word operation is primitive.
"""
from link import (initial,order_proofs,eliminate,ring,ri,declare,b,use,eq,add,mul,S,z,
                  one,pr,imp,nat,words,Block,con,trans,sym,follow,congr,change_to,
                  result,change,closed,chain,fork,val,all_of,mk,write)
from polynomial import ident,flipped,then,cong,sides
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import json,sys

def read_data():
    path=Path(__file__).resolve().parent.parent/"catalogue_data"
    w=(path/"words.json").read_bytes()
    c=(path/"inverses.jsonl").read_bytes()
    assert sha256(w).hexdigest()=="49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198"
    assert sha256(c).hexdigest()=="4248efc9742a724e579a272bbe6d3a5094c666b4199a3171e1e294290c903311"
    rows=json.loads(w)["rows"]
    certs=[json.loads(t) for t in c.splitlines()]
    assert len(rows)==len(certs)==26
    for r,(name,c) in zip(rows,certs):
        assert r["name"]==name and r["generators"]==len(c)
        assert all(v and all(0<=j<2*len(c) for j in v) for v in r["words"])
        for row in c:
            assert row and all(0<=i<len(r["words"]) and m for i,m in row)
            assert [i for i,_ in row]==sorted({i for i,_ in row})
    return rows,certs

def residue(x,y,u,v,d):
    return eq(add(x,mul(u,d)),add(y,mul(v,d)))

def laws():
    a,b0,c,d,e,f,g,h,m,k,x,y="abcd efgh mkxy".replace(" ","")
    # These small ring equalities are proved before the arithmetic linker runs.
    def permute(label,vs,p,q):
        declare(label,ring(p,q)," ".join(vs))
    permute("crossPairs","abcd",add(add(a,b0),add(c,d)),add(add(a,c),add(b0,d)))
    permute("slideL","abc",add(a,add(b0,c)),add(add(a,b0),c))
    permute("slideR","abc",add(add(a,b0),c),add(a,add(b0,c)))
    def lift(q,ls,p,rs):
        i,j=val(p)[1:]
        return follow(ri(q,ls,i),p,ri(q,j,rs))
    r=residue(a,b0,c,d,m)
    s=residue(e,f,g,h,m)
    q=Block(con(r,s))
    first=congr(q,lambda t:add(t,s[1]),q.find(r))
    second=congr(q,lambda t:add(r[2],t),q.find(s))
    t=residue(add(a,e),add(b0,f),add(c,g),add(d,h),m)
    declare("residueSum",lift(q,t[1],trans(first,second),t[2]),"a b c d e f g h m")
    q=Block(r)
    t=residue(mul(k,a),mul(k,b0),mul(k,c),mul(k,d),m)
    f0=congr(q,lambda t:mul(k,t),q.find(r))
    declare("residueScale",lift(q,t[1],f0,t[2]),"a b c d m k")
    # If P + y = N + x and P + c*m = N + d*m, then x + c*m = y + d*m.
    v=eq(add(a,y),add(b0,x))
    q=Block(con(r,v))
    first=congr(q,lambda t:add(t,mul(c,m)),sym(q.find(v)))
    second=congr(q,lambda t:add(t,y),q.find(r))
    t=residue(x,y,c,d,m)
    w=lift(q,add(t[1],b0),trans(first,trans(ri(q,val(first)[2],val(second)[1]),second)),add(t[2],b0))
    goal=imp(eq(add(t[1],"ci"),add(t[2],"ci")),t)
    cancel=closed(mk("cancelRight","ci","cj",t[1],t[2]),change("ci",b0,goal,"spec"))
    declare("residueExtract",chain(w,cancel),"a b c d m x y")

def balanced(xs,op=add):
    if len(xs)==1: return xs[0]
    assert xs
    k=len(xs)//2
    return op(balanced(xs[:k],op),balanced(xs[k:],op))

@lru_cache(None)
def tree(xs):
    """Canonical sum for a sorted sequence of variable indices."""
    if len(xs)==1: return "v"+str(xs[0])
    if xs[0]==xs[-1]: k=len(xs)//2
    else:
        pivot=(xs[0]^xs[-1]).bit_length()
        top=((xs[0]>>pivot)<<pivot)+(1<<(pivot-1))
        k=next(i for i,v in enumerate(xs) if v>=top)
    return add(tree(xs[:k]),tree(xs[k:]))

@lru_cache(None)
def merge(xs,ys):
    """Prove tree(xs) + tree(ys) = tree(sorted(xs+ys)), using a shared binary trie."""
    a,c=tree(xs),tree(ys)
    zs=tuple(sorted(xs+ys))
    if tree(zs)==add(a,c): return ident(tree(zs))
    if xs[0]==ys[0]==xs[-1]==ys[-1]:
        cut=len(zs)//2
        if len(xs)>cut:
            l,r=xs[:cut],xs[cut:]
            return then(cong(add,flipped(merge(l,r)),ident(c)),use("slideR",tree(l),tree(r),c),
                        cong(add,ident(tree(l)),merge(r,ys)))
        l,r=ys[:cut-len(xs)],ys[cut-len(xs):]
        return then(cong(add,ident(a),flipped(merge(l,r))),use("slideL",a,tree(l),tree(r)),
                    cong(add,merge(xs,l),ident(tree(r))))
    depth=(zs[0]^zs[-1]).bit_length()
    mid=((zs[0]>>depth)<<depth)+(1<<(depth-1))
    def cut(t):
        i=next((i for i,v in enumerate(t) if v>=mid),len(t))
        return t[:i],t[i:]
    l,r=cut(xs)
    u,v=cut(ys)
    if not l or not v:
        return then(use("plusComm",a,c),merge(ys,xs))
    if not r:
        assert u
        return then(use("slideL",a,tree(u),tree(v)),cong(add,merge(l,u),ident(tree(v))))
    if not u:
        return then(use("slideR",tree(l),tree(r),c),cong(add,ident(tree(l)),merge(r,v)))
    return then(use("crossPairs",tree(l),tree(r),tree(u),tree(v)),
                cong(add,merge(l,u),merge(r,v)))

def combine(x,y):
    xs,p=x
    ys,q=y
    return tuple(sorted(xs+ys)),then(cong(add,p,q),merge(xs,ys))

@lru_cache(None)
def letters(w):
    if len(w)==1: return w,ident(tree(w))
    k=len(w)//2
    return combine(letters(w[:k]),letters(w[k:]))

def numeral(m):
    t=z
    for _ in range(m): t=S(t)
    return t

@lru_cache(None)
def scale(m,w):
    xs,p=letters(w)
    raw=sides(p)[0]
    if m==1: return xs,then(use("mulOneLeft",raw),p)
    zs,q=combine(scale(m-1,w),letters(w))
    return zs,then(use("mulStep",numeral(m-1),raw),q)

def letter(i): return "v"+str(i)
def quotient(i,side): return ("s" if side==0 else "t")+str(i)
def symbol(i,j): return "wordIdentity"+str(i)+"g"+str(j)
def effect(i,j): return "residueRow"+str(i)+"g"+str(j)
def row_identity(i,j,relators,coefficients):
    def side(bit):
        terms=[scale(abs(m),tuple(l^bit^(m<0) for l in relators[r])) for r,m in coefficients]
        return combine(balanced(terms,combine),letters((2*j+(1-bit),)))
    xs,p=side(0)
    ys,q=side(1)
    assert xs==ys,(i,j,xs,ys)
    f=then(p,flipped(q))
    assert f.conclusion==pr(eq(sides(p)[0],sides(q)[0]))
    return f

def residue_proof(i,j,relators,coefficients,variables):
    m="width"
    def pair(r):
        w=relators[r]
        return (balanced([letter(t) for t in w]),balanced([letter(t^1) for t in w]),
                quotient(r,0),quotient(r,1))
    pairs=[pair(r) for r,_ in coefficients]
    facts=[residue(*g,m) for g in pairs]
    ctx=balanced(facts,con)
    q=Block(ctx)
    def weighted(t,f,w):
        p=q.find(f)
        if w<0:
            t=(t[1],t[0],t[3],t[2])
            p=sym(p)
        k=numeral(abs(w))
        s=tuple(mul(k,a) for a in t)
        return s,chain(p,use("residueScale",*t,m,k))
    def combine_pairs(u,v):
        (g,p),(h,r)=u,v
        t=tuple(map(add,g,h))
        return t,chain(fork(p,r),use("residueSum",*g,*h,m))
    t,p=balanced([weighted(t,f,w) for t,f,(_,w) in zip(pairs,facts,coefficients)],combine_pairs)
    row=use(symbol(i,j),*variables)
    x,y=letter(2*j),letter(2*j+1)
    from deduce import weaken
    out=chain(fork(p,weaken(ctx,row)),use("residueExtract",*t,m,x,y))
    assert val(out)==residue(x,y,t[2],t[3],m)
    return out

def unite(p,q):
    from deduce import weaken
    s=p.conclusion[1]
    return closed(p,fork(mk("ident",s),weaken(s,q)))
def close_group(i,all_vars,components):
    th="cyclicImages"+str(i)
    result=balanced(components,unite)
    declare(th,result," ".join(all_vars),
            "Implications for every generator of presentation "+str(i)+".")
    return use(th,*all_vars)

def build_catalogue(count=26,verbose=False):
    initial()
    order_proofs()
    laws()
    eliminate()
    data,inverses=read_data()
    combined=[]
    for i,(r,(name,cert)) in enumerate(zip(data[:count],inverses)):
        if verbose: print(i,name,len(cert),flush=True)
        v=[letter(l) for l in range(2*len(cert))]
        out=[]
        args=v+["width"]
        for j,row in enumerate(cert):
            f=row_identity(i,j,r["words"],row)
            declare(symbol(i,j),f," ".join(v),
                    name+" generator "+str(j)+", signed relator combination.")
            p=residue_proof(i,j,r["words"],row,v)
            vs=v+["width"]+[quotient(l,u) for l,_ in row for u in range(2)]
            declare(effect(i,j),p," ".join(vs),
                    "Every assignment satisfying the specified congruences satisfies this one.")
            out.append(use(effect(i,j),*vs))
            args+=vs[len(v)+1:]
        combined.append(close_group(i,list(dict.fromkeys(args)),out))
    from deduce import vars_of
    result=balanced(combined,unite)
    declare("allCyclicImages",result," ".join(sorted(vars_of(result.conclusion))),
            "All row implications in catalogue order, with freely instantiable natural variables.")
    return b

if __name__=="__main__":
    size=int(sys.argv[1]) if len(sys.argv)>1 else 26
    build_catalogue(size,True)
    write("word_sums" if size==26 else "words_mini")
