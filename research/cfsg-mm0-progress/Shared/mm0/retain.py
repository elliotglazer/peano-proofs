"""Prove the greedy array update preserves every rank-row invariant."""
from sequence import *

R=row(B,C,a)
Q=row(B2,C2,a)
array=read_grid(B2,C2,0,choice(B,C,t))
common=all_of(lt(z,t),lt(t,n),lt(a,n),lt(z,a),properties(R,t,a),array)
params=data_vars+" anchor"

def agreement():
    i,h="when","valueAt"
    return ba(t,i,ba(n,h,con(imp(R(i,h),Q(i,h)),imp(Q(i,h),R(i,h)))))
def new_rule():
    h="valueAt"
    return ba(n,h,imp(con(Q(t,h),mark(R,t,h)),candidate(R,t,a,h)))

def grid_value(k,i,name):
    f=k.take(k.inst(array,a,i),name)
    return apply(left(f),k.find(lt(z,a))),right(f)

def update_facts():
    k=Block(common)
    i,h,u="atIndex atLabel chosenY".split()
    wanted=k.all(agreement(),i+" "+h)
    k.keep(lo(k,i,t,n))
    guarantee,recent=grid_value(k,i,u)
    prior=apply(left(guarantee),k.find(lt(i,t)))
    def direction(Y,Z,y,z0):
        s=k.subproof()
        f=s.assume(Y(i,h))
        e=unique(s.lift(y),f)
        return s.done(change_to(s.lift(z0),lambda v:Z(i,v),e))
    same=k.done(fork(direction(R,Q,prior,recent),direction(Q,R,recent,prior)))
    declare("agreement",same,params)
    k=Block(common)
    request=k.all(new_rule(),h)
    k.assume(request[1])
    arg,entry=grid_value(k,t,u)
    valid=apply(right(arg),k.fact("reflexive",t))
    e=unique(entry,k.find(Q(t,h)))
    valid=change_to(valid,lambda v:imp(mark(R,t,v),candidate(R,t,a,v)),e)
    fresh=k.done(apply(valid,k.find(mark(R,t,h))))
    declare("freshEntry",fresh,params)
    k=Block(common)
    target=k.all(total_prefix(Q,S(t)),i)
    k.keep(ll(k,i,t,n))
    _,y=grid_value(k,i,u)
    declare("extendedTotal",k.done(k.exists(target,[u],y)),params)

def fwd(k,i,h,y):
    return apply(left(k.inst(agreement(),i,h)),k.lift(y))
def back(k,i,h,y):
    return apply(right(k.inst(agreement(),i,h)),k.lift(y))
def setup():
    k=Block(common)
    k.keep(use("agreement"))
    k.keep(use("freshEntry"))
    return k
def add_old_mark(k,h,f):
    def positive(g):
        return result(g.find(lt(z,h)),"orLeft",lt(z,h),missing(R,t))
    def miss(g):
        r,q="absentH","possIndex"
        g.take(missing(Q,S(t)),r)
        u=g.subproof()
        u.assume(seen(R,t,r))
        m=u.take(seen(R,t,r),q)
        found=fwd(u,q,r,m)
        upto(u,q,t)
        old=u.exists(seen(Q,S(t),r),[q],found)
        no=u.done(apply(u.find(contrary(seen(Q,S(t),r))),old))
        lost=g.exists(missing(R,t),[r],no)
        return result(lost,"orRight",lt(z,h),missing(R,t))
    return k.keep(k.cases(f,positive,miss))

def same_time(k,i,h,f):
    return change_to(k.lift(f),lambda s:Q(s,h),k.find(eq(i,t)))
def candidate_at(k,i,h,f):
    curr=same_time(k,i,h,f)
    return apply(k.inst(new_rule(),h),fork(curr,k.find(mark(R,t,h))))

def justify_update():
    i,h="atI atH".split()
    k=setup()
    request=k.all(justified(Q,a,S(t)),i+" "+h)
    k.assume(request[1])
    newer=k.find(Q(i,h))
    def prior(g):
        p=back(g,i,h,newer)
        return apply(g.inst(justified(R,a,t),i,h),fork(g.find(lt(z,h)),p))
    def now(g):
        g.keep(result(g.find(lt(z,h)),"orLeft",lt(z,h),missing(R,t)))
        f=left(candidate_at(g,i,h,newer))
        return change_to(f,lambda s:earlier(R,a,s,h),sym(g.find(eq(i,t))))
    p=k.cases(result(k.find(le(i,t)),"leCases",i,t),prior,now)
    j,x,d,g,y="fromJ fromX stepD stepG stepY".split()
    f=k.take(p,"fromJ fromX stepD stepG stepY")
    k.keep(lelt(k,j,i,t))
    step=fork(fwd(k,j,x,left(f)),right(f))
    pf=k.done(k.exists(request[2],[j,x,d,g,y],step))
    declare("extendedDescent",pf,params)

def unique_update():
    k=setup()
    i,j,h="atI atJ atH".split()
    goal=k.all(unambiguous(Q,S(t)),i+" "+j+" "+h)
    k.assume(goal[1])
    add_old_mark(k,h,k.find(mark(Q,S(t),h)))
    def both_prior(g):
        f=back(g,i,h,g.find(Q(i,h)))
        h1=back(g,j,h,g.find(Q(j,h)))
        return apply(g.inst(unambiguous(R,t),i,j,h),join(f,h1,g.find(mark(R,t,h))))
    def conflict(g,x,y):
        f=back(g,x,h,g.find(Q(x,h)))
        witness=g.exists(seen(R,t,h),[x],f)
        fresh=right(candidate_at(g,y,h,g.find(Q(y,h))))
        return contradiction_from(g,witness,fresh,eq(i,j))
    def both_new(g):
        return trans(g.find(eq(i,t)),sym(g.find(eq(j,t))))
    def second(g,left,right):
        return g.cases(result(g.find(le(j,t)),"leCases",j,t),left,right)
    proof=k.cases(result(k.find(le(i,t)),"leCases",i,t),
        lambda u:second(u,both_prior,lambda g:conflict(g,i,j)),
        lambda u:second(u,lambda g:conflict(g,j,i),both_new))
    declare("extendedUnique",k.done(proof),params)

def combine():
    k=setup()
    k.keep(lo(k,z,t,n))
    first=fwd(k,z,z,k.find(R(z,z)))
    f=join(first,use("extendedTotal"),use("extendedDescent"),use("extendedUnique"))
    assert val(f)==properties(Q,S(t),a)
    declare("nextRow",f,params)
    k=Block(all_of(lt(z,t),lt(t,n),rows(B,C,t),array))
    k.all(rows(B2,C2,S(t)),a)
    k.assume(lt(z,a))
    before=act(k,B,C,t,a)
    applied=k.infer(use("nextRow"),lt(z,t),lt(t,n),lt(a,n),lt(z,a),before,array)
    declare("nextRows",k.done(applied),data_vars)

def retention():
    update_facts()
    justify_update()
    unique_update()
    combine()
if __name__=="__main__":
    extend(arithmetic_grid,fill_next,retention)
    write("reverse")
