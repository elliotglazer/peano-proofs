"""Compare two supplied computations by bounded induction on common row indices."""
from prproof import *

def common_read(k,B,C,j,x):
    return k.keep(k.infer(use("residueBound",B,mul(S(j),C),x),beta(B,C,j,x)))

def recursive_unique(f):
    xs,n=f.inputs[:-1],f.inputs[-1]
    base,step=f.parts
    B,C,D,E,w,t="lhsB lhsC rhsB rhsC lhsW rhsW".split()
    x,y="readX","readY"
    u,v,r,s,h,e="oldX oldY newX newY lhsT rhsT".split()
    l,r0=f.initial(xs,w,B,C),f.initial(xs,t,D,E)
    a,d=f.rows(xs,n,w,B,C),f.rows(xs,n,t,D,E)
    env=all_of(l,r0,a,d)
    def P(i):
        term=imp(con(beta(B,C,i,"lhs"),beta(D,E,i,"rhs")),eq("lhs","rhs"))
        return imp(con(env,le(i,n)),ba(S(B),"lhs",ba(S(D),"rhs",term)))
    def start(k,i):
        p=k.all(P(i)[2],x+" "+y)
        k.assume(p[1])
    def end(k,i,eqn):
        first=unique(k.find(beta(B,C,i,x)),k.find(beta(B,C,i,r)))
        last=unique(k.find(beta(D,E,i,s)),k.find(beta(D,E,i,y)))
        return k.done(follow(first,eqn,last))
    k=Block(P(z)[1])
    start(k,z)
    k.take(l,r+" "+h)
    k.take(r0,s+" "+e)
    for v0,t0 in ((r,h),(s,e)):
        k.keep(certified(k,base,xs,v0,t0,k.find(base.graph(xs,v0,t0))))
    first=end(k,z,equal_here(k,base,xs,r,s))
    j="stage"
    k=Block(P(j))
    k.assume(P(S(j))[1])
    start(k,S(j))
    k.keep(k.fact("selfLess",j))
    k.keep(lelt(k,j,S(j),n))
    upto(k,j,n)
    k.take(k.inst(a,j),u+" "+r+" "+h)
    k.take(k.inst(d,j),v+" "+s+" "+e)
    common_read(k,B,C,j,u)
    common_read(k,D,E,j,v)
    old=apply(k.find(P(j)),k.find(P(j)[1]))
    match=apply(k.inst(old,u,v),fork(k.find(beta(B,C,j,u)),k.find(beta(D,E,j,v))))
    src=certified(k,step,(*xs,j,u),r,h,k.find(step.graph((*xs,j,u),r,h)))
    k.keep(change_to(src,lambda q:step.holds((*xs,j,q),r),match))
    k.keep(certified(k,step,(*xs,j,v),s,e,k.find(step.graph((*xs,j,v),s,e))))
    next0=end(k,S(j),equal_here(k,step,(*xs,j,v),r,s))
    result0=induct(P,first,next0,n)
    prove(f,"Agreement",result0,B,C,D,E,w,t)
    x,y=outX,outY
    k=Block(f.same(f.inputs,x,y)[1])
    k.take(f.holds(f.inputs,x),"lhsW lhsB lhsC")
    k.take(f.holds(f.inputs,y),"rhsW rhsB rhsC")
    common_read(k,B,C,n,x)
    common_read(k,D,E,n,y)
    prf=k.infer(f.call("Agreement",*f.inputs,B,C,D,E,w,t),env,k.fact("leSame",n))
    g=apply(k.inst(prf,x,y),fork(k.find(beta(B,C,n,x)),k.find(beta(D,E,n,y))))
    prove(f,"Unique",k.done(g),x,y)

if __name__=="__main__":
    a=Program("baseA",0,"zero")
    h=Program("firstA",2,"proj",slot=0)
    d=Program("predA",1,"rec",(a,h))
    r=Program("twiceA",2,"add")
    p=Program("incrA",2,"comp",(r,h,h))
    q=Program("binaryA",1,"rec",(a,p))
    g=Program("latA",1,"proj",slot=0)
    e=Program("sumA",3,"proj",slot=1)
    t=Program("subA",2,"rec",(g,e))
    extend(numerical_data,lambda:compile_programs((a,h,d,r,p,q,g,e,t)))
    write("uniqTest")
