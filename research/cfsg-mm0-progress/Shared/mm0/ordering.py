"""Discrete order and multiplication inequalities over the base equations."""
from base_arithmetic import *

def difference(k,x,y,d):
    return k.take(result(k.find(le(x,y)),"diffExists",x,y,"qdiff"),d)

def transitions():
    x,y,t,a="xyta"
    d,e="p1","p2"
    k=Block(con(le(x,y),le(y,t)))
    f=difference(k,x,y,d)
    g=difference(k,y,t,e)
    w=follow(sym(k.fact("addAssoc",x,d,e)),congr(k,lambda u:add(u,e),k.lift(f)),g)
    prove_as("leChain",k.done(give_le(k,x,t,add(d,e),w)))
    k=Block(con(lt(x,y),le(y,a)))
    k.keep(result(k.find(lt(x,y)),"nextLe",x,y))
    h=les(k,S(x),y,a)
    prove_as("ltLe",result(h,"succLtIff",x,a))
    k=Block(con(le(x,y),lt(y,t)))
    k.keep(result(k.find(le(x,y)),"nextLe",x,S(y)))
    k.keep(result(k.find(lt(y,t)),"nextLe",y,t))
    h=les(k,S(x),S(y),t)
    prove_as("leLt",result(h,"succLtIff",x,t))
    k=Block(con(lt(x,y),lt(y,t)))
    upto(k,x,y)
    prove_as("ltTrans",ll(k,x,y,t))
    k=Block(con(lt(x,y),eq(x,y)))
    eqn=sym(k.find(eq(x,y)))
    k.keep(change_to(k.find(lt(x,y)),lambda u:lt(x,u),eqn))
    f=get_sum(k,x,x,d)
    a0=S(d)
    h=follow(k.fact("plusComm",a0,x),f,sym(fact(k,"zeroAdd",x)))
    goal=imp(eq(add(a0,"ci"),add(z,"ci")),eq(a0,z))
    cancel=closed(mk("cancelRight","ci","cj",a0,z),change("ci",x,goal,"spec"))
    nope=result(chain(h,cancel),"noSuccZero",d,"r")
    prove_as("contra",k.done(nope))
    k=Block(con(lt(x,y),le(y,x)))
    f=lelt(k,x,y,x)
    prove_as("asym",result(fork(f,k.fact("reflexive",x)),"contra",x,x,"p"))

def alternatives():
    x,y="xy"
    pred=lambda u:be(u,"prior",eq(S("prior"),u))
    P=lambda u:dis(eq(u,z),pred(u))
    a=Block(true)
    initial0=close_plain(result(a.fact("reflexive",z),"orLeft",*P(z)[1:]))
    j="stage"
    k=Block(P(j))
    k.keep(k.fact("selfLess",j))
    witness=k.exists(pred(S(j)),[j],k.fact("reflexive",S(j)))
    up=result(witness,"orRight",*P(S(j))[1:])
    case=induct(P,initial0,up,x)
    declare("predecessorCases",case,x)
    a=Block(lt(z,x))
    def bad(h):
        return result(fork(h.find(lt(z,x)),sym(h.find(eq(x,z)))),"contra",z,x,pred(x))
    f=a.cases(weaken(a.ctx,case),bad,lambda h:h.find(pred(x)))
    prove_as("predExists",f)
    k=Block(true)
    g=dis(eq(x,z),lt(z,x))
    def good(h):
        u="prev"
        e=h.take(pred(x),u)
        f=change_to(h.fact("positiveNext",u),lambda t:lt(z,t),e)
        return result(f,"orRight",*g[1:])
    f=k.cases(weaken(k.ctx,case),lambda a:result(a.find(eq(x,z)),"orLeft",*g[1:]),good)
    prove_as("zeroCases",close_plain(f))
    k=Block(le(x,y))
    d="gap"
    v=difference(k,x,y,d)
    out=dis(lt(x,y),eq(x,y))
    def yes(h):
        e=change_to(h.lift(v),lambda t:eq(add(x,t),y),h.find(eq(d,z)))
        return result(trans(sym(h.fact("addZero",x)),e),"orRight",*out[1:])
    def no(h):
        u="pred"
        g=h.take(result(h.find(lt(z,d)),"predExists",d,"prior"),u)
        e=change_to(h.lift(v),lambda t:eq(add(x,t),y),sym(g))
        return result(as_lt(h,x,y,u,e),"orLeft",*out[1:])
    prove_as("leCases",k.done(k.cases(k.fact("zeroCases",d),yes,no)))
    k=Block(lt(x,y))
    f=result(result(k.find(k.ctx),"nextLe",x,y),"leCases",S(x),y)
    g=dis(eq(S(x),y),lt(S(x),y))
    pf=k.cases(f,lambda h:result(h.find(g[2]),"orRight",*g[1:]),lambda h:result(h.find(g[1]),"orLeft",*g[1:]))
    prove_as("succCases",pf)

def compare():
    x,y="xy"
    P=lambda i:dis(eq(i,y),dis(lt(i,y),lt(y,i)))
    def choose(h,g,how,f):
        if how==0: return result(f,"orLeft",*g[1:])
        part=result(f,"orLeft" if how==1 else "orRight",*g[2][1:])
        return result(part,"orRight",*g[1:])
    k=Block(true)
    base=close_plain(k.cases(k.fact("zeroCases",y),
         lambda h:choose(h,P(z),0,sym(h.find(eq(y,z)))),
         lambda h:choose(h,P(z),1,h.find(lt(z,y)))))
    j="stage"
    h=Block(P(j))
    q=P(S(j))
    def equal(a):
        f=change_to(a.fact("selfLess",j),lambda t:lt(t,S(j)),a.find(eq(j,y)))
        return choose(a,q,2,f)
    def smaller(a):
        g=result(a.find(lt(j,y)),"succCases",j,y)
        return a.cases(g,lambda d:choose(d,q,0,d.find(eq(S(j),y))),lambda d:choose(d,q,1,d.find(lt(S(j),y))))
    def larger(a):
        return choose(a,q,2,upto(a,y,j))
    step=h.cases(h.find(P(j)),equal,lambda d:d.cases(d.find(P(j)[2]),smaller,larger))
    prove_as("compare",induct(P,base,step,x))
    g=dis(lt(x,y),le(y,x))
    k=Block(true)
    def same(a):
        f=change_to(a.fact("leSame",x),lambda t:le(t,x),a.find(eq(x,y)))
        return result(f,"orRight",*g[1:])
    def neither(a):
        return a.cases(a.find(P(x)[2]),lambda e:result(e.find(g[1]),"orLeft",*g[1:]),
                                      lambda e:result(upto(e,y,x),"orRight",*g[1:]))
    prove_as("leSplit",close_plain(k.cases(k.fact("compare",x,y),same,neither)))

def monotone():
    x,y,a,d="xyad"
    k=Block(le(x,y))
    v="distance"
    f=difference(k,x,y,v)
    e=trans(sym(k.fact("distribute",x,v,a)),congr(k,lambda u:mul(u,a),f))
    prove_as("timesLe",k.done(give_le(k,mul(x,a),mul(y,a),mul(v,a),e)))
    k=Block(lt(z,d))
    e=result(result(k.find(lt(z,d)),"nextLe",z,d),"timesLe",one,d,x)
    e=change_to(e,lambda u:le(u,mul(d,x)),k.fact("mulOneLeft",x))
    prove_as("mulLower",change_to(e,lambda u:le(x,u),k.fact("mulComm",d,x)))
    k=Block(con(lt(x,y),lt(z,d)))
    k.keep(result(k.find(lt(x,y)),"nextLe",x,y))
    h=result(k.find(le(S(x),y)),"timesLe",S(x),y,d)
    lower=result(k.find(lt(z,d)),"addLt",z,d,mul(x,d))
    lower=change_to(lower,lambda t:lt(t,add(mul(x,d),d)),k.fact("addZero",mul(x,d)))
    lower=change_to(lower,lambda t:lt(mul(x,d),t),sym(k.fact("mulStep",x,d)))
    prove_as("mulStrict",result(fork(lower,h),"ltLe",mul(x,d),mul(S(x),d),mul(y,d)))

def order_proofs():
    transitions()
    alternatives()
    compare()
    monotone()

if __name__=="__main__":
    initial()
    order_proofs()
    print("Replacements",len(replacements))
    write("core")
