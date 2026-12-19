"""Numerical masks and selected witnesses for a finite family of existential questions."""
from collection import *

def mark(M,i): return residue_at(M[0],i,M[1],one)
def represents(M):
    return ba(N,T,count.interpretation(ex(W,Q),*M,T))
def signs():
    return deduce.U("ceiling0 marksM marksD",
                 all_of(lt(z,"marksD"),complete("ceiling0"),represents(("marksM","marksD"))))
def supply(s,M,D):
    from emit import substitute
    cell=residue_at(D[0],T,D[1],W)
    distinct=substitute(cell,{v:("witnessQuot" if v=="qrem" else v) for v in vars_of(cell)})
    return ba(N,T,be(s,W,con(imp(mark(M,T),Q),distinct)))
def choices():
    M=("marksM","marksD")
    D=("valuesB","valuesC")
    return deduce.U("width0 marksM marksD valuesB valuesC",
                    all_of(lt(z,M[1]),lt(z,D[1]),represents(M),supply("width0",M,D)))

def all_signs():
    facts=b.assume(*b.rules["finiteCollection"][1])
    with bind(depends,facts) as ren:
        k=Block(true)
        s="threshold"
        k.take(weaken(k.ctx,selfcall("finiteCollection",*facts)),s)
        test=event(s)
        terms={count.pred:test,count.pj:event(s,QJ),count.px:event(s,QX)}
        syntax=[shape(test,{Q:facts[0]}),ren(T,J,test),ren(T,X,test)]
        proof=mk("boundedMask",*arguments("boundedMask",terms),*syntax)
        M=("signedB","signedC")
        k.take(weaken(k.ctx,proof)," ".join(M))
        g=k.subproof()
        goal=g.all(represents(M),J)
        equivalence=g.inst(matches(s,M),J)
        bound=g.inst(complete(s),J)
        h=g.subproof()
        first=h.assume(goal[1][1])
        short=apply(h.lift(bound),first)
        put=h.done(apply(h.lift(left(equivalence)),short))
        h=g.subproof()
        yes=h.assume(goal[2][1])
        present=h.take(apply(h.lift(right(equivalence)),yes),Y)
        get0=h.done(h.exists(goal[2][2],[Y],present))
        encoded=g.done(fork(put,get0))
        w=k.exists(signs(),[s,*M],join(k.find(lt(z,M[1])),k.find(complete(s)),encoded))
        final=close_plain(k.done(w))
    establish("finiteAnswers","",facts,final,
              "A numerical mask says exactly which questions have some witness, with no input bound.")

def selector(ren,facts,M,s):
    test=imp(mark(M,T),Q)
    qj=imp(mark(M,J),QJ)
    qx=imp(mark(M,X),QX)
    leaves={Q:test,QJ:qj,QX:qx,QJY:imp(mark(M,J),QJY),QXU:imp(mark(M,X),QXU),
            cap:S(s),"qrem":"witnessQuot"}
    evidence=[shape(test,{Q:facts[0]}),ren(T,J,test),ren(T,X,test),ren(W,Y,qj),ren(W,U,qx)]
    return mk("boundedSelection",*arguments("boundedSelection",leaves),*evidence)

def selected_answers():
    facts=b.assume(*b.rules["finiteAnswers"][1])
    with bind(depends,facts) as ren:
        k=Block(true)
        s="threshold"
        M=("signedB","signedC")
        k.take(weaken(k.ctx,selfcall("finiteAnswers",*facts))," ".join((s,*M)))
        select=selector(ren,facts,M,s)
        h=k.subproof()
        goal=h.all(endpoints(select)[0],X)
        hit=mark(M,X)
        def success(g):
            unbounded=apply(right(g.inst(represents(M),X)),g.find(hit))
            some=apply(g.inst(complete(s),X),unbounded)
            event0=g.take(some,U)
            g.keep(chain(g.find(lt(U,s)),use("ltWeaken",U,s)))
            claim=g.subproof()
            claim.assume(hit)
            return g.exists(goal,[U],claim.done(event0))
        def missing(g):
            g.take(given(g,"residueTotal",s,z),U)
            claim=g.subproof()
            claim.assume(hit)
            impossible=claim.infer(mk("excluded",hit,QXU),hit,("neg",hit))
            return g.exists(goal,[U],claim.done(impossible))
        total0=h.done(conditional_scope(h,hit,goal,success,missing))
        coded=chain(total0,select)
        D=("arrayB0","arrayC0")
        data0=k.take(coded,D[1])
        good=k.take(right(data0),D[0])
        w=k.exists(choices(),[S(s),*M,*D],join(k.find(lt(z,M[1])),k.lift(left(data0)),
                  k.find(represents(M)),good))
        final=close_plain(k.done(w))
    establish("finiteWitnesses","",facts,final,
              "One mask answers the questions. A second list supplies a witness at each positive position.")

def package(full=True):
    construct(full)
    all_signs()
    selected_answers()
    return b

if __name__=="__main__":
    full="--legacy" not in sys.argv
    package(full)
    write("collection" if full else "conditional")
