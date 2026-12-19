"""A separately identified I-Sigma-1 foundation with an induction axiom schema.

It replaces, and then proves, the pilot's induction inference. This module
is never called in the legacy proof packages.
"""
from prefix import *
from arithmetic import true, close_plain
from link import ALLOWED

def formula(i,j,p):
    initial=at(i,z,p)
    step=imp(at(i,j,p),at(i,S(j),p))
    return imp(con(initial,al(j,step)),al(i,p))

def add_induction():
    b.rule("inductionFormula","i:!num j:!num p:form.i",[sg("p")],pr(formula("i","j","p")),
           comment="The induction axiom schema. Only the checked Sigma-1 predicate p is inducted on.")

def switch():
    assert list(b.rules)[:len(ALLOWED)]==ALLOWED
    original=b.rules.pop("induct")
    b.comments.pop("induct",None)
    before=dict(b.rules)
    b.rules.clear()
    for name in ALLOWED:
        if name=="induct": add_induction()
        else: b.rules[name]=before[name]
    decl,assumptions,goal=original
    i,j,p="ijp"
    valid,start,step=b.assume(*assumptions)
    universal=mk("close",j,step.conclusion[1],step)
    pair=close_plain(fork(weaken(true,start),weaken(true,universal)))
    old=closed(pair,mk("inductionFormula",i,j,p,valid))
    b.rule("induct",decl,assumptions,goal,old,
           comment="The original induction inference follows from the axiom schema.")
    for name in before:
        if name not in b.rules: b.rules[name]=before[name]
    assert set(b.rules)-set(b.proofs)==set(ALLOWED)-{"induct"}|{"inductionFormula"}

def apply_at(c,i,j,p,start,step,instance,n):
    """From c -> P(0) and (c and P(j)) -> P(Sj), obtain c -> P(n).

    c is absent from the induction formula and independent of i and j.
    """
    from pilot import generalize
    a=chain(start,change(i,z,p,"toAt"))
    old=chain(get(con(c,at(i,j,p)),at(i,j,p)),change(i,j,p,"fromAt"))
    f=fork(get(con(c,at(i,j,p)),c),old)
    h=chain(f,step,change(i,S(j),p,"toAt"))
    allsteps=generalize(j,introduce(h))
    return chain(fork(a,allsteps),instance,change(i,n,p,"spec"))

if __name__=="__main__":
    build(False)
    switch()
    write("contextTest")
