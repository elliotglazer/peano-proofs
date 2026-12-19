"""Existential induction: a bad mask or a full conjugacy sequence."""
from normal_mask import *
from retain import retention

def empty_cell(k,a,i):
    m=modulus(key(a,i),one)
    k.keep(k.fact("zeroOne"))
    eqn=sym(trans(k.fact("addZero",mul(z,m)),k.fact("mulZeroLeft",m)))
    return fork(k.fact("positiveNext",m[1]),
                k.exists(read(z,m,z)[2],[z],eqn))

def initial_search():
    k=Block(GT)
    positive_size(k)
    R=row(z,one,a)
    arg=k.all(rows(z,one,one),a)
    k.assume(arg[1])
    first=empty_cell(k,a,z)
    i,j,h="initialI initialJ initialH".split()
    g=k.subproof()
    q=g.all(total_prefix(R,one),i)
    total0=g.done(g.exists(q,[z],empty_cell(g,a,i)))
    g=k.subproof()
    q=g.all(justified(R,a,one),i+" "+h)
    g.assume(q[1])
    e=unique(empty_cell(g,a,i),g.find(R(i,h)))
    descend=g.done(empty_from_equal(g,g.find(lt(z,h)),e,q[2]))
    g=k.subproof()
    q=g.all(unambiguous(R,one),i+" "+j+" "+h)
    g.assume(q[1])
    def zero(f):
        goal=eq(f,z)
        return g.cases(result(g.find(le(f,z)),"leCases",f,z),
            lambda u:result(u.find(lt(f,z)),"noneLt",f,goal),lambda u:u.find(goal))
    inject=g.done(trans(zero(i),sym(zero(j))))
    pf=k.done(join(first,total0,descend,inject))
    declare("initialSearch",pf)

def invariant(B,C,t): return dis(bad(B,C),rows(B,C,t))
def either_at(t):
    return U("resultB resultC",invariant("resultB","resultC",t))
def step_search():
    ctx=all_of(GT,lt(z,t),lt(t,n),invariant(B,C,t))
    k=Block(ctx)
    positive_size(k)
    target=either_at(S(t))
    def left_case(g,m,s,mask):
        f=result(mask,"orLeft",bad(m,s),rows(m,s,S(t)))
        return g.exists(target,[m,s],f)
    def halted(g): return left_case(g,B,C,g.find(bad(B,C)))
    def live(g):
        def stops(u):
            done=u.infer(use("stalledSearch"),GT,lt(z,t),rows(B,C,t),stuck(B,C,t))
            m,s="outM","outD"
            mask=u.take(done,m+" "+s)
            return left_case(u,m,s,mask)
        def extends(u):
            next_entry=u.infer(use("nextEntries"),lt(z,n),rows(B,C,t),negative(u,stuck(B,C,t)))
            ready=u.infer(use("extendRows"),lt(z,n),next_entry)
            f=u.take(ready,B2+" "+C2)
            updated=u.infer(use("nextRows"),lt(z,t),lt(t,n),rows(B,C,t),right(f))
            given=result(updated,"orRight",bad(B2,C2),rows(B2,C2,S(t)))
            return u.exists(target,[B2,C2],given)
        return conditional_scope(g,stuck(B,C,t),target,stops,extends)
    pf=k.cases(k.find(invariant(B,C,t)),halted,live)
    declare("searchStep",pf,base_vars)

def search_induction():
    d,j="lengthLimit","step"
    def guard(i): return con(GT,le(S(i),n))
    def matrix(i,b0,c0): return invariant(b0,c0,S(i))
    def base(k,q):
        f=chain(k.find(GT),use("initialSearch"))
        return k.exists(q,[z,one],result(f,"orRight",bad(z,one),rows(z,one,one)))
    def step(k,q,previous,formula):
        k.keep(result(k.find(le(S(S(j)),n)),"succLtIff",S(j),n))
        upto(k,S(j),n)
        hypothesis=IH(k,formula,previous,B+" "+C)
        p=k.infer(use("searchStep",n,"b","c",B,C,S(j)),GT,k.fact("positiveNext",j),
                  lt(S(j),n),hypothesis)
        g=k.take(p,"gotA gotB")
        return k.exists(q,["gotA","gotB"],g)
    pf=ex_ind("resultB resultC",d,guard,matrix,base,step)
    declare("searchUntil",pf,"n b c lengthLimit",
            "The only induction predicate is existential with a bounded mask-or-search matrix.")
    k=Block(GT)
    positive_size(k)
    u="lastIndex"
    k.take(result(k.find(lt(z,n)),"predExists",n,"prior"),u)
    e=k.find(eq(S(u),n))
    k.keep(change_to(k.fact("leSame",n),lambda x:le(x,n),sym(e)))
    resolution=k.infer(use("searchUntil",n,"b","c",u),GT,le(S(u),n))
    final=k.done(change_to(resolution,either_at,e))
    declare("fullSearch",final,note="Either an actual bad normal mask, or a length-n search in every nonzero row.")

def run_search():
    arithmetic_grid()
    group_laws()
    barriers()
    masks()
    fill_next()
    retention()
    initial_search()
    step_search()
    search_induction()
if __name__=="__main__":
    extend(run_search)
    write("reverse")
