"""Bounded tag 1 formula with an explicit arithmetic trace.

Tag 0 needs no extra trace. For tag 1 pair the ordinary answer with
one flat list of calculations.
"""
from cyclic_proof import (total,ident,assoc,listed,complete,injective,onto,pair,triple,T)
from deduce import (add,mul,z,n,one,S,lt,le,eq,G,imp,con,dis,all_of,be,ba,read,modulus)
i,B,C,P,Q="a vecB vecC r s".split()
x,y,h="x y z".split()
p,q,t="g d h".split()
j,k,l="u v w".split()
two=S(one)
five=S(S(S(two)))
flat=mul(n,i)
square=mul(i,i)
stride=S(square)
base=add(flat,mul(n,stride))
length=add(base,S(i))
def block(op,cap,xs,f):
    for name in reversed(xs): f=op(cap,name,f)
    return f
def permAll(xs,f): return block(ba,i,xs,f)
def permSome(xs,f): return block(be,i,xs,f)
def at(index,a): return read(P,modulus(index,Q),a)
def image(row,col,a): return at(add(mul(row,i),col),a)
def count(row,idx,a): return at(add(flat,add(mul(row,stride),idx)),a)
def fact(u,a): return at(add(base,u),a)
def cardinality():
    step=be(S(add(n,n)),p,con(fact(x,p),fact(S(x),mul(p,S(x)))))
    return all_of(fact(z,one),ba(i,x,step),fact(i,add(n,n)))
def permutations():
    present=permAll([j],permSome([p],image(x,j,p)))
    unique=permAll([j,k,p],imp(con(image(x,j,p),image(x,k,p)),eq(j,k)))
    return G(x,con(present,unique))
def lexicographic():
    earlier=ba(j,k,be(i,p,con(image(x,k,p),image(y,k,p))))
    less=permSome([j,p,q],all_of(image(x,j,p),image(y,j,q),lt(p,q),earlier))
    return G("x y",imp(lt(x,y),less))
def inversion():
    address=add(mul(j,i),k)
    greater=con(lt(j,k),lt(q,p))
    stay=dis(le(k,j),le(p,q))
    step=be(stride,t,all_of(count(x,address,t),
             imp(greater,count(x,S(address),S(t))),imp(stay,count(x,S(address),t))))
    compare=permSome([p,q],all_of(image(x,j,p),image(x,k,q),step))
    final=be(stride,t,count(x,square,add(t,t)))
    return G(x,all_of(count(x,z,z),permAll([j,k],compare),final))
def iso():
    w=listed(B,C)
    cond=all_of(T(x,y,h),w(x,p),w(y,q),w(h,t))
    law=permAll([j],permSome([k,l],all_of(image(q,j,k),image(p,k,l),image(t,j,l))))
    hom=G(" ".join([x,y,h,p,q,t]),imp(cond,law))
    return all_of(lt(z,C),complete(w),injective(w),onto(w),hom)
def tag_one(answer="answer"):
    code=pair(triple(one,i,triple(n,B,C)),triple(length,P,Q))
    fields=all_of(eq(answer,code),le(five,i),le(i,n),lt(z,Q),total,ident,assoc,
                  cardinality(),permutations(),lexicographic(),inversion(),iso())
    return block(be,S(answer),[i,B,C,P,Q],fields)
