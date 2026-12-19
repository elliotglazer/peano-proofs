"""Checked last step of the odd-core branch, in the existing MM0 arithmetic.

This producer imports the shared proof builder without modifying it. It
appends proof-producing deductions. The remaining paper implications
have explicit arithmetic premises.
"""
from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "Shared" / "mm0"
sys.path.insert(0, str(SHARED))
from local_group import *
from grid import contrary, negative
from arithmetic import false
from cells import T as cell, GT, product, rotate, units
from normal_mask import closes, stable, positive_size
import local_tests as tests0

el = tests0.el
sg = tests0.subgroup
has_inv = tests0.even
nonempty = tests0.nontrivial
copies = mathlib.E
W = ("oddMask", "oddStride")
M = ("overMask", "overStride")
x, y, g, t = "x y g z".split()


def prop(L):
    return be(n,x,contrary(el(L,x)))


def moves(L):
    return all_of(el(L,x),involution(x),el(L,y),cell(g,x,t),cell(y,g,t))


def rigid(L):
    return G("g x y z",imp(moves(L),el(L,g)))


def fusion(L):
    u,v = "u","v"
    replacement = copies("u v",all_of(el(L,u),cell(u,x,v),cell(y,u,v)))
    return G("g x y z",imp(moves(L),replacement))


def centralizers(L):
    premise = all_of(el(L,x),involution(x),cell(g,x,t),cell(x,g,t))
    return G("g x z",imp(premise,el(L,g)))


def stabilizes(H,L):
    premise = all_of(el(L,g),el(H,y),cell(g,x,t),cell(y,g,t))
    return G("g x y z",imp(premise,el(H,x)))


def normalized_odd(H,L):
    return all_of(sg(H),nonempty(H),contrary(has_inv(H)),stabilizes(H,L),has_inv(L))


def data(H,L):
    return all_of(normalized_odd(H,L),sg(L),fusion(L),centralizers(L))


def normalizer_data():
    return deduce.U("oddMask oddStride overMask overStride",data(W,M))


def embedding():
    L=("a","h")
    return deduce.U("a h",all_of(sg(L),prop(L),has_inv(L),rigid(L)))


def bad_odd():
    # A nonidentity normal subgroup of odd order in C_G(bpred).
    D, H = tests0.A, tests0.B
    a = tests0.t
    central = G(x,mathlib.both(el(D,x),commuting(a,x)))
    subgroup = all_of(sg(H),nonempty(H),tests0.normal(H,D),contrary(has_inv(H)))
    return be(n,a,con(involution(a),tests0.quantify(D,
                all_of(sg(D),central,tests0.quantify(H,subgroup)))))


SE0 = embedding()
FOUND = normalizer_data()
ODD = bad_odd()
# The construction of the two masks in OddCores stops before the
# first use of the ambient absence of strong embedding.
BASE = all_of(A,contrary(abel),high,contrary(tests0.component))
CONSTRUCT = imp(con(BASE,ODD),FOUND)
CRITERION = imp(all_of(A,contrary(tests0.component),contrary(ODD)),tests0.charTwo)
BRIDGE = imp(SE0,SE)


def proper_odd():
    # If no label is missing from the overgroup mask, the odd mask
    # is normal in the whole table. Use the earlier checked simpleMask.
    k = Block(con(A,normalized_odd(W,M)))
    def blocked(h):
        member = lambda i: el(W,i)
        d = h.subproof()
        name = "actor"
        d.all(G("a",el(M,"a")),name)

        def missing(f):
            witness0 = f.exists(prop(M),[name],negative(f,el(M,name)))
            return f.infer(mk("excluded",prop(M),el(M,name)),witness0,neg(prop(M)))

        covers = d.done(conditional_scope(d,el(M,name),el(M,name),
                                        lambda f:f.find(el(M,name)),missing))
        u = h.subproof()
        v0,e0,y0="factorL factorR totalCell".split()
        rule = u.all(closes(member),"factorL factorR totalCell")
        u.assume(rule[1])
        closure = sg(W)[1][2]
        mult = u.done(apply(u.inst(closure,v0,e0,y0),u.find(rule[1])))

        u = h.subproof()
        a0,g0,d0,p0="normalA normalG normalD normalP".split()
        rule = u.all(stable(member),"normalA normalG normalD normalP")
        u.assume(rule[1])
        test = u.inst(stabilizes(W,M),g0,d0,a0,p0)
        conserved = u.done(apply(test,join(u.inst(covers,g0),u.find(member(a0)),
                                u.find(cell(g0,d0,p0)),u.find(cell(a0,g0,p0)))))

        v = "seed"
        h.take(nonempty(W),v)
        row = h.exists(be(n,"a",con(lt(z,"a"),member("a"))),[v],
                       h.find(con(lt(z,v),member(v))))
        full = h.infer(use("simpleMask",*G0,*W),A,
                       join(h.find(member(z)),h.lift(mult),h.lift(conserved)),row)
        i = "involutionLabel"
        h.take(has_inv(M),i)
        invol = h.exists(has_inv(W),[i],fork(h.inst(full,i),h.find(involution(i))))
        return chain(apply(h.find(contrary(has_inv(W))),invol),use("contradict",prop(M)))

    proof = conditional_scope(k,prop(M),prop(M),lambda h:h.find(prop(M)),blocked)
    declare("oddMaskProper",proof," ".join(G0+list(W+M)),
            "An even stabilizer of a nontrivial involution-free subgroup omits a label in a passing table.")


def transporter():
    # If gx=yg and ux=yu with u in M, then u^-1 g centralizes x.
    k=Block(all_of(GT,sg(M),fusion(M),centralizers(M)))
    a,h,d,r="conjG conjX conjY conjP".split()
    claim=k.all(rigid(M),"conjG conjX conjY conjP")
    k.assume(claim[1])
    positive_size(k)
    u,v="localG localP".split()
    k.take(apply(k.inst(fusion(M),a,h,d,r),k.find(claim[1])),u+" "+v)
    iv = "localInv"
    k.take(apply(k.inst(sg(M)[2],u),k.find(el(M,u))),iv)
    mid,adjust,value="inverseY adjustment commonProduct".split()
    product(k,iv,d,mid)
    product(k,iv,a,adjust)
    product(k,iv,r,value)
    # iv*v = x, (iv*y)*u=x and x*iv=iv*y.
    for label in [h,mid,a]:
        units(k,label)
    rotate(k,iv,u,h,z,v,h)
    rotate(k,iv,d,u,mid,v,h,False)
    rotate(k,mid,u,iv,h,z,mid,False)
    # (iv*g)*x = iv*(g*x) = (iv*y)*g = x*(iv*g).
    rotate(k,iv,a,h,adjust,r,value,False)
    rotate(k,iv,d,a,mid,r,value,False)
    rotate(k,h,iv,a,mid,adjust,value)
    event=all_of(el(M,h),involution(h),cell(adjust,h,value),cell(h,adjust,value))
    k.keep(apply(k.inst(centralizers(M),adjust,h,value),k.find(event)))
    rotate(k,u,iv,a,z,adjust,a)
    local=all_of(el(M,u),el(M,adjust),cell(u,adjust,a))
    proof=k.done(apply(k.inst(sg(M)[1][2],u,adjust,a),k.find(local)))
    declare("involutionTransporter",proof," ".join(G0+list(M)),
            "Involution fusion and containment of centralizers put each returning conjugator in the subgroup.")


def strong():
    k=Block(con(A,FOUND))
    k.take(FOUND,"supportA supportB groupA groupB")
    H=("supportA","supportB")
    L=("groupA","groupB")
    omitted=k.infer(use("oddMaskProper",*G0,*H,*L),A,normalized_odd(H,L))
    transport=k.infer(use("involutionTransporter",*G0,*L),GT,sg(L),fusion(L),centralizers(L))
    f=join(k.find(sg(L)),omitted,k.find(has_inv(L)),transport)
    proof=k.done(k.exists(SE0,list(L),f))
    declare("oddNormalizerStrong",proof,note=
            "The supplied odd subgroup and even stabilizer force a strongly embedded subgroup.")


def local_facts():
    proper_odd()
    transporter()
    strong()
