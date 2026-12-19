"""One stage suffices for every positive existential answer on a finite interval."""
from stages import *

def inclusion(k,s,M,t,H):
    a=k.subproof()
    q=a.all(incl(M,H,N),X)
    a.assume(q[1])
    old=apply(right(a.inst(matches(s,M),X)),a.find(q[1]))
    g=a.take(old,U)
    a.keep(a.infer(use("ltLe",U,s,t),lt(U,s),le(s,t)))
    f=a.exists(event(t,QX),[U],g)
    return a.done(apply(left(a.inst(matches(t,H),X)),f))

def freeze():
    facts=b.assume(*formation)
    with bind(depends,facts) as ren:
        k=Block(maximum_score)
        x,u="oldScore","oldLimit"
        k.take(maximum_score,x+" "+u)
        s,m,c,w="stageOld oldMask oldStride oldWitness".split()
        M=(m,c)
        k.take(attained(x,u)," ".join((s,m,c,w)))
        h=k.subproof()
        item=h.all(complete(s),J)
        q=h.assume(item[1])
        witness=h.take(q,Y)
        t=S(add(s,Y))
        step=given(h,"largerTrial",s,Y)
        h.keep(left(step))
        h.keep(right(step))
        ready=h.exists(event(t,QJ),[Y],witness)
        y,l,d,f="newScore newMask newStride newWitness".split()
        H=(l,d)
        unpack(h,weaken(h.ctx,apply_count(ren,facts,t)),y,l,d,f)
        included=inclusion(h,s,M,t,H)
        info=h.infer(use("countComparison",*M,*H,N,x,y),
                     count_proof(h,M,x,w),count_proof(h,H,y,f),included)
        def impossible(a):
            evidence=collect(a,t,H,y,f)
            larger="extraData"
            claim=a.take(evidence,larger)
            up=a.exists(higher(x),[y,larger],fork(a.find(lt(x,y)),claim))
            conflict=apply(a.find(mx.absent(higher(x))),up)
            return chain(conflict,use("noneLt",z,item[2]))
        def same(a):
            cover=apply(a.lift(right(info)),a.find(eq(x,y)))
            present=apply(left(a.inst(matches(t,H),J)),a.lift(ready))
            earlier=apply(a.inst(cover,J),present)
            return apply(right(a.inst(matches(s,M),J)),earlier)
        cases=chain(left(left(info)),use("leCases",x,y))
        complete_at_s=h.done(h.cases(cases,impossible,same))
        result0=k.done(k.exists(stabilization(),[s],complete_at_s))
    establish("maximumFreezesAnswers","",facts,result0,
              "A later witness would increase the count unless its question was already answered.")

def finish(full):
    assumptions=list(formation)
    if not full:
        dummy=b.assume(*assumptions)
        with bind(depends,dummy) as ren:
            assumptions.append(apply_maximum(ren,False))
    facts=b.assume(*assumptions)
    with bind(depends,facts) as ren:
        m=apply_maximum(ren,full,instance=facts[-1],bounded=facts[0])
        seed=selfcall("attainableAtZero",*facts[:3])
        result0=closed(closed(seed,m),selfcall("maximumFreezesAnswers",*facts[:5]))
    establish("finiteCollection","",facts,result0,
              "One numerical cap contains evidence for all positive answers, even when some questions fail.")

def construct(full=True):
    setup(full)
    freeze()
    finish(full)
    return b

if __name__=="__main__":
    full="--legacy" not in sys.argv
    construct(full)
    write("limitTest" if full else "limitLegacyTest")
