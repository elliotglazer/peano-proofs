# T23.N. A natural action when the Sylow quotient at two has mixed exponents

Use [the project hypotheses](PROJECT.md). For this argument, write
$Q=O_2(H)$, $U\in\operatorname{Syl}_2(K)$, and suppose
$$
 D=P\rtimes\Sigma,\qquad \Sigma=C_{2^a}\times C_2,\quad a\ge1,
 \qquad P\in\operatorname{Syl}_3(D).
$$
The action of $\Sigma$ on $P$ is faithful, since its kernel is normal
in $D$ and $O_{3'}(D)=1$. Take the lifts
$Y=UPT_1$, $T=UT_1\in\operatorname{Syl}_2(H)$ with $T_1$
normalizing $P,U$ as in [the main argument](Mixed.md). Here $P$
also denotes its isomorphic lift and $Y/U=P\rtimes\Sigma$.
Write $\pi:T\to\Sigma$ for projection,
$A=\Omega_1 Z(U)$ and $Z=\Omega_1 Z(T)$. Use $C_G(U)\le U$,
$Z=C_A(T)$ and $A\le Q$. Suppose $[P,A]=1$. Thus every nonzero
member of $A$ has centralizer contained in $H$, by local containment.

**Claim N.** Suppose $X$ is a minimal escape over $T$ as in
[Primitive §4](../../HighRank/three/Primitive.md) with
$R=O_2(X)$, $E=\langle Z^X\rangle\le U$, and
$$
 X/R=\operatorname{SL}_2(q),\quad q=2^n,\ n\ \text{odd},\qquad
 E\ \text{natural},\quad M=X\cap H=N_X(T).
$$
This is impossible. We use the two working inputs
[Binary](../../HighRank/three/Binary.md) and
[Subspace](../../HighRank/three/Subspace.md) on $K/Q$, as specified below.
The argument removes the elementary quotient hypothesis from the
fixed-centre natural comparison of [ClosePair](../../HighRank/three/ClosePair.md)
in this range. In particular it does not import the class-two exclusion at
the end of §5 of that note.

## 1. Lines, lifts and the return to one label

We give the details of the reduction to the small square forms in §§4–5.
In the natural action $R=C_T(E)$, $E\le\Omega_1 Z(R)$,
$Z=C_E(T)$ is a line of order $q$, and each nonidentity translation
has difference image $Z$. The distinct natural lines are transported by
$X$. Two corresponding $H$-labels are distinct, since $N_G(H)=H$
by strong embedding and the line stabilizer in $X$ is $M$. At distinct
labels $i,j$ we have $A_i\cap A_j=1$, since the centralizer of a common
nonzero member lies in both labels and contains a three. In particular
$3\nmid |C_G(E)|$, and every element of $E\setminus Z$ has
$3'$-centralizer in $H$. The torus of $M/R$ permutes the nonzero
translations transitively and $M$ preserves $U=T\cap K$. Thus $T=RU$,
for otherwise $U\le R$, $E\le A$, impossible.

We have $E\le Q$. In fact $Z\le Q$ and the torus on $E/Z$ leaves
only $E\cap Q=Z$ to exclude. Then $EQ/Q$ has rank $n$ on
$Q/\Phi(Q)$ and fixes the image of $Q\cap R$ of codimension at most
$n$, violating the factor two bound of Binary. Throughout, $K/Q$
has trivial 2-core since $O_2(K)=Q$ and acts faithfully by characteristic
two and the Frattini kernel test. It is a $3'$-group. Its elementary
5-rank is at most two by the coprime kernel $Q$ and prime selection in
$H$. Its simple sections have the certificates on sections of $H<G$
and hence meet the Suzuki condition of Binary and Subspace by
[ThreePrime](../../HighRank/three/ThreePrime.md).

For use here and in the strict case, the comparisons of ClosePair §§1–2
hold for the present $\Sigma$. Every acting group in §1 there can be
taken elementary, namely the actual image $S_i=\pi_i(W_j)$ when the
groups $W_i,W_j$ under comparison are elementary. In detail, suppose that
$$
 Z_i\le W_i\le U_i,\quad W_i\triangleleft Y_i,\quad
 [W_i,U_i]\le Z_i,\quad C_{P_i}(W_i)=1,\quad W_i\le T_j,
$$
and symmetrically, at distinct $H$-labels. On $V_i=W_i/Z_i$ the action
of $P_i$ is faithful by oddness and $[P_i,Z_i]=1$. Put
$V_{0i}=(W_i\cap U_j)Z_i/Z_i$, of codimension at most
$k_j=r_2(S_j)$. Since the two groups normalize each other,
$[V_i,S_i,S_i]=0$. Nonzero vectors in $[V_{0i},S_i]$ are free for
$P_i$, since they have representatives in $Z_j$ with centralizer
contained in $H_j$ and a stabilizer of the coset would fix the
representative by oddness.

For clarity, the weight arguments here use
[Code §1](../../HighRank/three/Code.md) only on $P_i\rtimes S_i$.
Its invariant elementary triple contains the order-three layer of a
self-centralizing invariant abelian normal subgroup. Such a subgroup
exists by taking an invariant maximal normal abelian subgroup and
adjoining a sign line from the centre of its centralizer modulo it
if necessary. Its order-three layer detects $S_i$, by the sign
argument of [Elementary §1](../../HighRank/three/Elementary.md).
Thus on the individual ternary character spaces over $\mathbf F_4$
the nontrivial orbit ranks sum to at least $k_i$ and an orbit of size
$2^b$ costs at least $2^b-1$ fixed codimensions. In particular
$d_{V_i}(S_i)\ge k_i$.

A nonzero free vector needs at least three independent weights in its
support. If $[V_{0i},s]\ne0$, deleting one orbit of two opposite
weight pairs exchanged under $s$, or two contributing single pairs,
costs at least two displacements and the remaining projection of
$[V_{0i},s]$ is injective. Hence $d_{V_i}(s)\ge\dim[V_{0i},s]+2$.
Further, if $[V_{0i},S_i]\ne0$ then $k_i=1$. Indeed quadraticity
allows only orbits of one or two individual weights. On an exchanged
pair the weight stabilizer acts trivially, since its difference would
otherwise be moved by the exchange. In a sign basis of the triple each
weight moved by $S_i$ uses, apart from fixed axes, axes of a single
nontrivial sign. For a fixed $v\in V_{0i}$ moved by $S_i$, each $s$
moving $v$ must therefore negate every occurring nontrivial sign of
the triple for the displacement to have spanning support. Faithfulness
on the triple permits only one such $s$. Thus $k_i=1$ and $k_j\ge2$.
If $[V_{0i},S_i]=0$ we have $k_i\le k_j$. Reversal forces equality
and zero displacement on both smaller spaces.

If this common rank were positive, equality in the orbit count gives
a basis of single exchanges, each a transvection. Indeed all moving
orbits are pairs with multiplicity one and independent switches, with
all remaining spaces pointwise fixed. By binary descent each such
pair consists of opposite weights. Lift the two bases in the opposite
$W$'s, and complete by generators of the kernels. Each commutator of
opposite generators projects to zero or to such a transvection line in
each $V$. Hence a plane of the corresponding triple fixes the projection
and, by oddness, the actual commutator at each label. Its centralizer
would lie in both labels and have order divisible by three if the
commutator were nonidentity. So the groups commute, inconsistent with
positive rank. We have proved
$$
                  W_i\le U_j,\quad W_j\le U_i,\quad [W_i,W_j]=1.       \tag{N1}
$$
The same proof works with $A_i$ replacing $Z_i$ in this comparison.

Put $W=\langle E^P\rangle$, $W^+=\langle E^{N_H(U)\cap N_H(Z)}\rangle$.
Both are contained in $Q$ and $W\le W^+$. If $W$ is abelian it is
elementary, normal in $Y$ and satisfies the conditions above at its own
label, since $[E^p,U]\le Z$ and $3\nmid|C_G(E)|$. Moreover
$C_T(W)\le U\cap R$ by faithfulness on $W/Z$ and $C_T(E)=R$.

There exists $h\in H$ with $[E,E^h]\ne1$. This is immediate if $W$ is
nonabelian. Otherwise use the cosets of $X,Y$ in $\langle X,Y\rangle$
with edges the cosets of $T$, carrying $W$ at the $Y$-vertices.
All transports commuting would make their join a nontrivial 2-group
normalized by $P$ and $X$, impossible by containment. Choose two closest
noncommuting transports. Each group passes along the path to the edge at
the opposite end. At an intermediate $Y$-vertex it centralizes the local
$W$ and so lies in the local $U$, by the previous centralizer calculation
inside the incoming edge. At an $X$-vertex it centralizes $E$, which
lies in the preceding $W$, and so lies in the local $R$. These normal
subgroups belong to every incident edge stabilizer. Now (N1) makes
the two $H$-labels equal. Conjugating back two noncommuting generators
and using $N_G(H)=H$ proves the assertion. Since $E,E^h\le Q$,
the two reciprocal natural actions give
$$
              [E,E^h]=Z=Z^h,\quad E^h R=T.                          \tag{N2}
$$
Indeed each nontrivial action has the full displacement line and
$C_{E^h}(E)=Z^h$. If $W^+$ is nonabelian, we can and do choose
$h\in N_H(U)\cap N_H(Z)$ directly from its definition.

## 2. The three-label case with abelian $W^+$

Suppose $W^+$ abelian. Transport it to $W_i$ at the $q+1$ lines of $E$.
This is well defined since $M$ normalizes $U,Z$. We have $W_i\le R$
since $W_i$ centralizes $E$. By (N1) the groups commute and
$W_j\le U_i$ for all $i,j$. Their join is normal in $X$. Write
$W_*=\bigcap_i W_i$ and $R_i=R\cap U_i$.
Then
$$
 W_j\cap Q_i=W_*\quad(i\ne j),\qquad
             c=\log_2|W_i:W_*|\le n+1.                              \tag{N3}
$$
For the first equality, translations at $i$ lifted in $E^{h_i}\le Q_i$
by (N2) change members of $W_j\cap Q_i$ only by members of $Z_i\le E$.
They reach every label other than $i$. Apply this again using a third
label to obtain membership in $W_i$ too. The reverse inclusion uses
$W_i\le Q_i$.

Apply Subspace to the image of $W_j$ on $Q_i/\Phi(Q_i)$ through
$K_i/Q_i$. Its action is quadratic since the join above is elementary
and normalized by $Q_i\le X$. The image of $Q_i\cap U_j$ has codimension
at most $n+2$. First intersect with $R$, losing at most $n$. Then
the quotient by the intersection with $U_j$ embeds in $R/R_j\simeq
\Sigma$, so loses at most two in any elementary quotient. This is
a generator count for an abelian group, independent of its exponent.
The total displacement on that subspace lies in the image of $Z_j$,
giving $2c\le 2n+2$.

Let $q=2$. For $i\ne j$, if $R_i$ acts nontrivially on $W_*$, its
displacement is in $Z_i$ and the action factors through
$S=\pi_j(R_i)$ since $R_i\cap R_j$ centralizes $W_*$. We claim that
$d_{W_*}(R_i)\le1$. The action is by shears into the fixed line $Z_i$.
If its fixed codimension were greater than one, the homomorphism
$S\to\operatorname{Hom}(W_*,Z_i)$ given by differences would have
rank two. As a subgroup of $C_{2^a}\times C_2$ of rank two, $S$ has
a direct factor of order two, by projecting on the first factor
or counting involutions in the squares. Consequently $S_0=\Omega_1 S$
has rank two and acts nontrivially even on $W_*/Z_j$.

Here are details of the short line test from ClosePair §1. Put
$V=W_j/Z_j$, $V_0=W_*/Z_j$. The nonzero space $[V_0,S_0]$ is the
line $E/Z_j$, free off zero for $P_j$. Choose $s$ moving $V_0$.
Then $d_V(s)\ge3$ by the support count in §1, with equality by
$\operatorname{codim} V_0\le2$. Thus $C_V(s)\le V_0$ and
$[V,s]\le V_0$. The operators $(s-1)(t-1)$, $t\in S_0$, vanish.
Their images are in the free line, so are zero on an orbit of at
most two binary pairs or on the fixed part of the triple. On an
orbit of four distinct pairs the operator has rank at least two,
since the projection from a pair back to itself is the identity.
Thus $[V,S_0]\le C_V(s)\le V_0$, and the same test now applies to any
product of two differences. Quadraticity and §1 give rank one for
$S_0$, a contradiction. This proves the claim **without** requiring
an elementary lift of $S$.

Now $C_{W_*}(R_i)\cap C_{W_*}(R_j)=E$. Indeed choose
$u_i\in U_i\setminus R_i$, $u_j\in U_j\setminus R_j$. The map
$E\to Z_i\times Z_j$ by the two commutators is an isomorphism by
the distinct natural fixed lines. Adjust any member centralizing
both kernels by an element of $E$ to centralize $U_i,U_j$, and use
$A_i\cap A_j=1$. Thus $\dim W_*\le4$. But the faithful action of
a ternary triple on $W_j/Z_j$ requires at least six dimensions by
independent opposite pairs. Hence $\dim W_*\ge7-c\ge5$.
This rules out abelian $W^+$ at $q=2$.

## 3. Coordinates of arbitrary exponent and the other abelian return

Put $J=\bigcap_i R_i$. Each $T_i$ acts trivially on $R/R_i$,
and $M_i$ does as well by the abelian projection from $H_i$.
Thus $R/J$ embeds, equivariantly, as a subgroup of
$\Sigma^{q+1}$ with the natural permutation action of $X/R$.
The coordinate at $i$ uses the transport of $\pi$, independent of
choices by the same point-stabilizer invariance.

Write the coordinates additively. Let $F\le\Sigma$ be generated by
all pairwise differences of entries of image vectors. The image
contains every zero-sum vector with entries in $F$. In fact average
a vector over the pointwise stabilizer of two positions. Its order
$q-1$ is odd and division by this number is an integer operator
on $\Sigma$. This stabilizer is transitive on the remaining positions,
also at $q=2$. Subtract a permutation interchanging the two specified
positions. The result has just the original difference and its negative
in the two positions. Double transitivity proves the assertion. Subtracting
the mean of all $q+1$ coordinates of any vector leaves a zero-sum vector
with entries in $F$, so the image is the direct sum of this zero-sum
module and a subgroup of the constants.

Suppose $q\ge8$ and $W^+$ abelian. Every member of $R$ with two zero
coordinates centralizes $W_*$, by membership in two distinct kernels,
whose displacements lie in disjoint lines. Thus the preimage of the
whole zero-sum summand centralizes $W_*$, using the two-position generators.
If a vector vanishes at $i$, its constant part lies in $F$, so adding
a zero-sum vector can make it vanish at a second position while retaining
zero at $i$. Hence every $R_i$ centralizes $W_*$.
As $[R,U_i]\le R_i$, the actions of $R,U_i$ commute on $W_*$.
Also $[W_*,U_i]\le Z_i$ is fixed by $R$. Thus $[W_*,R]$ centralizes
every $U_i$ and lies in every $A_i$, so vanishes.

On $V=W_i/Z_i$ this gives $d_V(\Sigma)\le n+1$ by (N3) and
$T_i=RU_i$. But $E/Z_i$ has dimension $n$ and is fixed by $\Sigma$
and free off zero for $P_i$. Use the invariant triple of §1 for
$\Omega_1\Sigma$ and choose two axes with independent signs.
Over $\mathbf F_4$ the projection of $E/Z_i$ onto the sum of the
individual weight orbits nontrivial on either specified axis is
injective for that axis, because its kernel consists of vectors fixed
by the axis. Injectivity over the binary field persists after extension.
On each orbit the fixed dimension is at most the dimension of one
weight space. Thus for each axis these dimensions sum to at least $n$.
The orbit length minus one is at least the number of the two axes
detected there, by independence. Summing gives
$d_V(\Omega_1\Sigma)\ge2n$, a contradiction.

## 4. The noncommuting return at three labels

Suppose $q=2$ and $W^+$ nonabelian. By (N2) there are involutions
$b_i\in U_i$ representing the transpositions at the labels, with
$U_i=R_i\langle b_i\rangle$ and $[U_i,b_i]\le Z_i$.
Since $E\le J$ the image of $R_i$ is fixed by its transposition.
In §3 the vectors $(0,a,-a)$ for $a\in F$ are among these images,
so $2F=0$. A vector vanishing at the first coordinate has the form
$(0,a,a)$ with $a\in F$ by taking the difference with that coordinate.
Thus the image of $R_i$ is exactly this copy $f_i(F)$, and
$R^+=\langle R_i\rangle$ maps onto the zero-sum part with kernel $J$.
In particular $|U_i:J|\le8$.

We recall why $J$ is elementary and $U_i'\le Z_i$, retaining the
argument of ClosePair §5 on the now binary zero-sum part.
Commutation with $b_i,b_j$ for distinct labels gives an isomorphism
$E\to Z_i\times Z_j$ as in §2. Thus
$J=E\times C_J(\langle b_i,b_j\rangle)$ by $E\le Z(J)$ and
$[J,b_i]\le Z_i$, $[J,b_j]\le Z_j$. In particular $\Phi(J)\cap E=1$.
The normal closure $B=\langle b_i^X\rangle$ centralizes $J/E$ and
projects onto $S_3$. Hence $R^+\le[R,B]J$, since each $f_i(a)$
is a difference of two permuted vectors $f_j(a),f_k(a)$.
If $\Phi(J)\ne1$, any nonidentity member of
$\Phi(J)\cap\Omega_1 Z(J)$ is fixed by every $b_i$ and by $[R,B]$
by their action modulo $E$. Such a member would belong to all the
$A_i$, impossible. This proves $J$ elementary.

The map $(R^+/J)^2\to J/E$ induced by commutation is well defined
and alternating bilinear by $[R^+,J]\le E$. Every $b_i$ fixes its
values. Its restriction to $f_i(F)^2$ is zero, since
$f_i(d)=f_j(d)+f_k(d)$ and the two resulting values agree under
$b_i$. Thus $R_i'\le E$, fixed pointwise by $b_i$ since $[R_i,b_i]$
is central in $U_i$. This gives $U_i'\le Z_i$.

Work at the original label. Since $[E,U]=Z$, we have $U'=Z$ of order
two. Put $C_0=Z(U)$. The commutator gives $U/C_0$ a nondegenerate
alternating binary form. The abelian group $J C_0/C_0$ is totally
isotropic, so the dimension is at most $2\log_2|U:J|\le6$.
On the other hand $P$ acts faithfully there. It fixes $C_0$
pointwise by oddness and fixation of $A$, and any kernel also on
$U/C_0$ acts by central differences of 2-power order and so centralizes
$U$. Since $C_G(U)\le U$ this kernel is trivial. A ternary triple
requires dimension at least six. Equality forces $C_0\le J$ and
$\dim J/C_0=3$.

In particular $C_0$ is elementary, and the square map from $U/C_0$
to $C_0$ is well defined. Its reduction modulo $Z$ is linear and
$P$-invariant, hence zero since the six dimensions are exactly
three independent pairs of nontrivial opposite weights for a triple.
The square map therefore gives a quadratic form with values in $Z$.
The three corresponding binary planes are pairwise perpendicular by
invariance of the bilinear form, since distinct pairs cannot pair
nontrivially. Each plane is nondegenerate and an element of order
three cycles its nonzero vectors. The quadratic form must take
value one on all three, since the all-zero restriction would have zero
polar form. There are consequently $1+3\cdot3^2=28$ singular vectors
including zero on the six-space.

But $J/C_0$ is a totally singular three-space. Splitting off a paired
vector to any nonzero vector in this space and adjusting the partner
by that vector to make it singular produces a hyperbolic plane, with
a totally singular two-space in its orthogonal complement.
Iteration gives the form $x\cdot y$ on two binary triples, with
$8+7\cdot4=36$ singular vectors. This is the contradiction at two.

## 5. The noncommuting return at larger fields

For $q\ge8$ choose the entire elementary group $B_i=E^{h_i}$ of (N2)
at each label. We have $U_i=R_i B_i$, $[U_i,B_i]\le Z_i$ and
$B_i\cap R_i=Z_i$. The translations at $i$ therefore fix the image of
$R_i$ in §3. A nonzero two-position difference away from $i$ cannot be
fixed by this transitive action on $q>2$ positions. Hence $F=0$ and
$J=R_i$ at all labels. Since $B_i$ fixes $\Phi(J)$ pointwise by the
central involution displacements on $J$, any nonzero member of
$\Phi(J)\cap\Omega_1 Z(J)$ would lie in every $A_i$. Thus $J$ is
elementary.

Write $U=JB$ at the original label. Some $p\in P$ moves $J$, for
otherwise the full normalizer of $J\ne1$ contains $X$ and $P$,
contrary to containment. Each element outside $J$ has displacement
onto the entire line $Z$ on $E\le J$, so its centralizer in
$J$ has index at least $q$. Since $|U:J|=q$ and $J^p$ is abelian,
$|J:J\cap J^p|=q$ and $U=J J^p$. Consequently $Z(U)=J\cap J^p$.
Indeed this intersection is central, and the displacement test excludes
a central element outside $J$ or outside $J^p$.

Now $E\cap Z(U)=Z$ and $|E:Z|=q$, so $J=E Z(U)$. The elementary
groups $E,B$ give the two coordinate axes of $U/Z(U)$ of order $q$
each. The centre is elementary. The square map has values in $Z$ and
in the translation coordinates is precisely
$$
                   (x,y)\longmapsto xy\qquad (x,y\in\mathbf F_q).
$$
This follows by squaring the product of two involutions and using the
natural action of $B/Z$ on $E$. Again $P$ fixes the centre and acts
faithfully on the quotient. A linear map preserving the square map
permutes the two axes since their union is the zero set, with each
axis a maximal subspace in it. The odd group $P$ fixes the axes
separately, so its elements are $(x,y)\mapsto (a(x),b(y))$ with
$a(x)b(y)=xy$. Taking $x=1$ and $y=1$ shows that these are mutually
inverse scalar multiplications. This cyclic group cannot contain a
ternary triple. Claim N follows.

All comparisons use finite subgroups, transported maps and finite-field
matrices. In particular the two counts in §4 are direct identities,
and the action in §5 is obtained on the original Sylow subgroup without
a splitting hypothesis. See [Checks](Checks.md) for the arithmetic
bounds and dependency ledger.
