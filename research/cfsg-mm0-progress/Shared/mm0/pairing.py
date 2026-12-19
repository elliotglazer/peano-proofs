"""Numerical list fields, unique pairing and total division in the numerical base."""
from grid import *
from cyclic_proof import pair, induct

def cancel_left(k,left,right,term,proof):
    p=follow(k.fact("plusComm",left,term),k.lift(proof),k.fact("plusComm",term,right))
    return cancel_add(k,left,right,term,p)

def pairing():
    x,y,u,v="inX inY inU inV".split()
    s,t=add(x,y),add(u,v)
    sq=mul(s,s)
    k=Block(lt(s,t))
    h=result(k.fact("plusLe",x,y),"addLt",x,S(s),sq)
    h=result(fork(h,k.fact("plusLe",add(sq,S(s)),s)),
             "ltLe",pair(x,y),add(sq,S(s)),add(add(sq,S(s)),s))
    r=mul(S(s),S(s))
    h=k.keep(change_to(h,lambda a:lt(pair(x,y),a),ri(k,val(h)[2],r)))
    f=succle(k,s,t)
    k.keep(result(f,"timesLe",S(s),t,S(s)))
    k.keep(lelt(k,pair(x,y),r,mul(t,S(s))))
    g=result(f,"timesLe",S(s),t,t)
    k.keep(change_to(g,lambda a:le(a,mul(t,t)),k.fact("mulComm",S(s),t)))
    k.keep(lelt(k,pair(x,y),mul(t,S(s)),mul(t,t)))
    k.keep(k.fact("plusLe",mul(t,t),u))
    declare("pairStrict",lelt(k,pair(x,y),mul(t,t),pair(u,v)),"inX inY inU inV")
    k=Block(eq(pair(x,y),pair(u,v)))
    wanted=con(eq(x,u),eq(y,v))
    def right_sum(a):
        e=a.find(eq(s,t))
        g=change_to(a.find(k.ctx),lambda r:eq(add(mul(r,r),x),pair(u,v)),e)
        h=cancel_left(a,x,u,mul(t,t),g)
        p=change_to(e,lambda q:eq(add(q,y),t),h)
        return fork(h,cancel_left(a,y,v,u,p))
    def wrong_sum(a):
        def bad(d,p,q,r,w,e):
            f=d.infer(use("pairStrict",p,q,r,w),lt(add(p,q),add(r,w)))
            return d.infer(mk("contra",pair(p,q),pair(r,w),wanted),f,e)
        g=a.find(k.ctx)
        return a.cases(a.find(dis(lt(s,t),lt(t,s))),
            lambda d:bad(d,x,y,u,v,g),lambda d:bad(d,u,v,x,y,sym(g)))
    declare("pairUnique",k.cases(k.fact("compare",s,t),right_sum,wrong_sum),"inX inY inU inV",
            "The code (x+y)^2+x determines both fields.")

def divisions():
    d,m0,r="dividend modBase remainder".split()
    m=S(m0)
    k=Block(read(d,m,r))
    q="quot"
    f=k.take(k.ctx[2],q)
    h=offset_right(k,mul(q,m),r)
    h=change_to(h,lambda a:le(r,a),sym(f))
    declare("residueBound",k.done(h),"dividend modBase remainder")
    def P(a): return be(S(a),r,read(a,m,r))
    k=Block(true)
    k.keep(k.fact("positiveNext",m0))
    k.keep(k.fact("leSame",z))
    g=read_cert(k,z,m,z,z,ri(k,z,add(mul(z,m),z)))
    initial=close_plain(k.exists(P(z),[z],g))
    i,x="stage","remOld"
    k=Block(P(i))
    h=k.take(P(i),x)
    e=k.take(right(h),q)
    def advance(a,rem,newq,last):
        g=read_cert(a,S(i),m,rem,newq,last)
        a.keep(a.infer(use("residueBound",S(i),m0,rem),g))
        return a.exists(P(S(i)),[rem],g)
    def lift(a):
        return change_to(a.fact("reflexive",S(i)),lambda l:eq(S(i),S(l)),a.lift(e))
    def carry(a):
        a.keep(a.fact("positiveNext",m0))
        f=trans(lift(a),ri(a,S(add(mul(q,m),x)),add(mul(q,m),S(x))))
        f=change_to(f,lambda t:eq(S(i),add(mul(q,m),t)),a.find(eq(S(x),m)))
        f=trans(f,ri(a,add(mul(q,m),m),add(mul(S(q),m),z)))
        return advance(a,z,S(q),f)
    def normal(a):
        f=trans(lift(a),ri(a,S(add(mul(q,m),x)),add(mul(q,m),S(x))))
        return advance(a,S(x),q,f)
    up=k.done(k.cases(result(k.find(lt(x,m)),"succCases",x,m),carry,normal))
    declare("residueTotal",induct(P,initial,up,d),"dividend modBase",
            "Every dividend admits a bounded read at every successor modulus.")

def basics():
    pairing()
    divisions()

if __name__=="__main__":
    extend(basics)
    write("testPair")
