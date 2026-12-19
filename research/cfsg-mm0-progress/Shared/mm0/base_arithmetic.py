"""Build arithmetic lemmas in the first-order object language of the pilot.

The final linking pass replaces provisional arithmetic interfaces by
the theorems below. The checker sees only the resulting single file.
"""
from arithmetic import *
from emit import Proof, substitute
from cyclic_proof import induct
from collections import OrderedDict
replacements={}
def prove_as(name,pf):
    decl,hyps,goal=b.rules[name]
    assert not hyps and goal==pf.conclusion,(name,goal,pf.conclusion)
    base="derived"+name.capitalize()
    args=[(v,ty) for v,ty,isbd,deps in varlist(decl) if not isbd]
    declare(base,pf," ".join(v for v,_ in args))
    d,h,g=b.rules[base]
    vs=d.split()
    for i,(v,ty) in enumerate(args): vs[i]=v+":"+ty
    b.rules[base]=(" ".join(vs),h,g)
    replacements[name]=base

def q_axioms():
    ax("mulZero",nat("x"),[],eq(mul("x",z),z))
    ax("mulSucc",nat("x y"),[],eq(mul("x",S("y")),add(mul("x","y"),"x")))
    ax("noSuccZero","x:num r:form",[],imp(eq(S("x"),z),"r"))
    ax("ltFromSum",nat("x y d"),[],imp(eq(add("x",S("d")),"y"),lt("x","y")))
    ax("ltToSum",nat("x y")+" diff:!num",[],imp(lt("x","y"),ex("diff",eq(add("x",S("diff")),"y"))))
def congr(k,template,pf):
    x,y=val(pf)[1:]
    return change_to(k.fact("reflexive",template(x)),lambda w:eq(template(x),template(w)),pf)
def prove_eq(name,free,by,P,start,step):
    a=Block(true)
    f=close_plain(start(a))
    h=Block(P("stage"))
    pf=induct(P,f,step(h,"stage",h.find(h.ctx)),by)
    if name in b.rules: prove_as(name,pf)
    else: declare(name,pf,free)
def fact(k,label,*args):
    return weaken(k.ctx,use(label,*args))

def sums():
    x,y,t="xyt"
    prove_eq("zeroAdd","x",x,lambda i:eq(add(z,i),i),
       lambda k:k.fact("addZero",z),
       lambda k,j,h:trans(k.fact("addSucc",z,j),congr(k,S,h)))
    def first(k):
        return trans(k.fact("addZero",S(x)),sym(congr(k,S,k.fact("addZero",x))))
    def up(k,j,h):
        return follow(k.fact("addSucc",S(x),j),congr(k,S,h),
                      sym(congr(k,S,k.fact("addSucc",x,j))))
    prove_eq("succPlus","x y",y,lambda i:eq(add(S(x),i),S(add(x,i))),first,up)
    prove_eq("plusComm","x y",y,lambda i:eq(add(x,i),add(i,x)),
        lambda k:trans(k.fact("addZero",x),sym(fact(k,"zeroAdd",x))),
        lambda k,j,h:follow(k.fact("addSucc",x,j),congr(k,S,h),sym(fact(k,"succPlus",j,x))))
    def init(k):
        return trans(k.fact("addZero",add(x,y)),sym(congr(k,lambda s:add(x,s),k.fact("addZero",y))))
    def step(k,j,h):
        return follow(k.fact("addSucc",add(x,y),j),congr(k,S,h),sym(k.fact("addSucc",x,add(y,j))),
                      sym(congr(k,lambda s:add(x,s),k.fact("addSucc",y,j))))
    prove_eq("addAssoc","x y t",t,lambda i:eq(add(add(x,y),i),add(x,add(y,i))),init,step)
    a=Block(true)
    prove_as("succAsAdd",close_plain(sym(trans(a.fact("addSucc",x,z),congr(a,S,a.fact("addZero",x))))))

def products():
    d,x,y,t="dxyt"
    prove_eq("mulZeroLeft","d",d,lambda i:eq(mul(z,i),z),
       lambda k:k.fact("mulZero",z),
       lambda k,j,h:follow(k.fact("mulSucc",z,j),k.fact("addZero",mul(z,j)),h))
    def base(k):
        return follow(k.fact("mulZero",S(x)),sym(k.fact("mulZero",x)),sym(k.fact("addZero",mul(x,z))))
    def up(k,j,h):
        mid=mul(x,j)
        switch=follow(k.fact("addSucc",j,x),congr(k,S,k.fact("plusComm",j,x)),sym(k.fact("addSucc",x,j)))
        return follow(k.fact("mulSucc",S(x),j),congr(k,lambda t:add(t,S(x)),h),
               k.fact("addAssoc",mid,j,S(x)),congr(k,lambda t:add(mid,t),switch),
               sym(k.fact("addAssoc",mid,x,S(j))),sym(congr(k,lambda t:add(t,S(j)),k.fact("mulSucc",x,j))))
    prove_eq("mulStep","x y",y,lambda i:eq(mul(S(x),i),add(mul(x,i),i)),base,up)
    prove_eq("mulComm","x y",y,lambda i:eq(mul(x,i),mul(i,x)),
       lambda k:trans(k.fact("mulZero",x),sym(k.fact("mulZeroLeft",x))),
       lambda k,j,h:follow(k.fact("mulSucc",x,j),congr(k,lambda t:add(t,x),h),sym(k.fact("mulStep",j,x))))
    a=Block(true)
    one_l=follow(a.fact("mulStep",z,d),congr(a,lambda s:add(s,d),a.fact("mulZeroLeft",d)),fact(a,"zeroAdd",d))
    prove_as("mulOneLeft",close_plain(one_l))
    def base2(k):
        return follow(congr(k,lambda t:mul(t,d),k.fact("addZero",x)),sym(k.fact("addZero",mul(x,d))),
                  sym(congr(k,lambda t:add(mul(x,d),t),k.fact("mulZeroLeft",d))))
    def up2(k,j,h):
        return follow(congr(k,lambda t:mul(t,d),k.fact("addSucc",x,j)),k.fact("mulStep",add(x,j),d),
             congr(k,lambda t:add(t,d),h),k.fact("addAssoc",mul(x,d),mul(j,d),d),
             sym(congr(k,lambda t:add(mul(x,d),t),k.fact("mulStep",j,d))))
    prove_eq("distribute","x y d",y,lambda i:eq(mul(add(x,i),d),add(mul(x,d),mul(i,d))),base2,up2)
    def base3(k):
        return follow(congr(k,lambda u:mul(u,t),k.fact("mulZeroLeft",y)),k.fact("mulZeroLeft",t),
                      sym(k.fact("mulZeroLeft",mul(y,t))))
    def up3(k,j,h):
        return follow(congr(k,lambda u:mul(u,t),k.fact("mulStep",j,y)),
            k.fact("distribute",mul(j,y),y,t),congr(k,lambda u:add(u,mul(y,t)),h),
            sym(k.fact("mulStep",j,mul(y,t))))
    prove_eq("mulAssoc","x y t",x,lambda i:eq(mul(mul(i,y),t),mul(i,mul(y,t))),base3,up3)

def equality_laws():
    x,y,a="xya"
    k=Block(con(eq(x,y),lt(a,y)))
    prove_as("orderEq",change_to(k.find(lt(a,y)),lambda s:lt(a,s),sym(k.find(eq(x,y)))))

def get_sum(k,x,y,d):
    return k.take(result(k.find(lt(x,y)),"ltToSum",x,y,"diff"),d)
def as_lt(k,x,y,d,f):
    return result(f,"ltFromSum",x,y,d)
def diff_le(k,x,y,d):
    f=get_sum(k,x,S(y),d)
    return result(trans(sym(k.fact("addSucc",x,d)),f),"inj",add(x,d),y)
def give_le(k,x,y,d,f):
    return as_lt(k,x,S(y),d,trans(k.fact("addSucc",x,d),congr(k,S,f)))

def order_basic():
    x,y,a,d,r="xyadr"
    h=Block(true)
    prove_as("selfLess",close_plain(give_le(h,x,x,z,h.fact("addZero",x))))
    prove_as("leSame",mk("selfLess",x))
    prove_as("plusLe",close_plain(give_le(h,x,add(x,y),y,h.fact("reflexive",add(x,y)))))
    prove_as("positiveNext",close_plain(as_lt(h,z,S(x),x,fact(h,"zeroAdd",S(x)))))
    prove_as("leZero",mk("positiveNext",x))
    prove_as("zeroOne",mk("selfLess",z))
    k=Block(lt(x,z))
    f=get_sum(k,x,z,d)
    bad=trans(sym(k.fact("addSucc",x,d)),f)
    prove_as("noneLt",k.done(result(bad,"noSuccZero",add(x,d),r)))
    prove_as("contradict",mk("noneLt",z,"p"))
    k=Block(lt(x,y))
    f=get_sum(k,x,y,d)
    h=trans(fact(k,"succPlus",x,S(d)),congr(k,S,f))
    prove_as("nextLe",k.done(as_lt(k,S(x),S(y),d,h)))
    k=Block(lt(S(x),S(y)))
    f=get_sum(k,S(x),S(y),d)
    h=result(trans(sym(fact(k,"succPlus",x,S(d))),f),"inj",add(x,S(d)),y)
    prove_as("succLtIff",k.done(as_lt(k,x,y,d,h)))
    k=Block(lt(x,y))
    f=get_sum(k,x,y,d)
    prove_as("ltWeaken",k.done(give_le(k,x,y,S(d),f)))
    k=Block(lt(x,y))
    f=get_sum(k,x,y,d)
    h=trans(k.fact("addAssoc",a,x,S(d)),congr(k,lambda u:add(a,u),f))
    prove_as("addLt",k.done(as_lt(k,add(a,x),add(a,y),d,h)))
    k=Block(le(x,y))
    e=diff_le(k,x,y,d)
    g=change_to(k.fact("plusLe",d,x),lambda u:le(d,u),trans(k.fact("plusComm",d,x),e))
    k.keep(g)
    out=k.exists(be(S(y),"qdiff",eq(add(x,"qdiff"),y)),[d],e)
    prove_as("diffExists",k.done(out))

def initial():
    numbers()
    q_axioms()
    sums()
    products()
    equality_laws()
    order_basic()

if __name__=="__main__":
    initial()
    write("core")
