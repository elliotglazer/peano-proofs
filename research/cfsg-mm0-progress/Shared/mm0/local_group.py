"""Specialize all four local predicate arguments before binding the address variables."""
from eight import *
from local_tests import local
from functools import lru_cache

replacements=dict(zip(tests,local))
@lru_cache(None)
def expand(expr):
    if isinstance(expr,str): return replacements.get(expr,expr)
    if not vars_of(expr).intersection(replacements): return expr
    return (expr[0],*(expand(x) for x in expr[1:]))

assumptions=list(map(expand,obligations))
def local_case_analysis(facts):
    # Inline the concrete tests into each logical inference. MM0 checks
    # the result from scratch, including every dependency restriction.
    @lru_cache(None)
    def specialize(current):
        if current.name.startswith("#"): return facts[int(current.name[1:])]
        args=tuple(map(expand,current.args))
        children=tuple(map(specialize,current.proofs))
        new=mk(current.name,*args,*children)
        assert new.conclusion==expand(current.conclusion)
        return new
    return specialize(at_group(b.assume(*obligations)))

def classify_local():
    facts=b.assume(*assumptions)
    cases=local_case_analysis(facts)
    final=selfcall("completeRectangle",*facts[:len(syntax)],cases)
    assert final.conclusion==pr(properties)
    free=nat(" ".join(box_names))+" "+formal_args(rest)
    table_name("localRectangle",prefix_bound+N0+G0+[witness],[],free,facts,final,
               "All four local tests expanded in arithmetic, inside each branch premise.")

def finish_local():
    facts=b.assume(*assumptions)
    with parameters(facts[:len(syntax)]) as ren:
        proof=selfcall("localRectangle",*facts)
        all_j=mk("close",J,properties,proof)
        where=index_of(G0)
        shift=ren(J,where,properties)
        picked=valid_at(where,G0)
        at_root=closed(all_j,mk("spec",J,where,properties,imp(picked,accept),shift))
        k=Block(A)
        k.take(weaken(k.ctx,use("rangeForRoot"))," ".join(box_names))
        g=k.done(chain(k.find(picked),at_root))
    for variable in reversed(G0):
        g=mk("close",variable,g.conclusion[1],g)
    assert g.conclusion==pr(close_group(imp(A,accept)))
    table_name("localInputs",N0+G0+[witness],[],formal_args(rest),facts,g,
               "Only the remaining catalogue disjunct and its renamings are formula parameters here.")

def construct_local():
    build_proper()
    classify_local()
    finish_local()
    return b

if __name__=="__main__":
    construct_local()
    write("local")
