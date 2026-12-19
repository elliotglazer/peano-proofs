# Strong closure without centrality

## 1. Inductive setting

The target is the following reduction. Let $G$ be finite
nonabelian simple with a nonidentity elementary abelian
subgroup $A$ strongly closed in a Sylow 2-subgroup $P$.
Then $A\le Z(P)$. In conjunction with the central case
this leaves exactly the alternatives in
[ClosedCoordinates §1](../outer/ClosedCoordinates.md).
For an abelian strongly closed subgroup it suffices to
apply the assertion to its elements of square one.
Indeed in the resulting models all involutions of $P$
are in its center, and the subgroup of elements killed
by two is a single orbit apart from zero.

Here is the exact induction convention. Take a least-order
counterexample among simple groups, using the central
case and [AbelianGuide](AbelianGuide.md) as independent
inputs. Thus a proper simple section with a nonidentity
elementary abelian strongly closed subgroup has abelian
Sylow 2-subgroup, or is Suzuki or projective unitary
of dimension three over a field of even parameter. In
each case the given subgroup consists exactly of the
elements of square one in the Sylow subgroup. An even
field parameter and rank-one coordinates always refer
to the models of [II.2](../../Embedding/02-models.tex).
The proof uses only the rank-three centralizer reduction
for the abelian-Sylow alternative, without identifying
the ambient simple groups in that row.

We may assume $A$ minimal nonzero among elementary
abelian strongly closed subgroups contained in the
original one. Indeed the conclusions of the central
case when applied to such a minimal subgroup imply
the whole target in the models. Put
$$
       N=N_G(A),\qquad C=C_G(A),\qquad L=N/C .
$$
Every 2-subgroup containing $A$ normalizes it by
strong closure, so $P\le N$. Two conjugates of $A$
inside one 2-subgroup coincide. If $B,B^g\le A$,
match the copies $A,A^g$ by conjugacy inside
$C_G(B^g)$ using this fact. Thus $N$ controls fusion
on $A$, and $L$ acts irreducibly by minimality.
The rank $r$ of $A$ is at least two by
[III.1](../../RankTwo/01-isolation.tex), and $L$ is
even as we are assuming $A$ is not central in $P$.

Let $H<G$ contain $A$ and set $X=H/O(H)$. The image
of $A$ remains strongly closed in a Sylow 2-subgroup
$S$ through it. This follows by placing the actual
$A$ in a Sylow subgroup of $H$ over $S$, and matching
the conjugated elements over $S$ by its odd kernel.
The argument also shows strong closure in every
2-subgroup containing the indicated $A$.

## 2. The normal product

Use the normal product $D\prod J$ of
[FourLocal §1](FourLocal.md), where $D=O_2(X)$ and the
$J$ are the perfect central lifts in $C_X(D)$,
permuted by $X$. Its centralizer is contained in
$Z(D)$. These assertions about $X$ used only $O(X)=1$.
Put $Q=S\cap J$, a Sylow subgroup of $J$,
$Z=Z(J)$, $\bar J=J/Z$. The center $Z$ is a 2-group.

No $a\in A$ interchanges two such factors. Otherwise,
for $x\in Q$ the displacement $x^{-1}x^a$ belongs to
$A$ by strong closure. Its projection to the first simple
coordinate is the image of $x^{-1}$. Thus $Q/Z$ is
elementary abelian, by taking all $x\in Q$. Lift an element normalizing
$Q/Z$ in $\bar J$ and moving a central involution
there. Such an element exists by III.1 and fusion
between central Sylow elements via Sylow matching.
Indeed the notation $Q/Z$ is legitimate since $Z$
is a 2-group, and the full preimage of that normalizer
normalizes $Q$. Choose $x$ lifting the moved involution
and call the normalizer element $h\in J$. Conjugating
$x^{-1}x^a$ by $h$ changes only the first simple
coordinate. The resulting element still belongs to
$S$ and hence to $A$ by strong closure. But it no
longer centralizes $a$ on the two simple coordinates.
This is impossible.

Suppose $A$ acts nontrivially on $J$. Then the image
$\bar V$ of $A\cap J$ in $\bar J$ is nontrivial.
Otherwise $[A,Q]\le A\cap J\le Z$ gives centralization
of $\bar Q$. For any $a\in A$ acting nontrivially,
use III.1 on the abstract involution acting by $a$
in $\bar J\rtimes C_2$, exactly as in FourLocal §1.
The odd core is trivial, the abstract involution is
central in a Sylow subgroup and a distinct conjugate
in that subgroup gives a displacement $[a,g]\in Q$
with nontrivial image in $\bar Q$. Strong closure
puts this displacement in $A\cap J$, impossible.
Now $\bar V$ is strongly closed in $\bar Q$ since
every lift of that Sylow subgroup belongs to $Q$.
Thus apply the simple induction of §1.

The action of $A$ on $\bar J$ is inner by members
of $\bar V$. In the abelian Sylow case it centralizes
$\bar Q=\bar V$, so use [AbelianSlots §2](AbelianSlots.md).
In the two other cases the action fixes $\bar V$
pointwise and is trivial on $\bar Q/\bar V$ by
$[A,Q]\le A\cap J$. Use [SuzukiLines §1](SuzukiLines.md)
and [UnitaryLines §1](UnitaryLines.md). In the unitary
case triviality on the norm space excludes a reflection
as well as every nontrivial norm-one scalar. Thus the
action is inner by root elements whose squares are
trivial in the simple group, giving precisely $\bar V$.
An automorphism trivial on $J/Z$ is trivial on $J$ by
perfectness. We call such a nontrivially acted-on $J$
moving and use the projection
$$
       \rho_J:A\to\bar V,\qquad B_J=\ker\rho_J=C_A(J).
                                                                  \tag{1}
$$
This projection is onto by $A\cap J$. Each $A\cap J$
centralizes all other factors.

For completeness put $D_0=A\cap D$, which is normal in
$X$ by strong closure. After correcting an element of
$A$ by its coordinates in the $A\cap J$, the remainder
centralizes each component. It acts trivially on $D_0$
and on $D/D_0$ since $[A,D]\le D_0$. The subgroup of
$X$ centralizing the product of all components and
acting trivially on both sections of $D$ is a normal
2-subgroup. Indeed its action on $D$ is a 2-group,
as can be seen by the translations on each $D_0$-coset,
and the kernel belongs to $Z(D)$. Thus the remainder
lies in $D_0$. We have proved
$$
 A=D_0\prod_{J\ {\rm moving}}(A\cap J),\qquad
 X=\left(\prod_{J\ {\rm moving}}J\right)N_X(A).                \tag{2}
$$
For the second equality, match any conjugate of $A$
in the normal product to $A$ by putting it in the
chosen Sylow subgroup of that product. Use strong closure,
the normalization of $A$ by $D$, and the centralization
by the other components. In particular $A$ is normal
in $X$ if there is no moving component.

## 3. The central kernel exception

If $\bar Q$ is abelian then $Q=(A\cap J)Z$ is abelian.
Transfer detects $Z$, so perfectness gives $Z=1$.
Otherwise take the scalar torus of the Suzuki or
unitary model and lift a generator to an element $h$
of odd order in $N_J(Q)$. This normalizes $A\cap J$
by strong closure. It induces a Singer cycle on
$$
                        V=[A\cap J,h],
$$
since the torus is transitive on $\bar V^\#$ and
fixes $Z$ pointwise. Here $V\to\bar V$ is an
isomorphism by averaging. To check that this action
is realized on all of $A$, use (2). The subgroup
$D_0$ and the other factors are fixed, as is
$A\cap Z$. Thus $h$ normalizes $A$, acts as a
Singer cycle on $V$ and fixes $B_J$ pointwise, with
$A=B_J\oplus V$. The same assertion holds for a
lift of the Singer action in the abelian Sylow
alternative, by (2) and [AbelianSlots §§1–3](AbelianSlots.md).
In each case this action on $A$ lifts from $X$
to $N_H(A)$ by Sylow matching over the odd kernel.

In the two nonabelian rows let
$X_0=Q/(V Z)$, the additive first coordinate of
the root group. The commutator induces an invariant
binary bilinear map
$$
                      X_0\times V\longrightarrow\Omega_1(Z).
                                                                  \tag{3}
$$
Indeed all these commutators are central, $V$ is
abelian and $Z$ central. For the unitary case the
nontrivial norm-one torus acts freely on $X_0^\#$
and fixes $V$, so the map is zero. For the Suzuki
case the weights are $\lambda$ and $\lambda^{1+\theta}$
as in SuzukiLines §1. A trivial weight on the tensor
requires a sum of three binary digits, two distinct,
to vanish modulo $2^n-1$. This requires $n=3$ by
cyclic carrying: replacing an equal pair by the
next digit reduces the number of digits and a
nonempty sum of distinct cyclic positions is zero
only if all $n$ occur.

If (3) vanishes then $V$ is central in $Q$, and the
invariant pairing argument of [FixedLines §2](FixedLines.md)
on $Q/V$ followed by transfer proves $Z=1$. The only
possible exception therefore has simple quotient
$\mathrm{Sz}(8)$ and (3) nonzero. In this case the
image of (3) spans a space of dimension at most two.
Indeed in the coordinates $X_0,V=\mathbf F_8$, each
scalar coordinate of (3) has the form
$$
                (x,v)\longmapsto\operatorname{Tr}(c x^2v).
                                                                  \tag{4}
$$
The weights $1,5$ give this formula by expanding a
binary bilinear function in the conjugate monomials
and using $2+5=7$. The commutator of first coordinates
in the root group modulo $Z$ is $y z^4+z y^4$.
In $Q$ the commutators lie in $VZ$ and all triple
commutators are central. The three-term commutator
identity in class at most three therefore gives
$$
    \operatorname{Tr}\Bigl(c\sum_{\rm cyc}x^2(yz^4+zy^4)\Bigr)=0.
$$
This identity also follows by collecting the word
$xyz$ in reverse order in the two possible adjacent
interchange orders, since all weight-four commutators
vanish. The sum is the determinant on the three
elements $x,y,z$ with exponents $1,2,4$. For a
binary basis it is nonzero, since a nontrivial
linearized polynomial of degree at most four cannot
vanish throughout the field. Its square is itself,
so it equals 1. Thus $\operatorname{Tr}(c)=0$,
proving the dimension bound. If $Z\ne1$ then some
element of $Q$ acts on $A$ by a nonidentity shear
from $V$ into $B_J$ of rank at most two. Indeed $Q$
normalizes $A$, (3) is nonzero and all its values
belong to $A\cap Z$ by strong closure. This observation
will suffice, without a multiplier table.

## 4. Passing to another attachment

Write $H_a=C_G(a)$, $U_a=O(H_a)$, $X_a=H_a/U_a$
for $a\in A^\#$. A moving component at $a$ has
$a\in B_J$. For a distinct $b\in A^\#$ compare
$H_a\cap H_b$ through the two odd kernels, as in
[ClosedCoordinates §5](../outer/ClosedCoordinates.md).
The list of moving components after centralization
and odd-core removal is obtained by these rules.

1. If $b\in B_J$ retain $J$ and its projection (1).
2. For the nonsoluble rank-three alternative of
   AbelianSlots (1), if $\rho_J(b)\ne1$ retain its
   internal projective factor. Its fixed space in
   $A$ is $B_J\oplus\langle\rho_J(b)\rangle$, viewing
   the latter as an element of $A\cap J$ using
   $Z(J)=1$ there.
3. Otherwise the factor supplies no moving component.

The lists are complete by the fixed component result
of [LocalTransfer §§1–2](../outer/LocalTransfer.md).
Indeed $b$ normalizes every component by §2. When the
fixed group on a moving component with nontrivial
projection is soluble, so is its full central preimage,
and a subgroup of the central preimage cannot contribute
a perfect factor. For the other components the action
of $A$ itself is trivial. When a component is retained
whole its image commutes with the odd core and survives
injectively since its center is a 2-group. Thus the
fixed subgroup $B_J$, $A\cap J$ and all the actions on
this component are unchanged: for the intersection
assertion write $a'=jo$ with $a'\in A$, $j\in J$
and $o$ in the odd core. Since $J$ and the core commute,
the equality $(a')^2=1$ forces $o=1$. Comparisons
around any number of simultaneous zero coordinates
agree by lifting the simultaneous fixed groups through
the odd kernels.

In particular if the dimension $d=\dim\bar V$ is the
largest moving dimension anywhere in this list, the
component at $a$ occurs with the same data at **every**
member of $B_J^\#$. It cannot occur there as an
internal factor, which would require a larger moving
dimension three over a dimension two. Such a component
is unique at each of those points since its projection
is onto and trivial on the other component coordinates.
The lift of a Singer action in §3 is an element of $L$
fixing $B_J$ pointwise. When $J$ is simple its moving
space $V=A\cap J$ is intrinsic, including under the
stabilizer of $B_J$ in $L$.
