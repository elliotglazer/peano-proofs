"""One finite choice of stride and dividend bound for all orders up to N."""
from pairing import divisions
from recode import *

N,W,D0="orderLimit","maxDividend","commonStep"
RANGE="orderLimit maxDividend commonStep"
def size(x): return add(mul(x,x),mul(x,x))
def top(x,c): return S(mul(size(x),c))
def uniform(x,w,d): return all_of(ready(size(x),x,d),common(top(x,d),S(w)),le(d,w))
def short_box(x): return U("boundB boundC",uniform(x,"boundB","boundC"))
def range_ready():
    k=Block(true)
    k.take(weaken(k.ctx,use("largeMultiple",size(N),N)),D0)
    fullW="period0"
    result0=k.take(weaken(k.ctx,use("largeMultiple",top(N,D0),D0)),fullW)
    k.keep(k.fact("leZero",N))
    k.keep(ll(k,z,N,D0))
    k.keep(lo(k,z,D0,fullW))
    e=k.take(result(k.find(lt(z,fullW)),"predExists",fullW,"prior"),W)
    f=change_to(k.lift(right(result0)),lambda q:common(top(N,D0),q),sym(e))
    limit=change_to(k.find(lt(D0,fullW)),lambda q:lt(D0,q),sym(e))
    a=k.exists(short_box(N),[W,D0],join(k.find(ready(size(N),N,D0)),f,limit))
    declare("commonRange",close_plain(k.done(a)),N,
            "One positive stride and a common multiple covering every modulus up to the size limit.")

def doubling():
    i,x,y="indexCell","limit0","limit1"
    k=Block(le(x,y))
    f=k.find(le(x,y))
    first=result(f,"timesLe",x,y,x)
    first=k.keep(change_to(first,lambda l:le(mul(x,x),l),k.fact("mulComm",y,x)))
    k.keep(result(f,"timesLe",x,y,y))
    small=les(k,mul(x,x),mul(x,y),mul(y,y))
    g=result(small,"timesLe",mul(x,x),mul(y,y),two)
    g=change_to(g,lambda t:le(t,mul(mul(y,y),two)),ri(k,mul(mul(x,x),two),size(x)))
    g=change_to(g,lambda t:le(size(x),t),ri(k,mul(mul(y,y),two),size(y)))
    declare("tableBound",g,x+" "+y)
    k=Block(all_of(uniform(N,W,D0),le(n,N)))
    k.keep(chain(k.find(le(n,N)),use("tableBound",n,N)))
    common0=k.infer(use("commonPrefix",size(n),size(N),D0),common(size(N),D0),le(size(n),size(N)))
    declare("prepareStride",fork(ll(k,n,N,D0),common0),"n "+RANGE)
    k=Block(all_of(uniform(N,W,D0),le(n,N),lt(i,size(n))))
    k.keep(chain(k.find(le(n,N)),use("tableBound",n,N)))
    k.keep(lelt(k,i,size(n),size(N)))
    below=result(succle(k,i,size(N)),"timesLe",S(i),size(N),D0)
    k.keep(result(below,"nextLe",mul(S(i),D0),top(N,D0)))
    m=modulus(i,D0)
    divides=apply(k.inst(common(top(N,D0),S(W)),m),k.fact("positiveNext",m[1]))
    declare("periodAt",divides,"n "+RANGE+" indexCell")

def wrap():
    d,i,x,v,r="stepC rowIndex dividend entryV reduced".split()
    m=modulus(i,d)
    q="multiple"
    k=Block(all_of(Div(m,S(W)),read(x,S(W),r),read(x,m,v)))
    e=k.take(read(x,S(W),r)[2],q)
    cell="remValue"
    f=k.take(weaken(k.ctx,use("residueTotal",r,m[1])),cell)
    same0=k.infer(use("sameResidue",r,cell,d,S(W),i,q),Div(m,S(W)),f)
    e=trans(k.lift(e),ri(k,add(mul(q,S(W)),r),add(r,mul(S(W),q))))
    g=change_to(same0,lambda h:read(h,m,cell),sym(e))
    h=unique(g,k.find(read(x,m,v)))
    pf=change_to(k.lift(f),lambda u:read(r,m,u),h)
    declare("reduceCode",k.done(pf),"maxDividend stepC rowIndex dividend entryV reduced",
            "Reducing the dividend modulo a common positive period preserves every covered entry.")

def range_arithmetic():
    divisions()
    arithmetic_grid()
    range_ready()
    doubling()
    wrap()
if __name__=="__main__":
    extend(range_arithmetic)
    write("rangeTest")
