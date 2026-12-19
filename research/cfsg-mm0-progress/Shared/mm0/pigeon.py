"""A checked descent for a hypothetical non-surjective injection of a beta array."""
from vectors import *
from cyclic_proof import injective, onto

def Inj(m,bound,H):
    x,y,i="rowX rowY rowI".split()
    return ba(m,x,ba(m,y,ba(bound,i,imp(con(H(x,i),H(y,i)),eq(x,y)))))
def Miss(m,H,r):
    return ba(m,"vanish",imp(H("vanish",r),false))
def Bad(m,B,C,r):
    L=listed(B,C)
    return all_of(defined(m,m,L),Inj(m,m,L),lt(r,m),Miss(m,L,r))

def either_choice(m,d,y,r):
    return dis(con(lt(y,m),eq(y,r)),con(eq(y,m),eq(d,r)))

def remapped(m,B,C,d,x,r):
    y="oldY"
    L=listed(B,C)
    return be(S(m),y,con(L(x,y),either_choice(m,d,y,r)))

m,B,C,d="shorter sourceB sourceC omitted".split()
L=listed(B,C)
def F(x,r): return remapped(m,B,C,d,x,r)

def false_from(k,f,goal):
    return result(k.lift(f),"noneLt",z,goal)

def avoid(k,x,t,e):
    # t=d contradicts the missing-value assumption.
    a=change_to(k.find(L(x,t)),lambda o:L(x,o),e)
    return apply(k.inst(Miss(S(m),L,d),x),a)

def remap_total():
    k=Block(Bad(S(m),B,C,d))
    x,t="row0","old"
    p=k.all(defined(S(m),m,F),x)
    k.take(k.inst(defined(S(m),S(m),L),x),t)
    def assemble(a,r,eqns,old):
        proof=result(eqns,"orLeft" if old else "orRight",*either_choice(m,d,t,r)[1:])
        g=a.exists(F(x,r),[t],fork(a.find(L(x,t)),proof))
        return a.exists(p,[r],g)
    def prior(a):
        return assemble(a,t,a.find(con(lt(t,m),eq(t,t))),True)
    def last(a):
        def ok(h):
            return assemble(h,d,h.find(con(eq(t,m),eq(d,d))),False)
        def clash(h):
            td=trans(h.find(eq(t,m)),sym(h.find(eq(d,m))))
            return false_from(h,avoid(h,x,t,td),p)
        return a.cases(result(a.find(le(d,m)),"leCases",d,m),ok,clash)
    pf=k.done(k.cases(result(k.find(le(t,m)),"leCases",t,m),prior,last))
    declare("smallerRange",pf,"shorter sourceB sourceC omitted")

def remap_injective():
    k=Block(Bad(S(m),B,C,d))
    x,y,r,u,v="arg0 arg1 head prevX prevY".split()
    p=k.all(Inj(S(m),m,F),"arg0 arg1 head")
    k.assume(p[1])
    k.take(F(x,r),u)
    k.take(F(y,r),v)
    def pair(a,leftlast,rightlast):
        if leftlast!=rightlast:
            bad,index=(v,y) if leftlast else (u,x)
            bd=trans(a.find(eq(bad,r)),sym(a.find(eq(d,r))))
            return false_from(a,avoid(a,index,bad,bd),eq(u,v))
        ref=m if leftlast else r
        return trans(a.find(eq(u,ref)),sym(a.find(eq(v,ref))))
    def first(h,islast):
        return h.cases(h.find(either_choice(m,d,v,r)),lambda a:pair(a,islast,False),lambda a:pair(a,islast,True))
    same=k.cases(k.find(either_choice(m,d,u,r)),lambda a:first(a,False),lambda a:first(a,True))
    f=change_to(k.find(L(x,u)),lambda t:L(x,t),same)
    pf=apply(k.inst(Inj(S(m),S(m),L),x,y,v),fork(f,k.find(L(y,v))))
    declare("smallerInjective",k.done(pf),"shorter sourceB sourceC omitted")

def trace_data(k,source,b0,c0,x,u):
    k.take(k.inst(source,x),u)

def faithful():
    b0,c0="destB destC".split()
    A=listed(b0,c0)
    inp=trace(S(m),m,F,b0,c0)
    k=Block(con(Inj(S(m),m,F),inp))
    h=k.subproof()
    x,y,i="arg0 arg1 key".split()
    q=h.all(defined(S(m),m,A),x)
    h.take(h.inst(inp,x),i)
    a=h.done(h.exists(q,[i],h.find(A(x,i))))
    t=k.all(Inj(S(m),m,A),"arg0 arg1 key")
    k.assume(t[1])
    k.take(k.inst(inp,x),"first")
    k.take(k.inst(inp,y),"second")
    def convert(l,r):
        return change_to(k.find(F(l,r)),lambda w:F(l,w),unique(k.find(A(l,r)),k.find(A(l,i))))
    pf=apply(k.inst(Inj(S(m),m,F),x,y,i),fork(convert(x,"first"),convert(y,"second")))
    declare("faithfulEncoding",fork(a,k.done(pf)),"shorter sourceB sourceC omitted destB destC")

def restrict_last():
    # An injection of m+1 positions into m values misses its last
    # value on the first m positions, including when m is zero.
    k=Block(con(defined(S(m),m,L),Inj(S(m),m,L)))
    k.keep(k.fact("selfLess",m))
    x,y,u="arg0 arg1 dropped".split()
    k.take(k.inst(defined(S(m),m,L),m),u)
    def smaller(a,x):
        a.keep(result(a.find(lt(x,m)),"ltWeaken",x,m))
    a=k.subproof()
    a.all(defined(m,m,L),x)
    smaller(a,x)
    total=a.done(a.inst(defined(S(m),m,L),x))
    a=k.subproof()
    p=a.all(Inj(m,m,L),"arg0 arg1 key")
    smaller(a,x)
    smaller(a,y)
    inj=a.done(a.inst(Inj(S(m),m,L),x,y,"key"))
    a=k.subproof()
    p=a.all(Miss(m,L,u),x)
    a.assume(p[1])
    smaller(a,x)
    eqn=apply(a.inst(Inj(S(m),m,L),x,m,u),a.find(con(L(x,u),L(m,u))))
    miss=a.done(result(fork(a.find(lt(x,m)),eqn),"contra",x,m,false))
    goal=ex("holeVal",Bad(m,B,C,"holeVal"))
    out=k.done(k.exists(goal,[u],join(total,inj,k.find(lt(u,m)),miss)))
    declare("restrictLast",out,"shorter sourceB sourceC")

def fall():
    array_theorem("compressRange","shorter sourceB sourceC omitted",S(m),m,F)
    k=Block(Bad(S(m),B,C,d))
    total=chain(k.find(k.ctx),use("smallerRange"))
    inj=chain(k.find(k.ctx),use("smallerInjective"))
    c0,b0="choiceC choiceB".split()
    k.take(chain(total,use("compressRange")),c0)
    h=k.take(ex("encodedB",trace(S(m),m,F,"encodedB",c0)),b0)
    once=k.infer(use("faithfulEncoding",m,B,C,d,b0,c0),inj,h)
    smaller=chain(once,use("restrictLast",m,b0,c0))
    goal=U("contractB contractC holeVal",Bad(m,"contractB","contractC","holeVal"))
    inner=k.take(smaller,"dropped")
    out=k.done(k.exists(goal,[b0,c0,"dropped"],inner))
    declare("smallerCounterexample",out,"shorter sourceB sourceC omitted",
        "Exchange the last possible value with an omitted one, then drop the last position.")

def build_fall():
    remap_total()
    remap_injective()
    faithful()
    restrict_last()
    fall()
if __name__=="__main__":
    numbers()
    arrays()
    build_fall()
    write("core")
