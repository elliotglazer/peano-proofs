"""Interpret the actual local formulas over the subgroup lattice of a finite input."""
from local_boundary import extract,keys
from catalogue import direct, cyclic_table as C, permutation_table as perm, special_linear_2
from sections import Lattice, elements, mask
from route import facts
from test_sections import dihedral
from functools import lru_cache
from math import isqrt
from collections import Counter

def conjuncts(f):
    if f[0]!="con": return {f}
    return conjuncts(f[1]) | conjuncts(f[2])
def valid_guards(f):
    if f[0] in ("any","all"):
        g=f[2]
        if f[0]=="all":
            while g[0]=="all": g=g[2]
            assert g[0]=="imp"
            g=g[1]
        assert ("subgroup",f[1]) in conjuncts(g)
    for x in f[1:]:
        if isinstance(x,tuple): valid_guards(x)

def interpret(forms,G):
    T=G.T
    inv=G.inv
    n=G.n
    masks=tuple(sorted(G.generators,key=int.bit_count))
    domains=set(masks)
    @lru_cache(None)
    def members(A): return tuple(elements(A))
    tests=Counter()
    invs=mask(i for i in range(1,n) if T[i][i]==0)
    @lru_cache(None)
    def normalizer(A):
        return mask(i for i in range(n) if all((1<<T[T[i][j]][inv[i]])&A for j in members(A)))
    @lru_cache(None)
    def central(A):
        return mask(i for i in range(n) if all(T[i][j]==T[j][i] for j in members(A)))
    @lru_cache(None)
    def center(A,B):
        return mask(i for i in members(A) if all((1<<T[T[i][j]][inv[T[j][i]]])&B for j in members(A)))
    @lru_cache(None)
    def divides(A,p):
        for i in members(A):
            v=0
            for _ in range(p): v=T[v][i]
            if v: return False
        return True
    def evaluate(f,state):
        op,*a=f
        if op=="neg": return not evaluate(a[0],state)
        if op=="con": return evaluate(a[0],state) and evaluate(a[1],state)
        if op=="dis": return evaluate(a[0],state) or evaluate(a[1],state)
        if op=="imp": return not evaluate(a[0],state) or evaluate(a[1],state)
        if op in ("any","all"):
            quant=any if op=="any" else all
            return quant(evaluate(a[1],{**state,a[0]:A}) for A in masks)
        if op in ("number","element"):
            return any(evaluate(a[0],{**state,op:i}) for i in range(n+(op=="number")))
        tests[op]+=1
        if op=="involution": return bool((1<<state["element"])&invs)
        if op=="odd-candidate": return state["number"]>2
        if op=="prime":
            p=state["number"]
            return p>1 and all(p%d for d in range(2,isqrt(p)+1))
        A=state[a[0]]
        if op=="subgroup": return A in domains
        if op=="nontrivial": return A!=1
        if op=="has-involution": return bool(A&invs)
        if op=="involution-centralizer":
            i=state["element"]
            return A==mask(j for j in range(n) if T[i][j]==T[j][i])
        if op=="power-of-two":
            k=A.bit_count()
            return all(k%d for d in range(3,k+1,2))
        if op=="abelian": return A&central(A)==A
        if op=="rank-threshold": return A.bit_count()>=state["number"]**a[1]
        if op=="exponent-divides": return divides(A,state["number"])
        B=state[a[1]]
        if op=="subset": return A&B==A
        if op=="stable": return B&normalizer(A)==B
        if op=="normalizer": return B==normalizer(A)
        if op=="self-centralizing": return B&central(A)&~A==0
        if op=="abelian-modulo": return A==center(A,B)
        if op=="center-modulo": return center(A,B)==state[a[2]]
        raise ValueError(op)
    return tuple(evaluate(forms[key],{}) for key in keys),tests

def check(specs):
    for f in specs.values(): valid_guards(f)
    cases=[("C"+str(i),C(i)) for i in range(1,10)]
    E2=direct(C(2),C(2))
    cases+=[("E8",direct(E2,C(2))),("D8",dihedral(4)),("D10",dihedral(5)),
            ("S3",perm(3,False)),("A4",perm(4)),("S4",perm(4,False)),("A5",perm(5)),
            ("SL2(3)",special_linear_2(3)),("SL2(5)",special_linear_2(5)),
            ("C2xA5",direct(C(2),perm(5))),
            ("SL2(5)xC3",direct(special_linear_2(5),C(3)))]
    E=C(3)
    for i in range(1,5):
        cases.append(("C2x3^"+str(i),direct(C(2),E)))
        if i<4: E=direct(C(3),E)
    covered=set()
    seen=Counter()
    masks=0
    for label,table in cases:
        group=Lattice(table)
        reference=facts(group)
        r=reference["e"]
        expected=(reference["component_type"],reference["characteristic_two_type"],r<=2,r==3)
        actual,counts=interpret(specs,group)
        assert expected==actual,(label,expected,actual)
        print(label,group.n,len(group.generators),"M,T,e",actual[0],actual[1],r)
        masks+=len(group.generators)
        covered.add(actual)
        seen.update(counts)
    assert all({row[i] for row in covered}=={False,True} for i in range(4))
    assert any(not a and not d for _,_,a,d in covered)
    assert {"abelian-modulo","normalizer","center-modulo","rank-threshold","exponent-divides"}<=set(seen)
    print("Matched",len(cases),"groups,",masks,"subgroups,",len(seen),"kinds of elementary tests.")
if __name__=="__main__": check(extract())
