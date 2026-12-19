"""Code the preserving elements by a beta mask and produce a bad-mask witness."""
from barrier import *

mb,mc="indicatorB","indicatorC"
def L(m,d):
    return lambda x:residue_at(m,x,d,one)
def mask_laws(M):
    return all_of(M(z),closes(M),stable(M))
def bad(m,d):
    M=L(m,d)
    return all_of(lt(z,d),mask_laws(M),E("a",con(lt(z,"a"),M("a"))),
                  E("outside",contrary(M("outside"))))
def mask_goal():
    return U("badB badC",bad("badB","badC"))
def both(x,y):
    return con(imp(x,y),imp(y,x))
def indicator(x,v):
    return both(preserves(x),eq(v,one))
def represents(m,d):
    return G("equivLabel",both(preserves("equivLabel"),L(m,d)("equivLabel")))

def make_indicator():
    premise=con(lt(z,n),lt(one,n))
    k=Block(premise)
    h="valueHere"
    q=k.all(defined(n,n,indicator),h)
    def yes(g):
        p=preserves(h)
        g1=g.subproof()
        g1.assume(p)
        proof=g1.done(g1.fact("reflexive",one))
        g2=g.subproof()
        g2.assume(eq(one,one))
        back=g2.done(g2.find(p))
        return g.exists(q,[one],fork(proof,back))
    def no(g):
        u=g.subproof()
        u.assume(preserves(h))
        f=u.done(u.infer(mk("excluded",preserves(h),eq(z,one)),preserves(h),neg(preserves(h))))
        v=g.subproof()
        v.assume(eq(z,one))
        g0=v.done(empty_from_equal(v,v.fact("zeroOne"),v.find(eq(z,one)),preserves(h)))
        return g.exists(q,[z],fork(f,g0))
    total0=k.done(conditional_scope(k,preserves(h),q,yes,no))
    declare("indicatorTotal",total0,row_vars)
    array_theorem("indicatorArray",row_vars,n,n,indicator)
    k=Block(GT)
    positive_size(k)
    encoded=chain(k.find(premise),use("indicatorTotal"),use("indicatorArray"))
    k.take(encoded,mc)
    k.take(ex("encodedB",trace(n,n,indicator,"encodedB",mc)),mb)
    g=k.subproof()
    h,v="entryH","entryV"
    g.all(represents(mb,mc),h)
    f=g.take(g.inst(trace(n,n,indicator,mb,mc),h),v)
    l,r=left(f),right(f)
    u=g.subproof()
    u.assume(preserves(h))
    step=apply(u.lift(left(l)),u.find(preserves(h)))
    forward=u.done(change_to(u.lift(r),lambda j:residue_at(mb,h,mc,j),step))
    u=g.subproof()
    target=u.assume(L(mb,mc)(h))
    backward=u.done(apply(u.lift(right(l)),unique(u.lift(r),target)))
    equivalence=g.done(fork(forward,backward))
    goal=U("outMask outStride",con(lt(z,"outStride"),represents("outMask","outStride")))
    pf=k.done(k.exists(goal,[mb,mc],fork(k.find(lt(z,mc)),equivalence)))
    declare("indicatorExists",pf,row_vars)

def out(k,x,f): return apply(left(k.inst(represents(mb,mc),x)),k.lift(f))
def into(k,x,f): return apply(right(k.inst(represents(mb,mc),x)),k.lift(f))

def transfer_laws():
    M=L(mb,mc)
    k=Block(con(GT,represents(mb,mc)))
    positive_size(k)
    zero=out(k,z,chain(k.find(GT),use("barrierZero")))
    v,d,h,p="firstX nextD finalH prodP".split()
    u=k.subproof()
    g=u.all(closes(M),v+" "+d+" "+h)
    u.assume(g[1])
    rule=inst(u,"barrierProduct",v,d,h)
    event=join(into(u,v,u.find(M(v))),into(u,d,u.find(M(d))),u.find(T(v,d,h)))
    prod_ok=u.done(out(u,h,apply(rule,event)))
    u=k.subproof()
    g=u.all(stable(M),v+" "+d+" "+h+" "+p)
    u.assume(g[1])
    rule=inst(u,"barrierConjugation",v,d,h,p)
    event=join(into(u,v,u.find(M(v))),u.find(T(d,h,p)),u.find(T(v,d,p)))
    conj_ok=u.done(out(u,h,apply(rule,event)))
    pf=join(zero,prod_ok,conj_ok)
    assert val(pf)==mask_laws(M)
    declare("convertedMask",pf,row_vars+" indicatorB indicatorC")

def blocked():
    problem=all_of(GT,lt(z,t),rows(B,C,t),stuck(B,C,t))
    k=Block(problem)
    k.take(stuck(B,C,t),a)
    act(k,B,C,t,a)
    absent="omitted"
    k.take(missing(R,t),absent)
    witness=chain(k.find(GT),use("indicatorExists"))
    k.take(witness,mb+" "+mc)
    M=L(mb,mc)
    laws=k.infer(use("convertedMask"),GT,represents(mb,mc))
    anchor=out(k,a,chain(k.find(contrary(frontier(R,t,a))),use("barrierAnchor")))
    positive=k.exists(E("a",con(lt(z,"a"),M("a"))),[a],fork(k.find(lt(z,a)),anchor))
    subset=k.infer(use("barrierSubset"),GT,lt(z,t),R(z,z))
    g=k.subproof()
    m=g.assume(M(absent))
    reachable=apply(g.inst(subset,absent),into(g,absent,m))
    conflict=g.done(apply(g.find(contrary(inside(absent))),reachable))
    nonmember=k.exists(E("outside",contrary(M("outside"))),[absent],conflict)
    given=join(k.find(lt(z,mc)),laws,positive,nonmember)
    answer0=k.done(k.exists(mask_goal(),[mb,mc],given))
    declare("stalledSearch",answer0,base_vars,
            "A stalled nontrivial conjugacy row supplies a proper normal product-closed mask.")

def masks():
    make_indicator()
    transfer_laws()
    blocked()
if __name__=="__main__":
    extend(group_laws,barriers,masks)
    write("reverse")
