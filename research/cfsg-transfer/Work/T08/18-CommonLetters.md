# Common alternating letters and odd completion

## 1. The common centralizer

Continue with [AR](17-Alternating.md). We show how to
match the two letter identifications through the odd
kernels, including the action of elements that are odd
on each of two disjoint sets.

**Lemma AT.** For reciprocal doubles $b,x$ take
identifications (A1) on a common set of $m+4$ letters
$A,B,D$, of sizes $4,4,m-4$ respectively. We may choose
them so the images of $b,x$ are the same doubles on
$A,B$ in both identifications and the two maps agree
on $J=H_b\cap H_x$. Both maps there have kernel $O(J)$
and image
$$
       (D_8(A)\times D_8(B)\times S_D)^+ ,                    \tag{A5}
$$
where each dihedral group centralizes its indicated
double. Here (A1) at $b$ has extra four-set $A$, and
(A1) at $x$ has extra four-set $B$.

To prove the lemma use (A3) and lifting of fixed
groups, so each side gives the displayed image and
kernel, initially with separate names for the letters.
Write $V_A,V_B$ for the two regular fours. They are
identified individually on the two sides since
they are the images of $R_b\cap J,R_x\cap J$ by
(A4) and its proof. Label the fours compatibly.
Every automorphism of a regular four preserving the
distinguished double is induced by a relabelling
preserving that double: interchange its two other
doubles by a constituent transposition if needed.

The pure $A_D$ is also identified as a subgroup.
Indeed it centralizes the two fours and is generated
by elements of order three. On the other side those
elements therefore belong to the spare alternating
group, since the centralizers on the two four-sets
are their regular fours. Equality follows by order.
The induced isomorphism of the two copies of $A_D$
extends to an identification of the $S_D$ actions:
each projection of (A5) onto its $S_D$ is onto, and
the kernel of this projection is the centralizer
of the spare alternating group in (A5).

The actions on $D$ agree up to relabelling by
[alternating automorphisms](../../HighRank/balance/Alternating.md)
and [the four-letter calculation](../../B5/Alternating.md),
except possibly for $|D|=6$. In that case we show that
regular fours on four spare letters go to regular fours
on four spare letters. Lift such a four $T$ in $J$
and take $t\in T^\#$. Each member of $T^\#$ lies
in both $K_b,K_x$ since it projects into the pure
alternating subgroup and the corresponding indices
in its preimages are odd. All are doubles on both
sides, since the spare space has six letters. By
(A4) and (A3) at $t,b$, the full preimage of that
regular four **in** $H_t\cap H_b$ is contained in
$R_t$. In particular $T\le R_t$. Thus $T$ acts at
$x$ as a large crossing four, since $t$ is internal
at $x$. By AR its action there is regular on a
four-set, as claimed.

A transposition on six letters centralizes precisely
one regular four on four letters, the one on its
complement. A triple transposition centralizes three,
by choosing two of its pairs. These counts follow
because the centralizer of a regular four on its
four-set is that four itself. The isomorphism of
the two symmetric actions preserves parity, so sends
transpositions to transpositions. Adjacency of the
corresponding pairs is noncommutation. The stars at
the six letters are the only cliques of size five
since pairwise incident edges without a common vertex
form at most a triangle. This gives the required
relabelling also in degree six.

## 2. Removing a possible extra double

In the identification at $b$ put
$$
                 P_B=(1\times D_8(B)\times S_D)^+.
$$
This is the image of $C_{K_b}(x)$ by fixed lifting.
In the identification at $x$, its image has $A$-part
in $V_A$, since it centralizes $V_A$. Also its image
meets the pure $V_A$ trivially by the already established
identification of that group. We claim the $A$-part
of the image is always trivial.

It suffices to treat a transposition of the double $x$
on $B$ multiplied by a transposition on $D$, since
this element, $V_B$ and $A_D$ generate $P_B$. Take
a lift $E$ of $V_A$ in $J$ containing $b$. It lies
in $R_b$ and $K_x$, by the identified fours and
odd indices. Lift the chosen element to an involution
$y$ of $C_{K_b}(x)$ centralizing $E$. Indeed $E$
normalizes that subgroup and acts trivially on its
image at $b$, so parity and Sylow lifting apply.

In $H_x$ lift a three-cycle of $A$ in $M_x$, choosing
the lift $g$ to normalize $E$ by Sylow conjugacy over
$U_x$. Then $y^g\in K_{b^g}$ centralizes $E$. Since
$b^g\in E^\#\subset R_b$,
(C1) gives $y^g\in K_b$ as well. Both $y,y^g$ centralize
$x$, so their images at $x$ lie in the image of $P_B$.
Their difference is in the pure $V_A$, hence trivial.
A three-cycle has no nontrivial fixed point on $V_A$.
This proves the claim.

We have identified $P_B$ on both sides. For the chosen
generator its action by conjugation on $V_B$ is a
nonidentity transvection on both sides, so the two
$B$-parts are transpositions in $D_8(B)$ inducing that
action. Here their squares are one and their signs are
odd. These are the two constituent transpositions of
$x$. If necessary interchange them by conjugating the
labels on $B$ by an element of $V_B$. This fixes all
three double labels. The maps now agree on $P_B$.
The symmetric argument on $P_A$ does not change the
comparison on $P_B$. Since $P_A,P_B$ generate (A5),
this finishes AT.

## 3. Even flips

**Theorem AW.** There is an odd subgroup $W\le G$
normalized by $H_b$ and $H_x$ for a reciprocal pair
from AR and satisfying
$$
                       C_W(b)=U_b,\qquad C_W(x)=U_x .          \tag{A6}
$$

Use the identifications of AT. Choose $d=\lfloor(m+4)/2\rfloor$
disjoint pairs of letters, starting with the two pairs
$1,2$ of $b$, then the two pairs $3,4$ of $x$. Thus
$d\ge6$. The even flips of these pairs give a binary
space of dimension $d-1$ in (A5). Lift it in $J$
to an elementary group $V$ through $b,x$, using
centrality of both there and the odd kernel. Refer to
its vectors by their pair indices. Write $R$ for the
involutions flipping exactly two pairs, called edges.

The action of $N_G(V)$ contains all pair permutations.
Indeed at $b$, permutations of the pairs other than
$1,2$ are induced by even permutations of their letters
and lift in $H_b$ to the normalizer by Sylow conjugacy
over $U_b$. The same argument at $x$ gives permutations
of all indices other than $3,4$. By AT these are
actions on the same coordinates. The two sets overlap
and cover all indices, so their transpositions generate
the required symmetric group.

For distinct edges $y,z$ one has
$$
                         C_{U_y}(z)\le U_z .                 \tag{A7}
$$
By this symmetry we can take $z=b$ and $y$ either
the disjoint edge $x$ or the edge $\{1,3\}$. The
first assertion is (A3). In the second case $y$
projects to a transposition on $A$ and a transposition
on the $m$ letters at $b$. Its centralizer in $X_b$
has trivial odd core. Its projection into $S_m$
contains the alternating centralizer of a transposition
with at least six spare letters and is contained in
the symmetric centralizer, so the odd core projects
trivially by [the fixed-letter test](../../HighRank/balance/Alternating.md).
The kernel has 2-power order. Since $H_y\cap H_b$
surjects onto this centralizer and $C_{U_y}(b)$ is
normal odd in the intersection, we get (A7).

Apply [T12, sparse completion](../T12/01-SparseSignalizer.md)
with the values $U_y$ for $y\in R$. They are
$V$-invariant. A linear functional on $V$ is the
sum of coordinates over some set of pair indices.
Two such functionals partition the $d$ indices into
at most four classes by their two coefficients. Two
indices in the same class give a common zero edge.
For a single functional three indices in one class
give the three edges of an all-$R$ four. Thus both
conditions hold. We obtain an odd group
$$
                         W=\langle U_y:y\in R\rangle
$$
with (A6). Moreover $W$ is generated by the values
on **any** triangle of three indices.

To see that $H_b$ normalizes $W$, its subgroup
centralizing a triangle normalizes $W$ by this last
description. On the triangle $\{1,2,j\}$ for $j>2$
its image in $X_b$ contains the pure alternating
group on the $m-2$ letters outside pair $j$ of the
$m$ ordinary letters. This follows by fixed lifting
under the triangle four. Two different $j$ give
$M_b$ by the intersecting-set argument. A triangle
with all three indices above two gives also $Q_b$
and an element projecting to an odd permutation on
the $m$ letters. For the latter take a flip on the
first pair and a flip on one of the three chosen
pairs. Thus the images generate $X_b$, and $U_b\le W$
already normalizes $W$. The same proof at $x$ works
by the common identification. This proves AW.
