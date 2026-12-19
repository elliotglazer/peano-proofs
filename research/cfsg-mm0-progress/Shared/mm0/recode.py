"""Rebuild the input guard with the same group cells and the new rank rows."""
from saturation import *
from cyclic_proof import assoc, ident, total

def Table(m,c0,x,y,h): return access(m,c0,0,x,y,h)
def Grade(m,c0,a,h,r): return access(m,c0,1,a,h,r)
def agrees(m,c0):
    return G("x y z",imp(T("x","y","z"),Table(m,c0,"x","y","z")))
def exact(m,c0):
    return G("x y z",both(T("x","y","z"),Table(m,c0,"x","y","z")))
def mapped(m,c0):
    return con(front.guard(n,m,c0),exact(m,c0))
def conclusion(m,c0):
    return dis(bad(m,c0),mapped(m,c0))
def alternative():
    return U("witnessB witnessC",conclusion("witnessB","witnessC"))

same=agrees(B2,C2)
table_trace=read_grid(B2,C2,0,T)
grade_trace=read_grid(B2,C2,1,pick_rank)
newA=front.guard(n,B2,C2)
newtotal=newA[1][1][1][2]
newidentity=newA[1][1][2]
newassoc=newA[1][2]
newreach=newA[2]
simple_params="n b c laterB laterC"
all_params="n b c seqB seqC laterB laterC"

def cell_equivalence():
    k=Block(table_trace)
    x,y,h,j="labelX labelY labelH jointValue".split()
    goal=k.all(exact(B2,C2),x+" "+y+" "+h)
    read0=k.take(k.inst(table_trace,x,y),j)
    def consequence(f,counterpart,entry,target):
        u=k.subproof()
        given=u.assume(entry)
        e=unique(u.lift(f),given)
        return u.done(change_to(u.lift(counterpart),target,e))
    f,g=left(read0),right(read0)
    fwd=consequence(f,g,goal[1][1],lambda r:Table(B2,C2,x,y,r))
    back=consequence(g,f,goal[2][1],lambda r:T(x,y,r))
    declare("exactCopy",k.done(fork(fwd,back)),simple_params)
    k=Block(exact(B2,C2))
    k.all(same,x+" "+y+" "+h)
    declare("sameProducts",k.done(left(k.inst(exact(B2,C2),x,y,h))),simple_params)

def mapped_cell(k,x,y,h):
    return apply(k.inst(same,x,y,h),k.find(T(x,y,h)))

def group_copy():
    k=Block(all_of(GT,lt(z,C2),same))
    positive_size(k)
    x,y,h,i,p,q,r="copyX copyY copyZ copyI copyU copyV copyW".split()
    u=k.subproof()
    goal=u.all(newtotal,x+" "+y)
    u.take(u.inst(total,x,y),h)
    complete0=u.done(u.exists(goal,[h],mapped_cell(u,x,y,h)))
    u=k.subproof()
    goal=u.all(newidentity,x)
    old=u.inst(ident,x)
    remember(u,left(old))
    units0=fork(mapped_cell(u,z,x,x),mapped_cell(u,x,z,x))
    v=u.subproof()
    v.take(right(old),i)
    inverse0=v.done(v.exists(goal[2],[i],fork(mapped_cell(v,x,i,z),mapped_cell(v,i,x,z))))
    identity0=u.done(fork(units0,inverse0))
    u=k.subproof()
    goal=u.all(newassoc,x+" "+y+" "+h)
    u.take(u.inst(assoc,x,y,h),p+" "+q+" "+r)
    products=join(mapped_cell(u,x,y,p),mapped_cell(u,y,h,q),
                  mapped_cell(u,p,h,r),mapped_cell(u,x,q,r))
    associative=u.done(u.exists(goal,[p,q,r],products))
    pf=join(k.find(lt(one,n)),k.find(lt(z,C2)),complete0,identity0,associative)
    assert val(pf)==newA[1]
    declare("copiedGroup",pf,simple_params)

def read_grade(k,h,r):
    copies=k.take(k.inst(grade_trace,a,h),r)
    f=apply(left(copies),k.find(lt(z,a)))
    return left(f),right(f),right(copies)

def descent_copy():
    k=Block(all_of(GT,rows(B,C,n),grade_trace,same))
    positive_size(k)
    goal=k.all(newreach,a)
    k.assume(goal[1])
    act(k,B,C,n,a)
    u=k.subproof()
    r0="rankAtZero"
    _,starts,grade=read_grade(u,z,r0)
    e=apply(starts,u.fact("reflexive",z))
    base=u.done(change_to(grade,lambda m:Grade(B2,C2,a,z,m),e))
    h,r,s,j,x,d,g,y="targetH rankH rankX beforeI prevX shiftD byG resultY".split()
    u=k.subproof()
    target=u.all(goal[2][2],h)
    u.assume(target[1])
    at_h,_,grade_h=read_grade(u,h,r)
    prev=apply(u.inst(justified(R,a,n),r,h),fork(u.find(lt(z,h)),at_h))
    u.take(prev," ".join((j,x,d,g,y)))
    u.keep(lo(u,j,r,n))
    at_x,as_zero,grade_x=read_grade(u,x,s)
    def old_is_zero(v):
        s0=apply(v.lift(as_zero),v.find(eq(x,z)))
        v.keep(v.fact("leZero",j))
        return change_to(ll(v,z,j,r),lambda m:lt(m,r),sym(s0))
    def positive(v):
        tagged=result(v.find(lt(z,x)),"orLeft",lt(z,x),missing(R,n))
        f=v.inst(unambiguous(R,n),s,j,x)
        e=apply(f,join(v.lift(at_x),v.find(R(j,x)),tagged))
        return change_to(v.find(lt(j,r)),lambda m:lt(m,r),sym(e))
    decreases=u.cases(u.fact("zeroCases",x),old_is_zero,positive)
    body=join(u.lift(grade_h),grade_x,decreases,mapped_cell(u,g,d,y),mapped_cell(u,a,g,y),mapped_cell(u,x,d,h))
    step=u.done(u.exists(target[2],[x,d,g,y,r,s],body))
    proof=k.done(fork(base,step))
    assert val(proof)==newreach
    declare("copiedDescent",proof,all_params,
            "The earlier index gives a strictly smaller selected rank, including a return to zero.")

def recode():
    k=Block(con(GT,rows(B,C,n)))
    positive_size(k)
    x,y,v="indexX indexY valZ".split()
    g=k.subproof()
    goal=g.all(rect(T),x+" "+y)
    f=g.take(g.inst(total,x,y),v)
    entries=g.done(g.exists(goal,[v],f))
    inv=chain(k.find(k.ctx),use("inversePositions"))
    coded=k.infer(use("combinedTable"),lt(z,n),entries,inv)
    k.take(coded,B2+" "+C2)
    eqv=k.keep(chain(k.find(table_trace),use("exactCopy")))
    k.keep(chain(eqv,use("sameProducts")))
    grp=k.infer(use("copiedGroup"),GT,lt(z,C2),same)
    desc=k.infer(use("copiedDescent"),GT,rows(B,C,n),grade_trace,same)
    answer=k.exists(U("witnessB witnessC",mapped("witnessB","witnessC")),[B2,C2],join(grp,desc,eqv))
    declare("encodeSearch",k.done(answer),"n b c seqB seqC")

def finish():
    k=Block(GT)
    k.take(use("fullSearch"),B+" "+C)
    def obstruction(g):
        pf=result(g.find(bad(B,C)),"orLeft",bad(B,C),mapped(B,C))
        return g.exists(alternative(),[B,C],pf)
    def accepted(g):
        encoded=g.infer(use("encodeSearch"),GT,rows(B,C,n))
        output=g.take(encoded,B2+" "+C2)
        pf=result(output,"orRight",bad(B2,C2),mapped(B2,C2))
        return g.exists(alternative(),[B2,C2],pf)
    pf=k.done(k.cases(k.find(invariant(B,C,n)),obstruction,accepted))
    assert pf.conclusion==pr(imp(GT,alternative()))
    declare("rankOrNormalMask",pf,note="Either a proper nontrivial normal product-closed mask or an exact copy satisfying the full input.")

def copied():
    cell_equivalence()
    group_copy()
    descent_copy()

def all_reverse():
    run_search()
    saturation_proofs()
    copied()
    recode()
    finish()
if __name__=="__main__":
    extend(all_reverse)
    write("reverse")
