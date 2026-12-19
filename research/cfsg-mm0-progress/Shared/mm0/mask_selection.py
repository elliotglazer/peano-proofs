"""A mask for an arbitrary bounded predicate in the arithmetic language."""
from selection import *
from arithmetic import conditional_scope
from pilot import neg

pred,pj,px="predicate atJ atX".split()
pred_form={pred:[T],pj:[J],px:[X]}
def pattern(p,w):
    return con(imp(p,eq(w,one)),imp(eq(w,one),p))
def interpretation(p,m,c,x):
    r=residue_at(m,x,c,one)
    return con(imp(p,r),imp(r,p))
def mask_property(m,c):
    return ba(length,T,interpretation(pred,m,c,T))
def binary_mask():
    return U0("maskCode maskStride",con(lt(z,"maskStride"),mask_property("maskCode","maskStride")))
U0=deduce.U
two=S(one)
def create_choice(ren,facts):
    typed={Q:pattern(pred,W),QJ:pattern(pj,W),QX:pattern(px,W),
           QJY:pattern(pj,Y),QXU:pattern(px,U),cap:two}
    expr=typed[Q]
    tests=[shape(expr,{pred:facts[0]}),ren(T,J,expr),ren(T,X,expr),
           ren(W,Y,typed[QJ]),ren(W,U,typed[QX])]
    args=[typed.get(v,v) for v,_,_,_ in varlist(b.rules["boundedSelection"][0])]
    return mk("boundedSelection",*args,*tests)
def fill(k,domain):
    g=k.subproof()
    goal=g.all(domain,X)
    def yes(a):
        a.keep(given(a,"selfLess",one))
        h=a.subproof()
        h.assume(px)
        f=h.done(h.fact("reflexive",one))
        h=a.subproof()
        h.assume(eq(one,one))
        w=h.done(h.find(px))
        return a.exists(goal,[one],fork(f,w))
    def no(a):
        a.keep(given(a,"positiveNext",one))
        h=a.subproof()
        h.assume(px)
        f=h.done(h.infer(mk("excluded",px,eq(z,one)),h.find(px),neg(px)))
        h=a.subproof()
        h.assume(eq(z,one))
        w=h.done(h.infer(use("contra",z,one,px),given(h,"zeroOne"),eq(z,one)))
        return a.exists(goal,[z],fork(f,w))
    return g.done(conditional_scope(g,px,goal,yes,no))

def arbitrary_mask():
    hypotheses=b.assume(bd(pred),sf(T,J,pred,pj),sf(T,X,pred,px))
    with bind(pred_form,hypotheses) as ren:
        proof=create_choice(ren,hypotheses)
        k=Block(true)
        initial=fill(k,endpoints(proof)[0])
        selected_entries=chain(initial,proof)
        m,c="maskB","maskC"
        info=k.take(selected_entries,c)
        cells=k.take(right(info),m)
        g=k.subproof()
        q=g.all(mask_property(m,c),X)
        f=g.take(g.inst(cells,X),Y)
        link,encoded=left(f),right(f)
        h=g.subproof()
        p=h.assume(px)
        same=apply(h.lift(left(link)),p)
        put=h.done(change_to(h.lift(encoded),lambda u:residue_at(m,X,c,u),same))
        h=g.subproof()
        r=h.assume(residue_at(m,X,c,one))
        e=h.infer(use("cellUnique",m,modulus(X,c),Y,one),encoded,r)
        retrieve=h.done(apply(h.lift(right(link)),e))
        verified=g.done(fork(put,retrieve))
        step=k.exists(binary_mask(),[m,c],fork(k.lift(left(info)),verified))
        final=close_plain(k.done(step))
    free="listSize:num predicate:form.row atJ:form.position atX:form.freshRow"
    exposed=prefix_bound+["maskCode","maskStride","qrem"]
    schema("boundedMask",exposed,free,hypotheses,final,
           "Every bounded numerical predicate on a finite interval has an exact membership mask.")

def general_masks():
    choice_theorems()
    arbitrary_mask()

if __name__=="__main__":
    build()
    general_masks()
    write("selectTest")
