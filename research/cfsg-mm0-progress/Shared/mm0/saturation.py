"""A full sequence hits each label. Select inverse positions as rank labels."""
from search import *
from cyclic_proof import complete, injective, onto

def cover(R):
    return G("coveredLabel",seen(R,n,"coveredLabel"))
def saturation():
    k=Block(properties(R,n,a))
    target="desiredLabel"
    goal=k.all(cover(R),target)
    def present(g):
        return g.find(goal)
    def missing_here(g):
        absent=g.exists(missing(R,n),[target],negative(g,goal))
        g.keep(absent)
        def H(i,h): return residue_at(B,add(z,key(a,i)),C,h)
        def switch(q,i,h,entry,to_window):
            off=key(a,i)
            same=ri(q,add(z,off),off)
            return change_to(q.lift(entry),lambda k0:residue_at(B,k0,C,h),
                             sym(same) if to_window else same)
        i,j,h="indexA indexB imageH".split()
        m=g.subproof()
        w=m.all(complete(H),i)
        f=m.take(m.inst(total_prefix(R,n),i),h)
        total0=m.done(m.exists(w,[h],switch(m,i,h,f,True)))
        m=g.subproof()
        w=m.all(injective(H),i+" "+j+" "+h)
        m.assume(w[1])
        p=switch(m,i,h,m.find(H(i,h)),False)
        q=switch(m,j,h,m.find(H(j,h)),False)
        tagged=result(m.lift(absent),"orRight",lt(z,h),missing(R,n))
        inj=m.done(apply(m.inst(unambiguous(R,n),i,j,h),join(p,q,tagged)))
        surj=chain(fork(total0,inj),use("betaPigeonhole",n,B,C,z,mul(n,a)))
        assert val(surj)==onto(H)
        found=g.take(g.inst(surj,target),i)
        return g.exists(goal,[i],switch(g,i,target,found,False))
    pf=k.done(conditional_scope(k,goal,goal,present,missing_here))
    declare("searchSaturates",pf,"n b c seqB seqC anchor",
            "If any label were missed the entire row would be injective, hence surjective.")

def rank_choice(B,C):
    def assign(v,h,i):
        S0=row(B,C,v)
        return imp(lt(z,v),con(S0(i,h),imp(eq(h,z),eq(i,z))))
    return assign

pick_rank=rank_choice(B,C)

def rank_selection():
    k=Block(con(GT,rows(B,C,n)))
    positive_size(k)
    h="rankLabel"
    q=k.all(rect(pick_rank),a+" "+h)
    def unused(g):
        m=g.subproof()
        m.assume(lt(z,a))
        f=m.done(empty_from_equal(m,m.find(lt(z,a)),sym(m.find(eq(a,z))),pick_rank(a,h,z)[2]))
        return g.exists(q,[z],f)
    def nonzero(g):
        prior=act(g,B,C,n,a)
        i="positionA"
        def produce(u,s,cell,eq0):
            v=u.subproof()
            v.assume(lt(z,a))
            result0=v.done(v.lift(fork(cell,eq0)))
            return u.exists(q,[s],result0)
        def at_zero(u):
            row0=change_to(u.find(R(z,z)),lambda x:R(z,x),sym(u.find(eq(h,z))))
            v=u.subproof()
            v.assume(eq(h,z))
            f=v.done(v.fact("reflexive",z))
            return produce(u,z,row0,f)
        def positive(u):
            hit=chain(u.lift(prior),use("searchSaturates"))
            f=u.take(u.inst(hit,h),i)
            v=u.subproof()
            v.assume(eq(h,z))
            eq0=v.done(empty_from_equal(v,v.find(lt(z,h)),sym(v.find(eq(h,z))),eq(i,z)))
            return produce(u,i,f,eq0)
        return g.cases(g.fact("zeroCases",h),at_zero,positive)
    pf=k.done(k.cases(k.fact("zeroCases",a),unused,nonzero))
    declare("inversePositions",pf,"n b c seqB seqC")
    compile_grid("combinedTable","n b c seqB seqC",T,pick_rank)

def saturation_proofs():
    saturation()
    rank_selection()

if __name__=="__main__":
    extend(arithmetic_grid,saturation_proofs)
    write("reverse")
