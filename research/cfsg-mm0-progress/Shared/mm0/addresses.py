"""Index all triples in a finite rectangular range, sorted by group order."""
from smallcode import *

def area(w): return mul(S(w),S(w))
def inner(w,d,e): return add(mul(S(w),d),e)
def serial(w,m,d,e): return add(mul(area(w),m),inner(w,d,e))
def inside(w,d,e): return con(le(d,w),le(e,w))
def room(n0,w,c,m,d,e): return all_of(uniform(n0,w,c),le(m,n0),le(d,w),le(e,w))
def wide_for(m,d,e):
    return U("largeN largeB largeC",room("largeN","largeB","largeC",m,d,e))

def ordered():
    i,d,e,j,p,q="smallN leftB leftC bigN rightB rightC".split()
    fields=[i,d,e,j,p,q]
    params=" ".join([W,*fields])
    k=Block(all_of(inside(W,d,e),lt(i,j)))
    bound=k.infer(use("inSquare",S(W),d,e),le(d,W),le(e,W))
    f=k.infer(use("beforeRow",area(W),i,inner(W,d,e),j,inner(W,p,q)),lt(i,j),bound)
    assert val(f)==lt(serial(W,i,d,e),serial(W,j,p,q))
    declare("earlierOrder",f,params,"Every smaller group order occurs strictly earlier.")
    k=Block(all_of(inside(W,d,e),inside(W,p,q),eq(serial(W,i,d,e),serial(W,j,p,q))))
    t=inner(W,d,e)
    u=inner(W,p,q)
    first=chain(k.find(inside(W,d,e)),use("inSquare",S(W),d,e))
    second=chain(k.find(inside(W,p,q)),use("inSquare",S(W),p,q))
    g=k.infer(use("squareUnique",area(W),i,t,j,u),first,second,k.ctx[2])
    coord=k.infer(use("squareUnique",S(W),d,e,p,q),le(e,W),le(q,W),right(g))
    declare("tableAtIndex",fork(left(g),coord),params,"An index in the finite range determines all three fields.")

def choose_range():
    groupSize,d,e=n,"b","c"
    high=add(add(n,d),e)
    k=Block(true)
    k.take(weaken(k.ctx,use("commonRange",high)),W+" "+D0)
    k.keep(k.fact("plusLe",n,d))
    offset_right(k,n,d)
    k.keep(k.fact("plusLe",add(n,d),e))
    offset_right(k,add(n,d),e)
    k.keep(les(k,n,add(n,d),high))
    k.keep(les(k,d,add(n,d),high))
    upto(k,high,D0)
    k.keep(les(k,high,D0,W))
    for v in (d,e): k.keep(les(k,v,high,W))
    goal=wide_for(n,d,e)
    proof=k.exists(goal,[high,W,D0],k.find(room(high,W,D0,n,d,e)))
    declare("rangeForRoot",close_plain(k.done(proof)),note=
            "Choose the range large enough to include the input itself, regardless of unused cells.")

def address_proofs():
    common_codes()
    ordered()
    choose_range()

if __name__=="__main__":
    extend(address_proofs)
    write("addressesTest")
