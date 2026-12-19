"""Eliminate the pigeonhole import by existential induction on the length lost."""
from pigeon import *

def tiny(k,x,r):
    k.keep(k.fact("leZero",r))
    return k.keep(ll(k,z,r,x))

def contradiction():
    n0,b0,c0,v0="length origB origC origD".split()
    init=Bad(n0,b0,c0,v0)
    j="step"
    def guard(i): return con(init,le(i,n0))
    def matrix(i,t,d0,e,r):
        return con(eq(add(i,t),n0),Bad(t,d0,e,r))
    def start(k,q):
        return k.exists(q,[n0,b0,c0,v0],fork(ri(k,add(z,n0),n0),k.find(init)))
    def step(k,q,prev_guard,prev_formula):
        k.keep(k.fact("selfLess",j))
        k.keep(lelt(k,j,S(j),n0))
        upto(k,j,n0)
        t,d0,e,r="oldN oldCode oldStep oldHole".split()
        IH(k,prev_formula,prev_guard,"oldN oldCode oldStep oldHole")
        tiny(k,t,r)
        u="len0"
        k.take(result(k.find(lt(z,t)),"predExists",t,"prior"),u)
        f=change_to(k.find(Bad(t,d0,e,r)),lambda s:Bad(s,d0,e,r),sym(k.find(eq(S(u),t))))
        new=chain(f,use("smallerCounterexample",u,d0,e,r))
        b1,c1,a1="newCode newStep newHole".split()
        g=k.take(new,"newCode newStep newHole")
        a=change_to(k.find(eq(add(j,t),n0)),lambda s:eq(add(j,s),n0),sym(k.find(eq(S(u),t))))
        l=trans(ri(k,add(S(j),u),add(j,S(u))),a)
        return k.exists(q,[u,b1,c1,a1],fork(l,g))
    f=ex_ind("currentN currentB currentC currentD",n0,guard,matrix,start,step)
    k=Block(init)
    h=k.infer(f,init,k.fact("leSame",n0))
    u,r="finalN","finalD"
    k.take(h,"finalN finalB finalC finalD")
    pos=tiny(k,u,r)
    plus=result(pos,"addLt",z,u,n0)
    less=change_to(plus,lambda s:lt(s,add(n0,u)),k.fact("addZero",n0))
    out=k.done(result(fork(less,sym(k.find(eq(add(n0,u),n0)))),"contra",n0,add(n0,u),false))
    declare("noCounterexample",out,"length origB origC origD",
            "After n contractions a missing value would be strictly below zero.")

def beta_dense():
    H=window("offset","shift")
    k=Block(con(complete(H),injective(H)))
    i="target"
    goal=k.all(onto(H),i)
    def present(a): return a.find(goal)
    def absent(a):
        B,C="srcB","srcC"
        L=listed(B,C)
        eg=chain(a.find(complete(H)),use("betaWindow"))
        a.take(eg,"srcB srcC")
        link=Same(H,L)
        def back(h,x,r):
            return apply(right(h.inst(link,x,r)),h.find(L(x,r)))
        h=a.subproof()
        x,y,r="row0 row1 key".split()
        t=h.all(defined(n,n,L),x)
        h.take(h.inst(complete(H),x),r)
        value=apply(left(h.inst(link,x,r)),h.find(H(x,r)))
        tot=h.done(h.exists(t,[r],value))
        h=a.subproof()
        p=h.all(Inj(n,n,L),"row0 row1 key")
        h.assume(p[1])
        inj=h.done(apply(h.inst(injective(H),x,y,r),fork(back(h,x,r),back(h,y,r))))
        h=a.subproof()
        p=h.all(Miss(n,L,i),x)
        h.assume(p[1])
        there=h.exists(goal,[x],back(h,x,i))
        miss=h.done(h.infer(mk("excluded",goal,false),there,neg(goal)))
        absurd0=a.infer(use("noCounterexample",n,B,C,i),tot,inj,lt(i,n),miss)
        return false_from(a,absurd0,goal)
    f=k.done(conditional_scope(k,goal,goal,present,absent))
    declare("betaPigeonhole",f,"n b c offset shift",
            "Every total injective n-cell window taking values below n hits them all.")

def numerical_proofs():
    numbers()
    arrays()
    build_fall()
    contradiction()
    beta_dense()

if __name__=="__main__":
    numerical_proofs()
    write("core")
