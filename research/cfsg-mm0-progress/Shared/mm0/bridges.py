"""Link the eight group-theoretic inputs to a conditional root theorem.

Every index selection and witness bound is a literal arithmetic formula. The
semantic validity test, K, other catalogue cases and local tests are parameters.
"""
from slots import *
import assembly as prior_file

# These are exactly the names in the first assembly except that the table
# selection and the common answer envelope are now concrete.
labels=prior_file.names[1:-1]
K,E,P,L,M,H,small,middle=labels
nb=all_of(chosen,neg(abel),K)
even_entry=con(nb,E)
connected=con(even_entry,P)
large_rank=con(connected,neg(L))
no_component=con(large_rank,neg(M))
hard=con(no_component,H)
group_cases=[
    imp(con(prior,chosen),K),
    imp(nb,E),
    imp(con(even_entry,neg(P)),accept),
    imp(con(connected,L),accept),
    imp(no_component,H),
    imp(con(large_rank,M),accept),
    imp(con(hard,small),accept),
    imp(con(con(hard,neg(small)),middle),accept),
    imp(con(con(hard,neg(small)),neg(middle)),accept),
]
coded_hypotheses=check_syntax+list(map(pr,group_cases))
name_types=" ".join(s+":form."+J+".n.b.c" for s in labels)

def dispatch(facts):
    *syntax,previous,odd,disc,low,dich,comp,thin,three,big=facts
    def specialize(ctx,lemma):
        return chain(get(ctx,endpoints(lemma)[0]),lemma)
    def split(ctx,p,yes,no):
        return mk("split",ctx,p,accept,yes(con(ctx,p)),no(con(ctx,neg(p))))
    def use_at(pf):
        return lambda ctx:specialize(ctx,pf)
    def add(ctx,lemma,fn):
        more=endpoints(lemma)[1]
        return chain(fork(mk("ident",ctx),specialize(ctx,lemma)),fn(con(ctx,more)))
    def by_rank(ctx):
        return split(ctx,small,use_at(thin),
                     lambda r:split(r,middle,use_at(three),use_at(big)))
    def by_type(ctx):
        return split(ctx,M,use_at(comp),lambda r:add(r,dich,by_rank))
    def by_connectivity(ctx):
        return split(ctx,P,lambda r:split(r,L,use_at(low),by_type),use_at(disc))
    def nonabelian(ctx):
        return add(ctx,previous,lambda r:add(r,odd,by_connectivity))
    def cyclic(ctx):
        return specialize(ctx,selfcall("abelianAccepts",syntax[-1]))
    proof=split(con(prior,chosen),abel,cyclic,nonabelian)
    return selfcall("codedEntries",*syntax,proof)

def classified_archive():
    facts=b.assume(*coded_hypotheses)
    final=dispatch(facts)
    assert final.conclusion==pr(claim)
    free=nat("archive stride length")+" valid:form "+formal_args(rest)+" "+name_types
    exposed=[J]+N0+G0+[witness]
    leaves=set().union(*(vars_of(e) for e in (*coded_hypotheses,claim)))
    exposed+=sorted(leaves-set(exposed)-set(s.split(":")[0] for s in free.split()))
    schema("classifiedArchive",exposed,free,facts,final,
           "An accepted answer at any passing position of a valid archive. Nine mathematical premises.")

book_vars=[archive,gap,width,J]
root_vars=["book","increment","size","slotNumber"]
V0,V1,V2="validRoot validBook validStride".split()
extra_conditions={v:book_vars[:i]+root_vars[i:3] for i,v in enumerate((V0,V1,V2))}
root_renamings=[sf(x,y,a,d) for x,y,a,d in zip(root_vars,book_vars,(V0,V1,V2),(V1,V2,valid))]
# The target table has to occur at one passing position in some valid archive.
def coverage():
    env={t:t for t in vars_of(chosen)}
    env.update(zip(book_vars,root_vars))
    env[valid]=V0
    body=substitute(chosen,env)
    return deduce.U(" ".join(root_vars),body)
entry_exists=coverage()
entry_lemma=imp(A,entry_exists)
end_hyps=coded_hypotheses+root_renamings+[pr(entry_lemma)]

def root_theorem():
    facts=b.assume(*end_hyps)
    entry=selfcall("classifiedArchive",*facts[:len(coded_hypotheses)])
    # Parameters may depend on archive, stride, length outside the theorem
    # about arbitrary entries. They do not occur free in the result.
    foreign.update(extra_conditions)
    foreign[valid]=book_vars[:3]
    try:
        with parameters(facts) as ren:
            k=Block(A)
            k.take(facts[-1]," ".join(book_vars))
            g=chain(k.find(chosen),entry)
            pf=k.done(g)
    finally:
        foreign[valid]=[]
        for t in extra_conditions: del foreign[t]
    assert pf.conclusion==pr(imp(A,accept))
    for v in reversed(G0):
        pf=mk("close",v,pf.conclusion[1],pf)
    validity_args=" ".join(k+":form."+".".join(v) for k,v in extra_conditions.items())
    free=formal_args(rest)+" "+validity_args+" valid:form.archive.stride.length "+name_types
    exposed=book_vars+root_vars+N0+G0+[witness]
    allvars=set().union(*(vars_of(e) for e in (*end_hyps,pf.conclusion)))
    exposed+=sorted(allvars-set(exposed)-set(s.split(":")[0] for s in free.split()))
    schema("conditionalRoot",exposed,free,facts,pf,
           "The literal input implies one common existential output, conditional on the listed interfaces.")
    assert pf.conclusion==pr(close_group(imp(A,accept)))

def construct():
    with_slots()
    classified_archive()
    root_theorem()
    return b
if __name__=="__main__":
    construct()
    write("schedule")
