"""Derive the proper-image hypothesis from earlier addresses alone."""
from earlier import *

image_input=copy_to(A,image_group)
proper=mathlib.proper_image(*image_group)
noncomm=neg(copy_to(abel,image_group))
domain=all_of(image_input,noncomm,proper)
single=imp(domain,covered(image_group))
K=single
for label in reversed(image_group): K=al(label,K)

def prove_K():
    facts=b.assume(*syntax[1:])
    k=Block(con(before,selected))
    k.assume(domain)
    smaller=k.keep(k.infer(use("properSmaller",*G0,*image_group),A[1],proper,lt(one,m)))
    bound=k.infer(use("ltLe",m,n,N),smaller,le(n,N))
    k.keep(chain(bound,use("ltWeaken",m,N)))
    normalize=k.infer(use("uniformInput",*image_group,*box_names),image_input,valid_box,le(m,N))
    k.take(normalize,short)
    prior_index=k.infer(use("earlierOrder",Blim,*short_group,*G0),
                        mathlib.inside(Blim,short,Cfix),lt(m,n))
    k.keep(change_to(prior_index,lambda t:lt(index_short,t),k.find(eq(index_of(G0),J))))
    found=k.infer(selfcall("earlierHit",*facts),known)
    final=k.done(found)
    assert val(final)==single
    for v in reversed(image_group): final=generalize(v,final)
    assert val(final)==K
    free=nat(" ".join(box_names))+" "+formal_args(rest)
    table_name("properSectionsFromPrefix",prefix_bound+N0+G0+[witness],[],free,facts,final,
               "Every proper nonabelian simple image has an earlier certified copy, with no enumeration premise.")

def build_proper():
    build_lookup()
    prove_K()
    return b

if __name__=="__main__":
    build_proper()
    write("properTest")
