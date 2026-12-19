"""Grow the stride with the data. The new entry has no prior bound."""
from pairing import *
B,C,L,V="oldB oldC oldLen lastV".split()
PARS="oldB oldC oldLen lastV"
def beta(B,C,i,v):
    return residue_at(B,i,C,v)
def valid(B,C,L,V):
    return lambda i,h:con(imp(lt(i,L),beta(B,C,i,h)),imp(eq(i,L),eq(h,V)))
def copied(B,C,L,B1,C1):
    i,x="copyIndex","copyValue"
    return ba(L,i,ba(S(B),x,imp(beta(B,C,i,x),beta(B1,C1,i,x))))
def extended(B,C,L,V,B1,C1):
    return all_of(lt(z,C1),beta(B1,C1,L,V),copied(B,C,L,B1,C1))
def prefix_read(k,B,C,L,B1,C1,i,x,orig):
    seen=k.lift(orig)
    k.keep(k.infer(use("residueBound",B,mul(S(i),C),x),seen))
    return apply(k.inst(copied(B,C,L,B1,C1),i,x),seen)
def arbitrary_append():
    H=valid(B,C,L,V)
    length=S(L)
    cap=S(add(B,V))
    array_theorem("packExtension",PARS,length,cap,H)
    k=Block(true)
    i="slotNow"
    h=k.subproof()
    entry=h.all(defined(length,cap,H),i)
    def previous(a):
        x="oldResult"
        r=a.take(weaken(a.ctx,use("residueTotal",B,mul(S(i),C))),x)
        a.keep(a.fact("plusLe",B,V))
        a.keep(les(a,x,B,add(B,V)))
        g=a.subproof()
        g.assume(lt(i,L))
        f=g.done(g.lift(r))
        g=a.subproof()
        g.assume(eq(i,L))
        e=g.done(g.infer(mk("contra",i,L,eq(x,V)),lt(i,L),eq(i,L)))
        return a.exists(entry,[x],fork(f,e))
    def last(a):
        offset_right(a,B,V)
        g=a.subproof()
        g.assume(lt(i,L))
        f=g.done(g.infer(mk("contra",i,L,beta(B,C,i,V)),lt(i,L),eq(i,L)))
        g=a.subproof()
        g.assume(eq(i,L))
        return a.exists(entry,[V],fork(f,g.done(g.fact("reflexive",V))))
    supplied=h.done(h.cases(result(h.find(le(i,L)),"leCases",i,L),previous,last))
    D,A="outStride","outCode"
    k.take(chain(supplied,use("packExtension")),D)
    k.take(ex("encodedB",trace(length,cap,H,"encodedB",D)),A)
    t=trace(length,cap,H,A,D)
    h=k.subproof()
    p=h.all(copied(B,C,L,A,D),"readAt priorV")
    v,x="priorV","readAt"
    h.assume(p[1])
    upto(h,x,L)
    y="otherV"
    h.take(h.inst(t,x),y)
    r=apply(h.find(H(x,y)[1]),h.find(lt(x,L)))
    e=unique(r,h.find(beta(B,C,x,v)))
    preserved=h.done(change_to(h.find(beta(A,D,x,y)),lambda u:beta(A,D,x,u),e))
    h=k.subproof()
    h.keep(h.fact("leSame",L))
    h.take(h.inst(t,L),y)
    e=apply(h.find(H(L,y)[2]),h.fact("reflexive",L))
    now=h.done(change_to(h.find(beta(A,D,L,y)),lambda u:beta(A,D,L,u),e))
    goal=U("resultB resultC",extended(B,C,L,V,"resultB","resultC"))
    w=k.exists(goal,[A,D],join(k.find(lt(z,D)),now,preserved))
    declare("appendAny",close_plain(k.done(w)),PARS,
            "Append without an a priori cap. Every earlier read is reproduced, even if the stride changes.")

def numerical_data():
    basics()
    arbitrary_append()
if __name__=="__main__":
    extend(numerical_data)
    write("testList")
