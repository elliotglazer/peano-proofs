"""Cardinality comparison for arbitrary numerical masks."""
from prnative import *
from prunique import common_read

zeroCount=Program("countBase",2,"zero")
tick=Program("countRule",4,"countStep")
howMany=Program("maskCount",3,"rec",(zeroCount,tick))

def incl(P,Q,n0):
    i="point"
    return ba(n0,i,imp(beta(*P,i,one),beta(*Q,i,one)))

def summary(P,Q,n0,x,y):
    return all_of(le(x,y),le(y,n0),imp(eq(x,y),incl(Q,P,n0)))
def inc(P,i,x,r): return tick.graph((*P,i,x),r,z)
def out(P,n0,x): return howMany.holds((*P,n0),x)
P=("maskB","maskC")
Q=("otherB","otherC")
pn="maskB maskC otherB otherC sizeN"
nn="sizeN"

def local_comparison():
    i=nn
    x,y,r,s="valueI otherI valueS otherS".split()
    p,q=beta(*P,i,one),beta(*Q,i,one)
    f,g=inc(P,i,x,r),inc(Q,i,y,s)
    k=Block(all_of(le(x,y),le(y,i),imp(p,q),f,g))
    def change(r,s):
        return all_of(le(r,s),le(s,S(i)),imp(eq(r,s),con(eq(x,y),imp(q,p))))
    goal=change(r,s)
    def known(a,yes,both):
        left_num=S(x) if yes else x
        right_num=S(y) if both else y
        if yes: assert both
        hf=apply(a.find(f[1] if yes else f[2]),a.find(p if yes else contrary(p)))
        hg=apply(a.find(g[1] if both else g[2]),a.find(q if both else contrary(q)))
        if yes:
            low=result(a.find(le(x,y)),"nextLe",x,S(y))
        elif both: low=upto(a,x,S(y))
        else: low=a.find(le(x,y))
        high=result(a.find(le(y,i)),"nextLe",y,S(i)) if both else upto(a,y,S(i))
        h=a.subproof()
        same=h.assume(eq(left_num,right_num))
        if yes:
            old=result(same,"inj",x,y)
            rec=fork(old,imply(h,q,p))
        elif both:
            rec=h.infer(mk("contra",x,S(y),con(eq(x,y),imp(q,p))),le(x,y),same)
        else:
            rec=fork(same,vacuous(h,q,p))
        data=join(low,high,h.done(rec))
        now=change_to(data,lambda l:change(l,right_num),sym(hf))
        return change_to(now,lambda l:change(r,l),sym(hg))
    def grows(a):
        a.keep(apply(a.find(imp(p,q)),a.find(p)))
        return known(a,True,True)
    def stays(a):
        a.keep(negative(a,p))
        def no(h):
            h.keep(negative(h,q))
            return known(h,False,False)
        return conditional_scope(a,q,goal,lambda h:known(h,False,True),no)
    result0=conditional_scope(k,p,goal,grows,stays)
    declare("countOneMore",result0,pn+" valueI otherI valueS otherS")

def extend_inclusion(k,P,Q,i,prior,last):
    h=k.subproof()
    j="checkIndex"
    p=h.all(incl(P,Q,S(i)),j)
    def done(a):
        return change_to(a.lift(last),lambda l:imp(beta(*P,l,one),beta(*Q,l,one)),sym(a.find(eq(j,i))))
    return h.done(h.cases(result(h.find(le(j,i)),"leCases",j,i),
                          lambda a:a.inst(prior,j),done))

def count_comparison():
    f=howMany
    B,C,D,E,w,t="lhsB lhsC rhsB rhsC lhsW rhsW".split()
    x,y="readX","readY"
    u,v,r,s,h,e="oldX oldY newX newY lhsT rhsT".split()
    n0=nn
    l,r0=f.initial(P,w,B,C),f.initial(Q,t,D,E)
    a,d=f.rows(P,n0,w,B,C),f.rows(Q,n0,t,D,E)
    include=incl(P,Q,n0)
    env=all_of(l,r0,a,d,include)
    def claim(i):
        tip=imp(con(beta(B,C,i,"lhs"),beta(D,E,i,"rhs")),summary(P,Q,i,"lhs","rhs"))
        return imp(con(env,le(i,n0)),ba(S(B),"lhs",ba(S(D),"rhs",tip)))
    def start(k,i):
        p=k.all(claim(i)[2],x+" "+y)
        k.assume(p[1])
    def end(k,i,old):
        left0=unique(k.find(beta(B,C,i,r)),k.find(beta(B,C,i,x)))
        right0=unique(k.find(beta(D,E,i,s)),k.find(beta(D,E,i,y)))
        g=change_to(old,lambda u:summary(P,Q,i,u,s),left0)
        return k.done(change_to(g,lambda v:summary(P,Q,i,x,v),right0))
    k=Block(claim(z)[1])
    start(k,z)
    k.take(l,r+" "+h)
    k.take(r0,s+" "+e)
    o=k.subproof()
    o.assume(eq(r,s))
    q=o.all(incl(Q,P,z),"emptyIndex")
    vac=o.done(result(o.find(lt("emptyIndex",z)),"noneLt","emptyIndex",q))
    low=change_to(k.fact("leZero",s),lambda a:le(a,s),sym(k.find(eq(r,z))))
    upper=change_to(k.fact("leSame",z),lambda a:le(a,z),sym(k.find(eq(s,z))))
    first=end(k,z,join(low,upper,vac))
    j="stage"
    k=Block(claim(j))
    k.assume(claim(S(j))[1])
    start(k,S(j))
    k.keep(k.fact("selfLess",j))
    k.keep(lelt(k,j,S(j),n0))
    upto(k,j,n0)
    k.take(k.inst(a,j),u+" "+r+" "+h)
    k.take(k.inst(d,j),v+" "+s+" "+e)
    common_read(k,B,C,j,u)
    common_read(k,D,E,j,v)
    old=apply(k.find(claim(j)),k.find(claim(j)[1]))
    match=apply(k.inst(old,u,v),fork(k.find(beta(B,C,j,u)),k.find(beta(D,E,j,v))))
    info=k.infer(use("countOneMore",*P,*Q,j,u,v,r,s),
                 left(match),k.inst(include,j),inc(P,j,u,r),inc(Q,j,v,s))
    o=k.subproof()
    same=o.assume(eq(r,s))
    prev=apply(o.lift(right(info)),same)
    prior=apply(o.lift(right(match)),left(prev))
    more=o.done(extend_inclusion(o,Q,P,j,prior,right(prev)))
    next0=end(k,S(j),fork(left(info),more))
    proof=induct(claim,first,next0,n0)
    declare("countPrefixes",proof,pn+" lhsB lhsC rhsB rhsC lhsW rhsW")
    x,y=outX,outY
    k=Block(all_of(out(P,n0,x),out(Q,n0,y),include))
    k.take(out(P,n0,x),"lhsW lhsB lhsC")
    k.take(out(Q,n0,y),"rhsW rhsB rhsC")
    common_read(k,B,C,n0,x)
    common_read(k,D,E,n0,y)
    both=k.infer(use("countPrefixes",*P,*Q,n0,B,C,D,E,w,t),env,k.fact("leSame",n0))
    g=apply(k.inst(both,x,y),fork(k.find(beta(B,C,n0,x)),k.find(beta(D,E,n0,y))))
    params=pn+" valueX valueY"
    declare("countComparison",k.done(g),params,
            "Inclusion forces ordered cardinalities. Equality forces reverse inclusion.")
    k=Block(all_of(out(P,n0,x),out(Q,n0,y),include,contrary(incl(Q,P,n0))))
    proof=k.infer(use("countComparison",*P,*Q,n0,x,y),out(P,n0,x),out(Q,n0,y),include)
    def bad(a):
        event=apply(a.lift(right(proof)),a.find(eq(x,y)))
        return contradiction_from(a,event,a.find(contrary(incl(Q,P,n0))),lt(x,y))
    smaller=k.cases(result(left(left(proof)),"leCases",x,y),lambda a:a.find(lt(x,y)),bad)
    declare("countStrict",smaller,params)
    k=Block(out(P,n0,x))
    h=k.subproof()
    q=h.all(incl(P,P,n0),"eachI")
    subset=h.done(weaken(h.ctx,mk("ident",q[1])))
    proof=k.infer(use("countComparison",*P,*P,n0,x,x),k.ctx,k.ctx,subset)
    declare("countBound",right(left(proof)),"maskB maskC sizeN valueX")

def counting():
    local_comparison()
    count_comparison()

if __name__=="__main__":
    extend(numerical_data,lambda:compile_programs((zeroCount,tick,howMany)),counting)
    write("countTest")
