"""A bounded arithmetic interface for a list of explicitly selected triples."""
from prefix import *
from pilot import neg, generalize
from cyclic_proof import D, A, abel, bounded_answer
from arithmetic import conditional_scope
from emit import substitute
from functools import lru_cache

archive,gap,width="archive stride length".split()
valid="valid"
G0=["n","b","c"]
N0=["orderSlot","tableSlot","strideSlot"]
answer="answer"
witness="newAnswer"
P0,P1,P2,P3,P4=rest="restStored restN restNB restInput restAt".split()
foreign={P0:N0+[answer],P1:G0[:1]+N0[1:]+[answer],P2:G0[:2]+N0[2:]+[answer],
         P3:G0+[answer],P4:G0+[witness],valid:[]}
check_syntax=[bd(P0),bd(valid)]+[sf(h,g,p,q) for h,g,p,q in zip(N0+[answer],G0+[witness],rest,rest[1:])]
def formal_args(ps):
    return " ".join(p+":form."+".".join(foreign[p]) for p in ps)
groupvars=" ".join(G0)
triplevars=" ".join(N0)
def copy_to(expr,variables):
    m={i:i for i in vars_of(expr)}
    m.update(zip(G0,variables))
    return substitute(expr,m)
def data(t,variables):
    n0,b0,c0=variables
    return all_of(valid,lt(z,gap),lt(t,width),
                  read(archive,modulus(t,gap),n0),
                  read(archive,modulus(add(width,t),gap),b0),
                  read(archive,modulus(add(add(width,width),t),gap),c0),
                  copy_to(A,variables))
def ranged(expr):
    for x in reversed(N0):
        expr=be(S(archive),x,expr)
    return expr
def record_at(t,w):
    ok=data(t,N0)
    cert=be(w,answer,dis(copy_to(bounded_answer(answer),N0),P0))
    return ranged(con(ok,cert))
def active_at(t):
    return ranged(data(t,N0))
def checked(t,w):
    return imp(active_at(t),record_at(t,w))
def state(i):
    return ex(R,ba(i,T,be(R,W,checked(T,W))))
def pick(t):
    return all_of(*(le(x,archive) for x in G0),data(t,G0))
ordinary=bounded_answer(answer)
accept=ex(answer,dis(ordinary,P3))
chosen=pick(J)
prior=state(J)
claim=imp(chosen,accept)
def close_group(f):
    for v in reversed(G0): f=al(v,f)
    return f

@contextmanager
def parameters(syntax):
    """Handle exactly the four syntactic dependencies of the open case."""
    old=deduce.subst
    other=rank.sub
    known={p.conclusion[:4]:p for p in syntax if p.conclusion[0]=="sf"}
    @lru_cache(None)
    def ren(i,t,f):
        if f in foreign:
            if i in foreign[f]: return known["sf",i,t,f]
            return mk("fixedF",i,t,f)
        deps=vars_of(f).intersection(foreign)
        if not deps: return old(i,t,f)
        if i not in vars_of(f) and not any(i in foreign[q] for q in deps):
            return mk("fixedF",i,t,f)
        head=f[0]
        if head in ("bex","ball"):
            _,m,h,p=f
            assert h!=i and h not in vars_of(t)
            a,d=ren(i,t,m),ren(i,t,p)
            return mk("subst"+head.capitalize(),i,h,t,m,a.conclusion[-1],p,d.conclusion[-1],a,d)
        if head=="ex":
            _,h,p=f
            assert h!=i and h not in vars_of(t)
            d=ren(i,t,p)
            return mk("substEx",i,h,t,p,d.conclusion[-1],d)
        if head in ("con","imp","dis"):
            l,r=f[1:]
            a,d=ren(i,t,l),ren(i,t,r)
            return mk("subst"+head.capitalize(),i,t,l,a.conclusion[-1],r,d.conclusion[-1],a,d)
        raise ValueError((i,t,f))
    deduce.subst=rank.sub=ren
    try:
        yield ren
    finally:
        deduce.subst=old
        rank.sub=other

def prove_bd(f,provided):
    if f in (P0,valid): return provided[f]
    if not vars_of(f).intersection(foreign): return bounded(f)
    op,*args=f
    if op in ("ball","bex"):
        return mk("bdAll" if op=="ball" else "bdEx",*args,prove_bd(args[-1],provided))
    return mk({"imp":"bdImp","con":"bdAnd","dis":"bdOr"}[op],*args,
              *(prove_bd(a,provided) for a in args))

def accepting():
    # Given the actual first case, allow the same output under any larger
    # disjunction. No mathematical property of the other case is used.
    renaming=b.assume(check_syntax[-1])
    with parameters(renaming):
        k=Block(D)
        f=k.take(use("abelianTagZero"),witness)
        proof=result(f,"orLeft",val(f),P4)
        g=k.done(k.exists(accept,[witness],proof))
    outer=G0+[witness]+sorted(vars_of(g.conclusion)-set(G0+[P3]))
    schema("abelianAccepts",outer,formal_args([P3,P4]),renaming,g,
           "A common existential consequent with a checked renaming of any additional case.")

def collect_one(ready):
    # The implication supplied by the branch deduction holds with n,b,c free.
    # Reuse it at the eigenvariables for the three fields of the actual entry.
    k=Block(prior)
    target=ex(W,checked(J,W))
    def yes(h):
        h.take(active_at(J),groupvars)
        f=chain(h.find(con(prior,chosen)),ready)
        result0=h.take(f,witness)
        limit=S(witness)
        h.keep(weaken(h.ctx,use("selfLess",witness)))
        present=be(limit,answer,dis(ordinary,P3))
        verified=h.exists(present,[witness],result0)
        record=h.exists(record_at(J,limit),G0,fork(h.find(data(J,G0)),verified))
        p=h.subproof()
        p.assume(active_at(J))
        return h.exists(target,[limit],p.done(record))
    def no(h):
        p=h.subproof()
        p.assume(active_at(J))
        impossible=p.infer(mk("excluded",active_at(J),record_at(J,z)),active_at(J),neg(active_at(J)))
        return h.exists(target,[z],p.done(impossible))
    proof=conditional_scope(k,active_at(J),target,yes,no)
    assert proof.conclusion==pr(imp(prior,target))
    return proof

def formation_data(ren,shape):
    matrix=checked(T,W)
    return [prove_bd(matrix,shape),ren(T,J,matrix),ren(T,X,matrix),
            ren(W,Y,checked(J,W)),ren(W,U,checked(X,W))]
def invoke_prefix(evidence,step):
    mapping={Q:checked(T,W),QJ:checked(J,W),QX:checked(X,W),
             QJY:checked(J,Y),QXU:checked(X,U)}
    args=[mapping.get(v,v) for v,_,_,_ in varlist(b.rules["boundedPrefixes"][0])]
    f=mk("boundedPrefixes",*args,*evidence,step)
    assert f.conclusion==pr(al(I,state(I)))
    return f

def slot_lemma():
    facts=b.assume(*check_syntax,pr(imp(con(prior,chosen),accept)))
    with parameters(facts) as ren:
        one=collect_one(facts[-1])
        all_good=invoke_prefix(formation_data(ren,{P0:facts[0],valid:facts[1]}),one)
        previous=closed(all_good,mk("spec",I,J,state(I),state(J),ren(I,J,state(I))))
    last=closed(previous,introduce(facts[-1]))
    assert last.conclusion==pr(claim)
    free=nat("archive stride length")+" valid:form "+formal_args(rest)
    exposed=prefix_bound+N0+G0+[witness]
    leaves=vars_of(con(state(I),claim))-set([archive,gap,width,valid])-set(rest)
    exposed+=sorted(leaves-set(exposed))
    schema("codedEntries",exposed,free,facts,last,
           "All passing entries of three explicit beta columns, by one sorted induction.")

def with_slots():
    import assembly
    assembly.construct()
    accepting()
    slot_lemma()
    return b
if __name__=="__main__":
    with_slots()
    write("schedule")
