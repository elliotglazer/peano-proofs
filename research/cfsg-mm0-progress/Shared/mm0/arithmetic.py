"""Proof-producing helpers for numerical induction and remainder computations."""
from polynomial import *
from cyclic_proof import Div, make_div, lelt, ll, lo, les, upto, succle, absurd
from pilot import neg
false=lt(z,z)
true=eq(z,z)

def numbers():
    add_rules()
    ring_rules()
    ax("excluded","p:form q:form",[],imp(con("p",neg("p")),"q"))
    ax("predExists",nat("x")+" prior:!num",[],imp(lt(z,"x"),be("x","prior",eq(S("prior"),"x"))))
    ax("succLtIff",nat("x y"),[],imp(lt(S("x"),S("y")),lt("x","y")))
def close_plain(f):
    assert endpoints(f)[0]==true
    return closed(mk("reflexive",z),f)

def sigma(t):
    if t[0]=="ex": return mk("sigmaEx",*t[1:],sigma(t[2]))
    return mk("sigmaZero",t,bounded(t))

def sigma_induction(P,initial,step,target):
    i,j="ind","step"
    p=P(i)
    first=closed(initial,change(i,z,p,"toAt"))
    next_case=chain(change(i,j,p,"fromAt"),step,change(i,S(j),p,"toAt"))
    all_i=mk("induct",i,j,p,sigma(p),first,next_case)
    return closed(all_i,change(i,target,p,"spec"))

def conditional_scope(k,cond,goal,yes,no):
    def within(t,f):
        st=Block(con(k.ctx,t),k)
        return st.done(f(st))
    return mk("split",k.ctx,cond,goal,within(cond,yes),within(neg(cond),no))

def ex_ind(variables,target,guard,matrix,start,next_case):
    """Derive guard(target) -> exists V matrix(target,V), using only induct.

    In the induction formula the bounded guard goes inside all existential
    binders. The two branches of split supply ordinary or dummy witnesses.
    Every formula submitted to induction carries a sigma derivation.
    """
    names=variables.split()
    opening=" ".join("given"+str(i) for i in range(len(names)))
    given=opening.split()
    def P(i): return U(variables,imp(guard(i),matrix(i,*names)))
    def Q(i): return U(variables,matrix(i,*names))
    def branch(k,i,is_step):
        def yes(d):
            q=Q(i)
            e=d.subproof()
            out=next_case(e,q,guard("step"),P("step")) if is_step else start(e,q)
            proof=e.done(out)
            assert val(proof)==q
            h=d.take(proof,opening)
            temp=d.subproof()
            temp.assume(guard(i))
            f=temp.done(h)
            return d.exists(P(i),given,f)
        def no(d):
            temp=d.subproof()
            temp.assume(guard(i))
            h=temp.infer(mk("excluded",guard(i),matrix(i,*[z]*len(names))),guard(i),neg(guard(i)))
            return d.exists(P(i),[z]*len(names),temp.done(h))
        return conditional_scope(k,guard(i),P(i),yes,no)
    initial=close_plain(branch(Block(true),z,False))
    step=branch(Block(P("step")),S("step"),True)
    last=sigma_induction(P,initial,step,target)
    e=Block(guard(target))
    h=e.take(weaken(e.ctx,last),opening)
    w=apply(h,e.find(guard(target)))
    return e.done(e.exists(Q(target),given,w))

def IH(k,previous,guard,variables):
    prior=k.take(previous,variables)
    result0=apply(prior,k.find(guard))
    def cache(f):
        k.keep(f)
        if val(f)[0]=="con":
            cache(left(f))
            cache(right(f))
    cache(result0)
    return result0

def mul_pos(k,x,y):
    l=k.keep(result(k.find(lt(z,y)),"mulLower",x,y))
    return k.keep(lelt(k,z,x,mul(x,y)))

def replace_r(k,x,y,e):
    """Rewrite the right argument of a comparison or equality."""
    f=k.lift(x)
    return change_to(f,lambda m:y(m),k.lift(e))

def rewrite(k,f,template,g):
    return change_to(k.lift(f),template,k.lift(g))

def offset_lower(k,x,y):
    return k.keep(k.fact("plusLe",x,y))

def offset_right(k,x,y):
    return k.keep(change_to(k.fact("plusLe",y,x),lambda m:le(y,m),k.fact("plusComm",y,x)))

def read_cert(k,b0,m,r,h,e):
    """From b0=h*m+r and r<m, supply the required bounded quotient h."""
    k.keep(k.fact("positiveNext",m[1]))
    k.keep(result(k.find(lt(z,m)),"mulLower",h,m))
    offset_lower(k,mul(h,m),r)
    l=les(k,h,mul(h,m),add(mul(h,m),r))
    k.keep(change_to(l,lambda t:le(h,t),sym(e)))
    q=read(b0,m,r)
    return fork(k.find(lt(r,m)),k.exists(q[2],[h],e))

def common(n0,c):
    return ba(S(n0),"numberD",imp(lt(z,"numberD"),Div("numberD",c)))

def ready(n0,limit,c):
    return con(lt(limit,c),common(n0,c))

def common_multiple():
    n0,limit="length","size"
    v,prev,j="seed","oldSeed","step"
    def matrix(i,c): return ready(i,limit,c)
    def start(k,q):
        c=S(limit)
        a=k.subproof()
        t="dd"
        p=a.all(common(z,c),t)
        a.assume(p[1])
        r=absurd(a,z,t,p[2])
        return k.exists(q,[c],fork(k.fact("selfLess",limit),a.done(r)))
    def step(k,q,guard,prev_formula):
        IH(k,prev_formula,guard,prev)
        c=mul(S(j),prev)
        k.keep(k.fact("positiveNext",j))
        l=result(k.find(lt(z,S(j))),"mulLower",prev,S(j))
        k.keep(change_to(l,lambda m:le(prev,m),k.fact("mulComm",prev,S(j))))
        bigger=lelt(k,limit,prev,c)
        a=k.subproof()
        t="dd"
        p=a.all(common(S(j),c),t)
        a.assume(p[1])
        def final(s):
            pf=change_to(s.fact("mulComm",prev,t),lambda m:eq(mul(prev,t),mul(m,prev)),s.find(eq(t,S(j))))
            return make_div(s,prev,t,c,pf)
        def prior(s):
            f=apply(s.inst(common(j,prev),t),s.find(lt(z,t)))
            d="coeff"
            s.take(f,d)
            pf=trans(ri(s,mul(mul(S(j),d),t),mul(S(j),mul(d,t))),
                change_to(s.fact("reflexive",mul(S(j),mul(d,t))),lambda m:eq(mul(S(j),mul(d,t)),mul(S(j),m)),s.find(eq(mul(d,t),prev))))
            return make_div(s,mul(S(j),d),t,c,pf)
        cases=a.cases(result(a.find(le(t,S(j))),"leCases",t,S(j)),prior,final)
        return k.exists(q,[c],fork(bigger,a.done(cases)))
    d=ex_ind(v,n0,lambda i:true,matrix,start,step)
    declare("largeMultiple",close_plain(d),"length size","A positive step exceeding size and divisible by 1 through length.")
if __name__=="__main__":
    numbers()
    common_multiple()
    write("core")
