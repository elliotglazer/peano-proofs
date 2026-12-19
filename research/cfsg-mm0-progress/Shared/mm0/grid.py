"""Proofs about row-major addresses and a compiler for finite square arrays."""
import link
from density import *
from cyclic_proof import A, T, abel
from vectors import array_theorem, defined, trace, residue_at
from emit import substitute

GT=A[1]
def extend(*generators):
    link.cyclic_proof.build()
    link.q_axioms()
    link.sums()
    link.products()
    link.equality_laws()
    link.order_basic()
    link.order_proofs()
    for generator in generators:
        generator()
    link.eliminate()
    return b

def cancel_add(k,left,right,term,proof):
    lemma=imp(eq(add(left,"idc"),add(right,"idc")),eq(left,right))
    cancel=closed(mk("cancelRight","idc","jdc",left,right),change("idc",term,lemma,"spec"))
    return chain(k.lift(proof),cancel)

def contrary(p): return imp(p,false)
def contradiction_from(k,event,reason,goal):
    return false_from(k,apply(k.lift(reason),k.lift(event)),goal)
def negative(k,p):
    branch=k.subproof()
    branch.assume(p)
    return branch.done(branch.infer(mk("excluded",p,false),p,neg(p)))
def key(x,y): return add(mul(n,x),y)
n2=mul(n,n)
n22=add(n2,n2)
def idx(block,x,y):
    if block==0: return key(x,y)
    assert block==1
    return add(n2,key(x,y))
def access(B,C,block,x,y,v): return residue_at(B,idx(block,x,y),C,v)
def dims(x,y): return con(lt(x,n),lt(y,n))

def arithmetic_grid():
    x,y,i,j="rowA rowB colA colB".split()
    k=Block(con(lt(x,y),lt(i,n)))
    a=result(k.find(lt(i,n)),"addLt",i,n,mul(n,x))
    a=change_to(a,lambda t:lt(key(x,i),t),sym(k.fact("mulSucc",n,x)))
    m=result(succle(k,x,y),"timesLe",S(x),y,n)
    m=change_to(m,lambda t:le(t,mul(y,n)),k.fact("mulComm",S(x),n))
    m=change_to(m,lambda t:le(mul(n,S(x)),t),k.fact("mulComm",y,n))
    a=result(fork(a,m),"ltLe",key(x,i),mul(n,S(x)),mul(n,y))
    a=result(fork(a,k.fact("plusLe",mul(n,y),j)),"ltLe",key(x,i),mul(n,y),key(y,j))
    declare("beforeRow",a,"n rowA colA rowB colB")
    k=Block(dims(x,i))
    a=chain(k.find(k.ctx),use("beforeRow",n,x,i,n,z))
    a=k.keep(change_to(a,lambda t:lt(key(x,i),t),k.fact("addZero",n2)))
    declare("inSquare",a,"n rowA colA")
    a1=result(fork(a,k.fact("plusLe",n2,n2)),"ltLe",key(x,i),n2,n22)
    a2=result(a,"addLt",key(x,i),n2,n2)
    declare("inDoubleSquare",fork(a1,a2),"n rowA colA")
    k=Block(all_of(lt(i,n),lt(j,n),eq(key(x,i),key(y,j))))
    p=con(eq(x,y),eq(i,j))
    def equal(h):
        e=h.find(eq(x,y))
        f=change_to(h.find(eq(key(x,i),key(y,j))),lambda u:eq(key(u,i),key(y,j)),e)
        c=follow(h.fact("plusComm",i,mul(n,y)),f,h.fact("plusComm",mul(n,y),j))
        return fork(e,cancel_add(h,i,j,mul(n,y),c))
    def different(h):
        def bad(g,t,u,v,w,e):
            q=g.infer(use("beforeRow",n,t,u,v,w),lt(t,v),lt(u,n))
            return g.infer(mk("contra",key(t,u),key(v,w),p),q,e)
        e=h.find(eq(key(x,i),key(y,j)))
        return h.cases(h.find(dis(lt(x,y),lt(y,x))),
            lambda g:bad(g,x,i,y,j,e),lambda g:bad(g,y,j,x,i,sym(e)))
    f=k.cases(k.fact("compare",x,y),equal,different)
    declare("squareUnique",f,"n rowA colA rowB colB")
    k=Block(all_of(lt(i,n),lt(j,n),eq(idx(1,x,i),idx(1,y,j))))
    wt=follow(k.fact("plusComm",key(x,i),n2),k.find(eq(idx(1,x,i),idx(1,y,j))),
              k.fact("plusComm",n2,key(y,j)))
    f=k.infer(use("squareUnique",n,x,i,y,j),lt(i,n),lt(j,n),cancel_add(k,key(x,i),key(y,j),n2,wt))
    declare("secondUnique",f,"n rowA colA rowB colB")
    k=Block(all_of(lt(x,n),lt(i,n),eq(idx(0,x,i),idx(1,y,j))))
    f=k.infer(use("inSquare",n,x,i),lt(x,n),lt(i,n))
    f=change_to(f,lambda t:lt(t,n2),k.find(eq(idx(0,x,i),idx(1,y,j))))
    f=k.infer(mk("asym",idx(1,y,j),n2,false),f,k.fact("plusLe",n2,key(y,j)))
    declare("disjointSquares",f,"n rowA colA rowB colB",
            "Row-major addresses in the two square blocks are disjoint.")

if __name__=="__main__":
    extend(arithmetic_grid)
    write("reverse")
