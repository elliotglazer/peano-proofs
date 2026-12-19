"""Directly parse the arithmetic target and its routing obligations.

The AST construction here is independent of the schedule proof generator.
"""
from itertools import product
from pathlib import Path
import re
import boundary
from cyclic import add_table, make_ranks, pack_input, encode, guard

def expression(s):
    stream=iter(re.findall(r"[()]|[^()\s]+",s))
    def read(t):
        if t!="(": return t
        r=[]
        for v in stream:
            if v==")": return tuple(r)
            r.append(read(v))
        raise ValueError("unclosed formula")
    data=read(next(stream))
    assert next(stream,None) is None
    return data

def theorem(text,name):
    statement=text.split("theorem "+name+" ",1)[1].split(";",1)[0]
    return [expression(f) for f in statement.split("$")[1::2]]

def renamed(t,env):
    if isinstance(t,str): return env.get(t,t)
    return (t[0],*(renamed(x,env) for x in t[1:]))
def join(*xs):
    r=xs[0]
    for y in xs[1:]: r=("con",r,y)
    return r
def boxed(op,variables,body):
    for x in reversed(variables.split()): body=(op,x,body)
    return body
def no(x): return "neg",x
def pr_imp(p,q): return ("pr",("imp",p,q))

def independent_matrix(t):
    a,c,n="archive","stride","length"
    slot=("lt",t,n)
    def value(k,x):
        m=("succ",("mul",("succ",k),c))
        eq=("eq",a,("add",("mul","qrem",m),x))
        return join(("lt",x,m),("bex",("succ",a),"qrem",eq))
    return join("valid",("lt","zero",c),slot,value(t,"n"),value(("add",n,t),"b"),
                value(("add",("add",n,n),t),"c"),boundary.guard_expr)

def stored(t,r):
    def guarded(expr):
        expr=renamed(expr,dict(n="orderSlot",b="tableSlot",c="strideSlot"))
        for v in ("strideSlot","tableSlot","orderSlot"):
            expr=("bex",("succ","archive"),v,expr)
        return expr
    info=independent_matrix(t)
    additional=("bex",r,"answer",("dis",boundary.bset,"restStored"))
    return "imp",guarded(info),guarded(join(info,additional))

def verify(text):
    expressions=theorem(text,"conditionalRoot")
    assert len(expressions)==20
    actual=expressions[-1]
    G=boundary.guard_expr
    result=("ex","answer",("dis",boundary.bset,"restInput"))
    assert actual==("pr",boxed("al","n b c",("imp",G,result)))
    first=expressions[:6]
    assert first==[("bd","restStored"),("bd","valid"),
                   ("sf","orderSlot","n","restStored","restN"),
                   ("sf","tableSlot","b","restN","restNB"),
                   ("sf","strideSlot","c","restNB","restInput"),
                   ("sf","answer","newAnswer","restInput","restAt")]
    cap=("succ","archive")
    chosen=join(*[("lt",q,cap) for q in ("n","b","c")],independent_matrix("position"))
    hypothetical=("ex","credit",("ball","position","row",
                 ("bex","credit","cert",stored("row","cert"))))
    assert expressions[6]==pr_imp(join(hypothetical,chosen),"proper")
    N=join(chosen,no(boundary.ab_expr),"proper")
    F=join(N,"even")
    L=join(F,"preconnected")
    H=join(L,no("lowRank"))
    R=join(H,no("component"))
    T=join(R,"characteristicTwo")
    assert expressions[7:15]==[
        pr_imp(N,"even"),
        pr_imp(join(F,no("preconnected")),result),
        pr_imp(join(L,"lowRank"),result),
        pr_imp(R,"characteristicTwo"),
        pr_imp(join(H,"component"),result),
        pr_imp(join(T,"atMostTwo"),result),
        pr_imp(join(T,no("atMostTwo"),"exactlyThree"),result),
        pr_imp(join(T,no("atMostTwo"),no("exactlyThree")),result)]
    assert expressions[15:18]==[("sf","book","archive","validRoot","validBook"),
        ("sf","increment","stride","validBook","validStride"),
        ("sf","size","length","validStride","valid")]
    covered=renamed(chosen,dict(archive="book",stride="increment",length="size",
                               position="slotNumber",valid="validRoot"))
    assert expressions[18]==pr_imp(G,boxed("ex","book increment size slotNumber",covered))
    # Fix an active nonabelian position with the preceding entries supplied
    # and the answer false. Check exactly what forces the contradiction.
    essential=[0]*9
    for assignment in product([False,True],repeat=8):
        k,e,p,l,m,h,q,u=assignment
        full=k and e and p and not l
        tail=full and not m and h
        valid=[k,not k or e,not(k and e and not p),not(k and e and p and l),
               not(full and not m) or h,not(full and m),not(tail and q),
               not(tail and not q and u),not(tail and not q and not u)]
        assert not all(valid)
        if valid.count(False)==1:
            essential[valid.index(False)]+=1
    assert min(essential)>0
    print("The target, all 19 hypotheses and 256 Boolean cases agree.")
    records=[]
    for n in (2,3,5):
        T0=add_table(n)
        records.append(pack_input(T0,make_ranks(T0)))
    records.append((1,0,1))
    workspace=encode(x for column in zip(*records) for x in column)
    trials=0
    for j,X in enumerate(records):
        for valid,position,values in product((0,1),range(len(records)+1),(X,(X[0],X[1]+1,X[2]))):
            env=dict(zip(("n","b","c"),values))
            env.update(archive=workspace[0],stride=workspace[1],length=len(records),
                       position=position,valid=valid)
            expected=bool(valid and position==j and X==values and guard(*X))
            assert bool(boundary.eval_at(chosen,env))==expected
            trials+=1
    print("Concrete archive-selection comparisons",trials)
if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    verify(Path(__file__).with_name("schedule.mm0").read_text(encoding="ascii"))
