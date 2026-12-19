"""Specialize the output inside the earlier proofs before binding private names.

A formula passed as a theorem argument must be fresh for all that theorem's
private binders. Inlining just the six affected proofs allows the same
alphabet of names in disjoint subformulas. All proof nodes are reconstructed
and subject to the ordinary verifier's freshness checks.
"""
from local_group import *
from alternate import tag_one
from functools import lru_cache

def views(test):
    alt=test(answer)
    result={}
    for name in rest:
        m={i:i for i in vars_of(alt)}
        m.update(zip(G0+[answer],foreign[name]))
        result[name]=substitute(alt,m)
    return result

def specialize_output(prefix,test,open_tail=True,verbose=False):
    tables=views(test)
    replacement={p:dis(tables[p],p) if open_tail else tables[p] for p in rest}
    @lru_cache(None)
    def expand(f):
        if isinstance(f,str): return replacement.get(f,f)
        if not vars_of(f).intersection(rest): return f
        return (f[0],*(expand(t) for t in f[1:]))
    evidence={}
    for j,hyp in enumerate(syntax):
        if j==0:
            f=bounded(tables[P0])
        else:
            _,a,y,l,r=hyp
            f=deduce.subst(a,y,tables[l])
            assert f.conclusion[-1]==tables[r]
        take=prefix+"Syntax"+str(j)
        table_name(take,[],[],"",[],f,"Boundedness." if not j else "Substitution "+str(j)+".")
        evidence[hyp]=selfcall(take)
    def lift(hyp,fact):
        if hyp[0]=="pr": return fact
        t=evidence[hyp]
        if not open_tail: return t
        if hyp[0]=="bd": return mk("bdOr",tables[P0],P0,t,fact)
        _,a,y,l,r=hyp
        return mk("substDis",a,y,tables[l],tables[r],l,r,t,fact)
    names={}
    for name in ("abelianAccepts","completeRectangle","earlierHit","properSectionsFromPrefix",
                 "localRectangle","localInputs"):
        decl,hyps,goal=b.rules[name]
        free=" ".join(t for t in decl.split() if ":!" not in t and
                      (open_tail or t.split(":")[0] not in rest))
        actual=b.assume(*(expand(q) if q[0]=="pr" else q for q in hyps if open_tail or q[0]=="pr"))
        rows=iter(actual)
        pool=[lift(h,next(rows) if open_tail or h[0]=="pr" else None) for h in hyps]
        assert all(p.conclusion==expand(q) for p,q in zip(pool,hyps))
        @lru_cache(None)
        def spec(p):
            if p.name.startswith("#"): return pool[int(p.name[1:])]
            children=tuple(map(spec,p.proofs))
            if p.name in names:
                d,h,g=b.rules[p.name]
                used=vars_of(g).union(*(vars_of(q) for q in h))
                assert all(v==u for (v,_,_,_),u in zip(varlist(d),p.args) if v in used)
                # The specializations prove their own syntax. Supply the
                # residual syntax facts from this theorem's hypotheses.
                args2=[]
                for hh,w0 in zip(h,children):
                    if hh[0]=="pr": args2.append(w0)
                    elif open_tail:
                        assert w0.conclusion==expand(hh)
                        args2.append(next(r for r in actual if r.conclusion==hh))
                y=selfcall(names[p.name],*args2)
            else:
                y=mk(p.name,*(expand(v) for v in p.args),*children)
            assert y.conclusion==expand(p.conclusion),p.name
            return y
        proved=spec(b.proofs[name])
        key=prefix+name[0].upper()+name[1:]
        table_name(key,[],[],free,actual,proved,"Specialized catalogue deduction.")
        names[name]=key
        assert b.rules[key][2]==expand(goal)
        if verbose: print(key,b.rules[key][0].count(":!num"),len(actual),flush=True)
    return names

def construct_alternate(open_tail=True,verbose=False):
    construct_local()
    specialize_output("alt",tag_one,open_tail,verbose)
    return b
if __name__=="__main__":
    import sys
    tail="--only" not in sys.argv
    construct_alternate(tail,True)
    write("alternate" if tail else "only")
