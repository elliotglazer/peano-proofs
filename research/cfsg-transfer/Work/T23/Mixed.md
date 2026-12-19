# T23.M. Exclusion of a mixed abelian complement

**Theorem M.** Under [the project hypotheses](PROJECT.md), subject to
the explicit preceding local and catalogue inputs in
[Checks](Checks.md), the case
$$
    H/O_{3'}(H)=P\rtimes\Sigma,\qquad
    P\in\operatorname{Syl}_3(D),\qquad
    \Sigma=C_{2^a}\times C_2,\quad a\ge2                             \tag{M}
$$
is impossible. This applies without a restriction on $P'$ or its
exponent. It includes the extraspecial Sylow case in (M).
The universal inputs do not include this assertion for a smaller
ambient simple table.

This argument extends the abelian and elementary calculations in
[the assignment](../../PLAN-30.md). In particular
[SquareCenter](../../HighRank/three/SquareCenter.md) stops after
producing a sign. We give the subsequent proof including the
change of exponent in the three-label comparison.
The working dependencies below are internal mathematical inputs,
with their scope recorded separately from that of this extension.

## 1. Actual lifts and the controlled centre

Put $Q=O_2(H)$, $K=O_{3'}(H)$, $U\in\operatorname{Syl}_2(K)$.
Then $1<Q\le U$. The map $N_H(U)\to D$ is onto by Sylow
conjugacy in $K$. The kernel modulo $U$ is an odd $3'$-group.
Choose a Sylow 3-subgroup in the preimage of $P$ in $N_H(U)$.
It maps isomorphically to $P$ and the normalizer of this lift in
$N_H(U)$ still surjects onto $D$ by Sylow conjugacy and adjustment
by a member of the lift. Thus we can take a 2-group $T_1$ in that
normalizer mapping onto $\Sigma$. Denote the lifted group too by
$P$. Then
$$
 T=UT_1\in\operatorname{Syl}_2(H),\quad Y=UPT_1,\quad
 T/U=\Sigma,\quad Y/U=P\rtimes\Sigma .
$$
Indeed $T_1\cap K\le U$, by the odd kernel modulo $U$, and it
centralizes $P$ by injectivity on $P$. No element order in $T_1$
is inferred from its order modulo $U$. The projection
$\pi:T\to\Sigma$ extends to $H$ by quotienting $D$ by $P$.
The action of $\Sigma$ on $P$ is faithful since its kernel would
be a normal $3'$-subgroup in $D$. Also $P=[P,\Sigma]$ since an
invariant line quotient on the Frattini space with trivial action
would give a quotient $C_3$ of $H$. Such a quotient is impossible
by transfer to it from the perfect $G$. On any nontrivial $x\in P$
the orbit of the coset $H$ contributes $x$ to transfer and every
other orbit of $\langle x\rangle$ is free by strong embedding.

The full 2-local $N_G(U)$ lies in $H$ by $P$. Its 2-core is $U$,
by its map onto $D$ and $O_2(D)=1$. Thus $C_G(U)\le U$. In particular
$$
 V=\Omega_1 Z(Q),\quad A=\Omega_1 Z(U)=C_V(U),\quad
                    Z=\Omega_1 Z(T)=C_A(T).
$$
Here $A\le Q$ by characteristic two for $H$. The action on $A$
factors through $P\rtimes\Sigma$ on $Y$.

Write $s$ for the unique involution in $\Sigma^2$.
[VisibleSquare](../../HighRank/three/VisibleSquare.md) gives
$[P,s]\le C_P(A)$. Its hypotheses are the lifts above, the local
containment and the rank-three condition for
[Twice](../../HighRank/three/Twice.md). The nonzero group $[P,s]$
cannot be cyclic, since a square root normalizes it whereas the
2-part of the automorphism group of a cyclic 3-group has order
two. Indeed $[P,s,s]=[P,s]$ by coprime action. Thus $C_P(A)$ has
elementary rank at least two. It follows that every nonidentity
subgroup of $A$ has full normalizer contained in $H$. Consequently
$N_G(T)\le H$ and $T$ is Sylow in $G$ by the normalizer condition.

Take $X$ minimal escaping over $T$ in an escaping 2-local by
[Primitive §4](../../HighRank/three/Primitive.md), and write
$$
 R_X=O_2(X),\quad M=X\cap H,\quad E=\langle Z^X\rangle .
$$
Below $R_X$ is abbreviated $R$ only within this local argument.
This $R$ is a 2-group. Then $E\le\Omega_1 Z(R)$ by characteristic
two, $C_T(E)=R$ by the core calculation, and $3\nmid|C_G(E)|$
since any $x\in X\setminus M$ gives two distinct $H$-labels whose
intersection contains $C_G(E)$. In particular $P$ acts faithfully
on any $P$-stable module containing the subgroup $E$ as actual
elements of $G$. By [SquareCrossing](../../HighRank/three/SquareCrossing.md),
$$
                              E\le U .                               \tag{1}
$$
That argument uses just the elementary sign axes for
$\Omega_1\Sigma$ and treats the possible interchange of two four-groups
in the dihedral case, without assuming that the square root fixes
each axis. We use precisely (1).

## 2. Completing the determination of $A$

If $P$ does not centralize $A$, there is a sign quotient of
$P_0=P/C_P(A)$ under $\Sigma$. We detail this step to specify the
part used from SquareCenter. If $P_0$ is cyclic the assertion follows
immediately. Otherwise set
$$
 I=C_\Sigma(P_0),\quad U_*=\pi^{-1}(I)\cap T,\quad
 A_*=C_A(I)=\Omega_1 Z(U_*),\quad S_*=\Sigma/I .
$$
The equality uses $C_G(U)\le U$. The $P_0$-action on $A_*$ is
faithful. For any nontrivial $p\in P_0$, $[A,p]$ is $I$-invariant
and contains a nonzero $I$-fixed vector, which cannot be fixed
by $p$ by coprime splitting. Also $C_P(I)$ surjects onto $P_0$
by coprime lifting, so has rank at least two by noncyclicity.
It normalizes $U_*$ by its induced action on the preimage of $I$
in $Y$. Thus the normalizer of the join of all maximum-order
elementary subgroups of $U_*$ lies in $H$ by containment.

Some nontrivial elementary subgroup $B\le S_*$ has
$d_{A_*}(B)\le r_2(B)$, where $d$ denotes fixed codimension.
Otherwise every maximum elementary subgroup of $T$ lies in $U_*$
by replacing it with its intersection with $U_*$ times $A_*$.
Some such subgroup $L$ leaves $R$, since otherwise their join is
also the corresponding characteristic subgroup of $R$, impossible
by the preceding normalizer containment. Comparing with $(L\cap R)E$
gives the offender of [Primitive §§1–3](../../HighRank/three/Primitive.md).
The argument of [Natural §3](../../HighRank/three/Natural.md)
through the natural quotient gives $X/R=\operatorname{SL}_2(q)$,
$q=2^n$, $n$ odd, $E$ natural, $M=N_X(T)$, and $LR=T$.
The zero fixed summand follows here from $3\nmid|C_G(E)|$ together
with control at every nonzero member of $Z$. The last assertion
$LR=T$ is the full-translation consequence for this offender.
In particular $R$ surjects onto $S_*$.

For this application the comparison of
[CentralStrict §§1–3](../../HighRank/three/CentralStrict.md)
can be shortened. If the image of $E$ in $S_*$ is nonzero, its
displacement on $A_*$ is at most $n$ since $A_*\cap R$ fixes it.
If $A_*\le R$ there would be no displacement. Otherwise a nontrivial
translation from $A_*$ centralizes $E\cap U_*$, so $E\cap U_*=Z$,
giving image rank $n$, again impossible. Thus $E\le U_*$ and
$A_*\le R$. Transport these objects to all labels by $X$, as the
projection extends to an abelian quotient of $H$. At different labels
the displacement of $A_{*j}$ on $A_{*i}$ is at most the rank of
the image of $A_{*i}$ modulo $U_{*j}$. The reversed bound and strict
displacement imply zero images at both labels. Thus $F=\langle A_*^X\rangle$
is elementary and contains $E$.

At label $i$, $L$ is transitive on the other labels. If $k$ is the
rank of the image of $L\cap R$ modulo $U_{*j}$ at $j\ne i$, then
$$
  n+d_{A_{*j}}(L\cap R)\le d_F(L)
       \le\log_2 |L:C_L(F)|\le n+k.
$$
For the lower bound, the fixed space on $A_{*j}$ of $L\cap R$
contains $Z_j$ of dimension $n$ whereas $C_F(L)$ misses $Z_j$
off zero. For the upper bounds use $C_L(F)F$ and transitivity of
the abelian $L$ on the other labels. Thus $k=0$ and
$F=E+C_F(L)$, $A_{*j}=Z_j+(A_{*j}\cap C_F(L))$. The latter
intersection must be zero since its nonzero members have centralizers
in $H_j$ and $L$ moves the label $j$. Hence $A_{*j}=Z_j$ for each
label, so $R$ fixes $A_*$, impossible since $S_*$ acts faithfully
on $P_0$ and $P_0=[P_0,S_*]\ne1$.

On $A_*$ apply [Elementary §1](../../HighRank/three/Elementary.md)
to $B$ acting faithfully on $P_0$, and the weight count of
[Natural §1](Natural.md) to the order-three layer of the invariant
self-centralizing abelian normal subgroup so obtained. Equality is
necessary. Thus some member of $B$ acts as a transvection normalizing
and moving $P_0$. Its $P_0$-conjugates have pairwise products of odd
order. Distinct transvections then have cross evaluations both one,
by the two-dimensional calculation in
[VisibleSquare §1](../../HighRank/three/VisibleSquare.md). There are
exactly three, as follows also by conjugating one pair by a member
of the pair, which gives the sum of their displacement vectors and
the sum of their functionals. A fourth transvection could not
evaluate to one on all three vectors. The group $P_0$ is transitive
on them, and $\Sigma$ preserves the set since the image $S_*$ is
abelian. This gives a nontrivial cyclic quotient of order three of
$P_0$, with $\Sigma$ acting by a nontrivial sign $\alpha$.
Together with the cyclic case this proves the sign assertion.

This yields a surjection $H\to S_3$ through $D$. We use the actual
class assertion of [Dihedral §§1–2](../../HighRank/three/Dihedral.md).
For precision if $\mu,\eta$ are the degree-two and sign rows of
$S_3$, inducing $\mu-1-\eta$ after inflation gives
$-1+\chi-\psi$, where $\chi,\psi$ are distinct irreducibles of
consecutive degrees $d,d-1$. Indeed the support is 3-singular, so
induction preserves the squared norm three by strong embedding,
and the principal coefficient is $-1$. For an involution $z$ set
$h(z)$ equal to the number of cosets $Hg$ with $gzg^{-1}\in H$
having negative sign. Then
$$
              \frac{(d-\chi(z))^2}{d(d-1)}
                      =\frac{2h(z)^2}{[G:H]}.                        \tag{2}
$$
The average on products of two independent elements of its class
is the negative of the left side by the class scalar and vanishing
at $z$. For each supporting coset both involutions belong to the
corresponding conjugate of $H$, as they invert the nontrivial
3-part of their product. Among those having negative sign the
images are independent uniform reflections. Their product is a
uniform rotation, giving average $-2$ on the local virtual row.
Double counting gives (2), including all lifts in every $H$-class.
The left side is nonzero by simplicity. Thus every involution class
has a member in $T$ of negative sign. This is an existence assertion
on the actual group, independent of the order of any prior lift.

Suppose $\dim A\ge3$ and fix $1\ne z\in Z$. Choose $y=z^g\in T$
of negative sign by (2), arranging $C_T(y)$ Sylow in $C_H(y)$
by $H$-conjugation, which preserves the sign. Since $z\in Q$ and
$y\notin K$, $g\notin H$. There is a $v\in A$ moved by $y$ and
fixed by the preimage of $\ker\alpha$. In fact lift a nonzero
vector of the sign quotient to $P_0$ fixed by $\ker\alpha$ by
coprime action. Its difference under the involution $\pi(y)$ is
nonidentity and inverted. On a nontrivial weight of its cyclic group
over a binary splitting field take a nonzero vector fixed by
$\ker\alpha$. The operator $\pi(y)$ interchanges this weight and its
distinct opposite, so the fixed spaces already differ over the binary field.

Now $z\in C_G(y)\le H^g$. Adjust $g$ on the left by a member of
$C_H(z)$ to have $z\in T^g$, using $T^g$ Sylow in $C_{H^g}(y)$.
Then $C_{A^g}(z)$ has dimension at least two by the involution
rank bound. Take $c$ there independent of $y$. As $C_G(z)\le H$,
$c\in C_H(y)$. Conjugate $c$ into $C_T(y)$ by $C_H(y)\le H^g$.
Both $c$ and $cy$ retain centralizers contained in $H^g$.
One has positive sign, so fixes $v$, whence $v\in H^g$.
Now $1\ne[v,y]\in A\cap V^g$ implies $V^g\le H$ by control.
This elementary group is normal in $C_H(y)$ and hence contained
in $C_T(y)$. Thus $v$ acts as a transvection on $V^g$, since it
fixes the positive kernel there and moves $y$.

By the triangularity argument of
[TransferLine §1](../../HighRank/three/TransferLine.md), an involution
in $H$ acting as a transvection on $V$ sends $A$ into $A$.
Indeed its conjugates under the image of $K$ have products of order
prime to three. In the directed graph of nonzero cross evaluations
on these conjugates, a two-cycle would give order three. A shortest
longer cycle shortens on replacing the second operator by its
conjugate under the first, still among the conjugates since $K$
is normal. In transvection notation $1+u_i f_i$ with $i\to j$
if $f_i(u_j)=1$, the replacement has vector $u_1+u_2$, functional
$f_2$, and receives the last arrow by minimality. Thus the operators
are triangular on the ordered displacement vectors and generate
a 2-group. Their pairwise products lie in the normal 2-core of the
image of $K$, which lies in the image of $U$ and fixes $A$.
Some $K$-conjugate is in $Y$ by $H=KY$ after Sylow conjugacy, and
it preserves $A$. This proves the assertion without fixing $A$
pointwise. Apply it in $H^g$. It gives $[v,y]\in A^g$, contrary
to $A^g\cap A=1$. We have proved the dichotomy
$$
    [A,P]=1\quad\hbox{or}\quad
    |A|=4,\quad P\text{ transitive on }A^\#,\quad
    |Z|=2,\quad Y\text{ induces }S_3\text{ on }A .                  \tag{3}
$$
The last assertion follows from $P=[P,\Sigma]$ and
$\operatorname{GL}_2(2)=S_3$.

## 3. The moving plane in the natural case

An offender on $E$ gives the natural action as in §2. In the first
case of (3) this contradicts [Claim N](Natural.md). In the second
case $q=2$, $|E|=4$ and $M=T$. We verify the use of
[MovingPair](../../HighRank/three/MovingPair.md) and
[MovingNatural](../../HighRank/three/MovingNatural.md) since the
quotient may have elements of order greater than two.

First the comparison (N1) with $A_i$ replacing $Z_i$ holds for
elementary $W_i$ with $A_i\le W_i\le U_i$, normal in $Y_i$,
$[W_i,U_i]\le A_i$ and $C_{P_i}(W_i)=1$, assuming the mutual
edge containments. Here are the changes.
A transvection on such a $W_i$ induced by an involution $x\in T_i$
outside $U_i$ has its displacement line centralized by a three of
$Y_i$. On the sum of simple factors of $W_i$, $U_i$ acts trivially
and $P_i$ still acts faithfully by triangularity. Since $\pi_i(x)$
moves $P_i$, some $xx^p$, $p\in P_i$, acts nontrivially there.
This product belongs to $U_i P_i$ and its action on the factors
has odd order. Thus the two transvections have cross evaluations
one and their product acts with order three on $W_i$, with a moving
plane containing the first displacement. Its odd part lies in a
Sylow three of $Y_i$, with order exactly three by faithfulness
there. Its centralizer in that Sylow has rank at least two, by
adjoining a central line when necessary, and hence has nontrivial
kernel on the moving plane. This proves the assertion.

For $x\in A_j^\#$, $[W_i,x]\le Z_j$. If $x\in U_i$ this also lies
in $A_i$, hence vanishes. Otherwise the preceding assertion and
control of $Z_j$ again force it to vanish. Since $C_{T_i}(W_i)\le U_i$
by the same simple-factor argument, $A_j\le U_i$ and in fact
$[A_j,W_i]=1$ at both labels. On $V_i=W_i/A_i$ the elementary image
$S_i=\pi_i(W_j)$ centralizes $A_i$ and acts faithfully by conjugation
on the image of $P_i$ on $V_i$, since the two actions on the layers
are jointly faithful on $P_i$. The ordinary lower bound
$d_{V_i}(S_i)\ge r_2(S_i)$ follows on that image from the orbit
argument of §2.

For $w\in W_i\setminus A_i$ the stabilizer of $wA_i$ in $P_i$
has a $U_i$-conjugate fixing $w$. If it fixes $A_i$ this holds by
oddness. Otherwise it acts irreducibly on $A_i$, so the nonzero
invariant space $[w,U_i]$ is all of $A_i$ and the $U_i$-orbit is
the full coset, which has a fixed point by averaging. Thus in
[Natural §1](Natural.md) the free-vector and fixed-plane tests
on the smaller space lift as required. The invariant triple used
in the free-vector argument is for $S_i$ acting on the original
$P_i$, where it acts faithfully. At equality the transvections
on $V_i$ moving the image of $P_i$ have a three-element orbit
of displacement vectors as in §2, so each vector has a stabilizer
of index three and hence containing a plane. The two arguments
together prove (N1) for the moving plane.

Take $c$ of order three in $X$ and $z$ generating $Z$.
Then $E=\langle z,v=z^c\rangle$. We have $T=UR$, $[E,U]=Z$,
$[A,R]=Z$, $A\le R$ and $E\le Q$. These follow from (1),
$3\nmid|C_G(E)|$, (3) and the rank-one application of Binary as
in Natural §1. The planes $A,A^c,A^{c^2}$ in $R$ commute and are
pairwise disjoint off zero as they normalize one another and the
labels are distinct. In fact $A^c,A^{c^2}\le U$. To check this take
$x\in A^c$, write $x=ut$, $u\in U$, $t\in T_1$, so $t$ fixes $A$.
For $a\in A^\#\setminus\{z\}$ put
$W_a=\langle E^p:p\in P,\ z^p=a\rangle$. It is normalized by
$U,t$, with $[W_a,U]\le\langle a\rangle$, and commutes with $E$
by disjoint displacement lines. Thus $W_a\le R$ and
$[W_a,x]\le W_a\cap\langle v\rangle=1$, since $[v,U]=Z$.
The kernel $P_* = C_P(A)$ acts faithfully on $W_a/\langle a\rangle$
by oddness and the $3'$-centralizer of the generators. Since $t$
acts trivially on this quotient, it centralizes $P_*$, and it acts
trivially on $P/P_*$ since it fixes $A$. Hence it acts trivially
on $P$ by coprime lifting, proving $x\in U$. The other plane follows
in the same way.

As in Natural §1, if $\langle E^P\rangle$ is abelian it now contains
$A$ and meets the moving-plane comparison just proved. The same
nearest noncommuting pair, or a pair of generators in case of
nonabelianness, gives $[E,E^h]\ne1$ for some $h\in H$.
Thus $[E,E^h]=Z=Z^h$ and $w\in E^h\setminus Z$ has
$[v,w]=z$, $w\in Q\setminus R$. Take $s'\in A^c\setminus\langle v\rangle$.
Then $[s',w]\notin Z$ since $w$ interchanges the two opposite planes
and $v v^w=z$. Thus $s'\in U\setminus Q$, and it centralizes $z$.
We have exactly the inputs of [OneLine §5](../../HighRank/three/OneLine.md)
from its equation (6). To recall the calculation,
$[Q,s']Z\le\langle v,[s',w],z\rangle$ and $|Q:C_Q(s')|\le4$ by
$[R,s']\le\langle v\rangle$ and $Q=(Q\cap R)\langle w\rangle$.
As $z\in\Phi(Q)$ the rank on $Q/\Phi(Q)$ is at most two, hence
exactly two by Binary. Thus $\Phi(Q)\le C_Q(s')$. A rank-two
involution in $K/Q$ inverts a five by
[LargeCenter §3](../../HighRank/three/LargeCenter.md), with the same
simple-section hypotheses as in Natural §1. Take a lift $k$ of
this five from the normal closure of $s'$ in $K$, so $k$ fixes
$\Phi(Q)$. The two planes $[Q,s']Z/Z$ and its $k$-translate span an
irreducible four-space for $s'(s')^k$, since their span covers the
displacement on $Q/\Phi(Q)$ of a nontrivial five and has dimension
at most four. The groups lie in $\{u\in Q:[u,Q]\le Z\}$, by
$[E,Q],[E^h,Q]\le Z$ and $[s',w]=w^{s'}w$.
If the generated group is abelian, commutation with $w$ induces
a nonzero invariant functional, impossible. Otherwise squaring gives
a nondegenerate binary quadratic form by irreducibility of the
four-space and nonzero polar form. Its two complementary totally
singular planes give nine nonzero singular vectors, impossible since
the five acts freely off zero. This excludes the natural case.

## 4. The strict alternative

With no offender on $E$, every nonzero elementary subgroup $B\le T/R$
has $d_E(B)>r_2(B)$. Both alternatives in (3) are impossible by
[the strict comparison](Strict.md). This proves Theorem M.
