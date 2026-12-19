"""Generate the zero and step equations and totality for one recursion."""
from prproof import *

def gather(k,f,args,y,w,B,C,*pieces):
    h=k.exists(f.graph(args,y,w),[B,C],join(*(k.lift(g) for g in pieces)))
    return certified(k,f,args,y,w,h)

def at_zero(f):
    xs=f.inputs[:-1]
    args=xs+(z,)
    base=f.parts[0]
    x=outX
    B,C,r,t,w="listB listC baseX baseT totalW".split()
    k=Block(f.holds(args,x))
    k.take(k.ctx,"totalW listB listC")
    k.take(f.initial(xs,w,B,C),"baseX baseT")
    e=unique(k.find(beta(B,C,z,r)),k.find(beta(B,C,z,x)))
    h=change_to(k.find(base.graph(xs,r,t)),lambda u:base.graph(xs,u,t),e)
    declare(f.name+"InitialSound",k.done(certified(k,base,xs,x,t,h))," ".join((*xs,x)))
    k=Block(base.holds(xs,x))
    g=k.take(k.ctx,t)
    k.take(weaken(k.ctx,use("appendAny",z,one,z,x)),B+" "+C)
    w=enough(k,[B,C,x,t])
    r0=k.find(beta(B,C,z,x))
    init=k.exists(f.initial(xs,w,B,C),[x,t],fork(r0,k.lift(g)))
    h=k.subproof()
    q=h.all(f.rows(xs,z,w,B,C),"unused")
    empty=h.done(result(h.find(lt("unused",z)),"noneLt","unused",q))
    p=gather(k,f,args,x,w,B,C,k.find(lt(z,C)),r0,init,empty)
    declare(f.name+"InitialComplete",k.done(p)," ".join((*xs,x)))

def step_sound(f):
    args=f.inputs
    xs,i=args[:-1],args[-1]
    g=f.parts[1]
    y=outY
    B,C,x,r,t,w="listB listC beforeX afterY stepT totalW".split()
    k=Block(f.holds((*xs,S(i)),y))
    k.take(k.ctx,"totalW listB listC")
    k.keep(k.fact("selfLess",i))
    k.take(k.inst(f.rows(xs,S(i),w,B,C),i),"beforeX afterY stepT")
    e=unique(k.find(beta(B,C,S(i),r)),k.find(beta(B,C,S(i),y)))
    params=(*xs,i,x)
    h=change_to(k.find(g.graph(params,r,t)),lambda u:g.graph(params,u,t),e)
    step=certified(k,g,params,y,t,h)
    a=k.subproof()
    j="former"
    a.all(f.rows(xs,i,w,B,C),j)
    upto(a,j,i)
    rows0=a.done(a.inst(f.rows(xs,S(i),w,B,C),j))
    before=gather(k,f,args,x,w,B,C,k.find(lt(z,C)),k.find(beta(B,C,i,x)),
                  k.find(f.initial(xs,w,B,C)),rows0)
    prove(f,"StepSound",k.done(k.exists(f.rhs(xs,i,y),[x],fork(before,step))),y)

def step_complete(f):
    args=f.inputs
    xs,i=args[:-1],args[-1]
    g=f.parts[1]
    x,y="state0",outY
    B,C,D,E,w,t="listB listC freshB freshC oldBound stepT".split()
    k=Block(f.rhs(xs,i,y))
    k.take(k.ctx,x)
    k.take(f.holds(args,x),"oldBound listB listC")
    step=k.take(g.holds((*xs,i,x),y),t)
    length=S(i)
    k.take(weaken(k.ctx,use("appendAny",B,C,length,y)),"freshB freshC")
    lim=enough(k,[D,E,w,x,y,t])
    k.keep(k.fact("positiveNext",i))
    k.keep(k.fact("selfLess",i))
    def copy(h,j,u):
        return prefix_read(h,B,C,length,D,E,j,u,h.find(beta(B,C,j,u)))
    a=k.subproof()
    u,v,r="stateX stateY proofT".split()
    a.take(f.initial(xs,w,B,C),u+" "+r)
    for d in (u,r): a.keep(les(a,d,w,lim))
    h=copy(a,z,u)
    init=a.done(a.exists(f.initial(xs,lim,D,E),[u,r],fork(h,a.find(f.parts[0].graph(xs,u,r)))))
    a=k.subproof()
    j="whichRow"
    q=a.all(f.rows(xs,length,lim,D,E),j)
    def now(h):
        row=join(copy(h,i,x),h.find(beta(D,E,length,y)),h.lift(step))
        pf=h.exists(f.row(xs,lim,D,E,i),[x,y,t],row)
        return change_to(pf,lambda l:f.row(xs,lim,D,E,l),sym(h.find(eq(j,i))))
    def old(h):
        h.take(h.inst(f.rows(xs,i,w,B,C),j),u+" "+v+" "+r)
        succle(h,j,i)
        for d in (u,v,r): h.keep(les(h,d,w,lim))
        row=join(copy(h,j,u),copy(h,S(j),v),h.find(g.graph((*xs,j,u),v,r)))
        return h.exists(q,[u,v,r],row)
    rows=a.done(a.cases(result(a.find(le(j,i)),"leCases",j,i),old,now))
    pf=gather(k,f,(*xs,length),y,lim,D,E,k.find(lt(z,E)),k.find(beta(D,E,length,y)),init,rows)
    prove(f,"StepComplete",k.done(pf),y)

def recursive_total(f):
    xs,i=f.inputs[:-1],f.inputs[-1]
    x,y="obtained","nextValue"
    init,g=f.parts
    P=lambda a:f.total((*xs,a))
    k=Block(true)
    got=call_here(k,init,xs,x)
    zero=chain(got,f.call("InitialComplete",*xs,x))
    first=close_plain(k.done(k.exists(P(z),[x],zero)))
    j="step"
    k=Block(P(j))
    previous=k.take(k.ctx,x)
    step=call_here(k,g,(*xs,j,x),y)
    rhs=k.exists(f.rhs(xs,j,y),[x],fork(k.lift(previous),step))
    elem=chain(rhs,f.call("StepComplete",*xs,j,y))
    up=k.done(k.exists(P(S(j)),[y],elem))
    prove(f,"Total",sigma_induction(P,first,up,i))

def equations(f):
    at_zero(f)
    step_sound(f)
    step_complete(f)
    recursive_total(f)

def recursive_proof(f):
    from prunique import recursive_unique
    equations(f)
    recursive_unique(f)

if __name__=="__main__":
    a=Program("baseA",0,"zero")
    h=Program("firstA",2,"proj",slot=0)
    d=Program("predA",1,"rec",(a,h))
    def main():
        for f in (a,h): elementary_proof(f)
        equations(d)
    extend(numerical_data,main)
    write("recTest")
