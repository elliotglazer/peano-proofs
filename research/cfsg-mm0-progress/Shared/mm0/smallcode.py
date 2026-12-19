"""Re-encode every passing input in one common finite code rectangle."""
from ranges import *
from cyclic_proof import reach

def choose(i,v):
    y="originalEntry"
    return ba(n,y,imp(residue_at("b",i,"c",y),eq(v,y)))
def agree(B,C):
    j,y="flatCell","entry0"
    return ba(size(n),j,ba(n,y,imp(residue_at("b",j,"c",y),residue_at(B,j,C,y))))
def identical(B,C):
    return all_of(exact(B,C),front.guard(n,B,C))
def normalized(w,C):
    return be(S(w),"shortB",identical("shortB",C))
given=all_of(A,uniform(N,W,D0),le(n,N))

def whole_table():
    array_theorem("copyCells","n b c",size(n),n,choose)
    k=Block(lt(z,n))
    i,x,y="address0 lead oldValue".split()
    q=k.all(defined(size(n),n,choose),i)
    available=be(n,"oldRead",residue_at("b",i,"c","oldRead"))
    def yes(a):
        h=a.take(available,x)
        g=a.subproof()
        test=g.all(choose(i,x),y)
        f=g.assume(test[1])
        return a.exists(q,[x],g.done(unique(g.lift(h),f)))
    def no(a):
        g=a.subproof()
        test=g.all(choose(i,z),y)
        f=g.assume(test[1])
        bad=g.exists(available,[y],f)
        e=g.infer(mk("excluded",available,test[2]),bad,neg(available))
        return a.exists(q,[z],g.done(e))
    declare("chooseLegal",k.done(conditional_scope(k,available,q,yes,no)))
    k=Block(all_of(uniform(N,W,D0),le(n,N),lt(z,n)))
    ready0=k.infer(use("prepareStride"),uniform(N,W,D0),le(n,N))
    h=k.infer(use("chooseLegal"),lt(z,n))
    pf=k.infer(use("copyCellsAtStride","n","b","c",D0),ready0,h)
    k.take(pf,B2)
    i,y,r="readIndex readLabel traceLabel".split()
    g=k.subproof()
    goal=g.all(agree(B2,D0),i+" "+y)
    f=g.assume(goal[1])
    g.take(g.inst(trace(size(n),n,choose,B2,D0),i),r)
    e=apply(g.inst(choose(i,r),y),g.lift(f))
    value=change_to(g.find(residue_at(B2,i,D0,r)),lambda a:residue_at(B2,i,D0,a),e)
    dest=ex("uniformB",agree("uniformB",D0))
    p=k.done(k.exists(dest,[B2],g.done(value)))
    declare("recopyInputs",p,"n b c "+RANGE)
    k=Block(all_of(uniform(N,W,D0),le(n,N),lt(z,n)))
    k.take(use("recopyInputs"),B2)
    short="smallCode"
    t=k.take(weaken(k.ctx,use("residueTotal",B2,W)),short)
    g=k.subproof()
    goal=g.all(agree(short,D0),i+" "+y)
    f=g.assume(goal[1])
    old=apply(g.inst(agree(B2,D0),i,y),f)
    period=g.infer(use("periodAt",n,N,W,D0,i),uniform(N,W,D0),le(n,N),lt(i,size(n)))
    preserved=g.infer(use("reduceCode",W,D0,i,B2,y,short),period,t,old)
    target=be(S(W),"shortB",agree("shortB",D0))
    declare("smallCells",k.done(k.exists(target,[short],g.done(preserved))),"n b c "+RANGE,
            "One common numerical box preserves all legal entries of the two input squares.")

def at_cell(k,i,x,y,v):
    bounds=chain(k.find(dims(x,y)),use("inDoubleSquare",n,x,y))
    k.keep([left,right][i](bounds))
    return apply(k.inst(agree(B2,C2),idx(i,x,y),v),k.find(access("b","c",i,x,y,v)))

def same_table():
    cell_equivalence()
    group_copy()
    x,y,v="entryX entryY oldZ".split()
    k=Block(con(A,agree(B2,C2)))
    q=k.all(table_trace,x+" "+y)
    old=k.take(k.inst(total,x,y),v)
    item=k.exists(q,[v],fork(old,at_cell(k,0,x,y,v)))
    declare("productReads",k.done(item),simple_params)

def same_rank():
    k=Block(all_of(A,agree(B2,C2),lt(z,C2)))
    positive_size(k)
    name="rankAnchor"
    q=k.all(newreach,name)
    k.assume(q[1])
    src=apply(k.inst(reach,name),k.find(lt(z,name)))
    k.keep(left(src))
    first=at_cell(k,1,name,z,z)
    g=k.subproof()
    h,x,d,p,u,r,s="labelH prevH factorD actorG outP gradeH gradeX".split()
    goal=g.all(q[2][2],h)
    g.assume(goal[1])
    step=apply(g.inst(right(src),h),g.find(lt(z,h)))
    entries=[x,d,p,u,r,s]
    g.take(step," ".join(entries))
    terms=join(at_cell(g,1,name,h,r),at_cell(g,1,name,x,s),g.find(lt(s,r)),
               at_cell(g,0,p,d,u),at_cell(g,0,name,p,u),at_cell(g,0,x,d,h))
    ok=g.done(g.exists(goal[2],entries,terms))
    pf=k.done(fork(first,ok))
    assert val(pf)==newreach
    declare("copiedRanks",pf,simple_params)

def combine_codes():
    k=Block(all_of(A,agree(B2,C2),lt(z,C2)))
    trace0=k.infer(use("productReads"),A,agree(B2,C2))
    eqv=chain(trace0,use("exactCopy"))
    same0=chain(eqv,use("sameProducts"))
    laws=k.infer(use("copiedGroup"),GT,lt(z,C2),same0)
    grade=k.infer(use("copiedRanks"),k.ctx)
    pf=fork(eqv,fork(laws,grade))
    assert val(pf)==identical(B2,C2)
    declare("copiedInput",pf,simple_params)
    k=Block(given)
    positive_size(k)
    short="smallCode"
    k.take(k.infer(use("smallCells"),uniform(N,W,D0),le(n,N),lt(z,n)),short)
    k.keep(ll(k,n,N,D0))
    k.keep(lo(k,z,n,D0))
    f=k.infer(use("copiedInput",n,"b","c",short,D0),A,agree(short,D0),lt(z,D0))
    declare("uniformInput",k.done(k.exists(normalized(W,D0),[short],f)),"n b c "+RANGE,
            "Any passing input up to the order limit has a short passing copy with exactly the same products.")

def common_codes():
    range_arithmetic()
    whole_table()
    same_table()
    same_rank()
    combine_codes()

if __name__=="__main__":
    extend(common_codes)
    write("shortTest")
