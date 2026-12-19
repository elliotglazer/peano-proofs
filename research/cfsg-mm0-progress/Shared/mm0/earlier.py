"""Read a classification result for a precisely matching labelled image."""
from flat import *

image_group=[mathlib.M,mathlib.P,mathlib.Q]
m,p0,q0=image_group
short="compressedB"
short_group=[m,short,Cfix]
def matches(group,d,e):
    g,y,w=group
    x,t,v="xyz"
    r=mathlib.table(g,y,w,x,t,v)
    s=mathlib.table(g,d,e,x,t,v)
    return mathlib.for_image(g,"x y z",mathlib.both(r,s))
def covered(group):
    order,d,e=N0
    stored=ex(answer,dis(copy_to(ordinary,N0),P0))
    return deduce.U(triplevars,all_of(eq(order,group[0]),matches(group,d,e),
                                     copy_to(A,N0),stored))

raw_bound=mathlib.room(*box_names,*short_group)
short_in=copy_to(A,short_group)
index_short=index_of(short_group)
copy_short=matches(image_group,short,Cfix)
past=lt(index_short,J)
known=all_of(before,raw_bound,short_in,copy_short,past)

def lift_lookup():
    facts=b.assume(*syntax[1:])
    with parameters(facts):
        k=Block(known)
        prev=k.take(before,V)
        ready=k.take(k.inst(prev,index_short),Y)
        entry=k.exists(active(index_short),short_group,k.find(select(index_short,short_group)))
        stored=k.take(apply(ready,entry),groupvars)
        accepted=k.take(right(stored),witness)
        current=k.exists(accept,[witness],accepted)
        same=k.infer(use("tableAtIndex",Blim,*G0,*short_group),mathlib.inside(Blim,"b","c"),
                     mathlib.inside(Blim,short,Cfix),eq(index_of(G0),index_short))
        correct=change_to(k.find(copy_short),lambda d:matches(image_group,d,Cfix),sym(left(right(same))))
        correct=change_to(correct,lambda e:matches(image_group,"b",e),sym(right(right(same))))
        data=join(left(same),correct,k.find(A),current)
        result0=k.done(k.exists(covered(image_group),G0,data))
    free=nat(" ".join(box_names+image_group+[short]))+" "+formal_args(rest)
    table_name("earlierHit",prefix_bound+N0+G0+[witness],[],free,facts,result0,
               "An earlier address supplies an answer on a passing copy of exactly this labelled operation.")

def build_lookup():
    numerical_schedule()
    lift_lookup()
    return b
if __name__=="__main__":
    build_lookup()
    write("lookupTest")
