"""A stalled Cayley search gives a proper normal product-closed predicate."""
from sequence import *
from cells import conjugated, units, rotate, inst, product, group_laws

R=row(B,C,a)
def inside(h): return seen(R,t,h)
def preserves(v):
    g,d,p,x,h="barG barD barP barX barH".split()
    return G("barG barD barP barX barH",
             imp(all_of(conjugated(v,g,d,p),inside(x),T(x,d,h)),inside(h)))
def closes(M):
    return G("x d h",imp(all_of(M("x"),M("d"),T("x","d","h")),M("h")))
def stable(M):
    return G("a g d prod",imp(all_of(M("a"),T("g","d","prod"),T("a","g","prod")),M("d")))
def full_domain():
    # Use variable v for the tested group element here. The anchor a is free.
    return G("V",imp(preserves("V"),inside("V")))
def step_in(k,v,g,d,p,x,h):
    premise=all_of(conjugated(v,g,d,p),inside(x),T(x,d,h))
    return k.keep(apply(k.inst(preserves(v),g,d,p,x,h),k.find(premise)))
def positive_size(k):
    k.keep(k.fact("zeroOne"))
    return k.keep(lo(k,z,one,n))
def protect_zero():
    k=Block(GT)
    g,d,p,x,h="gg dd pp xx hh".split()
    f=k.all(preserves(z),"gg dd pp xx hh")
    k.assume(f[1])
    positive_size(k)
    units(k,g)
    units(k,x)
    eq0=unique(k.find(T(z,g,g)),k.find(T(z,g,p)))
    f=change_to(k.find(T(g,z,g)),lambda v:T(g,z,v),eq0)
    e=apply(inst(k,"groupCancel",g,d,z,p),fork(k.find(T(g,d,p)),f))
    last=change_to(k.find(T(x,d,h)),lambda v:T(x,v,h),e)
    same=unique(k.find(T(x,z,x)),last)
    out=k.done(change_to(k.find(inside(x)),inside,same))
    declare("barrierZero",out,row_vars)

def protect_anchor():
    k=Block(contrary(frontier(R,t,a)))
    g,d,p,x,h="gg dd pp xx hh".split()
    f=k.all(preserves(a),"gg dd pp xx hh")
    k.assume(f[1])
    def yes(u): return u.find(inside(h))
    def no(u):
        j="priorJ"
        u.take(inside(x),j)
        present=u.exists(earlier(R,a,t,h),[j,x,d,g,p],
                         u.find(con(R(j,x),edge(a,x,h,d,g,p))))
        admission=u.exists(frontier(R,t,a),[h],fork(present,negative(u,inside(h))))
        return contradiction_from(u,admission,u.find(contrary(frontier(R,t,a))),inside(h))
    pf=k.done(conditional_scope(k,inside(h),inside(h),yes,no))
    declare("barrierAnchor",pf,row_vars)
def contained_in_seen():
    k=Block(all_of(GT,lt(z,t),R(z,z)))
    x="xx"
    f=k.all(full_domain(),x)
    k.assume(f[1])
    positive_size(k)
    units(k,x)
    k.keep(k.exists(inside(z),[z],k.find(R(z,z))))
    pf=k.done(step_in(k,x,z,x,x,z,x))
    declare("barrierSubset",pf,row_vars)
def product_protection():
    x,y,v,g,d,p,u,w="xx yy vv gg dd pp uu ww".split()
    k=Block(GT)
    rule=k.all(closes(preserves),"xx yy vv")
    k.assume(rule[1])
    f=k.all(rule[2],"gg dd pp uu ww")
    k.assume(f[1])
    i,j,l,r,m="conjI conjJ conjL conjR saved".split()
    k.take(inst(k,"conjugateExists",x,g),i+" "+l)
    k.take(inst(k,"conjugateExists",y,g),j+" "+r)
    condition=all_of(T(x,y,v),conjugated(x,g,i,l),conjugated(y,g,j,r),conjugated(v,g,d,p))
    k.keep(apply(inst(k,"productOfConjugates",x,y,v,g,i,j,d,l,r,p),k.find(condition)))
    product(k,u,i,m)
    rotate(k,u,i,j,m,d,w,False)
    step_in(k,x,g,i,l,u,m)
    f=step_in(k,y,g,j,r,m,w)
    pf=k.done(f)
    declare("barrierProduct",pf,row_vars)
def conjugation_protection():
    # The outer anchor remains free. Use different binder names from rank.mask.
    claim=G("vX vG vD vP",imp(all_of(preserves("vX"),T("vG","vD","vP"),
             T("vX","vG","vP")),preserves("vD")))
    x,g,y,p,h,d,q,u,w="xx gg yy pp hh dd qq uu ww".split()
    v,r="combinedG","combinedP"
    k=Block(GT)
    rule=k.all(claim,"xx gg yy pp")
    k.assume(rule[1])
    f=k.all(rule[2],"hh dd qq uu ww")
    k.assume(f[1])
    product(k,g,h,v)
    product(k,g,q,r)
    given=all_of(conjugated(x,g,y,p),conjugated(y,h,d,q),T(g,h,v),T(g,q,r))
    k.keep(apply(inst(k,"composeConjugators",x,g,y,p,h,d,q,v,r),k.find(given)))
    pf=k.done(step_in(k,x,v,d,r,u,w))
    declare("barrierConjugation",pf,row_vars)
def barriers():
    protect_zero()
    protect_anchor()
    contained_in_seen()
    product_protection()
    conjugation_protection()
if __name__=="__main__":
    extend(group_laws,barriers)
    write("reverse")
