# R. A quadratic maximum from dimension thirteen

## R1. Statement

In [Z1](Corollary.md) the maximum theorem extends to
**orthogonal dimension at least thirteen** at every odd parameter,
using instead the group of [Six O1–O6](Six.md). It is determined
by the pure even products on any five of the six hyperbolic pairs
and uses $k=3$. A point is not assumed in this system. The
conclusions include vanishing of that completion in (Z1)
and actual lifting with the witness of T7.

Only dimensions 13 through 16 need a new argument, by O6.
At three in these dimensions below fifteen the maximum excludes
25. Indeed the simple order is less than $3^{91}$ by the
orthogonal product formula, using the divisor two for the derived
group and $1+3^{-7}<2$ in the larger even order. This is smaller
than the order at 25. In particular the extra exclusions in O1
hold and even the perfect-cover condition at 25 in dimension
fourteen minus is unnecessary.

## R2. Transport and the host tests

Use the pure even four-space on five pairs in T2, preserved
through central covers by the unique odd-order lifts in O2.
The arguments for the full quotient and the unchanged component
in [T3–T5](Maximum.md) apply as follows.

The sectional 2-rank is at least $d-3\ge10$ by determinant and
spinor on basis signs, allowing the projective scalar. For
characteristic $p$ the six or more hyperbolic pairs give
$\rho_p(S)\ge15$ by alternating shears. For the alternating
comparison of [MarkedHosts §2](../../HighRank/lifting/MarkedHosts.md)
one can use directly the mark of N3 on the full source,
a proper split eight-space at three. This excludes an
alternating target both here and in SingleHosts. Alternatively
$\rho_2(S)\le d$ by [T14 Blocks (2)](../T14/Blocks.md), so
an alternating identification would have degree at most $2d+3$
by even products of transpositions. In dimensions at most sixteen
this gives $\rho_p\le\lfloor35/3\rfloor<15$.

Thus the rank bounds used in MarkedHosts §§3–4, including
the strict two-source inequality $2\rho_2(S)>16$, hold.
In the split-host comparison use a single supported sign
as in B3. The full source has $p$-valuation at least 36,
excluding every literal host without a maximum on a proper
normalizer. For SingleHosts use N3 as in B3 and the same
sectional ranks. This establishes the inputs for T3 and T5.
The source is beyond triality in T6.

## R3. The smaller fixed labels

In the component-preserving case of T4 use two distinct
selected members in $Y$, and in each a largest natural fixed
block as in B4. The split quadratic blocks have larger
dimension at least $\lceil d/2\rceil\ge7$. A dual pair or
quadratic scalar algebra gives a linear, unitary or quadratic
block of dimension at least seven. A field descent has the
full dimension. These are the matrix descriptions of
[TypeAFactors §3](../../HighRank/outer/TypeAFactors.md),
with at most interchange of blocks and the usual soluble
determinant, multiplier and scalar quotients.
For a fixed label $R_i$ the defining valuation is at least
nine at $p$, at least eighteen when the fixed parameter
has degree at least two. When $p=3$ and $d\ge15$ each lower
bound is already twelve. A linear or unitary label has
valuation at least 21.

Two such labels thus exclude every literal row. In detail
the only possible case from their valuations alone would be
25 at prime three in source dimensions thirteen and fourteen
with one fixed label of valuation nine. That label has
parameter three and dimension seven. The fixed parameter can
drop to three from nine **only** by field descent, which would
retain the entire dimension. Thus the source itself has
parameter three and R1 excludes 25 at this $X_b$. For the
exchanged case use the full quotient with valuation at least
36.

We give the modifications to B4 for the smaller labels.
All choices are in a component $B_i$ of $K_b/O(K_b)$ with simple
quotient $R_i$, using $K_b=C_N(b)$ as in B4. Each has factor
five. Choose a mark and an elementary four on the first
component by these rules. On the second one a single
mark suffices.

1. When $Z(B_i)\ne1$, take a central involution $f$ there.
   It is itself a mark, witnessed by the full component.
   Take for $g$ any supported plane sign in A or split
   four-space sign in O. It is a noncentral involution by
   the spare and F2. The two commute, and $g$ lies in the
   perfect component centralized by $f$.
2. When $Z(B_i)=1$ and the fixed label is quadratic,
   take $f$ negating a six-space of square determinant
   class and $g$ negating a split four-space inside it.
   The six-space is split when $-1$ is a square and nonsplit
   otherwise, with at least two hyperbolic pairs. Its
   complement of dimension at least one with the prescribed
   determinant class exists by T14 Blocks §2. The sign $f$
   is in the derived group on that six-space as in O2.
   It is a mark and $g$ belongs to the same perfect supported
   group in its centralizer. These involutions remain distinct
   and nonidentity in the projective quotient since they fix
   a common nonzero complement.
3. In the remaining centerless A cases use the signs $f,g$
   on two separate planes, so the complement of $f$ is
   perfect and contains $g$. The separate mark for the
   layer argument is the N3 mark on four coordinates at three
   or a plane otherwise.

Here is a justification of the case-1 mark in the layer
argument, since a central involution need not normally generate
$T_i$. Lift the four and each mark through the odd kernel as
in B4. At the marked involution $f$ the centralizers in $H_b$
and $K_b$ are equal by goodness. The terminal derived preimage
in that centralizer of the witnessing component maps into
$E(X_b)$ by LocalTransfer (2). In case 1 its image already
covers $B_i$ modulo $O(K_b)$ by odd-fiber lifting. It is in
$T_i$ by perfectness. Its normal closure in $T_i$ has odd
quotient and that quotient is perfect, hence trivial. Thus
$T_i$ maps into $E(X_b)$ also in this case. In the other cases
the noncentral mark itself normally generates $T_i$ as in B4.

The remainder of B4 now applies. For clarity, if a component
of $X_b$ is missing, every nonidentity member of the four
and the separate mark induces a nonidentity inner involution
on the missing simple coordinate $J$ by its centralizer
containment. The kernel argument of MarkedRecovery gives
both labels as a product section there. For the exceptional
test of ToralGeneration the element $g$ lies in the perfect
group in $C_{B_1}(f)$ specified above. Taking the terminal
derived preimage in $C_{T_1}(f)$ still contains $g$ by odd
index. Its projection gives $g\in C_J(f)^{(\infty)}$.
The commuting second component lifts through odd fibers to
give a nonsoluble section of $C_J(f,g)$ as in B4. The mark
condition at a separate central mark holds as well, because
the entire witnessing lift projects as in LocalTransfer (3).
In the exchanged case B4 uses the full source. Its ordinary
two supported signs have a perfect complement of dimension
at least five and need no modification. This proves the
recovery assertions before comparison of the exchanged systems.

## R4. Exchanged systems

Use X7 with $\Gamma_i$ the pure even four-space on five
pairs in each of the two members, and take matched products
for $\Delta$. A nonempty matching row $c=x_1x_2$ has weight
two or four on each copy. For every hyperplane $A$ of
$\Gamma_1$ we know $D(A)\le W$ and each individual sign
$e=z_{ij}$ on **either** copy satisfies $C_W(e)\le U_e$,
by the pure four-space at a good involution of the other
member. As in X7 use
$$
 C_{X_c}(x_1)/O(C_{X_c}(x_1))
       \cong C_Y(x_1,x_2)/O(C_Y(x_1,x_2)).
$$
At weight two the even subspace on the three remaining
positions has rank two and meets $A$ nontrivially. At weight
four use the rank-three even subspace on the four negative
positions. Thus C3 applies. C5 on the two copies forces
**both** positive receipts at weight two, and both negative
receipts at weight four. They have total defining valuation
at least 32 and 24 respectively. Use N3 on the positive space
or O2 on the negative. The proofs in X7 and C2 give
$W\le W(b)$.

Conversely at $p\in\Gamma_1^\#$ use its known eigenspace
blocks in (T3) and the unaffected second member. A hyperplane
in $\Delta$ meets the same rank-two or rank-three subspace
on the designated side, so any active coordinate is on the
positive block at weight two, the negative block at weight
four or the whole second member. These are known odd
orthogonal groups of dimensions at least eight and have
the required four-intersection property. B5 and C2 give
$W(b)\le W$. The arguments of T3–T6 now force vanishing
under (Z1). Use O5 and T7 to finish.

The comparison uses at most five pair positions on each copy
and two fixed-group lifts. All searches and transfer operations
are bounded as in O6, B6 and T7.
