"""General bounded selection, specialized below to binary masks.

The parameter Q is a formula with two possible free numerical labels.
The only premises concern formation and four capture-free renamings.
"""
from prefix import *
from arithmetic import common, ready, true, close_plain, conditional_scope
from vectors import residue_at, copy_before
import slots
from contextlib import contextmanager

length,cap,stride="listSize ceiling arrayStep".split()
base="arrayCode"
old,new="beforeB","afterB"
def required():
    return ba(length,T,be(cap,W,Q))
def pair_at(r,x,y,b0,c):
    return con(r,residue_at(b0,x,c,y))
def table(n0,b0,c):
    return ba(n0,T,be(cap,W,pair_at(Q,T,W,b0,c)))
env=con(ready(length,cap,stride),required())
def guard(i): return con(env,le(i,length))
def invariant(i): return ex(base,imp(guard(i),table(i,base,stride)))
def selected():
    return ex("choiceC",con(lt(z,"choiceC"),ex(base,table(length,base,"choiceC"))))
def domain(i): return ex(base,table(i,base,stride))

@contextmanager
def bind(dependencies,assumptions):
    assert not set(dependencies)&set(slots.foreign)
    slots.foreign.update(dependencies)
    try:
        with slots.parameters(assumptions) as ren:
            yield ren
    finally:
        for leaf in dependencies: del slots.foreign[leaf]

def shape(f,evidence):
    if f in evidence: return evidence[f]
    if not vars_of(f).intersection(evidence): return bounded(f)
    op,*args=f
    if op in ("bex","ball"):
        return mk("bdEx" if op=="bex" else "bdAll",*args,shape(args[-1],evidence))
    return mk({"imp":"bdImp","con":"bdAnd","dis":"bdOr"}[op],*args,
              *(shape(v,evidence) for v in args))

def given(k,name,*args):
    return weaken(k.ctx,use(name,*args))

def first():
    k=Block(true)
    g=k.subproof()
    g.assume(guard(z))
    h=g.subproof()
    f=h.all(table(z,z,stride),X)
    no=chain(h.find(lt(X,z)),use("noneLt",X,f))
    start=g.done(h.done(no))
    return close_plain(k.exists(invariant(z),[z],start))

def successor(ren):
    k=Block(invariant(J))
    def yes(u):
        u.keep(chain(u.find(le(S(J),length)),use("succLtIff",J,length)))
        u.keep(chain(u.find(lt(J,length)),use("ltWeaken",J,length)))
        f=u.take(invariant(J),old)
        previous=u.keep(apply(f,u.find(guard(J))))
        elem=u.take(u.inst(required(),J),Y)
        divs=u.infer(use("commonPrefix",J,length,stride),common(length,stride),le(J,length))
        small=u.infer(use("ltTrans",Y,cap,stride),lt(Y,cap),lt(cap,stride))
        fresh=u.infer(use("appendResidue",J,old,stride,Y,cap),divs,small)
        new_reads=u.take(fresh,new)
        h=u.subproof()
        goal=h.all(table(S(J),new,stride),X)
        def inside(a):
            prior=a.take(a.inst(previous,X),U)
            kept=apply(a.inst(copy_before(J,cap,stride,old,new),X,U),right(prior))
            return a.exists(goal,[U],fork(left(prior),kept))
        def last(a):
            p=be(cap,W,pair_at(Q,T,W,new,stride))
            pj=ren(T,J,p)
            px=ren(T,X,p)
            placed=a.exists(pj.conclusion[-1],[Y],fork(a.lift(elem),a.lift(left(new_reads))))
            return a.infer(mk("eqTransfer",T,J,X,p,val(placed),goal,pj,px),
                           sym(a.find(eq(X,J))),placed)
        cases=chain(h.find(le(X,J)),use("leCases",X,J))
        ok=h.done(h.cases(cases,inside,last))
        g=u.subproof()
        g.assume(guard(S(J)))
        return u.exists(invariant(S(J)),[new],g.done(ok))
    def no(u):
        g=u.subproof()
        r=g.assume(guard(S(J)))
        q=table(S(J),z,stride)
        f=g.infer(mk("excluded",val(r),q),r,("neg",val(r)))
        return u.exists(invariant(S(J)),[z],g.done(f))
    return conditional_scope(k,guard(S(J)),invariant(S(J)),yes,no)

def fixed_stride():
    facts=b.assume(*formation)
    with bind(depends,facts) as ren:
        p=invariant(I)
        matrix=shape(p[2],{Q:facts[0]})
        formed=mk("sigmaEx",base,p[2],mk("sigmaZero",p[2],matrix))
        def subst_at(t,key):
            return mk(key,I,t,p,invariant(t),ren(I,t,p))
        start=closed(first(),subst_at(z,"toAt"))
        step=chain(subst_at(J,"fromAt"),successor(ren),subst_at(S(J),"toAt"))
        every=mk("induct",I,J,p,formed,start,step)
        final=closed(every,subst_at(length,"spec"))
        k=Block(env)
        chosen=k.take(weaken(k.ctx,final),old)
        ok=apply(chosen,fork(k.find(env),given(k,"leSame",length)))
        pf=k.done(k.exists(domain(length),[old],ok))
    free=nat("listSize ceiling arrayStep")+" "+prefix_forms
    outer=prefix_bound+sorted(vars_of(pf.conclusion)-set(depends)-set(prefix_bound+[length,cap,stride]))
    schema("selectAtStride",outer,free,facts,pf,
           "Collect a bounded total relation at a supplied sufficiently divisible step.")

def any_stride():
    facts=b.assume(*formation)
    with bind(depends,facts):
        k=Block(required())
        k.take(given(k,"largeMultiple",length,cap),stride)
        p=k.infer(use("leLt",z,cap,stride),given(k,"leZero",cap),lt(cap,stride))
        ready_proof=k.infer(selfcall("selectAtStride",*facts),ready(length,cap,stride),required())
        pf=k.done(k.exists(selected(),[stride],fork(p,ready_proof)))
    free=nat("listSize ceiling")+" "+prefix_forms
    outer=prefix_bound+sorted(vars_of(pf.conclusion)-set(depends)-set(prefix_bound+[length,cap]))
    schema("boundedSelection",outer,free,facts,pf,
           "Every bounded total numerical relation has a beta-encoded choice array.")

def choice_theorems():
    fixed_stride()
    any_stride()
if __name__=="__main__":
    build()
    choice_theorems()
    write("selectTest")
