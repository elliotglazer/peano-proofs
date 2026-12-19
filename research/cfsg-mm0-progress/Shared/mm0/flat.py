"""Induction over a finite range of triples indexed by a single number.

This is the all-tables variant. The order comes first and both code fields
come from one finite rectangle. The original root may use arbitrary codes.
"""
from slots import *
import halfsize as mathlib

N,Blim,Cfix=mathlib.N,mathlib.W,mathlib.D0
box_names=[N,Blim,Cfix]
valid_box=mathlib.uniform(*box_names)
syntax=[check_syntax[0],*check_syntax[2:]]
def index_of(group): return mathlib.serial(Blim,*group)
def select(i,group):
    return all_of(valid_box,eq(index_of(group),i),copy_to(A,group))
def range_body(t):
    m,d,c=N0
    return be(S(N),m,be(S(Blim),d,be(S(Blim),c,t)))
def active(i): return range_body(select(i,N0))
def coded(i,w):
    hit=be(w,answer,dis(copy_to(ordinary,N0),P0))
    return range_body(con(select(i,N0),hit))
def check(i,w): return imp(active(i),coded(i,w))
def cumulative(i): return ex(R,ba(i,T,be(R,W,check(T,W))))
def valid_at(i,group):
    m,d,c=group
    return all_of(le(m,N),le(d,Blim),le(c,Blim),select(i,group))

before=cumulative(J)
selected=valid_at(J,G0)
progress=imp(con(before,selected),accept)
properties=imp(selected,accept)

def table_name(key,external,variables,free,facts,proof,note):
    bounded=list(external)
    unbound={e.split(":")[0] for e in free.split()}
    assert not set(bounded)&unbound
    fixed=unbound|set(bounded)
    kinds=vars_of(proof.conclusion).union(*(vars_of(g.conclusion) for g in facts))
    bounded+=sorted((kinds|set(variables))-fixed)
    schema(key,bounded,free,facts,proof,note)

def add_entry(ready):
    k=Block(before)
    goal=ex(W,check(J,W))
    def good(h):
        h.take(active(J),groupvars)
        info=chain(h.find(con(before,selected)),ready)
        yes=h.take(info,witness)
        cap=S(witness)
        h.keep(weaken(h.ctx,use("selfLess",witness)))
        certain=h.exists(be(cap,answer,dis(ordinary,P3)),[witness],yes)
        data=h.exists(coded(J,cap),G0,fork(h.find(select(J,G0)),certain))
        d=h.subproof()
        d.assume(active(J))
        return h.exists(goal,[cap],d.done(data))
    def dummy(h):
        d=h.subproof()
        d.assume(active(J))
        impossible=d.infer(mk("excluded",active(J),coded(J,z)),active(J),neg(active(J)))
        return h.exists(goal,[z],d.done(impossible))
    return conditional_scope(k,active(J),goal,good,dummy)

def flat_schedule():
    facts=b.assume(*syntax,pr(progress))
    with parameters(facts) as ren:
        step=add_entry(facts[-1])
        matrix=check(T,W)
        evidence=[prove_bd(matrix,{P0:facts[0]}),ren(T,J,matrix),ren(T,X,matrix),
                  ren(W,Y,check(J,W)),ren(W,U,check(X,W))]
        mapping={Q:matrix,QJ:check(J,W),QX:check(X,W),QJY:check(J,Y),QXU:check(X,U)}
        args=[mapping.get(v,v) for v,_,_,_ in varlist(b.rules["boundedPrefixes"][0])]
        all_prefix=mk("boundedPrefixes",*args,*evidence,step)
        assert all_prefix.conclusion==pr(al(I,cumulative(I)))
        prev=closed(all_prefix,mk("spec",I,J,cumulative(I),before,ren(I,J,cumulative(I))))
    final=closed(prev,introduce(facts[-1]))
    assert final.conclusion==pr(properties)
    free=nat(" ".join(box_names))+" "+formal_args(rest)
    table_name("completeRectangle",prefix_bound+N0+G0+[witness],[],free,facts,final,
               "Induct on the numerical address. Each active triple has its original output.")

def numerical_schedule():
    mathlib.extend(mathlib.sizes)
    prefixes()
    accepting()
    flat_schedule()
    return b

if __name__=="__main__":
    numerical_schedule()
    write("flatTest")
