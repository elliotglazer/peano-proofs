"""Remove every range parameter and universally close the original three inputs."""
from eight import *

def last_step():
    facts=b.assume(*obligations)
    with parameters(facts[:len(syntax)]) as ren:
        proof=selfcall("classifiedRectangle",*facts)
        all_j=mk("close",J,properties,proof)
        where=index_of(G0)
        shift=ren(J,where,properties)
        picked=valid_at(where,G0)
        at_root=closed(all_j,mk("spec",J,where,properties,imp(picked,accept),shift))
        k=Block(A)
        k.take(weaken(k.ctx,use("rangeForRoot"))," ".join(box_names))
        g=k.done(chain(k.find(picked),at_root))
        assert g.conclusion==pr(imp(A,accept))
    for variable in reversed(G0):
        g=mk("close",variable,g.conclusion[1],g)
    assert g.conclusion==pr(close_group(imp(A,accept)))
    table_name("eightInputs",N0+G0+[witness],[],parameters0,facts,g,
               "The literal input implies the common output under eight group premises and five syntax checks.")

def construct():
    rectangle()
    last_step()
    return b

if __name__=="__main__":
    construct()
    write("eight")
