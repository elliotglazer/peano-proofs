"""Certified bounded operations needed for finite data and counting."""
from prproof import *

def easy(k,p,claim,fun):
    a=k.subproof()
    a.assume(p)
    r=fun(a)
    assert val(r)==claim
    return a.done(r)

def imply(k,p,claim):
    return easy(k,p,claim,lambda a:a.find(claim))
def vacuous(k,p,claim):
    return easy(k,p,claim,lambda a:contradiction_from(a,a.find(p),a.find(contrary(p)),claim))
def impossible(k,p,claim):
    return easy(k,contrary(p),claim,lambda a:contradiction_from(a,a.find(p),a.find(contrary(p)),claim))

def value(k,f,x,pf):
    return k.exists(f.total(f.inputs),[x],certified(k,f,f.inputs,x,z,pf))

def native(f):
    a=f.inputs
    x,y=outX,outY
    k=Block(f.holds(a,x))
    prove(f,"Sound",k.done(k.take(k.ctx,"anyTrace")),x)
    k=Block(f.graph(a,x,z))
    prove(f,"Complete",certified(k,f,a,x,z,k.find(k.ctx)),x)
    if f.op=="beta":
        k=Block(true)
        B,C,i=a
        h=k.take(weaken(k.ctx,use("residueTotal",B,mul(S(i),C))),"answerX")
        total=k.done(value(k,f,"answerX",h))
    elif f.op=="countStep": total=inc_exists(f)
    else: total=projection(f)
    prove(f,"Total",close_plain(total))
    k=Block(f.same(a,x,y)[1])
    def info(t):
        return chain(k.find(f.holds(a,t)),f.call("Sound",*a,t))
    p,q=info(x),info(y)
    if f.op=="beta":
        answer=unique(p,q)
    else:
        test=beta(*a[:3],one) if f.op=="countStep" else paired(a[0])
        def positive(h):
            u,v=map(h.lift,(left(p),left(q)))
            if f.op=="countStep": fact=h.find(test)
            else:
                fact=h.take(test,"labelF labelS")
                u=h.inst(u,"labelF","labelS")
                v=h.inst(v,"labelF","labelS")
            return trans(apply(u,fact),sym(apply(v,fact)))
        def absent(h):
            none=negative(h,test)
            return trans(apply(h.lift(right(p)),none),sym(apply(h.lift(right(q)),none)))
        answer=conditional_scope(k,test,eq(x,y),positive,absent)
    prove(f,"Unique",answer,x,y)

def inc_exists(f):
    B,C,i,v=f.inputs
    p=beta(B,C,i,one)
    def present(k):
        yes=imply(k,p,eq(S(v),S(v)))
        no=impossible(k,p,eq(S(v),v))
        return value(k,f,S(v),fork(yes,no))
    def missing(k):
        k.keep(negative(k,p))
        yes=vacuous(k,p,eq(v,S(v)))
        no=imply(k,contrary(p),eq(v,v))
        return value(k,f,v,fork(yes,no))
    return conditional_scope(Block(true),p,f.total(f.inputs),present,missing)

def projection(f):
    c=f.inputs[0]
    x,y="givenX","givenY"
    u,v="checkX","checkY"
    first=f.op=="fst"
    out=x if first else y
    p=paired(c)
    def present(k):
        witness=k.take(p,x+" "+y)
        h=k.subproof()
        q=h.all(f.graph((c,),out,z)[1],u+" "+v)
        e=h.assume(q[1])
        same=trans(sym(h.lift(witness)),e)
        place=chain(same,use("pairUnique",x,y,u,v))
        g=h.done(left(place) if first else right(place))
        fallback=impossible(k,p,eq(out,z))
        return value(k,f,out,fork(g,fallback))
    def missing(k):
        k.keep(negative(k,p))
        h=k.subproof()
        q=h.all(f.graph((c,),z,z)[1],u+" "+v)
        e=h.assume(q[1])
        found=h.exists(p,[u,v],e)
        g=h.done(contradiction_from(h,found,h.find(contrary(p)),q[2]))
        return value(k,f,z,fork(g,imply(k,contrary(p),eq(z,z))))
    k=Block(f.holds((pair(x,y),),outX))
    rules=left(chain(k.find(k.ctx),f.call("Sound",pair(x,y),outX)))
    bounds=weaken(k.ctx,use("pairBounds",x,y))
    k.keep(left(bounds))
    k.keep(right(bounds))
    answer=apply(k.inst(rules,x,y),k.fact("reflexive",pair(x,y)))
    declare(f.name+"Field",answer,"givenX givenY valueX","Recover this field on every well-formed code.")
    return conditional_scope(Block(true),p,f.total((c,)),present,missing)

if __name__=="__main__":
    ps=tuple(Program(name,arity,op) for name,arity,op in (
        ("firstP",1,"fst"),("secondP",1,"snd"),("betaRead",3,"beta"),
        ("fromZero",2,"zero"),("countRule",4,"countStep")))
    f=Program("maskCount",3,"rec",ps[-2:])
    extend(numerical_data,lambda:compile_programs((*ps,f)))
    write("dataTest")
