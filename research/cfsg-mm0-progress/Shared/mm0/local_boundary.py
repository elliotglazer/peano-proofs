"""Read the four expanded hypotheses as arithmetic, with no generator imports.

The parse is checked against the preceding eight-premise proof. A dictionary
of exact arithmetic patterns gives short names to elementary finite tests.
The remaining quantifiers and connectives in the specification are retained.
"""
from eight_boundary import (root, theorem, arrow, both, block, some, product_at, rem, invol,
                            no, renamed, join, zero, one, s, eq, lt, le, false, boxed)
from data_boundary import validate
from itertools import product
from functools import lru_cache
import json

keys=("component","characteristicTwo","atMostTwo","exactlyThree")
pairs={"A":"a h","B":"r s","C":"g d","D":"u v","E":"I J","F":"H L"}
mask_names={tuple(x.split()):i for i,x in pairs.items()}
def read_local(spec,eight):
    previous=theorem(eight,"eightInputs")
    actual=theorem(spec,"localInputs")
    assert len(previous)==len(actual)==14
    substitutions={}
    def match(a,b):
        if isinstance(a,str):
            if a in keys:
                assert substitutions.setdefault(a,b)==b
            else: assert a==b
        elif a!=b:
            assert isinstance(b,tuple) and len(a)==len(b) and a[0]==b[0]
            for x,y in zip(a[1:],b[1:]): match(x,y)
    for a,b in zip(previous,actual): match(a,b)
    assert set(substitutions)==set(keys)
    for formula in substitutions.values(): assert free(formula)==frozenset(("n","b","c"))
    assert actual[-1]==previous[-1] and actual[:5]==previous[:5]
    assert substitutions["exactlyThree"][1]==substitutions["atMostTwo"][1]
    return substitutions

@lru_cache(None)
def free(t):
    if isinstance(t,str): return frozenset() if t=="zero" else frozenset([t])
    op=t[0]
    if op in ("ex","al"): return free(t[2])-{t[1]}
    if op in ("bex","ball"):
        assert t[2] not in free(t[1])
        return (free(t[3])-{t[2]})|free(t[1])
    return frozenset().union(*(free(q) for q in t[1:]))

def member(A,j):
    b,c=pairs[A].split()
    return rem(b,c,j,one)
def divides(d,k):
    return some("factor",eq(("mul","factor",d),k),s(k))
def conjugate_test(H):
    pre=join(member(H,"x"),product_at("ix","x","z"),product_at("y","ix","z"))
    return block("x y z",arrow(pre,member(H,"y")))
def commutes(x,y):
    return some("prod",join(product_at(x,y,"prod"),product_at(y,x,"prod")))

def readings():
    tests={}
    def add(t,*semantic):
        assert tests.setdefault(t,semantic)==semantic
    def total(A,k):
        p,q=pairs[A].split()
        return renamed(mask_count,dict(argIn0=p,argIn1=q,argIn2="n",computed=k,certified="z",
                         rowB1="vecB",rowC1="vecC",rowI1="prod",rowX1="w",rowY1="X",rowT1="Y"))
    def relation(A,B):
        # For x and every y in A, (xy)(yx)^-1 is in B.
        coeff=some("X Y w",join(product_at(x,y,"X"),product_at(y,x,"Y"),
                                 product_at("w","Y","X"),member(B,"w")))
        return block(y,arrow(member(A,y),coeff))
    def included(A,B): return block(x,arrow(member(A,x),member(B,x)))
    mask_count=theorem((root/"data.mm0").read_text(encoding="ascii"),"maskCountTotal")[0][1][2]
    x,y,z,t,g="x","y","z","bpred","ix"
    k,p,v="imageN","d","divisor"
    two=s(one)
    add(invol(t),"involution")
    add(lt(two,p),"odd-candidate")
    prime=join(lt(one,p),block(v,arrow(join(lt(one,v),divides(v,p)),false),p))
    add(prime,"prime")
    for a in pairs:
        b,c=pairs[a].split()
        mem=lambda j:member(a,j)
        closure=block("x y z",arrow(join(mem(x),mem(y),product_at(x,y,z)),mem(z)))
        inv=block(x,arrow(mem(x),some(y,join(mem(y),product_at(x,y,zero),product_at(y,x,zero)))))
        add(join(lt(zero,c),mem(zero),closure,inv),"subgroup",a)
        add(some(x,join(mem(x),lt(zero,x))),"nontrivial",a)
        add(some(x,join(mem(x),invol(x))),"has-involution",a)
        add(block(x,both(mem(x),commutes(t,x))),"involution-centralizer",a)
        comm=block(y,arrow(mem(y),commutes(x,y)))
        add(block(x,arrow(mem(x),comm)),"abelian",a)
        only_two=block(v,arrow(join(lt(one,v),divides(v,k)),divides(two,v)),s(k))
        add(some(k,join(total(a,k),only_two),s("n")),"power-of-two",a)
        for r in (3,4):
            power=p
            for _ in range(1,r): power="mul",power,p
            add(some(k,join(total(a,k),le(power,k)),s("n")),"rank-threshold",a,r)
        for b in pairs:
            if a==b: continue
            add(included(a,b),"subset",a,b)
            add(block(g,arrow(member(b,g),conjugate_test(a))),"stable",a,b)
            add(block(g,both(member(b,g),conjugate_test(a))),"normalizer",a,b)
            add(block(x,arrow(member(b,x),arrow(comm,member(a,x)))),"self-centralizing",a,b)
            add(block(x,arrow(mem(x),relation(a,b))),"abelian-modulo",a,b)
            for c in pairs:
                if c in (a,b): continue
                add(block(x,both(member(c,x),join(mem(x),relation(a,b)))),"center-modulo",a,b,c)
    row=lambda i,y:rem("u","v",i,y)
    step=some("y prod",join(row(z,y),row(s(z),"prod"),product_at(y,x,"prod")))
    exponent=boxed("ex","u v",join(lt(zero,"v"),row(zero,zero),block(z,step,p),row(p,zero)))
    add(block(x,arrow(member("B",x),exponent)),"exponent-divides","B")
    return tests

def recognize(formulas):
    tests=readings()
    def parse(t):
        if t in tests: return tests[t]
        op=t[0]
        if op in ("imp","con","neg","dis"):
            return op,*(parse(v) for v in t[1:])
        if op=="bex" and t[1:3] in (("n","bpred"),(s("n"),"d")):
            return ("element" if t[2]=="bpred" else "number"),parse(t[3])
        if op in ("ex","al") and t[2][0]==op:
            tag=mask_names[t[1],t[2][1]]
            return ("any" if op=="ex" else "all"),tag,parse(t[2][2])
        raise ValueError(str(t)[:440])
    return {k:parse(v) for k,v in formulas.items()}

def extract():
    f=lambda key:(root/(key+".mm0")).read_text(encoding="ascii")
    return recognize(read_local(f("local"),f("eight")))
if __name__=="__main__":
    for k,v in extract().items(): print(k,v)
