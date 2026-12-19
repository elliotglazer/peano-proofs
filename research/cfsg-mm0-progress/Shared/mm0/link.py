"""Emit a single proof whose arithmetic lemmas are all earlier theorems.

The linker is untrusted. It adjusts only proof-local binder arguments, checks
exact equality of each imported judgement, orders dependencies, and emits
one self-contained specification and proof checked by the ordinary verifiers.
"""
from ordering import *
import cyclic_proof
from hashlib import sha256

def eliminate():
    old=dict(b.rules)
    trees=dict(b.proofs)
    comments=dict(b.comments)
    assert len(set(replacements.values()))==len(replacements)
    source={k:replacements.get(k,k) for k in old if k not in replacements.values()}
    # The set of new equations is fixed. No formerly postulated lemma can
    # survive merely by being omitted from the list of replacements.
    assert len(replacements)==38
    for k,t in replacements.items():
        assert old[k][1:]==old[t][1:]
        assert t in trees and k not in trees
    b.rules.clear()
    b.proofs.clear()
    b.comments.clear()
    pending=set()
    def visit(key):
        if key in b.rules: return
        assert key not in pending,("cycle",key)
        pending.add(key)
        t=source[key]
        decl,hyps,goal=old[t]
        comment=comments.get(t,comments.get(key,""))
        if t not in trees:
            assert key==t
            b.rule(key,decl,list(hyps),goal,comment=comment)
            pending.remove(key)
            return
        assert not hyps
        pf=trees[t]
        def process(p,seen):
            if p in seen: return
            seen.add(p)
            for q in p.proofs: process(q,seen)
            visit(p.name)
        process(pf,set())
        # Re-allocate any auxiliary bound arguments introduced by deriving
        # a numeric rule. Rigidity of terms in its conclusion is unchanged.
        @lru_cache(None)
        def rec(p):
            name=p.name
            rule=b.rules[name]
            updated=varlist(rule[0])
            args=p.args
            if rule[0]!=old[name][0]:
                assert rule[1:]==old[name][1:]
                env=dict(zip([v[0] for v in varlist(old[name][0])],p.args))
                assert not rule[1]
                active=vars_of(rule[2])
                new=[]
                for v,sort,is_bound,deps in updated:
                    if v in active or not is_bound:
                        new.append(env[v])
                    else:
                        new.append("padTemp"+str(len(new)))
                args=tuple(new)
            return Proof(p.conclusion,name,args,tuple(rec(q) for q in p.proofs))
        # Repack by the same local fresh-slot pass used by the original builder.
        free=" ".join(v for v,_,bound,_ in varlist(decl) if not bound)
        declare(key,rec(pf),free,comment)
        newdecl,newhyps,newgoal=b.rules[key]
        # Restore the exact sorts of any free formula or judgement variables.
        oldtypes={q.split(":")[0]:q for q in decl.split()}
        ds=newdecl.split()
        for i,(name,srt,bdv,deps) in enumerate(varlist(newdecl)):
            if not bdv: ds[i]=oldtypes[name]
        assert (newhyps,newgoal)==(hyps,goal)
        b.rules[key]=(" ".join(ds),newhyps,newgoal)
        pending.remove(key)
    # Declarations of rules first, followed by checked derivations.
    for k,t in source.items():
        if t not in trees: visit(k)
    for k in source: visit(k)
    assert not pending
    assert all(k in b.proofs for k in replacements)
    assert len(b.proofs)==len(trees)
    assert all(not b.rules[k][1] for k in b.proofs)
    assert set(b.rules)-set(b.proofs)==set(ALLOWED)
    assert b.rules["abelianTagZero"][2]==pr(imp(cyclic_proof.D,ex("answer",cyclic_proof.bounded_answer("answer")))) if "abelianTagZero" in b.rules else True

ALLOWED="""ident left right chain fork weaken curry split either generalize renameAt
eqSym eqTrans addCong addZero addSucc inj bdEq bdLt bdNeg bdImp bdAnd bdOr bdAll bdEx
sigmaZero sigmaEx induct close applyImp selfN fixedN fixedF substSucc substAdd substMul substEq
substLt substImp substCon substBall substBex fromAt toAt spec replace boundSpec boundAll
boundCases detach substDis reflexive orLeft orRight eqTransfer introBex introEx exCases
substEx addEq mulEq excluded mulZero mulSucc noSuccZero ltFromSum ltToSum""".split()

def build(full=True):
    if full:
        cyclic_proof.build()
        q_axioms()
        sums()
        products()
        equality_laws()
        order_basic()
    else: initial()
    order_proofs()
    eliminate()
    return b
if __name__=="__main__":
    full="--basic" not in sys.argv
    build(full)
    write("abelian" if full else "core")
