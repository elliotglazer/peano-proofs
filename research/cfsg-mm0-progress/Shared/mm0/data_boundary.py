"""Read the numerical specification independently of the proof generator.

All equation shapes are checked on the separate MM0 source. The finite tests
exercise supplied witnesses and injected errors. Universality and uniqueness
are established by the proof, not by enumerating small examples.
"""
from pathlib import Path
from schedule_boundary import theorem, join, boxed, pr_imp, renamed
from reverse_boundary import read, both, zero, one, false
from boundary import eval_at, p as pairing
from cyclic import pair, unpair, encode, beta
from math import factorial
from itertools import product
import json

root=Path(__file__).resolve().parent
def s(t): return "succ",t
def lt(t,u): return "lt",t,u
def le(t,u): return lt(t,s(u))
def eq(t,u): return "eq",t,u
def arrow(t,u): return "imp",t,u
def no(t): return arrow(t,false)
def bind(cap,vs,t,op="bex"):
    for v in reversed(vs): t=op,s(cap),v,t
    return t
def aargs(d): return tuple("argIn"+str(i) for i in range(d))
def exists(v,t): return "ex",v,t
def atom(f,X,y):
    op=f["op"]
    if op=="zero": return eq(y,zero)
    if op=="proj": return eq(y,X[f["slot"]])
    if op=="succ": return eq(y,s(X[0]))
    if op in ("add","mul"): return eq(y,(op,*X))
    if op=="pair": return eq(y,pairing(*X))
    if op=="beta": return read(X[0],X[2],X[1],y)
    if op=="countStep":
        h=read(X[0],X[2],X[1],one)
        return join(arrow(h,eq(y,s(X[3]))),arrow(no(h),eq(y,X[3])))
    assert op in ("fst","snd")
    x=X[0]
    inners=["fieldX","fieldY"]
    good=eq(x,pairing(*inners))
    claimed=eq(y,inners[op=="snd"])
    return join(bind(x,inners,arrow(good,claimed),"ball"),arrow(no(bind(x,inners,good)),eq(y,zero)))

def validate(spec,registry):
    graphs={}
    levels={}
    def matrix(n,X,y,w):
        assert len(X)==len(graphs[n][0])
        inputs,t=graphs[n]
        return renamed(t,dict(zip(inputs+("computed","certified"),(*X,y,w))))
    def holds(n,X,y):
        return exists("certified",matrix(n,X,y,"certified"))
    def check(n,prop):
        assert theorem(spec,n)==[("pr",prop)],n
    def equation(n,left,right):
        check(n+"Sound",arrow(left,right))
        check(n+"Complete",arrow(right,left))
    for entry in registry:
        key=entry["name"]
        parts=entry["parts"]
        op=entry["op"]
        X=aargs(entry["arity"])
        y,w="computed","certified"
        x0,y0="valueX","valueY"
        level=levels[key]=1+max((levels[n] for n in parts),default=-1)
        if op=="comp":
            prefix="c"+str(level)
            def formula(Z,T,y,naked):
                data=list(zip(parts[1:],[X]*len(Z),Z))+[(parts[0],Z,y)]
                if naked:
                    return boxed("ex"," ".join(Z),join(*(holds(p,a,v) for p,a,v in data)))
                return bind(w,Z+T,join(*(matrix(p,a,v,t) for (p,a,v),t in zip(data,T))))
            names=lambda pre,k:tuple(pre+str(i) for i in range(k))
            nn=len(parts)-1
            body=formula(names(prefix+"v",nn),names(prefix+"w",nn+1),y,False)
            rhs=formula(names("component",nn),(),x0,True)
        elif op=="rec":
            base,step=parts
            A,n=X[:-1],X[-1]
            b,c,j,x,v,t=(h+str(level) for h in ("rowB","rowC","rowI","rowX","rowY","rowT"))
            initial=bind(w,(x,t),join(read(b,zero,c,x),matrix(base,A,x,t)))
            row=bind(w,(x,v,t),join(read(b,j,c,x),read(b,s(j),c,v),matrix(step,(*A,j,x),v,t)))
            body=bind(w,(b,c),join(lt(zero,c),read(b,n,c,y),initial,("ball",n,j,row)))
        else:
            body=atom(entry,X,y)
            rhs=atom(entry,X,x0)
        raw=theorem(spec,key+"Total")
        assert raw==[("pr",exists(y,exists(w,body)))],key
        graphs[key]=(X,raw[0][1][2][2])
        check(key+"Unique",arrow(join(holds(key,X,x0),holds(key,X,y0)),eq(x0,y0)))
        if op=="rec":
            equation(key+"Initial",holds(key,(*A,zero),x0),holds(base,A,x0))
            prev="previous"
            rhs=exists(prev,join(holds(key,X,prev),holds(step,(*X,prev),y0)))
            equation(key+"Step",holds(key,(*A,s(n)),y0),rhs)
        else: equation(key,holds(key,X,x0),rhs)
    return graphs,matrix,holds,check

def targets(spec,matrix,holds,check):
    x,y,u,v="inX","inY","inU","inV"
    check("pairUnique",arrow(eq(pairing(x,y),pairing(u,v)),join(eq(x,u),eq(y,v))))
    for label,field in (("numFirst","givenX"),("numSecond","givenY")):
        a=pairing("givenX","givenY")
        check(label+"Field",arrow(holds(label,(a,),"valueX"),eq("valueX",field)))
    n="sizeN"
    P,Q=("maskB","maskC"),("otherB","otherC")
    x,y="valueX","valueY"
    def incl(A,B):
        return "ball",n,"point",arrow(read(A[0],"point",A[1],one),read(B[0],"point",B[1],one))
    def card(A,n,y): return holds("maskCount",(*A,n),y)
    prem=join(card(P,n,x),card(Q,n,y),incl(P,Q))
    check("countStrict",arrow(join(prem,no(incl(Q,P))),lt(x,y)))
    check("countComparison",arrow(prem,join(le(x,y),le(y,n),arrow(eq(x,y),incl(Q,P)))))
    check("countBound",arrow(card(P,n,x),le(x,n)))
    L="listSize"
    M,C="maskCode","maskStride"
    cert=("ball",L,"row",both("predicate",read(M,"row",C,one)))
    def counted(x):
        m=matrix("maskCount",(M,C,L),x,"traceLimit")
        return boxed("ex","maskCode maskStride traceLimit",join(lt(zero,C),cert,m))
    syn=[("bd","predicate"),("sf","row","position","predicate","atJ"),
         ("sf","row","freshRow","predicate","atX")]
    goal=exists("cardinality",join(le("cardinality",L),counted("cardinality")))
    assert theorem(spec,"boundedCount")==syn+[("pr",goal)]
    assert theorem(spec,"boundedMask")==syn+[("pr",boxed("ex","maskCode maskStride",join(lt(zero,C),cert)))]
    agr=pr_imp(join(counted("countX"),counted("countY")),eq("countX","countY"))
    assert theorem(spec,"boundedCountUnique")==syn[2:]+[agr]
    B,C,L,r="oldB oldC oldLen lastV".split()
    A,D="resultB","resultC"
    i,v="copyIndex","copyValue"
    preserve=("ball",L,i,("ball",s(B),v,arrow(read(B,i,C,v),read(A,i,D,v))))
    check("appendAny",boxed("ex","resultB resultC",join(lt(zero,D),read(A,L,D,r),preserve)))

def trace(programs,name,args):
    meta=programs[name]
    assert len(args)==meta["arity"]
    op=meta["op"]
    if op=="comp":
        f,*children=meta["parts"]
        calls=[trace(programs,g,args) for g in children]
        temp=[a for a,w,cert in calls]
        head=trace(programs,f,temp)
        calls.append(head)
        local=temp+[w for a,w,cert in calls]
        return head[0],max(local),local+[t for a,w,cert in calls for t in cert]
    if op=="rec":
        f,g=meta["parts"]
        earlier=args[:-1]
        x,w,cert=trace(programs,f,earlier)
        values=[x]
        row=[x,w]+cert
        widths=[x,w]
        for j in range(args[-1]):
            y,t,sub=trace(programs,g,[*earlier,j,x])
            widths.extend([y,t])
            values.append(y)
            row+=[x,y,t]+sub
            x=y
        b,c=encode(values)
        return x,max([b,c]+widths),[b,c]+row
    if op=="zero": y=0
    elif op=="proj": y=args[meta["slot"]]
    elif op=="succ": y=args[0]+1
    elif op=="add": y=sum(args)
    elif op=="mul": y=args[0]*args[1]
    elif op=="pair": y=pair(*args)
    elif op=="beta": y=beta(*args)
    elif op=="countStep": y=args[3]+int(beta(*args[:3])==1)
    elif op in ("fst","snd"):
        try: y=unpair(args[0])[op=="snd"]
        except ValueError: y=0
    else: raise ValueError(op)
    return y,0,[]

def accepts(registered,args,y,cap,path):
    inputs,body=registered
    tape=iter(path)
    def evaluate(t,env):
        op=t[0]
        if op=="bex" and t[2] not in ("qrem","fieldX","fieldY"):
            u=next(tape)
            return 0<=u<eval_at(t[1],env) and evaluate(t[3],{**env,t[2]:u})
        if op=="ball":
            return all(evaluate(t[3],{**env,t[2]:u}) for u in range(eval_at(t[1],env)))
        if op=="con":
            return evaluate(t[1],env) and evaluate(t[2],env)
        return eval_at(t,env)
    initial=dict(zip((*inputs,"computed","certified"),(*args,y,cap)))
    return evaluate(body,initial) and next(tape,None) is None

def samples(graphs,registry):
    programs={r["name"]:r for r in registry}
    tried=wrong=smaller=positions=0
    def one_test(name,args,expected=None):
        nonlocal tried,wrong,smaller,positions
        y,w,path=trace(programs,name,args)
        if expected is not None: assert y==expected
        test=graphs[name]
        assert accepts(test,args,y,w,path),(name,args,y,w)
        tried+=1
        assert not accepts(test,args,y+1,w,path)
        wrong+=1
        if path:
            assert not accepts(test,args,y,w,[w+1]+path[1:])
            positions+=1
        if w>0:
            assert not accepts(test,args,y,w-1,path)
            smaller+=1
    for row in registry:
        for args in product(range(3),repeat=row["arity"]):
            one_test(row["name"],args)
    for a in range(24):
        for k,name in enumerate(("numFirst","numSecond")):
            try: field=unpair(a)[k]
            except ValueError: field=0
            one_test(name,[a],field)
    for x,y in product(range(5),repeat=2):
        for name,r in (("addRec",x+y),("mulRec",x*y),("powerRec",x**y)):
            one_test(name,[x,y],r)
    for n in range(8):
        one_test("pred",[n],max(0,n-1))
        one_test("factorial",[n],factorial(n))
        for bits in product((0,1),repeat=n):
            one_test("maskCount",[*encode(bits),n],sum(bits))
    for entries in product(range(3),repeat=4):
        one_test("maskCount",[*encode(entries),4],entries.count(1))
    print("Concrete paths",tried,"wrong answers",wrong,
          "out-of-range entries",positions,"undersized top bounds",smaller)

def verify(spec):
    regs=json.loads((root/"programs.json").read_text(encoding="ascii"))
    graphs,matrix,holds,check=validate(spec,regs)
    targets(spec,matrix,holds,check)
    print("Independent graph, totality, functionality and equations for",len(graphs),"programs")
    samples(graphs,regs)
if __name__=="__main__":
    verify((root/"data.mm0").read_text(encoding="ascii"))
