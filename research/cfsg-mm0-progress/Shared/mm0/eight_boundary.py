"""Parse all premises of the rectangular eight-input theorem without its generator."""
from schedule_boundary import theorem, boxed, no, renamed, join, pr_imp
from data_boundary import read, both, zero, one, false, lt, le, s, eq, arrow, exists, eval_at
import boundary
from pathlib import Path
from itertools import product
from cyclic import encode, guard, pack_input, make_ranks

root=Path(__file__).resolve().parent
M,P,Q="imageN imageB imageC".split()
F,G,D="orderSlot tableSlot strideSlot".split()
def rem(b,c,i,v): return read(b,i,c,v)
def product_at(x,y,h,n="n",b="b",c="c"):
    return rem(b,c,("add",("mul",n,x),y),h)
def block(names,t,limit="n",op="ball"):
    for j in reversed(names.split()): t=op,limit,j,t
    return t
def some(v,t,limit="n"): return block(v,t,limit,"bex")
def member(x): return rem("a","h",x,one)
def maps(x,i): return rem("r","s",x,i)
def invol(x): return join(lt(zero,x),product_at(x,x,zero))

x,y,z="xyz"
u,v,w="uvw"
def pieces():
    closed=block("x y z",arrow(join(member(x),member(y),product_at(x,y,z)),member(z)))
    inv=block(x,arrow(member(x),some(y,join(member(y),product_at(x,y,zero),product_at(y,x,zero)))))
    return closed,inv

def image_of_subgroup():
    closed,inv=pieces()
    prop=join(lt("d","n"),arrow(member("d"),false))
    tot=block(x,arrow(member(x),some(u,maps(x,u),M)))
    onto=block(u,some(x,join(member(x),maps(x,u))),M)
    group=join(lt(zero,"h"),lt(zero,"s"),member(zero),closed,inv,prop,tot,onto)
    arg=join(member(x),member(y),product_at(x,y,z),maps(x,u),maps(y,v),maps(z,w))
    rhs=product_at(u,v,w,M,P,Q)
    hom=block("x y z",block("u v w",arrow(arg,rhs),M))
    return boxed("ex","a h r s d",join(group,hom))

def strong():
    g="g"
    closure,inv=pieces()
    outside=some(x,no(member(x)))
    even=some(x,join(member(x),invol(x)))
    pairs=join(member(x),invol(x),member(y),product_at(g,x,z),product_at(y,g,z))
    overlap=block("g x y z",arrow(pairs,member(g)))
    return boxed("ex","a h",join(lt(zero,"h"),member(zero),closure,inv,outside,even,overlap))

def rank_three():
    def comm(a,d):
        return some("prod",join(product_at(a,d,"prod"),product_at(d,a,"prod")))
    return some("x y z",join(lt(x,y),lt(y,z),invol(x),invol(y),invol(z),
                             comm(x,y),comm(x,z),comm(y,z),no(product_at(x,y,z))))

def same_operation(n,p,q,b,c):
    return block("x y z",both(product_at(x,y,z,n,p,q),product_at(x,y,z,n,b,c)),n)

def image_premise():
    raw=renamed(boundary.guard_expr,dict(n=M,b=P,c=Q))
    ab=renamed(boundary.ab_expr,dict(n=M,b=P,c=Q))
    condition=join(raw,no(ab),image_of_subgroup())
    same=same_operation(M,P,Q,G,D)
    guest=renamed(boundary.guard_expr,dict(n=F,b=G,c=D))
    good=renamed(boundary.bset,dict(n=F,b=G,c=D))
    accept=exists("answer",("dis",good,"restStored"))
    witness=boxed("ex","orderSlot tableSlot strideSlot",join(eq(F,M),same,guest,accept))
    return boxed("al","imageN imageB imageC",arrow(condition,witness))

def parse(text):
    claims=theorem(text,"eightInputs")
    assert len(claims)==14
    actual=theorem((root/"schedule.mm0").read_text(encoding="ascii"),"conditionalRoot")[-1]
    result=exists("answer",("dis",boundary.bset,"restInput"))
    assert claims[-1]==actual==("pr",boxed("al","n b c",arrow(boundary.guard_expr,result)))
    assert claims[:5]==[("bd","restStored"),("sf",F,"n","restStored","restN"),
                       ("sf",G,"b","restN","restNB"),("sf",D,"c","restNB","restInput"),
                       ("sf","answer","newAnswer","restInput","restAt")]
    k=image_premise()
    N=join(boundary.guard_expr,no(boundary.ab_expr),k)
    even=some("factor",eq(("mul","factor",s(one)),"n"),s("n"))
    E=join(N,even)
    J=join(E,no(strong()))
    H=join(J,rank_three())
    R=join(H,no("component"))
    T=join(R,"characteristicTwo")
    expected=[pr_imp(N,even),pr_imp(join(E,strong()),result),
              pr_imp(join(J,no(rank_three())),result),pr_imp(R,"characteristicTwo"),
              pr_imp(join(H,"component"),result),pr_imp(join(T,"atMostTwo"),result),
              pr_imp(join(T,no("atMostTwo"),"exactlyThree"),result),
              pr_imp(join(T,no("atMostTwo"),no("exactlyThree")),result)]
    for i,(g,t) in enumerate(zip(claims[5:13],expected),1): assert g==t,("branch",i)
    group=boundary.guard_expr[1]
    assert theorem(text,"properHalf")==[pr_imp(join(group,image_of_subgroup()),le(("add",M,M),"n"))]
    matched=same_operation("n","b","c","shortB","commonStep")
    short=renamed(boundary.guard_expr,dict(b="shortB",c="commonStep"))
    uniform=theorem(text,"uniformInput")
    assert len(uniform)==1 and uniform[0][1][0]=="imp"
    assert uniform[0][1][2]==some("shortB",join(matched,short),s("maxDividend"))
    assert theorem(text,"properSectionsFromPrefix")[-1][1][2]==k
    print("Five syntax premises, all eight branch formulas, image hypothesis and identical root conclusion.")

def logic():
    sole=[0]*8
    for e,se,r,m,h,q,d in product((False,True),repeat=7):
        rem=e and not se
        large=rem and r
        hard=large and not m
        top=hard and h
        permitted=[e,not(e and se),not(rem and not r),not hard or h,not(large and m),
                   not(top and q),not(top and not q and d),not(top and not q and not d)]
        assert not all(permitted)
        if permitted.count(False)==1: sole[permitted.index(False)]+=1
    assert min(sole)>0
    print("128 branch assignments, isolated failures",sole)

if __name__=="__main__":
    parse((root/"eight.mm0").read_text(encoding="ascii"))
    logic()
