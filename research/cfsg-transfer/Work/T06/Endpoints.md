# B. Smaller source dimensions at three

## B1. Result

In [T1](Maximum.md) at parameter three the same implication holds
from the following dimensions.

| Family of the selected type | Dimension |
| --- | ---: |
| linear or unitary | 9 |
| symplectic | 12 |
| quadratic | 17 |

As in T1, fix one simple type $S$ of maximum order, allowing every
tie. The sufficient hypothesis at the given occurrence is a second
component over $S$ or projected centralizer of 2-rank at least two.
Use the upper multiples of the [ledger](README.md), with the exact
order at 25. B2 details the little extra arithmetic. This result
does not need the perfect-cover input of P1.

The two changes from T concern the choice of systems in T2 and
the recovery argument in T4. We give both, including the ranks
used at the small fixed factors.

## B2. The frames and order tests

In A at $d=9,10$ use four plane signs with nonzero spare, as in
D2 for $q\ge5$. In A from dimension eleven use D1 at three. In
C in dimensions 12 and 14 use the even products of five disjoint
plane signs with nonzero spare, together with the point. In C at
dimension 16 use H of F1 with the extra displacement check below.
In C from dimension eighteen use D1. In O at dimensions 17,18 use
[Seven Q1–Q5](Seven.md), and from dimension 19 use D1. Thus in each
case we have a pure group $\Gamma$ of rank $l$ giving the system
$E=\langle t,\Gamma\rangle$ with $k=l-1$. Here $l=6$ for Seven
and H and $l=4$ otherwise.

For A at 9,10 the large block in D2 at weight at most two has
dimension at least five, and at weight at least three the negative
block has dimension at least six. At dimensions five and six,
the projective linear orders over three contain
$11^2$ from $3^5-1$, and the projective unitary orders contain
$61$ from $3^5+1$. These factors survive the scalar divisors.
Each order has 3-valuation at least ten. The respective pairs
of divisibility conditions are impossible at the literal indices
except possibly 25, directly from the upper multiples. At that
index the exact order is larger than $m$. In fact both source
orders are below $2\cdot 3^{99}$, using the order formula of
[TypeAFactors §2](../../HighRank/outer/TypeAFactors.md) and
$\prod_{j\ge2}(1+3^{-j})<2$. For this elementary bound on each
finite product, the sum of all $3^{-j}$ in it is at most $1/6$,
so expansion is bounded by the geometric series of ratio $1/6$.
The mark of N3 is a proper four-space even in dimension five.
The unmarked solitary plane at three in F3 is handled there by
omitting that one position.

In C at 12 and 14 the large dimensions for even five are at least
eight. Dimension eight requires $3^{16}\cdot41$, possible only
at 25. Both source orders are below $3^{105}$, less than the
order at 25. In C at 16 row H already gives normalization, balance
and the paired comparison. In its displacement argument F6 the
positive dimension may drop to eight. For that dimension the
chief-factor calculation of [P4](Three.md) gives the required
quasisimplicity at any literal host under N1.1 alone. Indeed the
residual valuation at three is at most four and the other odd
chief factors have dimension at most twenty, while the
$\operatorname{PSL}_2(81)$ section needs at least forty in another
characteristic. P4 in this use has no need of P2's central kernel
argument. The Lie and alternating tests use N3 with the proper
four-space. This proves displacement at 16.

In O the Seven proof uses only N1.1. In every row all the small
uses of the maximum above are on supporting coordinates in an
$X_c$, before introducing any proper normalizer. T2 follows
unchanged by the common rank-$l$ systems and the diagonal comparisons.

## B3. Before recovery and in the larger host test

Apply T3. The input from
[MarkedHosts §§2–4](../../HighRank/lifting/MarkedHosts.md)
continues to hold here. In detail $\rho_2(S)\ge8$ by disjoint
quaternion planes and the two rulings on each split four-space.
The 3-rank lower bounds from the rectangular additions, Hermitian or
symmetric shears and alternating shears give $\rho_3(S)\ge15$ and
$\rho_3(S)>d+1$. In A the respective minima are 20 and 16 at
dimension nine. In the unitary odd-dimensional case one can also
use the full radical with the extra middle column and take a section.
The bound 16 already exceeds ten. In C the minimum is 21 at twelve,
in O it is 28 at seventeen by eight hyperbolic pairs. These are
the only source inequalities of MarkedHosts §2, together with
$\rho_3(S)>d+1$ in the alternating comparison. The latter follows
throughout from the same quadratic lower bounds, with the loss
of one pair at even minus type allowed. In the rank-sixteen
exceptional equality case the four disjoint quaternion planes in
each A nine-space still have a nonzero spare. The source valuation
$v_3(|S|)\ge36$ excludes a literal singleton. In the split classical
case the final sign on one block used by MarkedHosts §4 may be
any noncentral supported quaternion commutator. Indeed its actual
lift through the scalar kernel is an involution with both eigenspaces
nonzero and the new positive eigenspace properly enlarges the
other block. The mark need not extend to an auxiliary triple.
This checks T3 and (T4).

For T5 the input to [SingleHosts §2](../../HighRank/outer/SingleHosts.md)
can be a **single** marked position on four coordinates of $S$
in A,C or a split eight-space in O. The construction and the two
hypotheses of MarkedAction are verified directly in N3. This is
all that §2 uses from the earlier triple. SingleHosts §3 then
uses only the quasisimplicity conclusion, uniqueness over $S$,
fixed generation and $\rho_2(S)\ge8$. Its §4 uses
$\rho_3(S)\ge15$ and $5\mid |S|$, still available. The larger
literal coordinate is again excluded by the full source valuation.
The cover generation and odd automorphism arguments in T6 apply
at these dimensions by FixedGeneration §1 and Separation §2
away from triality.

## B4. Recovery with separate witnesses

We replace the first part of T4. Retain $K_b=C_N(b)$, $Z=X_b$.
When $\bar b$ preserves the selected members individually, use two
distinct ones. In each take a largest natural fixed component by
[TypeAFactors §3](../../HighRank/outer/TypeAFactors.md) and
[LocalTransfer](../../HighRank/outer/LocalTransfer.md). The
corresponding lifts $T_1,T_2$ in $K_b$ have all their involutions
good by (T4). In the exchanged case, which is used only after
the individual case is proved, take the single full diagonal
lift $T_1$ over $S$. Each of its involutions then already has
centralizer contained in $N$, as in T4.

Here are all the size conditions on the simple labels $R_i$ of
the chosen lifts.

* A or C in the fixed group has dimension at least five or
  six respectively. In a split decomposition take the larger
  dimension and in a doubled representation take half. A polarity
  giving a symplectic fixed group uses the full even dimension.
* A quadratic fixed group has dimension at least nine. A polarity
  in A uses the full dimension, and a split or doubled O uses
  at least the ceiling of half the source dimension.
* The field parameter is three or nine in the fixed blocks. Thus
  the defining valuations are at least ten in A, nine in C and
  sixteen in O. For a symplectic source of dimension at least
  sixteen a six-dimensional fixed label cannot occur, so both
  valuations there are at least sixteen. For an A source of
  dimension at least eleven both valuations are at least fifteen.
  For an O source of dimension at least seventeen both are at
  least sixteen. These statements follow from the same cases
  and the formulas of N2.

Choose in $R_1$ the signs $f,g$ negating two separate planes,
or two separate split four-spaces in O. They and their product
are noncentral by the spare. Lift them as a four $F$ through
the component in $K_b/O(K_b)$ by the commutator prescription,
then simultaneously into $T_1$ through its odd kernel.
No perfectness of a plane group is required. Since the three
involutions have centralizers in $N$, we obtain $U_b\le K_b$
by four generation, and for $Z_1=K_b/U_b$ we obtain
$C_Z(v)\le Z_1$ for $v\in F^\#$ by odd lifting.

Now use a **different** sign $e_i$ in each $R_i$, negating a
four-space, or a split eight-space in O. Each such sign belongs
to a perfect block in its own centralizer as in N3. Lift it into
$T_i$. Since $C_{K_b}(e_i)=C_{H_b}(e_i)$, the marked witness
maps into $E(Z)$ by LocalTransfer (2), exactly as in
[MarkedRecovery §2](../../HighRank/lifting/MarkedRecovery.md).
Here the mark is needed only one position at a time. It follows
that each $T_i$ maps into $E(Z)$ by normal generation, and hence
$O_2(Z)\le Z_1$ via $F$. On a missing component of $Z$ with simple
quotient $J$, every $T_i$ has nontrivial projection and each
nonidentity member of $F$ and each $e_i$ induces an inner
nonidentity involution. Otherwise the corresponding fixed group
would include that component. The kernel argument of MarkedRecovery
gives a section $R_1\times R_2$ of $J$ in the individual case, or
$S$ in the exchanged case.

This excludes every literal $J$. In the exchanged case use the full
source valuation. In the individual case both valuations sum to
at least 18, excluding every index except 25. When the sum need not
exceed twenty the source is in A at nine or ten or C at twelve or
fourteen. In each case the bound $|J|\le m$ at this actual $X_b$
excludes 25 by B2.

The marked witness of $e_i$ in the simple-coordinate centralizer
contains its image by LocalTransfer (3), so MarkedAction §2
excludes alternating and even-characteristic $J$. A projective line
and $\operatorname{PSp}_4(3)$ have soluble inner involution
centralizers as in MarkedPairs §7. For the other odd classical
groups use FixedGeneration §1 on the inner four induced by $F$.

For the remaining odd exceptional or half rows apply
[ToralGeneration §1](../../HighRank/outer/ToralGeneration.md).
We verify its precise hypotheses. The complement of the support
of $f$ in $R_1$ has dimension at least three, four, five in A,C,O
respectively. Its special group is perfect and contains the
quaternion for $g$ even at three. In the cover take the terminal
derived preimage of that group, which centralizes $f$ by central
displacement and contains $g$ by the commutator prescription.
Lift this subgroup in $C_{T_1}(f)$ by odd fibers and take the
terminal derived preimage there. It still contains $g$ by odd
index. Thus the induced $g$ belongs to the terminal derived
group of $C_J(f)$.

Further $C_J(F)$ is nonsoluble. In the individual case $F$ fixes
the component corresponding to $T_2$ pointwise modulo $O(K_b)$.
Consequently $C_{T_2}(F)$ maps onto that component by parity in
each odd fiber. The projection to $J$ has soluble kernel on $T_2$
by nontrivial projection and the kernel argument, so its image
in $C_J(F)$ is nonsoluble. In the exchanged case use the special
group on the complement of both positions in $S$, of dimension
at least five in A, eight in C, nine in O. The same central
preimage and odd-fiber argument puts its nonsoluble section
in $C_J(F)$. This checks both hypotheses of ToralGeneration.
The generating elements it gives have odd order and lift fixed
through the central 2-kernel by uniqueness. The same applies
to FixedGeneration. They generate the whole component upstairs,
since it is perfect and covered modulo its center. This contradicts
the putative missing component.

Thus $O_2(Z)E(Z)\le Z_1$ and FourGeneration §2 identifies the odd
cores and actual canonical lifts. The first-case conjugation of
T4 now gives $H_b\le N$. In the exchanged case we have recovered
the selected lift of $H_b$, so $W(b)$ is defined.

## B5. Exchanged systems

Use the simultaneous pure and diagonal groups from the last part
of T4, with the systems of B2. In the direction $W\le W(b)$ the
proof there is unchanged. For any diagonal word $x_1x_2$ the
system at $x_1$ contains $x_1$ as the point and $x_2$ as the
opposite pure word.

For the reverse inclusion fix a nonzero pure $p$ in the first
system. In (T3) at $p$ the second component is unchanged. On
the first coordinate the eigenspace blocks and their actual
perfect preimages are known directly in $Y$. In a four or H
system omit a single soluble negative position if necessary.
In even five the positions all have perfect witnesses. In Seven
use just the even products inside the two parts separately,
omitting the entire negative side at weight two. In that last
case the positive even subspace has rank four. At weight four
the two sides together give rank five, and at weight six the
negative side alone gives rank five. In every case each
hyperplane of the diagonal pure group meets this indicated
subspace nontrivially. Its image in $X_p$ lies in the layer,
by the actual eigenspace inclusion and the unchanged second
component. The only possible active simple coordinates in C3
are therefore these odd classical blocks or the full second
component. All satisfy the four-intersection test, including
the split eight-space. In particular a supported position on
a nonsoluble A block at three has dimension at least three,
and no projective-line component from a solitary plane or split
four-space at three has been used. C3 and C2 give the reverse
inclusion exactly as in T4. This proves recovery in the
exchanged case as well.

T3–T6 now force $W(t)=1$ under either hypothesis of T1. Applying
displacement from B2 gives the claimed lifting result. The
subnormality and output identification are exactly T7.

## B6. Arithmetic scope

All additional choices above are supported signs, individual
four-groups, products of at most two proper-section labels and
terminal derived chains on supplied tables. Q2 uses only
three-coordinate groups over the field of three. Subspaces in
Q3 and Q5 are binary masks of length at most seven. The numerical
bound on the small source orders is a fixed integer comparison.
The action and witness searches of C4, F7 and T7 apply without
a bound on unprovided certificates or a hypothesis on arbitrary
sections of the full ambient group.
