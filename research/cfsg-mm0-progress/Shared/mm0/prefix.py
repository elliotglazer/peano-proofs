"""Prefix collection by a common bound, with an explicit MM0 formation proof.

Slot formulas are schematic. Every required renaming is an sf premise.
No premise postulates existence of a partial list or an induction step.
"""
import rank, deduce
from link import build
from deduce import *
from pilot import al, sg
from emit import Proof
from functools import lru_cache
from contextlib import contextmanager

I,J,T,W,R,X,Y,U,V="index position row cert credit freshRow freshCert oldCert oldCredit".split()
Q,QJ,QX,QJY,QXU="slot current another obtained earlier".split()
depends={Q:(T,W),QJ:(J,W),QX:(X,W),QJY:(J,Y),QXU:(X,U)}
prefix_bound=[I,J,T,W,R,X,Y,U,V]
prefix_forms=" ".join(q+":form."+".".join(dd) for q,dd in depends.items())
formation=[bd(Q),sf(T,J,Q,QJ),sf(T,X,Q,QX),sf(W,Y,QJ,QJY),sf(W,U,QX,QXU)]
def cells(length,credit):
    return ba(length,T,be(credit,W,Q))
def prefix(length):
    return ex(R,cells(length,R))
def here():
    return ex(W,QJ)
def enough():
    return imp(prefix(J),here())

@contextmanager
def schematic(assumptions):
    """For opaque leaves, never infer their dependencies from their names."""
    old=deduce.subst
    other=rank.sub
    known={p.conclusion[:4]:p for p in assumptions if p.conclusion[0]=="sf"}
    @lru_cache(None)
    def ren(i,t,f):
        if f in depends:
            if i in depends[f]: return known["sf",i,t,f]
            return mk("fixedF",i,t,f)
        if isinstance(f,str) or not vars_of(f).intersection(depends):
            return old(i,t,f)
        head=f[0]
        if i not in vars_of(f) and not any(i in depends[q] for q in vars_of(f) if q in depends):
            return mk("fixedF",i,t,f)
        if head in ("bex","ball"):
            _,m,h,p=f
            assert h!=i and h not in vars_of(t)
            a,d=ren(i,t,m),ren(i,t,p)
            return mk("subst"+head.capitalize(),i,h,t,m,a.conclusion[-1],p,d.conclusion[-1],a,d)
        if head=="ex":
            _,h,p=f
            assert h!=i and h not in vars_of(t)
            d=ren(i,t,p)
            return mk("substEx",i,h,t,p,d.conclusion[-1],d)
        raise ValueError((i,t,f))
    deduce.subst=rank.sub=ren
    try:
        yield ren
    finally:
        deduce.subst=old
        rank.sub=other

def schema(name,visible,free,assumptions,pf,note):
    """Share dummy bound slots across theorems, respecting all parameters."""
    judgment=[p.conclusion for p in assumptions]
    fixed=set(s.split(":")[0] for s in free.split())
    bound=list(visible)
    assert len(bound)==len(set(bound)) and not fixed.intersection(bound)
    live=set().union(*(vars_of(x) for x in judgment+[pf.conclusion]))
    assert live<=set(bound)|fixed,(name,live-set(bound)-fixed)
    assert not fixed.intersection(b.terms)
    layouts={}
    needed=0
    seen=set()
    def walk(p):
        nonlocal needed
        if p in seen: return
        seen.add(p)
        spare=[]
        if p.name in b.proofs:
            types,hyp,goal=b.rules[p.name]
            used=set().union(*(vars_of(t) for t in (*hyp,goal)))
            spare=[i for i,(v,sort,isbound,_) in enumerate(varlist(types))
                   if isbound and v not in used]
        layouts[p]=spare
        real=set().union(*(vars_of(t) for i,t in enumerate(p.args) if i not in spare))
        hidden=set()
        for d in free.split():
            v,parts=d.split(":")
            if v in real: hidden.update(parts.split(".")[1:])
        needed=max(needed,len((real|hidden)-fixed)+len(spare))
        for v in sorted(real-fixed):
            if v not in bound: bound.append(v)
        for child in p.proofs: walk(child)
    walk(pf)
    while len(bound)<needed:
        bound.append("filler"+str(len(bound)))
    assert len(bound)<=55,(len(bound),bound)
    assert not set(bound).intersection(b.terms)
    @lru_cache(None)
    def rep(p):
        slots=layouts[p]
        args=list(p.args)
        if slots:
            used=set().union(*(vars_of(t) for i,t in enumerate(args) if i not in slots))
            for d in free.split():
                v,parts=d.split(":")
                if v in used: used.update(parts.split(".")[1:])
            available=iter(v for v in bound if v not in used)
            for i in slots: args[i]=next(available)
        return Proof(p.conclusion,p.name,tuple(args),tuple(map(rep,p.proofs)))
    b.rule(name,words(bound)+" "+free,judgment,pf.conclusion,rep(pf),note)

def begin():
    h=Block(eq(z,z))
    p=h.all(cells(z,z),X)
    empty=chain(h.find(lt(X,z)),use("noneLt",X,p))
    k=Block(eq(z,z))
    return closed(mk("reflexive",z),k.exists(prefix(z),[z],h.done(empty)))

def advance(ren,next_entry):
    k=Block(prefix(J))
    entries=k.take(k.find(k.ctx),V)
    found=k.take(next_entry,Y)
    cap=add(V,S(Y))
    # V <= cap and Y < cap.
    old_limit=k.keep(weaken(k.ctx,use("plusLe",V,S(Y))))
    yless=weaken(k.ctx,use("selfLess",Y))
    greater=weaken(k.ctx,use("plusLe",S(Y),V))
    same=weaken(k.ctx,use("plusComm",S(Y),V))
    greater=change_to(greater,lambda x:le(S(Y),x),same)
    k.keep(chain(fork(yless,greater),use("ltLe",Y,S(Y),cap)))
    h=k.subproof()
    goal=h.all(cells(S(J),cap),X)
    def earlier(a):
        q=a.take(a.inst(entries,X),U)
        a.keep(chain(fork(a.find(lt(U,V)),a.lift(old_limit)),use("ltLe",U,V,cap)))
        return a.exists(goal,[U],q)
    def last(a):
        exists=a.exists(be(cap,W,QJ),[Y],found)
        p=be(cap,W,Q)
        sfj,sfx=ren(T,J,p),ren(T,X,p)
        return a.infer(mk("eqTransfer",T,J,X,p,val(exists),goal,sfj,sfx),
                       sym(a.find(eq(X,J))),exists)
    dich=chain(h.find(le(X,J)),use("leCases",X,J))
    filled=h.done(h.cases(dich,earlier,last))
    return k.done(k.exists(prefix(S(J)),[cap],filled))

def prefix_proof():
    facts=b.assume(*formation,pr(enough()))
    with schematic(facts) as ren:
        formed=mk("bdEx",R,W,Q,facts[0])
        formed=mk("bdAll",I,T,be(R,W,Q),formed)
        ok=mk("sigmaEx",R,cells(I,R),mk("sigmaZero",cells(I,R),formed))
        def subst_at(arg,key):
            return mk(key,I,arg,prefix(I),prefix(arg),ren(I,arg,prefix(I)))
        initial=closed(begin(),subst_at(z,"toAt"))
        step=chain(subst_at(J,"fromAt"),advance(ren,facts[-1]),subst_at(S(J),"toAt"))
        result=mk("induct",I,J,prefix(I),ok,initial,step)
    schema("boundedPrefixes",prefix_bound,prefix_forms,facts,result,
           "A witness bound for every prefix follows from correctness at the next slot.")

def selfcall(name,*proofs):
    names=[v[0] for v in varlist(b.rules[name][0])]
    return mk(name,*names,*proofs)
def every_position():
    facts=b.assume(*formation,pr(enough()))
    all_good=selfcall("boundedPrefixes",*facts)
    with schematic(facts) as ren:
        prev=closed(all_good,mk("spec",I,J,prefix(I),prefix(J),ren(I,J,prefix(I))))
    at_j=closed(prev,facts[-1])
    pf=mk("close",J,here(),at_j)
    schema("allSlots",prefix_bound,prefix_forms,facts,pf,
           "Every slot, including the final slot of a nonempty finite ordering, gets a witness.")

def prefixes():
    prefix_proof()
    every_position()
if __name__=="__main__":
    build(False)
    prefixes()
    write("small")
