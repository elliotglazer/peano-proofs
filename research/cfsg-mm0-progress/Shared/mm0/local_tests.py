"""Arithmetic expansions of the four remaining local tests in eightInputs.

These formulas occur only in the hypotheses of a conditional deduction. They
are first-order formulas with unbounded quantifiers over numerical encodings.
They do not occur in the induction matrix or as premises asserting existence.
"""
from eight import mathlib as mlib, n, z, one, S, neg, mul, add, lt, le, eq, con, dis, imp, all_of, be, ba, al, ex, G, involution, commuting, substitute, vars_of
from cardinality import howMany
from cyclic_proof import prime

# Each mask is a (dividend, positive stride) pair. Numerical binder names
# are reused in disjoint portions of the output and earlier-section formulas.
A=("a","h")
B=("r","s")
C=("g","d")
D=("u","v")
E=("I","J")
F=("H","L")
x,y,h,g,t="x y z ix bpred".split()
op=mlib.T
two=S(one)
def el(A,x):
    return mlib.element(x,*A)
def quantify(A,p,universal=False):
    q=al if universal else ex
    return q(A[0],q(A[1],p))
def subset(A,B): return G(x,imp(el(A,x),el(B,x)))
def strict(A,B): return con(subset(A,B),neg(subset(B,A)))
def whole(A,p):
    return G(x,imp(el(A,x),p(x)))
def subgroup(A):
    closed=G("x y z",imp(all_of(el(A,x),el(A,y),op(x,y,h)),el(A,h)))
    inverses=whole(A,lambda x:be(n,y,all_of(el(A,y),op(x,y,z),op(y,x,z))))
    return all_of(lt(z,A[1]),el(A,z),closed,inverses)
def nontrivial(A):
    return be(n,x,con(el(A,x),lt(z,x)))
def even(A):
    return be(n,x,con(el(A,x),involution(x)))
def fixes(A,a):
    return G("x y z",imp(all_of(el(A,x),op(a,x,h),op(y,a,h)),el(A,y)))
def normal(A,B):
    return con(subset(A,B),ba(n,g,imp(el(B,g),fixes(A,g))))
def normalizer(P,N):
    return ba(n,g,mlib.both(el(N,g),fixes(P,g)))
def centralizes(A,u):
    return G(y,imp(el(A,y),commuting(u,y)))

def count(A,k):
    # Alpha-rename exactly the local binders of the certified graph.
    graph=howMany.holds((*A,n),k)
    env={name:name for name in vars_of(graph)}
    dest="vecB vecC prod w X Y z".split()
    assert set(dest).isdisjoint({*A,k,n,"qrem"})
    env.update(zip("rowB1 rowC1 rowI1 rowX1 rowY1 rowT1 certified".split(),dest))
    return substitute(graph,env)
def power_two(A):
    k,d="imageN","divisor"
    no_odd=ba(S(k),d,imp(con(lt(one,d),mlib.Div(d,k)),mlib.Div(two,d)))
    return be(S(n),k,con(count(A,k),no_odd))
def le_prime(d):
    e=prime()
    env={v:v for v in vars_of(e)}
    env.update(n=d)
    return substitute(e,env)
def exponent(x,p):
    # Verify the power calculation from 1 through p right multiplications.
    i,y,t0="z","y","prod"
    b,c="u","v"
    def val(j,a): return mlib.residue_at(b,j,c,a)
    step=be(n,y,be(n,t0,all_of(val(i,y),val(S(i),t0),op(y,x,t0))))
    return ex(b,ex(c,all_of(lt(z,c),val(z,z),ba(p,i,step),val(p,z))))
def rank_at_least(r):
    p,k="d","imageN"
    q=p
    for _ in range(1,r): q=mul(q,p)
    size=be(S(n),k,con(count(B,k),le(q,k)))
    normalized=ba(n,g,imp(el(B,g),fixes(A,g)))
    elementary=all_of(subgroup(B),normalized,whole(B,lambda u:centralizes(B,u)),
                       whole(B,lambda u:exponent(u,p)),size)
    witness=be(S(n),p,all_of(lt(two,p),le_prime(p),quantify(B,elementary)))
    return quantify(A,all_of(subgroup(A),nontrivial(A),power_two(A),witness))

def core(D,R,S0,kind):
    def eligible(T):
        return all_of(subgroup(T),normal(T,D),kind(T))
    largest=quantify(S0,imp(eligible(S0),subset(S0,R)),True)
    return con(eligible(R),largest)

def char_two():
    hypothesis=all_of(subgroup(A),nontrivial(A),power_two(A),subgroup(B),normalizer(A,B))
    contains=whole(B,lambda u:imp(centralizes(C,u),el(C,u)))
    goal=quantify(C,con(core(B,C,D,power_two),contains))
    return quantify(A,quantify(B,imp(hypothesis,goal),True),True)

def commutes_mod(A,x,B):
    # For every y in A, xy and yx are in the same B-coset.
    u,v,w="X","Y","w"
    congruent=mlib.E("X Y w",all_of(op(x,y,u),op(y,x,v),op(w,v,u),el(B,w)))
    return G(y,imp(el(A,y),congruent))
def central_mod(A,Q,Z):
    return G(x,mlib.both(el(Z,x),con(el(A,x),commutes_mod(A,x,Q))))
def abelian_mod(A,B):
    return whole(A,lambda u:commutes_mod(A,u,B))
def subnormal(A,L):
    # Every intermediate overgroup K>L contains a proper normal subgroup
    # containing L. Intersecting a subnormal chain proves necessity.
    premise=all_of(subgroup(E),strict(L,E),subset(E,A))
    smaller=quantify(F,all_of(subgroup(F),normal(F,E),strict(F,E),subset(L,F)))
    return con(subset(L,A),quantify(E,imp(premise,smaller),True))
def perfect_mod(L,N):
    proper_normal=all_of(subgroup(E),normal(E,L),strict(E,L),subset(N,E))
    return quantify(E,imp(proper_normal,neg(abelian_mod(L,E))),True)
def simple_mod(L,Z):
    intermediate=all_of(subgroup(E),normal(E,L),subset(Z,E))
    return con(neg(abelian_mod(L,Z)),quantify(E,imp(intermediate,dis(subset(E,Z),subset(L,E))),True))
def component_type():
    # A=C_G(t), B=O_{2'}(A), C/B a component, D/B=Z(C/B).
    cent=G(x,mlib.both(el(A,x),commuting(t,x)))
    odd=core(A,B,E,lambda mask:neg(even(mask)))
    simple=quantify(D,all_of(subgroup(D),normal(D,C),subset(B,D),
                             central_mod(C,B,D),simple_mod(C,D)))
    layer=quantify(C,all_of(subgroup(C),subset(B,C),subnormal(A,C),perfect_mod(C,B),simple))
    return be(n,t,con(involution(t),quantify(A,all_of(subgroup(A),cent,quantify(B,con(odd,layer))))))

component=component_type()
charTwo=char_two()
thin=neg(rank_at_least(3))
three=con(rank_at_least(3),neg(rank_at_least(4)))
local=(component,charTwo,thin,three)
