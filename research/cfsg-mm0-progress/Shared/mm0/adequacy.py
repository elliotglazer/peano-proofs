"""The rank input is equivalent to simplicity against numerical masks."""
from recode import *

mask_free=contrary(mask_goal())
certified=U("witnessB witnessC",mapped("witnessB","witnessC"))
mb0,mc0="testMask","testStride"
def back_cell(k,x,y,v):
    return apply(right(k.inst(exact(B2,C2),x,y,v)),k.find(Table(B2,C2,x,y,v)))
def no_bad_copy():
    M=L(mb0,mc0)
    ctx=con(mapped(B2,C2),bad(mb0,mc0))
    k=Block(ctx)
    # Instantiate the original v2 descent on the actual re-encoded group.
    descent=use("simpleMask",n,B2,C2,mb0,mc0)
    premise,every=endpoints(descent)
    laws=premise[1][2]
    prod,action=laws[1][2],laws[2]
    x,y,h,p="inputX inputY inputH inputP".split()
    g=k.subproof()
    q=g.all(prod,x+" "+y+" "+h)
    g.assume(q[1])
    claim=g.inst(closes(M),x,y,h)
    closed0=g.done(apply(claim,join(g.find(M(x)),g.find(M(y)),back_cell(g,x,y,h))))
    g=k.subproof()
    q=g.all(action,x+" "+y+" "+h+" "+p)
    g.assume(q[1])
    claim=g.inst(stable(M),x,y,h,p)
    normal0=g.done(apply(claim,join(g.find(M(x)),back_cell(g,y,h,p),back_cell(g,x,y,p))))
    prepared=join(k.find(M(z)),closed0,normal0)
    all_good=chain(
        join(k.find(newA),prepared,k.find(premise[2])),descent)
    omission="missed"
    k.take(bad(mb0,mc0)[2],omission)
    impossible=apply(k.find(contrary(M(omission))),k.inst(all_good,omission))
    pf=k.done(impossible)
    declare("noBadCopy",pf,simple_params+" testMask testStride",
            "A bad mask on the old product would contradict simpleMask on the copied product.")

def completeness():
    k=Block(con(GT,mask_free))
    k.take(chain(k.find(GT),use("rankOrNormalMask")),B2+" "+C2)
    def fail(g):
        counter=g.exists(mask_goal(),[B2,C2],g.find(bad(B2,C2)))
        return contradiction_from(g,counter,g.find(mask_free),certified)
    def win(g):
        return g.exists(certified,[B2,C2],g.find(mapped(B2,C2)))
    final=k.done(k.cases(k.find(conclusion(B2,C2)),fail,win))
    declare("rankCompleteness",final,note="A group with no proper nontrivial normal mask admits the actual two-array guard.")

def soundness():
    k=Block(certified)
    k.assume(mask_goal())
    k.take(certified,B2+" "+C2)
    k.take(mask_goal(),mb0+" "+mc0)
    conflict=k.infer(use("noBadCopy"),mapped(B2,C2),bad(mb0,mc0))
    answer=k.done(conflict)
    assert val(answer)==mask_free
    declare("rankSoundness",answer)
    k=Block(A)
    g=k.subproof()
    x,y,v="oldX oldY oldV".split()
    p=g.all(exact("b","c"),x+" "+y+" "+v)
    same=weaken(g.ctx,mk("ident",T(x,y,v)))
    copied=k.exists(certified,["b","c"],fork(k.find(A),g.done(fork(same,same))))
    declare("inputHasNoBadMask",chain(copied,use("rankSoundness")))
    forward=introduce(use("rankCompleteness"))
    k=Block(GT)
    final=fork(forward,k.lift(weaken(GT,use("rankSoundness"))))
    assert final.conclusion==pr(imp(GT,both(mask_free,certified)))
    declare("maskRankEquivalence",final,
            note="For a nontrivial encoded group, absence of a bad mask iff an exactly matching input passes.")

def all_proofs():
    all_reverse()
    no_bad_copy()
    completeness()
    soundness()
def construct():
    return extend(all_proofs)
if __name__=="__main__":
    construct()
    write("reverse")
