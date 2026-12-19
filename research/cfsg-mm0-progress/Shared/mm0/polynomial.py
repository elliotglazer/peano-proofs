"""Construct MM0 equality proofs for small polynomials over a commutative semiring."""
from deduce import *
from cyclic_proof import semiring
def ring_rules():
    semiring()
    x,y,t,u="xytu"
    ax("addAssoc",nat("x y t"),[],eq(add(add(x,y),t),add(x,add(y,t))))
    ax("mulAssoc",nat("x y t"),[],eq(mul(mul(x,y),t),mul(x,mul(y,t))))
    ax("mulComm",nat("x y"),[],eq(mul(x,y),mul(y,x)))
    ax("succAsAdd",nat("x"),[],eq(S(x),add(x,one)))
    for f,name in ((add,"addEq"),(mul,"mulEq")):
        ax(name,nat("x y t u"),[eq(x,y),eq(t,u)],eq(f(x,t),f(y,u)))
    x,y,t="v1","v2","v3"
    pf=then(mk("mulComm",x,add(y,t)),mk("distribute",y,t,x),
        cong(add,mk("mulComm",y,x),mk("mulComm",t,x)))
    declare("leftDist",pf,"v1 v2 v3")

def sides(f): return f.conclusion[1][1:]
def ident(x): return mk("reflexive",x)
def flipped(f): return closed(f,mk("eqSym",*sides(f)))
def then(*proofs):
    h=proofs[0]
    for f in proofs[1:]:
        a,t=sides(h)
        w,d=sides(f)
        assert t==w,(t,w)
        if a==t: h=f
        elif w!=d:
            # Empty-context transitivity by a proof of a conjunction.
            h=closed(h,introduce(chain(mk("ident",con(eq(a,t),eq(t,d))),mk("eqTrans",a,t,d))))
            h=closed(f,h)
    return h
def cong(op,f,g):
    return mk("addEq" if op==add else "mulEq",*sides(f),*sides(g),f,g)
def chainexpr(items,op,id0):
    if not items: return id0
    t=items[-1]
    for w in reversed(items[:-1]): t=op(w,t)
    return t
def mono(m): return chainexpr(m,mul,one)
def poly(p): return chainexpr(list(map(mono,p)),add,z)
def folding(op):
    fn=mono if op==mul else poly
    atom=(lambda s:s) if op==mul else mono
    comm="mulComm" if op==mul else "plusComm"
    assoc="mulAssoc" if op==mul else "addAssoc"
    unit=one if op==mul else z
    def unit_l(x):
        if op==mul: return mk("mulOneLeft",x)
        return then(mk("plusComm",z,x),mk("addZero",x))
    @lru_cache(None)
    def combine(a,b):
        # merge the two ordered operands
        if not a: return b,unit_l(fn(b))
        if not b: return a,then(mk(comm,fn(a),unit),unit_l(fn(a)))
        if a[0]>b[0]:
            out,pr=combine(b,a)
            return out,then(mk(comm,fn(a),fn(b)),pr)
        if len(a)==1: return a+b,ident(op(fn(a),fn(b)))
        out,pr=combine(a[1:],b)
        x=atom(a[0])
        return (a[0],)+out,then(mk(assoc,x,fn(a[1:]),fn(b)),cong(op,ident(x),pr))
    return combine
merge_m=folding(mul)
merge_p=folding(add)
@lru_cache(None)
def times(a,b):
    if not a: return (),mk("mulZeroLeft",poly(b))
    if not b: return (),then(mk("mulComm",poly(a),z),mk("mulZeroLeft",poly(a)))
    if len(a)==len(b)==1:
        m,pf=merge_m(a[0],b[0])
        return (m,),pf
    if len(a)>1:
        f=mk("distribute",mono(a[0]),poly(a[1:]),poly(b))
        x,xp=times(a[:1],b)
        y,yp=times(a[1:],b)
    else:
        f=use("leftDist",poly(a),mono(b[0]),poly(b[1:]))
        x,xp=times(a,b[:1])
        y,yp=times(a,b[1:])
    out,g=merge_p(x,y)
    return out,then(f,cong(add,xp,yp),g)

@lru_cache(None)
def normalized(t):
    if isinstance(t,str): return ((t,),),ident(t)
    if t==z: return (),ident(z)
    if t==one: return ((),),ident(one)
    if t[0]=="succ":
        v,f=normalized(add(t[1],one))
        return v,then(mk("succAsAdd",t[1]),f)
    a,fa=normalized(t[1])
    b0,fb=normalized(t[2])
    assert t[0] in ("add","mul")
    op=add if t[0]=="add" else mul
    p,g=(merge_p if op==add else times)(a,b0)
    return p,then(cong(op,fa,fb),g)
def ring(a,d):
    p,g=normalized(a)
    q,h=normalized(d)
    assert p==q,(a,d,p,q)
    return then(g,flipped(h))
def ri(k,x,y): return weaken(k.ctx,ring(x,y))
def plus(*xs): return reduce(add,xs)
def times_of(*xs): return reduce(mul,xs)
two=S(one)
if __name__=="__main__":
    add_rules()
    ring_rules()
    x,y,u,v="xyuv"
    declare("binom",ring(mul(add(x,y),add(x,y)),plus(mul(x,x),times_of(two,x,y),mul(y,y))),"x y")
    declare("unitProd",ring(mul(S(mul(v,y)),S(mul(u,y))),S(mul(plus(times_of(u,v,y),v,u),y))),"u v y")
    write("core")
