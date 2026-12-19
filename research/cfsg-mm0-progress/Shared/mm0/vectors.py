"""Encode a finite relation using the verified numerical append lemma."""
from crt import *
from cyclic_proof import window, listed, Same, Recoded, complete

def residue_at(b0,t,v,i): return read(b0,modulus(t,v),i)

def do_append():
    w,b0,u,v,t,r="w0 b0 u0 v0 t0 r0".split()
    m=S(t)
    k=Block(unit(w,m,u,v))
    x=add(r,mul(b0,t))
    change=mul(u,x)
    b1=add(b0,mul(w,change))
    q=add(b0,mul(v,x))
    f=ri(k,b1,add(b0,mul(mul(w,u),x)))
    f=change_to(f,lambda l:eq(b1,add(b0,mul(l,x))),k.find(k.ctx))
    f=trans(f,ri(k,val(f)[2],add(mul(q,m),r)))
    declare("newResidue",f,"w0 b0 u0 v0 t0 r0")

def preserve():
    b0,y,c,w,x,t="b0 y0 stride w0 x0 t0".split()
    m=modulus(x,c)
    b1=add(b0,mul(w,t))
    k=Block(con(Div(m,w),read(b0,m,y)))
    d,e="oldDiv","oldQ"
    k.take(Div(m,w),d)
    k.take(read(b0,m,y)[2],e)
    q=add(e,mul(d,t))
    f=change_to(k.fact("reflexive",b1),lambda l:eq(b1,add(l,mul(w,t))),k.find(eq(b0,add(mul(e,m),y))))
    f=change_to(f,lambda l:eq(b1,add(add(mul(e,m),y),mul(l,t))),sym(k.find(eq(mul(d,m),w))))
    f=trans(f,ri(k,val(f)[2],add(mul(q,m),y)))
    declare("sameResidue",k.done(read_cert(k,b1,m,y,q,f)),"b0 y0 stride w0 x0 t0")

def copy_before(i,cap,c,b0,new):
    x,y="oldSlot","oldValue"
    return ba(i,x,ba(cap,y,imp(residue_at(b0,x,c,y),residue_at(new,x,c,y))))

def append_lemma():
    i,b0,c,r,cap="atI array seed entry cap".split()
    w,u,v="pw pu pv".split()
    k=Block(all_of(common(i,c),lt(r,c)))
    k.take(chain(k.find(common(i,c)),use("prefixWeight",i,c)),"pw pu pv")
    t=mul(S(i),c)
    m=S(t)
    x=add(r,mul(b0,t))
    addend=mul(u,x)
    new=add(b0,mul(w,addend))
    q=add(b0,mul(v,x))
    k.keep(k.fact("positiveNext",i))
    gt=result(k.find(lt(z,S(i))),"mulLower",c,S(i))
    k.keep(change_to(gt,lambda l:le(c,l),k.fact("mulComm",c,S(i))))
    k.keep(lelt(k,r,c,t))
    upto(k,r,t)
    e=chain(k.find(unit(w,m,u,v)),use("newResidue",w,b0,u,v,t,r))
    now=read_cert(k,new,m,r,q,e)
    h=k.subproof()
    a,d="jj","vv"
    g=h.all(copy_before(i,cap,c,b0,new),"jj vv")
    h.assume(g[1])
    old=h.infer(use("sameResidue",b0,d,c,w,a,addend),h.inst(mults(i,c,w),a),g[1])
    body=con(read("outB",m,r),copy_before(i,cap,c,b0,"outB"))
    pf=k.done(k.exists(ex("outB",body),[new],fork(now,h.done(old))))
    declare("appendResidue",pf,"atI array seed entry cap",
            "With a fixed common step, write a residue and preserve every earlier read below the cap.")

def restrict_common():
    j,i,c="short","long","seed"
    k=Block(con(common(i,c),le(j,i)))
    x="dd"
    p=k.all(common(j,c),x)
    k.keep(les(k,x,j,i))
    f=k.inst(common(i,c),x)
    declare("commonPrefix",k.done(f),"short long seed")

def defined(n0,cap,H):
    return ba(n0,"arg",be(cap,"value",H("arg","value")))

def trace(n0,cap,H,b0,c):
    return defined(n0,cap,lambda x,y:con(H(x,y),residue_at(b0,x,c,y)))

def array_theorem(name,params,length,cap,H):
    """Generate a theorem with actual syntax H. No relation or array axiom."""
    c="stride"
    j="step"
    given=defined(length,cap,H)
    env=con(ready(length,cap,c),given)
    def guard(t): return con(env,le(t,length))
    def matrix(t,b0): return trace(t,cap,H,b0,c)
    def start(k,q):
        h=k.subproof()
        p=h.all(matrix(z,z),"arg0")
        f=h.done(result(h.find(lt("arg0",z)),"noneLt","arg0",p))
        return k.exists(q,[z],f)
    def step(k,q,prevguard,prev):
        old="src"
        r="entry0"
        k.keep(k.fact("selfLess",j))
        k.keep(lelt(k,j,S(j),length))
        upto(k,j,length)
        IH(k,prev,prevguard,old)
        k.take(k.inst(given,j),r)
        earlier=k.infer(use("commonPrefix",j,length,c),common(length,c),le(j,length))
        f=k.infer(use("appendResidue",j,old,c,r,cap),earlier,lo(k,r,cap,c))
        new="dest"
        k.take(f,new)
        h=k.subproof()
        x="curr"
        p=h.all(matrix(S(j),new),x)
        def fresh(a):
            target=con(H(x,r),residue_at(new,x,c,r))
            g=change_to(a.find(con(H(j,r),residue_at(new,j,c,r))),
                      lambda t:con(H(t,r),residue_at(new,t,c,r)),sym(a.find(eq(x,j))))
            assert val(g)==target
            return a.exists(p,[r],g)
        def earlier_case(a):
            y="earlier"
            a.take(a.inst(matrix(j,old),x),y)
            readnew=apply(a.inst(copy_before(j,cap,c,old,new),x,y),a.find(residue_at(old,x,c,y)))
            return a.exists(p,[y],fork(a.find(H(x,y)),readnew))
        f=h.cases(result(h.find(le(x,j)),"leCases",x,j),earlier_case,fresh)
        return k.exists(q,[new],h.done(f))
    lemma=ex_ind("encodedB",length,guard,matrix,start,step)
    k=Block(env)
    k.keep(k.fact("leSame",length))
    f=chain(k.find(guard(length)),lemma)
    declare(name+"AtStride",f,params+" stride")
    h=Block(given)
    c0="choiceC"
    h.take(weaken(h.ctx,use("largeMultiple",length,cap)),c0)
    h.keep(h.fact("leZero",cap))
    h.keep(ll(h,z,cap,c0))
    f=h.infer(use(name+"AtStride",*params.split(),c0),ready(length,cap,c0),given)
    goal=ex("encodedC",con(lt(z,"encodedC"),ex("encodedB",trace(length,cap,H,"encodedB","encodedC"))))
    pf=h.done(h.exists(goal,[c0],fork(h.find(lt(z,c0)),f)))
    declare(name,pf,params,"Select one permitted entry per position and encode the resulting array.")

def window_theorem():
    H=window("offset","shift")
    array_theorem("encodeWindow","n b c offset shift",n,n,H)
    k=Block(complete(H))
    h=k.subproof()
    g=h.all(defined(n,n,H),"curr0")
    h.take(h.inst(complete(H),"curr0"),"entry0")
    f=h.done(h.exists(g,["entry0"],h.find(H("curr0","entry0"))))
    C,B="stride","array"
    k.take(chain(f,use("encodeWindow")),C)
    k.take(ex("encodedB",trace(n,n,H,"encodedB",C)),B)
    L=listed(B,C)
    x,i,j="posn","first","second"
    a=k.subproof()
    p=a.all(Same(H,L),"posn first")
    a.take(a.inst(trace(n,n,H,B,C),x),j)
    def direction(A,Z):
        h=a.subproof()
        h.assume(A(x,i))
        e=unique(h.find(A(x,j)),h.find(A(x,i)))
        return h.done(change_to(h.find(Z(x,j)),lambda t:Z(x,t),e))
    v=a.done(fork(direction(H,L),direction(L,H)))
    goal=U("vecB vecC",Recoded(H,"vecB","vecC"))
    out=k.done(k.exists(goal,[B,C],fork(k.find(lt(z,C)),v)))
    declare("betaWindow",out,"n b c offset shift",
            "Copy a total window with values below n, preserving both directions of each relevant read.")

def arrays():
    common_multiple()
    weight_lemmas()
    do_append()
    preserve()
    append_lemma()
    restrict_common()
    window_theorem()
if __name__=="__main__":
    numbers()
    arrays()
    write("core")
