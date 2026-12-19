"""Counting an arbitrary bounded formula via a certified numerical mask."""
from mask_selection import *
from cardinality import howMany, incl, out

def exact(P,x,w):
    return all_of(lt(z,P[1]),mask_property(*P),howMany.graph((*P,length),x,w))
def counted(x):
    return U0("maskCode maskStride traceLimit",exact(("maskCode","maskStride"),x,"traceLimit"))
def has_count():
    return ex("cardinality",con(le("cardinality",length),counted("cardinality")))

def total_count():
    hypotheses=b.assume(bd(pred),sf(T,J,pred,pj),sf(T,X,pred,px))
    with bind(pred_form,hypotheses):
        k=Block(true)
        P=("maskB","maskC")
        mask=k.take(weaken(k.ctx,selfcall("boundedMask",*hypotheses))," ".join(P))
        x,w="number0","bound0"
        proof=k.take(given(k,"maskCountTotal",*P,length),x)
        small=k.infer(use("countBound",*P,length,x),proof)
        g=k.take(proof,w)
        h=k.exists(counted(x),[*P,w],fork(k.lift(mask),g))
        final=close_plain(k.done(k.exists(has_count(),[x],fork(k.lift(small),h))))
    free="listSize:num predicate:form.row atJ:form.position atX:form.freshRow"
    visible=prefix_bound+sorted(vars_of(final.conclusion)-set(prefix_bound)-{length,pred})
    schema("boundedCount",visible,free,hypotheses,final,
           "There is an exact count below or equal to the length, with a mask and checked computation.")

def unique_count():
    hypotheses=b.assume(sf(T,X,pred,px))
    with bind({pred:[T],px:[X]},hypotheses):
        x,y="countX","countY"
        P,Q=("maskB","maskC"),("maskD","maskE")
        k=Block(con(counted(x),counted(y)))
        for d,A,r in ((x,P,"creditX"),(y,Q,"creditY")):
            h=k.take(counted(d)," ".join((*A,r)))
            k.keep(k.exists(out(A,length,d),[r],right(h)))
        def direction(A,H,u,v):
            a=k.subproof()
            q=a.all(incl(A,H,length),X)
            a.assume(q[1])
            member=apply(right(a.inst(mask_property(*A),X)),a.find(q[1]))
            was=apply(left(a.inst(mask_property(*H),X)),member)
            eqmask=a.done(was)
            info=k.infer(use("countComparison",*A,*H,length,u,v),
                         out(A,length,u),out(H,length,v),eqmask)
            return k.keep(left(left(info)))
        low=direction(P,Q,x,y)
        high=direction(Q,P,y,x)
        def bad(a): return a.infer(use("asym",x,y,eq(x,y)),lt(x,y),high)
        g=k.cases(chain(low,use("leCases",x,y)),bad,lambda a:a.find(eq(x,y)))
        final=k.done(g)
    free="listSize:num countX:num countY:num predicate:form.row atX:form.freshRow"
    visible=[T,X]+sorted(vars_of(final.conclusion)-{T,X,x,y,length,pred})
    schema("boundedCountUnique",visible,free,hypotheses,final,
           "Two exact counts for this predicate agree, even if their numerical masks differ.")

def schemas():
    general_masks()
    total_count()
    unique_count()

if __name__=="__main__":
    from cardinality import extend, numerical_data, compile_programs, zeroCount, tick, counting
    extend(numerical_data,lambda:compile_programs((zeroCount,tick,howMany)),counting)
    schemas()
    write("bsTest")
