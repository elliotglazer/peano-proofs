"""Produce totality, functionality, and both directions of the defining equations."""
from prgraph import *

outX,outY="valueX","valueY"

def prove(f,tag,proof,*fields):
    declare(f.name+tag,proof," ".join(f.inputs+fields))

def certified(k,f,args,out,w,h):
    return k.exists(f.holds(args,out),[w],h)

def enough(k,items):
    """A sum bound with a deduction for every summand in the current block."""
    assert items
    acc=items[0]
    k.keep(k.fact("leSame",acc))
    for j,x in enumerate(items[1:]):
        offset_lower(k,acc,x)
        offset_right(k,acc,x)
        for y in items[:j+1]:
            k.keep(les(k,y,acc,add(acc,x)))
        acc=add(acc,x)
    return acc

def call_here(k,f,args,name):
    return k.take(weaken(k.ctx,f.call("Total",*args)),name)
def equal_here(k,f,args,x,y):
    return k.infer(f.call("Unique",*args,x,y),f.holds(args,x),f.holds(args,y))

def elementary_proof(f):
    args=f.inputs
    rhs=f.elementary(args)
    x,y=outX,outY
    k=Block(f.holds(args,x))
    g=k.take(k.ctx,"numericProof")
    prove(f,"Sound",k.done(g),x)
    k=Block(eq(x,rhs))
    prove(f,"Complete",certified(k,f,args,x,z,k.find(k.ctx)),x)
    k=Block(true)
    g=certified(k,f,args,rhs,z,k.fact("reflexive",rhs))
    prove(f,"Total",close_plain(k.exists(f.total(args),[rhs],g)))
    k=Block(f.same(args,x,y)[1])
    def which(v): return chain(k.find(f.holds(args,v)),f.call("Sound",*args,v))
    prove(f,"Unique",trans(which(x),sym(which(y))),x,y)

def composition_proof(f):
    args=f.inputs
    x,y=outX,outY
    m=len(f.parts)-1
    head=f.parts[0]
    ys=letters("termX",m)
    zs=letters("termY",m)
    ts=letters("boundX",m+1)
    calls=f.comb(args,ys,x)
    k=Block(f.holds(args,x))
    k.take(k.ctx," ".join(("holder",)+ys+ts))
    vals=join(*(certified(k,p,a,v,t,k.find(p.graph(a,v,t))) for (p,a,v),t in zip(calls,ts)))
    g=k.exists(f.comp_rhs(args,x),ys,vals)
    prove(f,"Sound",k.done(g),x)
    k=Block(f.comp_rhs(args,x))
    if ys: k.take(k.ctx," ".join(ys))
    reads=[k.take(p.holds(a,v),t) for (p,a,v),t in zip(calls,ts)]
    w=enough(k,ys+ts)
    g=k.exists(f.graph(args,x,w),ys+ts,join(*map(k.lift,reads)))
    prove(f,"Complete",k.done(certified(k,f,args,x,w,g)),x)
    k=Block(true)
    for p,terms,j in calls:
        call_here(k,p,terms,j if j!=x else "answerX")
    result0="answerX"
    r=k.exists(f.comp_rhs(args,result0),ys,k.find(f.terms(args,ys,result0)))
    arrow=chain(r,f.call("Complete",*args,result0))
    prove(f,"Total",close_plain(k.done(k.exists(f.total(args),[result0],arrow))))
    k=Block(f.same(args,x,y)[1])
    for v,subs in ((x,ys),(y,zs)):
        ev=chain(k.find(f.holds(args,v)),f.call("Sound",*args,v))
        if subs: k.take(ev," ".join(subs))
        else: k.keep(ev)
    point=k.find(head.holds(ys,x))
    for j,p in enumerate(f.parts[1:]):
        e=equal_here(k,p,args,ys[j],zs[j])
        point=change_to(point,lambda l:head.holds(zs[:j]+(l,)+ys[j+1:],x),e)
    k.keep(point)
    prove(f,"Unique",k.done(equal_here(k,head,zs,x,y)),x,y)

def compile_programs(programs):
    import prsteps, prnative
    compiled=set()
    for f in programs:
        if not set(f.parts)<=compiled: raise ValueError("missing call")
        if f in compiled: raise ValueError("duplicate")
        if f.op=="comp": composition_proof(f)
        elif f.op=="rec": prsteps.recursive_proof(f)
        elif f.op in ("beta","fst","snd","countStep"): prnative.native(f)
        else: elementary_proof(f)
        compiled.add(f)

if __name__=="__main__":
    a=Program("zeroA",0,"zero")
    c=Program("succA",1,"succ")
    h=Program("firstA",2,"proj",slot=0)
    d=Program("oneA",0,"comp",(c,a))
    e=Program("fixedA",2,"comp",(d,))
    g=Program("twoA",2,"comp",(h,e,h))
    def main():
        for f in (a,c,h): elementary_proof(f)
        for f in (d,e,g): composition_proof(f)
    extend(numerical_data,main)
    write("compTest")
