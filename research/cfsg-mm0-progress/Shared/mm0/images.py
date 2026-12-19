"""Arithmetic coding for a proper subgroup mapping onto a group table."""
from addresses import *
from cells import units, product, rotation, cancellation, rotate

M,P,Q="imageN imageB imageC".split()
imagevars="imageN imageB imageC"
MS,CS,FV,CV,O="subsetB subsetC mapB mapC outsider".split()
fields=(MS,CS,FV,CV,O)
underlying="n b c imageN "+" ".join(fields)
expanded="n b c "+imagevars+" "+" ".join(fields)
basicvars="n b c "+imagevars

def table(m,p,q,i,j,k):
    return residue_at(p,add(mul(m,i),j),q,k)
def element(x,b0=MS,c0=CS): return residue_at(b0,x,c0,one)
def image(x,i,F=FV,C=CV): return residue_at(F,x,C,i)
def for_image(m,xs,t):
    for v in reversed(xs.split()): t=ba(m,v,t)
    return t

def structure(m,b0,c0,F,C,o):
    member=lambda x:element(x,b0,c0)
    arrow=lambda x,i:image(x,i,F,C)
    x,y,h,i="xyzu"
    closure=G("x y z",imp(all_of(member(x),member(y),T(x,y,h)),member(h)))
    inverse=G("x",imp(member(x),be(n,y,all_of(member(y),T(x,y,z),T(y,x,z)))))
    proper=con(lt(o,n),contrary(member(o)))
    all_defined=G("x",imp(member(x),be(m,i,arrow(x,i))))
    surjective=ba(m,i,be(n,x,con(member(x),arrow(x,i))))
    return all_of(lt(z,c0),lt(z,C),member(z),closure,inverse,proper,all_defined,surjective)

def respects(m,p,q,b0,c0,F,C):
    x,y,h,i,j,k="xyzuvw"
    premise=all_of(element(x,b0,c0),element(y,b0,c0),T(x,y,h),
                   image(x,i,F,C),image(y,j,F,C),image(h,k,F,C))
    return G("x y z",for_image(m,"u v w",imp(premise,table(m,p,q,i,j,k))))

def image_test(m,p,q,b0,c0,F,C,o):
    return con(structure(m,b0,c0,F,C,o),respects(m,p,q,b0,c0,F,C))
def proper_image(m,p,q):
    names="a h r s d"
    return U(names,image_test(m,p,q,*names.split()))

info=structure(M,*fields)
surjective=info[2]
contains=info[1][1][1]
inverse=contains[2]
closure=contains[1][2]
assert inverse[0]==closure[0]=="ball" and inverse[3][0]=="imp"
env=con(GT,info)
double=add(M,M)

def disjoint():
    x,y="memberX","memberY"
    k=Block(all_of(env,lt(x,n),lt(y,n),element(x),element(y),T(O,x,y)))
    positive_size(k)
    i="memberInverse"
    k.take(apply(k.inst(inverse,x),k.find(element(x))),i)
    units(k,O)
    rotate(k,O,x,i,y,z,O,False)
    p=apply(k.inst(closure,y,i,O),join(k.find(element(y)),k.find(element(i)),k.find(T(y,i,O))))
    h=apply(k.find(contrary(element(O))),p)
    declare("disjointCoset",k.done(h),underlying+" memberX memberY",
            "A translate by an outsider is disjoint from the original subgroup.")

def part(j,x,y):
    d="halfLabel"
    return dis(con(image(y,j),eq(x,y)),
               be(M,d,all_of(eq(add(M,d),j),image(y,d),T(O,y,x))))
def selector(j,x):
    return be(n,"member",con(element("member"),part(j,x,"member")))
def locate():
    j,d="slot0","addend"
    k=Block(con(lt(j,double),le(M,j)))
    f=k.take(result(k.find(le(M,j)),"diffExists",M,j,"qdiff"),d)
    def smaller(g): return g.find(lt(d,M))
    def too_large(g):
        h=g.take(result(g.find(le(M,d)),"diffExists",M,d,"qdiff"),"extra")
        e=change_to(g.fact("addAssoc",M,M,"extra"),lambda p:eq(add(double,"extra"),add(M,p)),h)
        e=trans(e,g.lift(f))
        g.keep(change_to(g.fact("plusLe",double,"extra"),lambda p:le(double,p),e))
        return absurd(g,j,double,lt(d,M))
    k.keep(k.cases(k.fact("leSplit",d,M),smaller,too_large))
    p=be(M,"otherHalf",eq(add(M,"otherHalf"),j))
    declare("subtractHalf",k.done(k.exists(p,[d],f)),"imageN slot0")
    k=Block(env)
    target=k.all(defined(double,n,selector),j)
    y,x="chosenY","chosenX"
    def first(a):
        h=a.take(a.inst(surjective,j),y)
        pf=fork(right(h),a.fact("reflexive",y))
        pick=result(pf,"orLeft",*part(j,y,y)[1:])
        entry=a.exists(selector(j,y),[y],fork(left(h),pick))
        return a.exists(target,[y],entry)
    def second(a):
        h=a.take(a.infer(use("subtractHalf",M,j),lt(j,double),le(M,j)),d)
        ydata=a.take(a.inst(surjective,d),y)
        f=product(a,O,y,x)
        pack=a.exists(part(j,x,y)[2],[d],join(a.lift(h),a.lift(right(ydata)),f))
        pick=result(pack,"orRight",*part(j,x,y)[1:])
        entry=a.exists(selector(j,x),[y],fork(a.lift(left(ydata)),pick))
        return a.exists(target,[x],entry)
    declare("chooseTwoLifts",k.done(k.cases(k.fact("leSplit",j,M),first,second)),underlying)

def no_duplicates():
    i,j,x,y,v="liftI liftJ atX fromY fromV".split()
    k=Block(env)
    q=k.all(Inj(double,n,selector),i+" "+j+" "+x)
    k.assume(q[1])
    k.take(selector(i,x),y)
    k.take(selector(j,x),v)
    a,d="smallA","smallD"
    def seen(g,index,y,index2,v,equal):
        same=change_to(g.find(image(y,index)),lambda m:image(m,index),equal)
        return unique(same,g.find(image(v,index2)))
    def clash(g,left0,right0):
        h=change_to(g.find(T(O,left0,x)),lambda m:T(O,left0,m),g.find(eq(x,right0)))
        deny=g.infer(use("disjointCoset",n,"b","c",M,*fields,left0,right0),
                     env,lt(left0,n),lt(right0,n),element(left0),element(right0),h)
        return false_from(g,deny,eq(i,j))
    def first(g):
        def plain(h):
            same=trans(sym(h.find(eq(x,y))),h.find(eq(x,v)))
            return seen(h,i,y,j,v,same)
        def shifted(h):
            h.take(part(j,x,v)[2],d)
            return clash(h,v,y)
        return g.cases(g.find(part(j,x,v)),plain,shifted)
    def second(g):
        g.take(part(i,x,y)[2],a)
        def shifted(h):
            h.take(part(j,x,v)[2],d)
            same=apply(h.inst(chain(h.find(GT),use("groupCancel")),O,y,v,x),
                       h.find(con(T(O,y,x),T(O,v,x))))
            e=seen(h,a,y,d,v,same)
            f=change_to(h.find(eq(add(M,a),i)),lambda m:eq(add(M,m),i),e)
            return trans(sym(f),h.find(eq(add(M,d),j)))
        return g.cases(g.find(part(j,x,v)),lambda h:clash(h,y,v),shifted)
    out=k.done(k.cases(k.find(part(i,x,y)),first,second))
    declare("distinctLifts",out,underlying,
            "No representative in either copy can be selected at two distinct indices.")

def two_copies():
    rotation()
    cancellation()
    disjoint()
    locate()
    no_duplicates()

if __name__=="__main__":
    extend(address_proofs,two_copies)
    write("liftsTest")
