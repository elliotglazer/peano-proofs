"""Interpret the actual abelianTagZero text over small standard inputs."""
import re
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cyclic import (guard, produce, out0, table, abelian, make_ranks, pack_input,
                    triple, split3, add_table, encode)
if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parent
text = (root/"abelian.mm0").read_text(encoding="ascii")
part = text.split("theorem abelianTagZero ",1)[1].split(";",1)[0]
assert part.count("$")==2, "unexpected hypotheses"
tokens = iter(re.findall(r"[()]|[^()\s]+",part.split("$")[1]))
def parse(t):
    if t!="(":
        return t
    row=[]
    for v in tokens:
        if v==")":
            return tuple(row)
        row.append(parse(v))
    raise ValueError("unclosed expression")
goal=parse(next(tokens))
assert next(tokens,None) is None
assert goal[0]=="pr"
arrow,condition,some=goal[1]
assert (arrow,some[:2])==("imp",("ex","answer"))
assert condition[0]=="con"
guard_expr, ab_expr=condition[1:]
bset=some[-1]
assert bset[:3]==("bex",("succ","answer"),"vecB")
cset=bset[-1]
assert cset[:3]==("bex",("succ","answer"),"vecC")
core=cset[-1]
# Check the actual packing expression. The decoded witnesses are forced
# because the intervals [s^2,s^2+s] are disjoint.
left=core
while left[0]=="con":
    left=left[1]
def p(x,y):
    s=("add",x,y)
    return ("add",("mul",s,s),x)
assert left==("eq","answer",p("zero",p("n",p("n",p("vecB","vecC")))))

def eval_at(t,env):
    if t=="zero": return 0
    if isinstance(t,str): return env[t]
    op=t[0]
    if op=="succ": return eval_at(t[1],env)+1
    if op in ("ball","bex"):
        _,lim,v,f=t
        size=eval_at(lim,env)
        if v=="qrem":
            # Equivalent to testing every quotient below the given bound.
            assert op=="bex" and f[0]=="eq" and f[2][0]=="add" and f[2][1][:2]==("mul","qrem")
            a,m,r=(eval_at(s,env) for s in (f[1],f[2][1][2],f[2][2]))
            assert m>0
            return a>=r and (a-r)%m==0 and (a-r)//m<size
        fold=all if op=="ball" else any
        return fold(eval_at(f,{**env,v:k}) for k in range(size))
    x=eval_at(t[1],env)
    if op=="imp": return not x or eval_at(t[2],env)
    if op=="con": return x and eval_at(t[2],env)
    if op=="dis": return x or eval_at(t[2],env)
    y=eval_at(t[2],env)
    if op=="lt": return x<y
    if op=="eq": return x==y
    if op=="add": return x+y
    if op=="mul": return x*y
    raise ValueError(op)

def interpret(X,answer):
    try:
        tag,number,w=split3(answer)
        length,B,C=split3(w)
    except ValueError:
        return False
    if B>answer or C>answer:
        return False
    env=dict(zip(("n","b","c"),X))
    return eval_at(core,{**env,"answer":answer,"vecB":B,"vecC":C})

def run():
    guards=answers=0
    for n in (2,3):
        T=add_table(n)
        for row in product(range(n),repeat=n*(n-1)):
            R=((999,)*n,)+tuple(row[k:k+n] for k in range(0,len(row),n))
            X=pack_input(T,R)
            env=dict(zip(("n","b","c"),X))
            assert eval_at(guard_expr,env)==guard(*X)
            assert eval_at(ab_expr,env)==abelian(T)
            guards+=1
    for n in (2,3,4,5):
        T=add_table(n)
        ranks=make_ranks(T) if n!=4 else (tuple(range(n)),)*n
        X=pack_input(T,ranks)
        for v in product(range(n+1),repeat=n):
            # Exhaust all n<=4. At 5, sample one varied coordinate at a time.
            if n==5 and sum(a!=b for a,b in enumerate(v))>1: continue
            w=triple(0,n,triple(n,*encode(v)))
            assert interpret(X,w)==out0(*X,w)
            answers+=1
        if n!=4:
            w=produce(*X)
            assert interpret(X,w)
            for t in (w+1,triple(1,n,split3(w)[2]),triple(0,n+1,split3(w)[2]),3):
                assert not interpret(X,t)
                answers+=1
        bad=[list(row) for row in T]
        bad[0][0]=n
        Y=pack_input(bad,ranks)
        assert not eval_at(guard_expr,dict(zip(("n","b","c"),Y)))
        guards+=1
    print("Parsed abelianTagZero from the checked specification.")
    print("Input comparisons:",guards,"Output comparisons:",answers)
if __name__=="__main__": run()
