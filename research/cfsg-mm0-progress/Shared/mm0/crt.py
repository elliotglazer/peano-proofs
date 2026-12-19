"""Proof-producing Chinese remainder construction using only natural coefficients."""
from arithmetic import *

def unit(a,m,u,v): return eq(mul(a,u),S(mul(m,v)))
def inv(a,m): return U("rinv rcarry",unit(a,m,"rinv","rcarry"))
def inverse_id():
    p,t,l="baseP","baseT","auxL"
    a,m=S(p),S(t)
    u=add(mul(t,l),mul(two,m))
    v=add(mul(p,add(l,two)),m)
    k=Block(eq(mul(t,l),add(mul(p,l),mul(t,t))))
    rem=add(times_of(p,t,l),times_of(two,a,m))
    h=ri(k,mul(a,u),add(mul(t,l),rem))
    h=change_to(h,lambda s:eq(mul(a,u),add(s,rem)),k.find(k.ctx))
    pf=trans(h,ri(k,val(h)[2],S(mul(m,v))))
    declare("residueInverse",k.exists(inv(a,m),[u,v],pf),"baseP baseT auxL",
            "If (t-p)l=t^2 then (p+1)(tl+2(t+1))=1+(t+1)(p(l+2)+(t+1)).")

def pair_inverse():
    i,j,c="atI","atJ","seed"
    d,e="gap","coeff"
    r=mul(S(j),c)
    t=mul(S(i),c)
    goal=inv(S(r),S(t))
    k=Block(all_of(common(i,c),lt(j,i)))
    upto(k,j,i)
    k.take(result(k.find(le(j,i)),"diffExists",j,i,"qdiff"),d)
    def zero(a):
        w=change_to(a.find(eq(add(j,d),i)),lambda m:eq(add(j,m),i),a.find(eq(d,z)))
        v=trans(sym(a.fact("addZero",j)),w)
        return result(fork(a.find(lt(j,i)),v),"contra",j,i,goal)
    def pos(a):
        a.take(apply(a.inst(common(i,c),d),a.find(lt(z,d))),e)
        l=times_of(S(i),S(i),e)
        t0=mul(S(add(j,d)),c)
        start=rewrite(a,a.fact("reflexive",t),lambda m:eq(t,mul(S(m),c)),sym(a.find(eq(add(j,d),i))))
        part=trans(start,ri(a,t0,add(r,mul(d,c))))
        h=change_to(a.fact("reflexive",mul(t,l)),lambda m:eq(mul(t,l),mul(m,l)),part)
        e1=add(mul(r,l),times_of(S(i),S(i),c,mul(e,d)))
        h=trans(h,ri(a,mul(add(r,mul(d,c)),l),e1))
        h=change_to(h,lambda m:eq(mul(t,l),add(mul(r,l),times_of(S(i),S(i),c,m))),
                    a.find(eq(mul(e,d),c)))
        h=trans(h,ri(a,val(h)[2],add(mul(r,l),mul(t,t))))
        return chain(h,use("residueInverse",r,t,l))
    out=k.done(k.cases(k.fact("zeroCases",d),zero,pos))
    declare("differentSlots",out,"atI atJ seed",
            "Each earlier modulus has an explicit inverse modulo the later one.")

def multiple0(d,t):
    return Div(d,t)

def product_multiples():
    x,y,m="x0","y0","m0"
    k=Block(con(lt(z,m),Div(m,x)))
    r="rr"
    k.take(Div(m,x),r)
    f=ri(k,mul(mul(r,y),m),mul(mul(r,m),y))
    f=change_to(f,lambda s:eq(mul(mul(r,y),m),mul(s,y)),k.find(eq(mul(r,m),x)))
    declare("divProduct",k.done(make_div(k,mul(r,y),m,mul(x,y),f)),"x0 y0 m0")

def product_inverse():
    x,y,m="x0","y0","m0"
    u,v,a,d="uu vv aa dd".split()
    k=Block(con(unit(x,m,u,v),unit(y,m,a,d)))
    f=ri(k,mul(mul(x,y),mul(u,a)),mul(mul(x,u),mul(y,a)))
    f=change_to(f,lambda t:eq(mul(mul(x,y),mul(u,a)),mul(t,mul(y,a))),k.find(unit(x,m,u,v)))
    f=change_to(f,lambda t:eq(mul(mul(x,y),mul(u,a)),mul(S(mul(m,v)),t)),k.find(unit(y,m,a,d)))
    w=plus(v,d,times_of(m,v,d))
    f=trans(f,ri(k,val(f)[2],S(mul(m,w))))
    declare("invProduct",k.exists(inv(mul(x,y),m),[mul(u,a),w],f),"x0 y0 m0 uu vv aa dd")

def mults(j,c,w):
    return ba(j,"prevSlot",Div(modulus("prevSlot",c),w))

def certified(c,i,w,u,v):
    return con(mults(i,c,w),unit(w,modulus(i,c),u,v))

def crt_weight():
    i,c,j="atI","seed","step"
    M=modulus(i,c)
    def guard(t): return con(common(i,c),le(t,i))
    def matrix(t,w,u,v): return con(mults(t,c,w),unit(w,M,u,v))
    def start(k,q):
        h=k.subproof()
        f=h.all(mults(z,c,one),"slot")
        none=result(h.find(lt("slot",z)),"noneLt","slot",f)
        prev=h.done(none)
        return k.exists(q,[one,one,z],fork(prev,ri(k,mul(one,one),S(mul(M,z)))))
    def step(k,q,prevguard,ph):
        k.keep(k.fact("selfLess",j))
        k.keep(lelt(k,j,S(j),i))
        upto(k,j,i)
        w,u,v="oldW oldU oldV".split()
        IH(k,ph,prevguard,"oldW oldU oldV")
        r=modulus(j,c)
        a,d="thisU","thisV"
        k.take(k.infer(use("differentSlots",i,j,c),common(i,c),lt(j,i)),"thisU thisV")
        unit1=k.infer(use("invProduct",w,r,M,u,v,a,d),unit(w,M,u,v),unit(r,M,a,d))
        b1,b2="ansU","ansV"
        f=k.take(unit1,"ansU ansV")
        new=mul(w,r)
        h=k.subproof()
        l="slot"
        t=h.all(mults(S(j),c,new),l)
        lm=modulus(l,c)
        h.keep(h.fact("positiveNext",lm[1]))
        def old(e):
            return e.infer(use("divProduct",w,r,lm),lt(z,lm),e.inst(mults(j,c,w),l))
        def now(e):
            g=change_to(e.fact("reflexive",mul(w,lm)),lambda m:eq(mul(w,lm),mul(w,modulus(m,c))),e.find(eq(l,j)))
            return make_div(e,w,lm,new,g)
        prev=h.done(h.cases(result(h.find(lt(l,S(j))),"leCases",l,j),old,now))
        return k.exists(q,[new,b1,b2],fork(prev,f))
    g=ex_ind("weight invW carryW",i,guard,matrix,start,step)
    k=Block(common(i,c))
    pf=chain(fork(k.find(k.ctx),k.fact("leSame",i)),g)
    declare("prefixWeight",pf,"atI seed",
            "One multiple of every earlier modulus, congruent to a unit at slot i.")

def weight_lemmas():
    inverse_id()
    pair_inverse()
    product_multiples()
    product_inverse()
    crt_weight()
if __name__=="__main__":
    numbers()
    common_multiple()
    weight_lemmas()
    write("core")
