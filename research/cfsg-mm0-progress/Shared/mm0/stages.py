"""Compute how many existential tests have witnesses below a trial stage."""
from selection import *
from arithmetic import false
from prgraph import many
from cardinality import howMany, incl, out
import bounded_count as count
import maximum as mx

N=length
limit="trialLimit"
A,H="firstMask","firstStep"
R0="proofLimit"
take4=(limit,A,H,R0)
def event(s,leaf=Q): return be(s,W,leaf)
def matches(s,P):
    return ba(N,T,count.interpretation(event(s),*P,T))
def checked(s,P,x,w):
    return all_of(lt(z,P[1]),matches(s,P),howMany.graph((*P,N),x,w))
def attained(x,t):
    return many(t,take4,checked(limit,(A,H),x,R0))
def higher(x):
    return be(S(N),mx.r,ex(mx.t,con(lt(x,mx.r),attained(mx.r,mx.t))))
some_score=be(S(N),mx.a,ex(mx.h,attained(mx.a,mx.h)))
maximum_score=be(S(N),mx.a,ex(mx.h,con(attained(mx.a,mx.h),mx.absent(higher(mx.a)))))
def complete(s):
    return ba(N,T,imp(ex(W,Q),event(s)))
def stabilization():
    return ex("enoughTime",complete("enoughTime"))

def arguments(rule,bindings):
    return [bindings.get(v,v) for v,_,_,_ in varlist(b.rules[rule][0])]

def apply_count(ren,facts,s):
    bound=event(s)
    terms={count.pred:bound,count.pj:event(s,QJ),count.px:event(s,QX)}
    sig=shape(bound,{Q:facts[0]})
    return mk("boundedCount",*arguments("boundedCount",terms),sig,ren(T,J,bound),ren(T,X,bound))

def apply_maximum(ren,full,instance=None,bounded=None):
    name="maximumAttained" if full else "maximumUsingInstance"
    terms={mx.N:N,**{key:attained(*args) for key,args in mx.forms.items()}}
    subs=[ren(i,j,terms[src]) for op,i,j,src,dst in mx.renamings]
    if full: subs.insert(0,shape(terms[mx.D],{Q:bounded}))
    elif instance is not None: subs.append(instance)
    else:
        from emit import substitute
        env=dict(zip((v for v,_,_,_ in varlist(b.rules[name][0])),arguments(name,terms)))
        return substitute(pr(mx.induction),env)
    result0=mk(name,*arguments(name,terms),*subs)
    assert endpoints(result0)==(some_score,maximum_score)
    return result0

def establish(name,params,hypotheses,f,note):
    also=params.split()
    names=set(also+list(depends)+prefix_bound+[N])
    letters=vars_of(f.conclusion)
    extra=set().union(*(vars_of(h.conclusion) for h in hypotheses))
    visible=prefix_bound+sorted((letters|extra)-names)
    live=letters|extra
    forms0=" ".join(e for e in prefix_forms.split() if e.split(":")[0] in live)
    schema(name,visible,nat(" ".join([N,*also]))+" "+forms0,hypotheses,f,note)

def unpack(k,obtained,x,m,c,w):
    found=k.take(obtained,x)
    k.take(right(found)," ".join((m,c,w)))
    return k.lift(left(found))
def count_proof(k,M,v,w):
    return k.exists(out(M,N,v),[w],k.find(howMany.graph((*M,N),v,w)))

def collect(k,s,M,x,w):
    m,c=M
    cap=add(add(add(s,m),c),w)
    four=given(k,"fourBound",s,m,c,w)
    for prf in [right(four),right(left(four)),right(left(left(four))),left(left(left(four)))]: k.keep(prf)
    exists=ex(mx.h,attained(x,mx.h))
    witness=k.exists(attained(x,cap),[s,m,c,w],k.find(checked(s,M,x,w)))
    return k.exists(exists,[cap],witness)

def initial_possible():
    facts=b.assume(*formation[:3])
    with bind(depends,facts) as ren:
        k=Block(true)
        x,m,c,w="baseScore","baseB","baseC","baseW"
        unpack(k,weaken(k.ctx,apply_count(ren,facts,z)),x,m,c,w)
        h=collect(k,z,(m,c),x,w)
        start=close_plain(k.done(k.exists(some_score,[x],h)))
    establish("attainableAtZero","",facts,start,
              "Count the indices with witnesses below zero to obtain an initial score.")

def intermediate():
    from prproof import enough
    xs="itemA itemB itemC itemD".split()
    k=Block(true)
    cap0=enough(k,xs)
    pf=close_plain(join(*(k.find(le(x,cap0)) for x in xs)))
    declare("fourBound",pf," ".join(xs))
    x,y=xs[:2]
    k=Block(true)
    from arithmetic import offset_right
    small=offset_right(k,x,y)
    big=k.fact("plusLe",x,y)
    nxt=k.infer(mk("ltWeaken",x,S(add(x,y))),big)
    declare("largerTrial",close_plain(fork(nxt,small)),"itemA itemB")

def setup(full):
    from cardinality import extend, numerical_data, compile_programs, zeroCount, tick, counting
    extend(numerical_data,lambda:compile_programs((zeroCount,tick,howMany)),counting,intermediate)
    count.schemas()
    mx.maximal(full)
    initial_possible()

if __name__=="__main__":
    setup(True)
    write("stageTest")
