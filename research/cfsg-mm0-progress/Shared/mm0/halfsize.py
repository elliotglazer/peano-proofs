"""Numerical half-size inequality for every proper subgroup image."""
from images import *

def cardinal_inequality():
    size0,b0,c0="largeSize","injB","injC"
    L=listed(b0,c0)
    whole=defined(size0,n,L)
    one_to_one=Inj(size0,n,L)
    k=Block(con(whole,one_to_one))
    x,y,r="firstX","secondY","entryR"
    def too_many(a):
        missing="miss"
        a.take(a.inst(whole,n),missing)
        h=a.subproof()
        h.all(defined(n,n,L),x)
        h.keep(lo(h,x,n,size0))
        total0=h.done(h.inst(whole,x))
        h=a.subproof()
        q=h.all(Inj(n,n,L)," ".join((x,y,r)))
        h.assume(q[1])
        h.keep(lo(h,x,n,size0))
        h.keep(lo(h,y,n,size0))
        unique0=h.done(apply(h.inst(one_to_one,x,y,r),h.find(q[1])))
        h=a.subproof()
        q=h.all(Miss(n,L,missing),x)
        h.assume(q[1])
        h.keep(lo(h,x,n,size0))
        equal=apply(h.inst(one_to_one,x,n,missing),h.find(con(L(x,missing),L(n,missing))))
        miss=h.done(h.infer(mk("contra",x,n,false),lt(x,n),equal))
        no=a.infer(use("noCounterexample",n,b0,c0,missing),total0,unique0,lt(missing,n),miss)
        return false_from(a,no,le(size0,n))
    proof=k.cases(k.fact("leSplit",n,size0),too_many,lambda a:a.find(le(size0,n)))
    declare("injectionSize",proof,"n largeSize injB injC",
            "An injective numerical list of length m with values below n has m at most n.")

def two_injections():
    params=underlying
    array_theorem("representativeList",params,double,n,selector)
    k=Block(env)
    bc,cc="chosenB","chosenC"
    L=listed(bc,cc)
    exist=chain(k.find(env),use("chooseTwoLifts"),use("representativeList"))
    k.take(exist,cc)
    selected=trace(double,n,selector,bc,cc)
    k.take(ex("encodedB",trace(double,n,selector,"encodedB",cc)),bc)
    x,y,r="testIndexA testIndexB chosenRep".split()
    h=k.subproof()
    target=h.all(defined(double,n,L),x)
    entry=h.take(h.inst(selected,x),r)
    first=h.done(h.exists(target,[r],right(entry)))
    h=k.subproof()
    p=h.all(Inj(double,n,L),x+" "+y+" "+r)
    h.assume(p[1])
    def genuine(a,j,w):
        q=a.take(a.inst(selected,j),w)
        e=unique(right(q),a.find(L(j,r)))
        return change_to(left(q),lambda u:selector(j,u),e)
    a=genuine(h,x,"firstLift")
    f=genuine(h,y,"secondLift")
    distinct=h.inst(chain(h.find(env),use("distinctLifts")),x,y,r)
    same=h.done(apply(distinct,fork(h.lift(a),f)))
    bound=k.infer(use("injectionSize",n,double,bc,cc),first,same)
    declare("twoImageCopies",k.done(bound),underlying)

def conclusion_half():
    k=Block(con(GT,proper_image(M,P,Q)))
    k.take(proper_image(M,P,Q)," ".join(fields))
    bound=k.infer(use("twoImageCopies"),GT,info)
    declare("properHalf",k.done(bound),basicvars,
            "For any surjection from a proper subgroup onto m labels, m+m is at most the group order.")
    k=Block(all_of(GT,proper_image(M,P,Q),lt(one,M)))
    k.keep(k.infer(use("properHalf"),GT,proper_image(M,P,Q)))
    k.keep(k.fact("zeroOne"))
    gt=lo(k,z,one,M)
    high=result(gt,"addLt",z,M,M)
    k.keep(change_to(high,lambda l:lt(l,double),k.fact("addZero",M)))
    declare("properSmaller",k.done(lelt(k,M,double,n)),basicvars)

def sizes():
    address_proofs()
    two_copies()
    cardinal_inequality()
    two_injections()
    conclusion_half()

if __name__=="__main__":
    extend(sizes)
    write("halfTest")
