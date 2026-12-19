"""A largest attainable score. The size of its witness is unbounded."""
from selection import *
from induction_formula import formula, apply_at, switch
from arithmetic import false
from grid import negative

a,h,x,u,y,v,r,t="score traceA trial traceX nextTrial traceY larger traceR".split()
i,j,N="floorIndex","floorStep","maxScore"
D,Dx,Dxu,Dy,Dyv,Dr,Dyt="achieved atTrial atTraceX atNext atTraceY atLarger atNextR".split()
forms={D:[a,h],Dx:[x,h],Dxu:[x,u],Dy:[y,h],Dyv:[y,v],Dr:[r,t],Dyt:[y,t]}
renamings=[sf(a,x,D,Dx),sf(h,u,Dx,Dxu),sf(a,y,D,Dy),sf(h,v,Dy,Dyv),
           sf(r,y,Dr,Dyt),sf(t,v,Dyt,Dyv)]
def larger(d): return be(S(N),r,ex(t,con(lt(d,r),Dr)))
def absent(p): return imp(p,false)
some=be(S(N),a,ex(h,D))
best=be(S(N),a,ex(h,con(D,absent(larger(a)))))
def P(m): return ex(a,ex(h,all_of(D,le(a,N),le(m,a))))
ctx=con(some,absent(best))
induction=formula(i,j,P(i))
public=[a,h,x,u,y,v,r,t,i,j]
free=nat(N)+" "+" ".join(name+":form."+".".join(deps) for name,deps in forms.items())

def begin_max():
    k=Block(ctx)
    w=k.take(some,x+" "+u)
    return k.done(k.exists(P(z),[x,u],join(w,k.find(le(x,N)),given(k,"leZero",x))))

def contradiction(k,event,goal):
    f=apply(k.find(absent(best)),event)
    return chain(f,use("noneLt",z,goal))

def advance_max():
    k=Block(con(ctx,P(j)))
    k.take(P(j),x+" "+u)
    goal=P(S(j))
    def yes(g):
        g.take(larger(x),y+" "+v)
        gt=g.infer(use("leLt",j,x,y),le(j,x),lt(x,y))
        bound=chain(gt,use("nextLe",j,y))
        return g.exists(goal,[y,v],join(g.find(Dyv),g.find(le(y,N)),bound))
    def no(g):
        denied=negative(g,larger(x))
        win=g.exists(best,[x,u],fork(g.find(Dxu),denied))
        return contradiction(g,win,goal)
    return k.done(conditional_scope(k,larger(x),goal,yes,no))

def conditional_max():
    facts=b.assume(*renamings,pr(induction))
    with bind(forms,facts):
        rise=apply_at(ctx,i,j,P(i),begin_max(),advance_max(),facts[-1],S(N))
        k=Block(some)
        def pass0(g): return g.find(best)
        def fail(g):
            q=negative(g,best)
            top=chain(fork(g.find(some),q),rise)
            g.take(top,x+" "+u)
            bad=g.infer(use("leChain",S(N),x,N),le(S(N),x),le(x,N))
            return g.infer(use("contra",S(N),S(N),best),bad,g.fact("reflexive",S(N)))
        result0=conditional_scope(k,best,best,pass0,fail)
    schema("maximumUsingInstance",public,free,facts,result0,
           "The precise internal induction instance is the last premise.")

def prove_max():
    facts=b.assume(bd(D),*renamings)
    p=P(i)
    matrix=p[2][2]
    shape0=shape(matrix,{D:facts[0]})
    sigma=mk("sigmaEx",a,p[2],mk("sigmaEx",h,matrix,mk("sigmaZero",matrix,shape0)))
    premise=mk("inductionFormula",i,j,p,sigma)
    result0=selfcall("maximumUsingInstance",*facts[1:],premise)
    schema("maximumAttained",public,free,facts,result0,
           "Among inhabited scores up to a bound, some score has no larger attainable competitor.")

def maximal(full):
    if full: switch()
    conditional_max()
    if full: prove_max()

if __name__=="__main__":
    build(False)
    maximal("--legacy" not in sys.argv)
    write("maximumTest")
