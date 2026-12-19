"""Raw multiplication-table calculations with the group part of the input."""
from grid import *
from cyclic_proof import total, ident, assoc

def product(k,x,y,r):
    return k.take(k.inst(total,x,y),r)

def units(k,x):
    identities=left(k.inst(ident,x))
    k.keep(left(identities))
    k.keep(right(identities))

def rotation():
    x,y,d,l,r,w="xx yy dd ll rr ww".split()
    old=G("X Y D L R W",imp(con(T("X","Y","L"),T("Y","D","R")),
          con(imp(T("L","D","W"),T("X","R","W")),imp(T("X","R","W"),T("L","D","W")))))
    k=Block(GT)
    claim=k.all(old,"xx yy dd ll rr ww")
    k.assume(claim[1])
    p,q,v="atL atR atP".split()
    k.take(k.inst(assoc,x,y,d),"atL atR atP")
    f=unique(k.find(T(x,y,p)),k.find(T(x,y,l)))
    g=unique(k.find(T(y,d,q)),k.find(T(y,d,r)))
    a=change_to(k.find(T(p,d,v)),lambda i:T(i,d,v),f)
    h=change_to(k.find(T(x,q,v)),lambda i:T(x,i,v),g)
    def direction(A0,B0,H):
        s=k.subproof()
        s.assume(H(w))
        return s.done(change_to(s.lift(B0),lambda m:(T(x,r,m) if A0 is a else T(l,d,m)),
                                unique(s.lift(A0),s.find(H(w)))))
    out=k.done(fork(direction(a,h,lambda m:T(l,d,m)),direction(h,a,lambda m:T(x,r,m))))
    assert val(out)==old
    declare("rotateProduct",out)

def inst(k,name,*args):
    return k.inst(chain(k.find(GT),use(name)),*args)
def rotate(k,x,y,d,l,r,w,to_right=True):
    f=apply(inst(k,"rotateProduct",x,y,d,l,r,w),k.find(con(T(x,y,l),T(y,d,r))))
    if to_right: out=apply(left(f),k.find(T(l,d,w)))
    else: out=apply(right(f),k.find(T(x,r,w)))
    return k.keep(out)

def cancellation():
    x,y,d,w="xx yy dd ww".split()
    claim=G("X Y D W",imp(con(T("X","Y","W"),T("X","D","W")),eq("Y","D")))
    k=Block(GT)
    q=k.all(claim,"xx yy dd ww")
    k.assume(q[1])
    inv="leftInv"
    k.take(right(k.inst(ident,x)),inv)
    units(k,y)
    units(k,d)
    k.keep(k.fact("zeroOne"))
    k.keep(lo(k,z,one,n))
    f=rotate(k,inv,x,y,z,w,y)
    h=rotate(k,inv,x,d,z,w,d)
    pf=k.done(unique(f,h))
    assert val(pf)==claim
    declare("groupCancel",pf)

def conjugated(x,g,d,p):
    return con(T(g,d,p),T(x,g,p))
def conjugate_exists():
    x,g="xx gg".split()
    claim=G("X Gg",E("D P",conjugated("X","Gg","D","P")))
    k=Block(GT)
    q=k.all(claim,"xx gg")
    p,d,r="mid prodD invG".split()
    product(k,x,g,p)
    k.take(right(k.inst(ident,g)),r)
    product(k,r,p,d)
    units(k,p)
    k.keep(k.fact("zeroOne"))
    k.keep(lo(k,z,one,n))
    rotate(k,g,r,p,z,d,p)
    pf=k.done(k.exists(q,[d,p],k.find(conjugated(x,g,d,p))))
    declare("conjugateExists",pf)

def product_of_conjugates():
    x,y,v,g,u,r,d,p,q,w="xx yy vv gg uu rr dd pp qq ww".split()
    goal=G("X Y V Gg U R D P Q W",imp(all_of(T("X","Y","V"),
             conjugated("X","Gg","U","P"),conjugated("Y","Gg","R","Q"),
             conjugated("V","Gg","D","W")),T("U","R","D")))
    k=Block(GT)
    f=k.all(goal,"xx yy vv gg uu rr dd pp qq ww")
    k.assume(f[1])
    rotate(k,x,y,g,v,q,w)
    rotate(k,x,g,r,p,q,w,False)
    m="productM"
    product(k,u,r,m)
    rotate(k,g,u,r,p,m,w)
    e=apply(inst(k,"groupCancel",g,m,d,w),k.find(con(T(g,m,w),T(g,d,w))))
    pf=k.done(change_to(k.find(T(u,r,m)),lambda s:T(u,r,s),e))
    declare("productOfConjugates",pf)
def chained_conjugates():
    x,g,y,p,h,d,q,v,r="xx gg yy pp hh dd qq vv rr".split()
    goal=G("X Gg Y P H D Q V R",imp(all_of(conjugated("X","Gg","Y","P"),
           conjugated("Y","H","D","Q"),T("Gg","H","V"),T("Gg","Q","R")),
           conjugated("X","V","D","R")))
    k=Block(GT)
    f=k.all(goal,"xx gg yy pp hh dd qq vv rr")
    k.assume(f[1])
    rotate(k,g,y,h,p,q,r,False)
    rotate(k,x,g,h,p,v,r)
    rotate(k,g,h,d,v,q,r,False)
    pf=k.done(k.find(conjugated(x,v,d,r)))
    declare("composeConjugators",pf)

def group_laws():
    rotation()
    cancellation()
    conjugate_exists()
    product_of_conjugates()
    chained_conjugates()

if __name__=="__main__":
    extend(group_laws)
    write("reverse")
