"""Small proof-producing conveniences. Everything returned is an emit.Proof."""
from functools import lru_cache, reduce
import rank
from rank import (b, ax, z, S, eq, lt, le, con, dis, imp, mul, add, be, ba, pr,
                  closed, apply, specialize, sub, change, sym, trans, endpoints,
                  fork, chain, introduce, get, weaken, all_of, cell, ranking,
                  modulus, read, forall, words, sf, at)
from pilot import bd, ex
from emit import varlist
varlist=lru_cache(None)(varlist)
import front
from pathlib import Path
import sys
sys.setrecursionlimit(6000)
if not __debug__:
    raise RuntimeError("proof generation requires assertions")
n, one = "n", S(z)
nat = lambda vs: " ".join(v+":num" for v in vs.split())
val = lambda f: endpoints(f)[1]
mk = b.use
def G(xs,p):
    return forall(xs,p)
def E(xs,p):
    for i in reversed(xs.split()):
        p = be(n,i,p)
    return p
def U(xs,p):
    for i in reversed(xs.split()):
        p = ex(i,p)
    return p

def add_rules():
    rank.build()
    i,j,x,y,p,q,r,t="ijxypqrt"
    # Expand the substitution and formation library to disjunction.
    b.rule("substDis","i:!num u:num p:form.i q:form r:form.i s:form",
           [sf(i,"u",p,q),sf(i,"u",r,"s")],sf(i,"u",dis(p,r),dis(q,"s")))
    ax("reflexive","x:num",[],eq(x,x))
    ax("orLeft","p:form q:form",[],imp(p,dis(p,q)))
    ax("orRight","p:form q:form",[],imp(q,dis(p,q)))
    ax("contradict","p:form",[],imp(lt(z,z),p))
    b.rule("eqTransfer","i:!num x:num y:num p:form.i q:form r:form",
           [sf(i,x,p,q),sf(i,y,p,r)],pr(imp(con(eq(x,y),q),r)))
    b.rule("introBex","i:!num x:num m:num p:form.i q:form",
           [sf(i,x,p,q)],pr(imp(con(lt(x,"m"),q),be("m",i,p))))
    b.rule("introEx","i:!num x:num p:form.i q:form",
           [sf(i,x,p,q)],pr(imp(q,ex(i,p))))
    b.rule("exCases","i:!num j:!num p:form.i q:form.j a:form.i r:form.i",
           [sf(i,j,p,q),pr(imp(con("a",q),r))],pr(imp(con("a",ex(i,p)),r)))
    b.rule("substEx","i:!num j:!num u:num p:form.i.j q:form.j",
           [sf(i,"u",p,q)],sf(i,"u",ex(j,p),ex(j,q)))
    # Elementary discrete order. Le means < S.
    ax("zeroOne","",[],lt(z,one))
    ax("ltTrans",nat("x y t"),[],imp(con(lt(x,y),lt(y,t)),lt(x,t)))
    ax("leLt",nat("x y t"),[],imp(con(le(x,y),lt(y,t)),lt(x,t)))
    ax("ltWeaken",nat("x y"),[],imp(lt(x,y),le(x,y)))
    ax("leCases",nat("x y"),[],imp(le(x,y),dis(lt(x,y),eq(x,y))))
    ax("leSame","x:num",[],le(x,x))
    ax("leZero","x:num",[],le(z,x))
    ax("leSplit",nat("x y"),[],dis(lt(x,y),le(y,x)))
    ax("asym",nat("x y")+" p:form",[],imp(con(lt(x,y),le(y,x)),p))
    ax("zeroCases","x:num",[],dis(eq(x,z),lt(z,x)))
    ax("succCases",nat("x y"),[],imp(lt(x,y),dis(eq(S(x),y),lt(S(x),y))))
    ax("leChain",nat("x y t"),[],imp(con(le(x,y),le(y,t)),le(x,t)))
    ax("positiveNext","x:num",[],lt(z,S(x)))
    ax("selfLess","x:num",[],lt(x,S(x)))

# Extend rank.sub only for unbounded existential introduction.
base_occurs, base_sub = rank.occurs, rank.sub
@lru_cache(None)
def occurs(t,i):
    if isinstance(t,tuple) and t[0]=="ex":
        return i!=t[1] and occurs(t[2],i)
    return base_occurs(t,i)
@lru_cache(None)
def subst(i,u,t):
    if isinstance(t,tuple) and t[0]=="ex" and occurs(t,i):
        _,j,p=t
        assert not occurs(u,j)
        f=subst(i,u,p)
        return mk("substEx",i,j,u,p,f.conclusion[-1],f)
    return base_sub(i,u,t)
rank.occurs, rank.sub = occurs, subst

@lru_cache(None)
def bounded(t):
    f,*a=t
    if f in ("eq","lt"):
        return mk("bdEq" if f=="eq" else "bdLt",*a)
    if f in ("ball","bex"):
        return mk("bdAll" if f=="ball" else "bdEx",*a,bounded(a[-1]))
    return mk({"imp":"bdImp","con":"bdAnd","dis":"bdOr"}[f],*a,*map(bounded,a))

@lru_cache(None)
def vars_of(expr):
    if isinstance(expr,str):
        return {expr}
    return set().union(*(vars_of(c) for c in expr[1:]))

def declare(name,proof,free="n b c",note=""):
    used=set()
    seen=set()
    def walk(p):
        if p in seen: return
        seen.add(p)
        for e in p.args: used.update(vars_of(e))
        for a in p.proofs: walk(a)
    walk(proof)
    # Auxiliary bound variables in earlier proofs are locally fresh. Allocate
    # their argument slots from this proof's binder pool, with no capture.
    reserved=set(free.split())
    actual=set()
    required=0
    layouts={}
    for p in seen:
        if p.name in b.proofs:
            decl,hyps,concl=b.rules[p.name]
            assert not hyps
            refs=vars_of(concl)
            slots=[i for i,(v,_,isbound,_) in enumerate(varlist(decl)) if isbound and v not in refs]
            layouts[p]=slots
        else: slots=[]
        fixed=set().union(*(vars_of(v) for i,v in enumerate(p.args) if i not in slots))
        actual.update(fixed)
        required=max(required,len(fixed-reserved)+len(slots))
    bound=sorted(actual-reserved)
    while len(bound)<required:
        var='aux'+str(len(bound))
        while var in bound or var in reserved: var+='x'
        bound.append(var)
    assert len(bound)<=55,(name,bound)
    assert not set(bound).intersection(b.terms)
    @lru_cache(None)
    def rebuild(p):
        args=list(p.args)
        slots=layouts.get(p,[])
        if slots:
            occupied=set().union(*(vars_of(v) for i,v in enumerate(args) if i not in slots))
            avail=iter(v for v in bound if v not in occupied)
            for i in slots: args[i]=next(avail)
        return type(p)(p.conclusion,p.name,tuple(args),tuple(map(rebuild,p.proofs)))
    proof=rebuild(proof)
    b.rule(name,nat(free)+" "+words(bound),[],proof.conclusion,proof,note)

def use(name,*args):
    vs=varlist(b.rules[name][0])
    if not args: args=tuple(v[0] for v in vs if not v[2])
    assert len(args)==sum(not v[2] for v in vs)
    # Reuse bound slots that are private to the called theorem.
    active=vars_of(b.rules[name][2])
    inargs=set().union(*(vars_of(a) for a in args))
    pool=("xx yy ii jj vv ww kk ll ax ar ast bqx bqr bqs X Y I J V W K L "
          "stage index hole ci cj alphaQ betaQ hp rp ss tt pp nn uu dd gg").split()
    pool+=["tmp"+str(i) for i in range(56)]
    avail=iter(t for t in pool if t not in active|inargs)
    bound=[v[0] if v[0] in active else next(avail) for v in vs if v[2]]
    assert len(set(bound))==len(bound)
    return mk(name,*args,*bound)

def change_to(f,template,equality):
    _,x,y=val(equality)
    i="hole"
    p=template(i)
    a,d=subst(i,x,p),subst(i,y,p)
    assert a.conclusion[-1]==val(f),(a.conclusion[-1],val(f))
    return chain(fork(equality,f),mk("eqTransfer",i,x,y,p,val(f),d.conclusion[-1],a,d))

def unique(f,g):
    m=val(f)[1][2]
    x,y=val(f)[1][1],val(g)[1][1]
    total=val(f)[2][1][1]
    return chain(fork(f,g),mk("cellUnique",total,m,x,y,"qrem","alphaQ","betaQ","ci","cj"))

def join(*fs):
    return reduce(fork,fs)
def follow(*fs):
    return reduce(trans,fs)
def result(f,rule,*args):
    return chain(f,mk(rule,*args))
def left(f):
    return result(f,"left",*val(f)[1:])
def right(f):
    return result(f,"right",*val(f)[1:])

class Block:
    """A local proof of ctx -> target. Undo all openings when returning."""
    def __init__(self,ctx,parent=None):
        self.ctx,self.parent=ctx,parent
        self.stack=[]
        self.bank={}
    def subproof(self):
        return Block(self.ctx,self)
    def lift(self,f):
        if endpoints(f)[0]==self.ctx: return f
        return chain(get(self.ctx,endpoints(f)[0]),f)
    def keep(self,f):
        self.bank[val(f)]=f
        return f
    def find(self,t):
        k=self
        while k:
            if t in k.bank: return self.lift(k.bank[t])
            k=k.parent
        try: return get(self.ctx,t)
        except LookupError:
            if t[0]=="con": return fork(self.find(t[1]),self.find(t[2]))
            if t[0]=="eq" and t[1]==t[2]: return self.fact("reflexive",t[1])
            raise
    def fact(self,name,*args):
        return weaken(self.ctx,mk(name,*args))
    def infer(self,rule,*facts):
        return chain(join(*[self.find(f) if isinstance(f,tuple) else self.lift(f) for f in facts]),rule)
    def assume(self,t):
        self.ctx=con(self.ctx,t)
        self.stack.append(introduce)
        return self.find(t)
    def all(self,f,names):
        for v in names.split():
            _,m,i,p=f
            g=subst(i,v,p)
            q=g.conclusion[-1]
            c=self.ctx
            self.ctx=con(c,lt(v,m))
            self.stack.append(lambda h,i=i,v=v,m=m,p=p,q=q,c=c,g=g:mk(
                "boundAll",i,v,m,p,q,c,g,h))
            f=q
        return f
    def inst(self,f,*xs):
        f=self.find(f) if isinstance(f,tuple) else self.lift(f)
        for x in xs:
            m=val(f)[1]
            f=chain(fork(f,self.find(lt(x,m))),specialize(f,x))
        return f
    def take(self,f,names):
        f=self.find(f) if isinstance(f,tuple) else self.lift(f)
        for v in names.split():
            def open_one(f,v):
                c=self.ctx
                t=val(f)
                isb=t[0]=="bex"
                i,p=t[-2:]
                g=subst(i,v,p)
                q=g.conclusion[-1]
                intro=fork(mk("ident",c),f)
                if isb:
                    m=t[1]
                    self.ctx=con(con(c,lt(v,m)),q)
                    self.stack.append(lambda h:chain(intro,mk(
                        "boundCases",i,v,m,p,q,c,val(h),g,h)))
                else:
                    assert t[0]=="ex"
                    self.ctx=con(c,q)
                    self.stack.append(lambda h:chain(intro,mk(
                        "exCases",i,v,p,q,c,val(h),g,h)))
                return self.find(q)
            f=open_one(f,v)
        return f
    def exists(self,goal,entries,f):
        if not entries:
            assert goal==val(f),(goal,val(f))
            return self.lift(f)
        x=entries[0]
        i,p=goal[-2:]
        g=subst(i,x,p)
        q=g.conclusion[-1]
        h=self.exists(q,entries[1:],f)
        if goal[0]=="ex": return result(h,"introEx",i,x,p,q,g)
        return self.infer(mk("introBex",i,x,goal[1],p,q,g),lt(x,goal[1]),h)
    def cases(self,f,yes,no):
        f=self.lift(f)
        _,a,d=val(f)
        def side(q,k):
            sub=Block(con(self.ctx,q),self)
            return sub.done(k(sub))
        h,g=side(a,yes),side(d,no)
        return mk("either",self.ctx,a,d,val(h),f,h,g)
    def done(self,f):
        f=self.lift(f)
        for close in reversed(self.stack):
            f=close(f)
        return f

def record(label,h,goal,proof,note=""):
    pf=h.done(proof)
    assert val(pf)==goal,(label,val(pf),goal)
    declare(label,pf,note=note)
def write(name):
    root=Path(__file__).parent/name
    root.with_suffix(".mm0").write_bytes(b.header())
    root.with_suffix(".mmb").write_bytes(b.binary())
    print(name,"theorems",len(b.proofs),"rules",len(b.rules))
