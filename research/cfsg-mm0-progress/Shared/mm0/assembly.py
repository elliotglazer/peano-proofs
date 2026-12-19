"""The one-group argument and its well-founded schedule, with the actual tag-0 proof.

There is no new primitive rule. See Assembly.md for the exact remaining premises.
"""
from prefix import *
from pilot import neg, generalize
from cyclic_proof import A, abel, D, bounded_answer

names=("selected proper even preconnected lowRank component characteristicTwo "
       "atMostTwo exactlyThree otherAnswer").split()
selected,proper,even,pre,low,component,char2,thin,three,other=names
groupvars=["n","b","c"]
active=con(selected,A)
tag0=ex("answer",bounded_answer("answer"))
answer=dis(tag0,other)
entry=imp(active,answer)
def on_group(f):
    for v in reversed(groupvars):
        f=al(v,f)
    return f
local=all_of(active,neg(abel),proper)
E=con(local,even)
linked=con(E,pre)
high=con(linked,neg(low))
reduced=con(high,neg(component))
two=con(reduced,char2)
previous=prefix(J)
requirements=[
    imp(con(previous,active),proper),
    imp(local,even),
    imp(con(E,neg(pre)),answer),
    imp(con(linked,low),answer),
    imp(reduced,char2),
    imp(con(high,component),answer),
    imp(con(two,thin),answer),
    imp(con(con(two,neg(thin)),three),answer),
    imp(con(con(two,neg(thin)),neg(three)),answer),
    imp(on_group(entry),here()),
]
hypotheses=formation+list(map(pr,requirements))

def one_group(facts):
    known,odd,disc,small,dich,comp,narrow,middle,large=facts
    def specialize(ctx,lemma):
        return chain(get(ctx,endpoints(lemma)[0]),lemma)
    def split(ctx,p,yes,no):
        return mk("split",ctx,p,answer,yes(con(ctx,p)),no(con(ctx,neg(p))))
    def use_at(pf):
        return lambda ctx:specialize(ctx,pf)
    def add(ctx,lemma,fn):
        more=endpoints(lemma)[1]
        return chain(fork(mk("ident",ctx),specialize(ctx,lemma)),fn(con(ctx,more)))
    def by_rank(ctx):
        return split(ctx,thin,use_at(narrow),
                     lambda r:split(r,three,use_at(middle),use_at(large)))
    def by_type(ctx):
        return split(ctx,component,use_at(comp),lambda r:add(r,dich,by_rank))
    def by_conn(ctx):
        return split(ctx,pre,lambda r:split(r,low,use_at(small),by_type),use_at(disc))
    def nonabelian(ctx):
        return add(ctx,known,lambda r:add(r,odd,by_conn))
    def cyclic(ctx):
        return chain(specialize(ctx,use("abelianTagZero")),mk("orLeft",tag0,other))
    case=split(con(previous,active),abel,cyclic,nonabelian)
    step=introduce(case)
    for v in reversed(groupvars): step=generalize(v,step)
    assert step.conclusion==pr(imp(previous,on_group(entry)))
    return step

def assemble():
    assumptions=b.assume(*hypotheses)
    route=one_group(assumptions[5:-1])
    next_entry=chain(route,assumptions[-1])
    assert next_entry.conclusion==pr(enough())
    all_good=selfcall("boundedPrefixes",*assumptions[:5],next_entry)
    with schematic(assumptions[:5]) as ren:
        available=closed(all_good,mk("spec",I,J,prefix(I),prefix(J),ren(I,J,prefix(I))))
    final=closed(available,route)
    conclusion=mk("close",J,on_group(entry),final)
    variables=prefix_bound+groupvars
    leaves=vars_of(con(use("abelianTagZero").conclusion[1],active))-set(names)
    variables=variables+sorted(leaves-set(variables))
    rest=" ".join(s+":form."+J+".n.b.c" for s in names)
    schema("classifiedSlots",variables,prefix_forms+" "+rest,assumptions,conclusion,
           "Conditional sorted-section assembly. The abelian case and prefix collection are derived.")
    assert b.rules["classifiedSlots"][1:]==(tuple(hypotheses),pr(al(J,on_group(entry))))
    return b

def construct():
    build()
    prefixes()
    assemble()
    return b
if __name__=="__main__":
    construct()
    write("assembly")
