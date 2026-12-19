"""Build the abelian MM0 extension. See README.md for the proof boundary."""
from deduce import *
A=front.guard()
# front.guard is a left fold of six conjuncts.
reach=A[2]
assoc=A[1][2]
ident=A[1][1][2]
total=A[1][1][1][2]
T=cell
def R(x,i):
    return ranking(one,x,i)
def F(x,y):
    return T(x,one,y)
abel=G("x y h",imp(T("x","y","h"),T("y","x","h")))
D=con(A,abel)
def basics(k):
    k.keep(k.fact("zeroOne"))
    k.keep(k.infer(mk("ltTrans",z,one,n),lt(z,one),lt(one,n)))
    return k

def th(k,name,*xs):
    f=use(name)
    return k.inst(chain(k.find(endpoints(f)[0]),f),*xs)

def cancel():
    x,y,u,w="xx yy uu ww".split()
    goal=G("X Y U W",imp(con(T("X","Y","W"),T("X","U","W")),eq("Y","U")))
    k=basics(Block(A))
    q=k.all(goal,"xx yy uu ww")
    k.assume(q[1])
    i="ii"
    k.take(right(k.inst(ident,x)),i)
    def prod(a,prefix):
        s,t,r=(prefix+v for v in "str")
        k.take(k.inst(assoc,i,x,a),f"{s} {t} {r}")
        f=unique(k.find(T(i,x,s)),k.find(T(i,x,z)))
        g=unique(k.find(T(x,a,t)),k.find(T(x,a,w)))
        h=change_to(k.find(T(s,a,r)),lambda m:T(m,a,r),f)
        ha=unique(h,left(left(k.inst(ident,a))))
        entry=change_to(k.find(T(i,t,r)),lambda m:T(i,m,r),g)
        return change_to(entry,lambda m:T(i,w,m),ha)
    e=prod(y,"pp")
    f=prod(u,"q")
    record("leftCancel",k,goal,unique(k.lift(e),f),"Left cancellation with the literal input cells.")

def raw_step(k,a,h,prefix):
    """Open an actual guard row, then cancel g in g*d=a*g=g*a."""
    x,d,g,y,r,s=(prefix+v for v in "xdgyrs")
    row=apply(k.inst(reach,a),k.find(lt(z,a)))
    f=apply(k.inst(right(row),h),k.find(lt(z,h)))
    k.take(f," ".join([x,d,g,y,r,s]))
    ga=apply(k.inst(abel,a,g,y),k.find(T(a,g,y)))
    same=apply(th(k,"leftCancel",g,d,a,y),fork(k.find(T(g,d,y)),ga))
    k.keep(change_to(k.find(T(x,d,h)),lambda m:T(x,m,h),same))
    return x,r,s

def pred():
    x,r,s,h="X I J H".split()
    goal=G("H",imp(lt(z,h),E("X I J",all_of(F(x,h),R(h,r),R(x,s),lt(s,r)))))
    k=basics(Block(D))
    q=k.all(goal,"hp")
    k.assume(q[1])
    a,t,u=raw_step(k,one,"hp","d")
    k0=k.find(all_of(F(a,"hp"),R("hp",t),R(a,u),lt(u,t)))
    record("predecessor",k,goal,k.exists(q[-1],[a,t,u],k0),
           "For the first nonzero row, the predecessor edge is right multiplication by label one.")

def base(k):
    return left(apply(k.inst(reach,one),k.find(lt(z,one))))

def down(k,h,i,p):
    x,r,s=[p+v for v in "xrs"]
    k.take(apply(th(k,"predecessor",h),k.find(lt(z,h)))," ".join((x,r,s)))
    same=unique(k.find(R(h,r)),k.find(R(h,i)))
    k.keep(change_to(k.find(lt(s,r)),lambda m:lt(s,m),same))
    return x,s

def total_ranks():
    h="hp"
    goal=G("H",E("I",R("H","I")))
    k=basics(Block(D))
    q=k.all(goal,h)
    def zero(a):
        f=change_to(base(a),lambda m:R(m,z),sym(a.find(eq(h,z))))
        return a.exists(q,[z],f)
    def pos(a):
        a.take(apply(th(a,"predecessor",h),a.find(lt(z,h))),"ax ar ast")
        return a.exists(q,["ar"],a.find(R(h,"ar")))
    record("ranksTotal",k,goal,k.cases(k.fact("zeroCases",h),zero,pos))

def lo(k,x,y,t):
    return k.infer(mk("ltTrans",x,y,t),lt(x,y),lt(y,t))
def ll(k,x,y,t):
    return k.infer(mk("leLt",x,y,t),le(x,y),lt(y,t))
def lelt(k,x,y,t):
    return k.infer(mk("ltLe",x,y,t),lt(x,y),le(y,t))
def les(k,x,y,t):
    return k.infer(mk("leChain",x,y,t),le(x,y),le(y,t))
def absurd(k,x,y,q):
    return k.infer(mk("asym",x,y,q),lt(x,y),le(y,x))
def upto(k,x,y):
    return k.keep(result(k.find(lt(x,y)),"ltWeaken",x,y))
def succle(k,x,y):
    return k.keep(result(k.find(lt(x,y)),"nextLe",x,y))

def zero_rank():
    h,r="hp rp".split()
    goal=G("H I",imp(con(R("H","I"),eq("I",z)),eq("H",z)))
    k=basics(Block(D))
    q=k.all(goal,"hp rp")
    k.assume(q[1])
    def pos(a):
        _,s=down(a,h,r,"d")
        less=change_to(a.find(lt(s,r)),lambda m:lt(s,m),a.find(eq(r,z)))
        return result(less,"noneLt",s,q[-1])
    record("rankZero",k,goal,k.cases(k.fact("zeroCases",h),lambda a:a.find(q[-1]),pos))

def first_facts():
    pred()
    total_ranks()
    zero_rank()

def edge(j,x,y,s,t):
    return all_of(F(x,y),R(x,s),R(y,t),lt(s,j),le(j,t))
def cut(j):
    return G("X Y I J V W K L",imp(con(edge(j,"X","Y","I","J"),edge(j,"V","W","K","L")),eq("X","V")))

def induct(P,initial,up,m):
    i,j="index","stage"
    p=P(i)
    start=closed(initial,change(i,z,p,"toAt"))
    step=chain(change(i,j,p,"fromAt"),up,change(i,S(j),p,"toAt"))
    ok=mk("sigmaZero",p,bounded(p))
    all_i=mk("induct",i,j,p,ok,start,step)
    return closed(all_i,change(i,m,p,"spec"))

def crossing():
    j="stage"
    vs="xx yy ii jj vv ww kk ll"
    X,Y,I,J,V,W,K,L=vs.split()
    P=lambda i:imp(D,cut(i))
    h=Block(D)
    goal=h.all(cut(z),vs)
    h.assume(goal[1])
    initial=h.done(result(h.find(lt(I,z)),"noneLt",I,goal[-1]))
    k=basics(Block(con(P(j),D)))
    g=k.all(cut(S(j)),vs)
    k.assume(g[1])
    def zero(a):
        def show(x,s):
            h=change_to(a.find(le(s,j)),lambda m:le(s,m),a.find(eq(j,z)))
            def none(d):
                return result(d.find(lt(s,z)),"noneLt",s,eq(x,z))
            def yes(d):
                return apply(th(d,"rankZero",x,s),d.find(con(R(x,s),eq(s,z))))
            return a.cases(result(h,"leCases",s,z),none,yes)
        return trans(show(X,I),sym(show(V,K)))
    def positive(a):
        def lower(h,x,y,s,t,prefix,fn):
            def old(e):
                e.keep(e.fact("leSame",j))
                e.keep(result(lelt(e,j,S(j),t),"ltWeaken",j,t))
                return fn(e,(x,y,s,t),False)
            def new(e):
                e.keep(change_to(e.find(R(x,s)),lambda m:R(x,m),e.find(eq(s,j))))
                e.keep(change_to(e.find(lt(s,n)),lambda m:lt(m,n),e.find(eq(s,j))))
                def bad(d):
                    r=unique(d.find(R(x,j)),change_to(base(d),lambda m:R(m,z),sym(d.find(eq(x,z)))))
                    return result(fork(d.find(lt(z,j)),sym(r)),"contra",z,j,g[-1])
                def usepred(d):
                    v,i=down(d,x,j,prefix)
                    d.keep(d.fact("leSame",j))
                    return fn(d,(v,x,i,j),True)
                return e.cases(e.fact("zeroCases",x),bad,usepred)
            return h.cases(result(h.find(le(s,j)),"leCases",s,j),old,new)
        def both(d,first,f,second,s):
            hyp=apply(d.find(P(j)),d.find(D))
            ih=apply(d.inst(hyp,*first,*second),d.find(con(edge(j,*first),edge(j,*second))))
            if not f and not s: return ih
            _,u,_,r=first
            v,w,_,t=second
            same=unique(change_to(d.find(F(first[0],u)),lambda m:F(m,u),ih),d.find(F(v,w)))
            if f and s: return same
            e=unique(change_to(d.find(R(u,r)),lambda m:R(m,r),same),d.find(R(w,t)))
            if f:
                d.keep(sym(e))
                higher=lelt(d,j,S(j),t)
                return result(fork(higher,e),"contra",j,t,g[-1])
            higher=lelt(d,j,S(j),r)
            return result(fork(higher,sym(e)),"contra",j,r,g[-1])
        return lower(a,X,Y,I,J,"a",lambda d,e,f:
                     lower(d,V,W,K,L,"bq",lambda m,t,s:both(m,e,f,t,s)))
    main=k.cases(k.fact("zeroCases",j),zero,positive)
    up=introduce(k.done(main))
    result0=induct(P,initial,up,"cutpoint")
    declare("crossing",result0,"n b c cutpoint",
            "At most one translation edge crosses a given rank threshold from below.")

def cross(k,j,e1,e2):
    f=use("crossing",n,"b","c",j)
    both=k.inst(chain(k.find(D),f),*e1,*e2)
    return apply(both,k.find(con(edge(j,*e1),edge(j,*e2))))

def injective(H):
    return G("X Y I",imp(con(H("X","I"),H("Y","I")),eq("X","Y")))
def complete(H):
    return G("H",E("I",H("H","I")))
def onto(H):
    return G("I",E("H",H("H","I")))

def iszero(k,x,i):
    return apply(th(k,"rankZero",x,i),k.find(con(R(x,i),eq(i,z))))

def pos_label(k,x,i,q,fn):
    def fail(d):
        g=unique(change_to(d.find(R(x,i)),lambda m:R(m,i),d.find(eq(x,z))),base(d))
        return result(fork(d.find(lt(z,i)),sym(g)),"contra",z,i,q)
    return k.cases(k.fact("zeroCases",x),fail,fn)

def rank_inj():
    k=basics(Block(D))
    x,y,i="xx yy ii".split()
    goal=injective(R)
    q=k.all(goal,"xx yy ii")
    k.assume(q[1])
    def zero(a):
        return trans(iszero(a,x,i),sym(iszero(a,y,i)))
    def positive(e):
        p,s=down(e,x,i,"a")
        r,t=down(e,y,i,"bq")
        e.keep(e.fact("leSame",i))
        same=cross(e,i,(p,x,s,i),(r,y,t,i))
        return unique(change_to(e.find(F(p,x)),lambda m:F(m,x),same),e.find(F(r,y)))
    pf=k.cases(k.fact("zeroCases",i),zero,
          lambda a:pos_label(a,x,i,q[-1],lambda d:pos_label(d,y,i,q[-1],positive)))
    record("rankInjective",k,goal,pf,"Two labels at the same first-row rank must coincide.")

def window(o,p):
    return lambda x,i:read("b",modulus(add(o,add(p,x)),"c"),i)

def dense():
    f=use("betaPigeonhole",n,"b","c",mul(n,n),mul(n,one))
    pf=chain(fork(use("ranksTotal"),use("rankInjective")),f)
    declare("rankOnto",pf,note="Every number below n occurs as a first-row rank.")

def rank_bijection():
    rank_inj()
    dense()

def rankEq(k,x,y,i):
    return apply(th(k,"rankInjective",x,y,i),k.find(con(R(x,i),R(y,i))))

def edgeRanks(x,y,i,j):
    return all_of(F(x,y),R(x,i),R(y,j))

def no_skip():
    X,Y,I,J="X Y I J".split()
    x,y,i,j="xx yy ii jj".split()
    k=basics(Block(D))
    goal=G("X Y I J",imp(all_of(edgeRanks(X,Y,I,J),lt(I,J)),eq(S(I),J)))
    q=k.all(goal,"xx yy ii jj")
    k.assume(q[1])
    def skip(a):
        a.keep(lo(a,S(i),j,n))
        a.keep(a.fact("positiveNext",i))
        h="hh"
        a.take(th(a,"rankOnto",S(i)),h)
        def positive(d):
            v,r=down(d,h,S(i),"ax")
            d.keep(d.fact("selfLess",i))
            d.keep(d.fact("leSame",S(i)))
            upto(d,S(i),j)
            same=cross(d,S(i),(x,y,i,j),(v,h,r,S(i)))
            eqy=unique(change_to(d.find(F(x,y)),lambda m:F(m,y),same),d.find(F(v,h)))
            eqj=unique(change_to(d.find(R(y,j)),lambda m:R(m,j),eqy),d.find(R(h,S(i))))
            return sym(eqj)
        return pos_label(a,h,S(i),q[-1],positive)
    pf=k.cases(result(k.find(lt(i,j)),"succCases",i,j),lambda a:a.find(q[-1]),skip)
    record("noSkippedRank",k,goal,pf,"An increasing edge cannot skip an intervening rank.")

def rise():
    X,Y,I,J="X Y I J".split()
    x,y,i,j="xx yy ii jj".split()
    k=basics(Block(D))
    goal=G("X Y I J",imp(all_of(edgeRanks(X,Y,I,J),lt(z,Y)),eq(S(I),J)))
    q=k.all(goal,"xx yy ii jj")
    k.assume(q[1])
    v,t=down(k,y,j,"a")
    def flip(l):
        return apply(k.inst(abel,l,one,y),k.find(F(l,y)))
    same=apply(th(k,"leftCancel",one,v,x,y),fork(flip(v),flip(x)))
    rank=unique(change_to(k.find(R(v,t)),lambda m:R(m,t),same),k.find(R(x,i)))
    smaller=change_to(k.find(lt(t,j)),lambda m:lt(m,j),rank)
    f=apply(th(k,"noSkippedRank",x,y,i,j),fork(k.find(edgeRanks(x,y,i,j)),smaller))
    record("positiveRise",k,goal,f)

def nextMod(i,j):
    return dis(eq(S(i),j),con(eq(S(i),n),eq(j,z)))

def cyclic_edge():
    X,Y,I,J="X Y I J".split()
    x,y,i,j="xx yy ii jj".split()
    k=basics(Block(D))
    goal=G("X Y I J",imp(edgeRanks(X,Y,I,J),nextMod(I,J)))
    q=k.all(goal,"xx yy ii jj")
    k.assume(q[1])
    def positive(a):
        f=apply(th(a,"positiveRise",x,y,i,j),a.find(con(edgeRanks(x,y,i,j),lt(z,y))))
        return result(f,"orLeft",*q[-1][1:])
    def zero(a):
        def final(d):
            f=unique(change_to(d.find(R(y,j)),lambda m:R(m,j),d.find(eq(y,z))),base(d))
            return result(fork(d.find(eq(S(i),n)),f),"orRight",*q[-1][1:])
        def early(d):
            t=S(i)
            d.keep(d.fact("positiveNext",i))
            h="hh"
            d.take(th(d,"rankOnto",t),h)
            def pos(e):
                v,s=down(e,h,t,"ax")
                step=apply(th(e,"noSkippedRank",v,h,s,t),e.find(con(edgeRanks(v,h,s,t),lt(s,t))))
                si=result(step,"inj",s,i)
                e.keep(change_to(e.find(R(v,s)),lambda m:R(v,m),si))
                vx=rankEq(e,v,x,i)
                hy=unique(change_to(e.find(F(v,h)),lambda m:F(m,h),vx),e.find(F(x,y)))
                h0=trans(hy,e.find(eq(y,z)))
                return result(fork(e.find(lt(z,h)),sym(h0)),"contra",z,h,q[-1])
            return pos_label(d,h,t,q[-1],pos)
        return a.cases(result(a.find(lt(i,n)),"succCases",i,n),final,early)
    pf=k.cases(k.fact("zeroCases",y),zero,positive)
    record("cyclicStep",k,goal,pf,"Translation by label one increases the rank modulo n.")

def edge_lemmas():
    no_skip()
    rise()
    cyclic_edge()

def Sum(i,j,t):
    return dis(eq(add(i,j),t),eq(add(i,j),add(n,t)))

def sumStep():
    x,y,s,t,r="xx yy ss tt rr".split()
    g=Sum(x,S(y),t)
    k=Block(all_of(lt(x,n),lt(S(y),n),Sum(x,y,s),nextMod(s,t)))
    def case(a,wrap1,wrap2):
        w=add(n,s) if wrap1 else s
        e=a.find(eq(add(x,y),w))
        h=change_to(a.fact("addSucc",x,y),lambda m:eq(add(x,S(y)),S(m)),e)
        if wrap1:
            h=trans(h,sym(a.fact("addSucc",n,s)))
        u=n if wrap2 else t
        h=change_to(h,lambda m:eq(add(x,S(y)),add(n,m) if wrap1 else m),a.find(eq(S(s),u)))
        if wrap1 and wrap2:
            v=result(a.find(lt(S(y),n)),"addLt",S(y),n,x)
            w0=result(a.find(lt(x,n)),"addLt",x,n,n)
            v0=change_to(v,lambda m:lt(add(x,S(y)),m),a.fact("plusComm",x,n))
            less=result(fork(v0,w0),"ltTrans",add(x,S(y)),add(n,x),add(n,n))
            return result(fork(less,h),"contra",add(x,S(y)),add(n,n),g)
        if wrap2:
            h=trans(h,sym(a.fact("addZero",n)))
            h=change_to(h,lambda m:eq(add(x,S(y)),add(n,m)),sym(a.find(eq(t,z))))
        return result(h,"orRight" if wrap1 or wrap2 else "orLeft",*g[1:])
    def split(a,u):
        return a.cases(a.find(nextMod(s,t)),lambda d:case(d,u,False),lambda d:case(d,u,True))
    f=k.cases(k.find(Sum(x,y,s)),lambda a:split(a,False),lambda a:split(a,True))
    declare("sumStep",f,"n xx yy ss tt")

def homData(H,x,y,h,i,j,r):
    return all_of(T(x,y,h),H(x,i),H(y,j),H(h,r))

def Hom(H,limit=None):
    a=homData(H,"X","Y","H","I","J","L")
    if limit is not None: a=con(a,lt("J",limit))
    return G("X Y H I J L",imp(a,Sum("I","J","L")))

def prod_edge(k,x,v,y,h,u):
    # (x*v)*1 = x*(v*1), with all three supplied products identified.
    aa,bb,cc="pa pb pc".split()
    k.take(k.inst(assoc,x,v,one),"pa pb pc")
    e=unique(k.find(T(x,v,aa)),k.find(T(x,v,u)))
    f=unique(k.find(F(v,bb)),k.find(F(v,y)))
    g=change_to(k.find(T(x,bb,cc)),lambda m:T(x,m,cc),f)
    r=unique(g,k.find(T(x,y,h)))
    l=change_to(k.find(F(aa,cc)),lambda m:F(m,cc),e)
    return k.keep(change_to(l,lambda m:F(u,m),r))

def homomorphism():
    vs="xx yy hh ii jj rr"
    x,y,h,i,j,r=vs.split()
    a="stage"
    P=lambda m:imp(D,Hom(R,m))
    d=Block(D)
    q=d.all(Hom(R,z),vs)
    d.assume(q[1])
    initial=d.done(result(d.find(lt(j,z)),"noneLt",j,q[-1]))
    k=basics(Block(con(P(a),D)))
    q=k.all(Hom(R,S(a)),vs)
    k.assume(q[1])
    def zero(g):
        ez=g.find(eq(y,z))
        j0=unique(change_to(g.find(R(y,j)),lambda m:R(m,j),ez),base(g))
        hx=unique(change_to(g.find(T(x,y,h)),lambda m:T(x,m,h),ez),right(left(g.inst(ident,x))))
        ir=unique(g.find(R(x,i)),change_to(g.find(R(h,r)),lambda m:R(m,r),hx))
        f=change_to(g.fact("addZero",i),lambda m:eq(add(i,m),i),sym(j0))
        return result(trans(f,ir),"orLeft",*q[-1][1:])
    def positive(g):
        v,t=down(g,y,j,"d")
        u,s="uu","ss"
        g.take(g.inst(total,x,v),u)
        prod_edge(g,x,v,y,h,u)
        g.take(th(g,"ranksTotal",u),s)
        g.keep(lelt(g,t,j,a))
        ih=g.inst(apply(g.find(P(a)),g.find(D)),x,v,u,i,t,s)
        old=apply(ih,g.find(con(homData(R,x,v,u,i,t,s),lt(t,a))))
        advance=apply(th(g,"cyclicStep",u,h,s,r),g.find(edgeRanks(u,h,s,r)))
        tj=apply(th(g,"noSkippedRank",v,y,t,j),g.find(con(edgeRanks(v,y,t,j),lt(t,j))))
        less=change_to(g.find(lt(j,n)),lambda m:lt(m,n),sym(tj))
        now=g.infer(use("sumStep",n,i,t,s,r),lt(i,n),less,old,advance)
        return change_to(now,lambda m:Sum(i,m,r),tj)
    st=k.cases(k.fact("zeroCases",y),zero,positive)
    up=introduce(k.done(st))
    last=induct(P,initial,up,n)
    m=Block(D)
    g=m.all(Hom(R),vs)
    m.assume(g[1])
    pf=apply(m.inst(chain(m.find(D),last),x,y,h,i,j,r),m.find(con(g[1],lt(j,n))))
    record("rankProduct",m,Hom(R),pf,"The supplied first rank row turns all products into sums modulo n.")

def product_laws():
    sumStep()
    homomorphism()

def Div(d,t):
    return be(S(t),"factor",eq(mul("factor",d),t))
def prime():
    return con(lt(one,n),G("divisor",imp(con(lt(one,"divisor"),Div("divisor",n)),lt(z,z))))
def semiring():
    x,y,d="xyd"
    ax("mulZeroLeft",nat("d"),[],eq(mul(z,d),z))
    ax("mulOneLeft",nat("d"),[],eq(mul(one,d),d))
    ax("distribute",nat("x y d"),[],eq(mul(add(x,y),d),add(mul(x,d),mul(y,d))))
    ax("mulStrict",nat("x y d"),[],imp(con(lt(x,y),lt(z,d)),lt(mul(x,d),mul(y,d))))
    ax("mulLower",nat("x d"),[],imp(lt(z,d),le(x,mul(x,d))))
    ax("diffExists",nat("x y")+" qdiff:!num",[],imp(le(x,y),
       be(S(y),"qdiff",eq(add(x,"qdiff"),y))))
def make_div(k,a,d,t,f):
    small=result(k.find(lt(z,d)),"mulLower",a,d)
    k.keep(change_to(small,lambda m:le(a,m),f))
    return k.exists(Div(d,t),[a],f)

def diff():
    a,c,d,t="aa cc dd tt".split()
    k=Block(con(lt(z,d),eq(mul(a,d),add(mul(c,d),t))))
    q=Div(d,t)
    def bad(h):
        f=h.infer(mk("mulStrict",a,c,d),lt(a,c),lt(z,d))
        e=change_to(f,lambda m:lt(m,mul(c,d)),h.find(eq(mul(a,d),add(mul(c,d),t))))
        return result(fork(e,h.fact("plusLe",mul(c,d),t)),"asym",add(mul(c,d),t),mul(c,d),q)
    def good(h):
        w="diff"
        h.take(result(h.find(le(c,a)),"diffExists",c,a,"qdiff"),w)
        u,v,s=mul(w,d),t,mul(c,d)
        r=change_to(h.find(eq(mul(a,d),add(s,t))),lambda m:eq(mul(m,d),add(s,t)),sym(h.find(eq(add(c,w),a))))
        r=trans(sym(h.fact("distribute",c,w,d)),r)
        e=follow(h.fact("plusComm",u,s),r,h.fact("plusComm",s,v))
        lemma=imp(eq(add(u,"idc"),add(v,"idc")),eq(u,v))
        cancel=closed(mk("cancelRight","idc","jdc",u,v),change("idc",s,lemma,"spec"))
        return make_div(h,w,d,t,chain(e,cancel))
    f=k.cases(k.fact("leSplit",a,c),bad,good)
    declare("divDifference",f,"aa cc dd tt")

def divsum():
    i,j,d,t="ii jj dd tt".split()
    k=Block(all_of(lt(z,d),Div(d,n),Div(d,i),Div(d,j),Sum(i,j,t)))
    a,bq,c="ac bc cc".split()
    for v,m in [(a,i),(bq,j),(c,n)]: k.take(Div(d,m),v)
    def calc(h):
        r=h.fact("distribute",a,bq,d)
        r=change_to(r,lambda m:eq(mul(add(a,bq),d),add(m,mul(bq,d))),h.find(eq(mul(a,d),i)))
        return change_to(r,lambda m:eq(mul(add(a,bq),d),add(i,m)),h.find(eq(mul(bq,d),j)))
    def small(h):
        e=trans(calc(h),h.find(eq(add(i,j),t)))
        return make_div(h,add(a,bq),d,t,e)
    def large(h):
        e=trans(calc(h),h.find(eq(add(i,j),add(n,t))))
        r=change_to(e,lambda m:eq(mul(add(a,bq),d),add(m,t)),sym(h.find(eq(mul(c,d),n))))
        return h.infer(use("divDifference",add(a,bq),c,d,t),lt(z,d),r)
    proof=k.done(k.cases(k.find(Sum(i,j,t)),small,large))
    declare("divSum",proof,"n dd ii jj tt")

def divone():
    d,q="dd","coef"
    k=Block(con(lt(one,d),Div(d,one)))
    k.take(Div(d,one),q)
    def zero(a):
        h=change_to(a.find(eq(mul(q,d),one)),lambda m:eq(mul(m,d),one),a.find(eq(q,z)))
        e=trans(sym(a.fact("mulZeroLeft",d)),h)
        return result(fork(a.fact("zeroOne"),e),"contra",z,one,lt(z,z))
    def positive(a):
        ge=succle(a,z,q)
        e=result(ge,"timesLe",one,q,d)
        e=change_to(e,lambda m:le(m,mul(q,d)),a.fact("mulOneLeft",d))
        e=change_to(e,lambda m:le(d,m),a.find(eq(mul(q,d),one)))
        return result(fork(a.find(lt(one,d)),e),"asym",one,d,lt(z,z))
    pf=k.done(k.cases(k.fact("zeroCases",q),zero,positive))
    declare("noProperDivisorOne",pf,"dd")

def divisibility():
    diff()
    divsum()
    divone()

def div_row():
    vs="aa hh ii jj dd"
    a,h,i,j,d=vs.split()
    m="stage"
    def claim(v):
        A,H,I,J,B="A H I J B".split()
        args=all_of(lt(z,A),lt(z,B),Div(B,n),R(A,B),R(H,I),ranking(A,H,J),lt(J,v))
        return G("A H I J B",imp(args,Div(B,I)))
    P=lambda u:imp(D,claim(u))
    g=Block(D)
    q=g.all(claim(z),vs)
    g.assume(q[1])
    initial=g.done(result(g.find(lt(j,z)),"noneLt",j,q[-1]))
    k=basics(Block(con(P(m),D)))
    q=k.all(claim(S(m)),vs)
    k.assume(q[1])
    def zero(e):
        i0=unique(change_to(e.find(R(h,i)),lambda r:R(r,i),e.find(eq(h,z))),base(e))
        f=trans(e.fact("mulZeroLeft",d),sym(i0))
        return make_div(e,z,d,i,f)
    def positive(e):
        x,r,s=raw_step(e,a,h,"pqa")
        t="tt"
        e.take(th(e,"ranksTotal",x),t)
        rj=unique(e.find(ranking(a,h,r)),e.find(ranking(a,h,j)))
        e.keep(change_to(e.find(lt(s,r)),lambda w:lt(s,w),rj))
        e.keep(lelt(e,s,j,m))
        ih=e.inst(apply(e.find(P(m)),e.find(D)),a,x,t,s,d)
        dt=apply(ih,e.find(val(ih)[1]))
        dd=make_div(e,one,d,d,e.fact("mulOneLeft",d))
        rule=th(e,"rankProduct",x,a,h,t,d,i)
        sm=apply(rule,e.find(val(rule)[1]))
        return e.infer(use("divSum",n,d,t,d,i),lt(z,d),Div(d,n),dt,dd,sm)
    up=introduce(k.done(k.cases(k.fact("zeroCases",h),zero,positive)))
    last=induct(P,initial,up,n)
    declare("divisorRow",last,note="Divisibility of the chosen first-row rank propagates down a different guard row.")

def prime_order():
    k=basics(Block(D))
    d,a,h,i="dd aa hh ii".split()
    g=k.all(prime()[2],d)
    k.assume(g[1])
    k.keep(lo(k,z,one,d))
    k.take(th(k,"rankOnto",d),a)
    k.take(th(k,"rankOnto",one),h)
    def label(d0):
        def target(e):
            r=apply(e.inst(reach,a),e.find(lt(z,a)))
            sub=apply(e.inst(right(r),h),e.find(lt(z,h)))
            e.take(sub,"predx ddx ggx prodx rankx predRank")
            w=th(e,"divisorRow",a,h,one,"rankx",d)
            div=apply(w,e.find(val(w)[1]))
            return e.infer(use("noProperDivisorOne",d),lt(one,d),div)
        return pos_label(d0,h,one,g[-1],target)
    all_d=k.done(pos_label(k,a,d,g[-1],label))
    pf=fork(get(D,lt(one,n)),all_d)
    declare("primeOrder",pf,note="n is greater than one and has no divisor strictly between one and n.")

def primality():
    div_row()
    prime_order()

def listed(B,C):
    return lambda x,i:read(B,modulus(x,C),i)
def Same(H,L):
    h=H("X","I")
    t=L("X","I")
    return G("X I",con(imp(h,t),imp(t,h)))
def Recoded(H,B,C):
    return con(lt(z,C),Same(H,listed(B,C)))
def vector(B,C):
    L=listed(B,C)
    return all_of(lt(z,C),complete(L),injective(L),onto(L),Hom(L))
def square_bound():
    x="xx"
    h=Block(eq(z,z))
    def zero(k):
        return change_to(k.fact("leZero",mul(x,x)),lambda t:le(t,mul(x,x)),sym(k.find(eq(x,z))))
    def positive(k):
        return result(k.find(lt(z,x)),"mulLower",x,x)
    f=h.cases(h.fact("zeroCases",x),zero,positive)
    declare("squareBound",closed(mk("reflexive",z),f),x)

def transport():
    B,C="newB newC".split()
    L=listed(B,C)
    ctx=con(D,Recoded(R,B,C))
    k=Block(ctx)
    rel=Same(R,L)
    def out(a,x,i):
        return apply(left(a.inst(rel,x,i)),a.find(R(x,i)))
    def back(a,x,i):
        return apply(right(a.inst(rel,x,i)),a.find(L(x,i)))
    def total1():
        a=k.subproof()
        q=a.all(complete(L),"xx")
        a.take(th(a,"ranksTotal","xx"),"ii")
        return a.done(a.exists(q,["ii"],out(a,"xx","ii")))
    def onto1():
        a=k.subproof()
        q=a.all(onto(L),"ii")
        a.take(th(a,"rankOnto","ii"),"xx")
        return a.done(a.exists(q,["xx"],out(a,"xx","ii")))
    def inj1():
        a=k.subproof()
        q=a.all(injective(L),"xx yy ii")
        a.assume(q[1])
        pf=apply(th(a,"rankInjective","xx","yy","ii"),fork(back(a,"xx","ii"),back(a,"yy","ii")))
        return a.done(pf)
    def hom1():
        a=k.subproof()
        vs="xx yy hh ii jj rr"
        q=a.all(Hom(L),vs)
        a.assume(q[1])
        pf=apply(th(a,"rankProduct",*vs.split()),join(a.find(T("xx","yy","hh")),
                     back(a,"xx","ii"),back(a,"yy","jj"),back(a,"hh","rr")))
        return a.done(pf)
    pf=join(k.find(lt(z,C)),total1(),inj1(),onto1(),hom1())
    assert val(pf)==vector(B,C)
    declare("transportVector",pf,"n b c newB newC")

def encoded():
    k=Block(D)
    f=use("betaWindow",n,"b","c",mul(n,n),mul(n,one))
    B,C="newB newC".split()
    k.take(chain(use("ranksTotal"),f),"newB newC")
    v=k.infer(use("transportVector",n,"b","c",B,C),D,Recoded(R,B,C))
    goal=U("vecB vecC",vector("vecB","vecC"))
    record("cyclicVector",k,goal,k.exists(goal,[B,C],v))

def pair(x,y):
    return add(mul(add(x,y),add(x,y)),x)
def triple(x,y,t):
    return pair(x,pair(y,t))
def packed(B,C):
    return triple(z,n,triple(n,B,C))
def lePair():
    x,y="xx","yy"
    ct=eq(z,z)
    a=Block(ct)
    s=add(x,y)
    m=mul(s,s)
    a.keep(weaken(a.ctx,use("squareBound",s)))
    a.keep(a.fact("plusLe",m,x))
    a.keep(les(a,s,m,add(m,x)))
    a.keep(a.fact("plusLe",x,y))
    a.keep(change_to(a.fact("plusLe",y,x),lambda t:le(y,t),a.fact("plusComm",y,x)))
    f=fork(les(a,x,s,pair(x,y)),les(a,y,s,pair(x,y)))
    declare("pairBounds",closed(mk("reflexive",z),f),"xx yy")
def bounded_answer(w):
    B,C="vecB vecC".split()
    return be(S(w),B,be(S(w),C,all_of(eq(w,packed(B,C)),total,ident,assoc,prime(),vector(B,C))))

def tag0():
    B,C="newB newC".split()
    w=packed(B,C)
    k=Block(D)
    k.take(th(k,"cyclicVector"),"newB newC")
    term=pair(B,C)
    both=weaken(k.ctx,use("pairBounds",B,C))
    k.keep(left(both))
    k.keep(right(both))
    for x in [n,n,z]:
        k.keep(right(weaken(k.ctx,use("pairBounds",x,term))))
        for v in (B,C): k.keep(les(k,v,term,pair(x,term)))
        term=pair(x,term)
    assert term==w
    data=join(k.fact("reflexive",w),k.find(total),k.find(ident),k.find(assoc),th(k,"primeOrder"),k.find(vector(B,C)))
    goal=ex("answer",bounded_answer("answer"))
    proof=k.exists(goal,[w,B,C],data)
    record("abelianTagZero",k,goal,proof,
       "Literal In and commutativity imply a packed f=0 answer. B and C are bounded by the answer.")
    f=use("abelianTagZero")
    assert f.conclusion==pr(imp(D,goal))
    declare("tagZeroBounded",bounded(bounded_answer("answer")),"n b c answer",
            "Syntactic boundedness of the tag-zero test after the answer has been supplied.")

def package():
    square_bound()
    transport()
    encoded()
    lePair()
    tag0()

def build():
    from density import numerical_proofs
    numerical_proofs()
    cancel()
    first_facts()
    crossing()
    rank_bijection()
    edge_lemmas()
    product_laws()
    divisibility()
    primality()
    package()
if __name__=="__main__":
    from link import build as linked_build
    linked_build()
    write("abelian")
