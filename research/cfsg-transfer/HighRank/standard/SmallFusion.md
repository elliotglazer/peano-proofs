# The six labels on two planes

## 1. Small inner and nonsplit centralizers

Let $G$ be nonabelian simple and $t$ an involution. Write
$H=C_G(t)$ and $X=H/O(H)$. Assume $8\le m\le11$.

**Theorem TF.** The group $X$ cannot be the subgroup of
$S_m\times C_4$ given by equality of parity and residue
modulo two with $\bar t$ its central involution. If
$X=\langle\bar t\rangle\times A_m$ and $m=8,9$, then the
full conclusion of [Fusion](Fusion.md) holds, including
all the simultaneous translations.

Use $E=\langle t\rangle\oplus V$ as in that paper, with
$V=P_1\oplus P_2$ lifting the two regular four-groups. Let
$\mathcal A=\operatorname{Aut}_G(E)$ and write $W=\mathcal A_t$.
All involutions are inner on the alternating factor in either
case. The pure alternating involutions are excluded from the
class of $t$ by the derived-group calculation of
[Fusion §2](Fusion.md), using the map to $C_4$ when appropriate.

Thus isolation gives $x\in t^G\cap E$ distinct from $t$ by
pairing transpositions and lifting. At $x$ the group $E$ again
projects to the central line times a rank-four elementary
abelian group in $A_m$. Its alternating normalizer fixes no
nonzero vector in that group. For $m\le11$ this follows by
the orbit list of [Eleven §2](Eleven.md). In detail an eight
orbit leaves at most a single pair and parity removes any
additional rank. The other possibilities are two regular
fours, one regular four and three pairs with even flips, or
five pairs with even flips. For $m=8,9$ only the first
occurs. Independent rotations and permutations of pairs
give the assertion in each case. By lifting at $x$ it follows
that $\mathcal A$ moves $t$.

In the nonsplit case for $m=10,11$ this is already impossible.
As in [NonSplit §3](NonSplit.md), $C_G(E)/O(C_G(E))$
has the unique nontrivial square $t$ coming from a lift of
a spare transposition. Hence we may assume $m=8,9$.

The affine orbit argument in [Fusion §§3–4](Fusion.md) uses
only the independent rotations and plane interchange here.
The orbit of $t$ is $t+Y$ for $0\in Y\subseteq V$, and its
differences span $V$. There are just two positive weights.
If a vector of weight one occurs then the linear part of a
map sending $t$ to this vector plus $t$ preserves the set of
planes. Indeed the rotation on the inactive plane fixes both
points and its difference image must be a plane also for the
transported decomposition. Its fixed complement is the other
plane. The argument of [Fusion §6](Fusion.md) now gives all
translations, since the possible parity correction needs just
one other plane. For the inner case this gives the asserted
fusion. For the nonsplit case use a lift of a transposition
on the first plane, squaring to $t$ modulo the odd kernel of
$C_G(E)$, and a translation on the other plane. Their actions
commute on $E$, but the displacement of the square cannot
lie in the first plane. This is exactly the last argument
of [NonSplit §3](NonSplit.md).

## 2. A six-letter action

It remains to treat the case where $Y$ consists of zero and
all nine vectors of weight two. The orbit has size ten.
The six remaining elements of the affine space $t+V$ are
$$
             \mathcal B=\{t+v:0\ne v\in P_1\text{ or }
                                              0\ne v\in P_2\}.
$$
The action on $\mathcal B$ is faithful. Within each plane
the differences of the three displayed labels span the plane,
so the six labels span $E$.

For the inner case $W$ has order $36$, as the group on the
two planes of even total internal sign. Hence the image on
$\mathcal B$ has order $360$ and is the unique index-two
subgroup of $S_6$. This is impossible. The interchange of the
two planes matching their three labels is induced by an even
permutation of the eight letters, but on $\mathcal B$ it
interchanges three disjoint pairs. This finishes the inner
case. Notice that parity here is that of the action on six
labels, not the action on the original eight or nine letters.

## 3. Lifting three disjoint transpositions

For the nonsplit case $W$ has order $72$. Thus the action is
all of $S_6$. The center of the calculation is the quotient
$$
     D=N_G(E)/\bigl(O(C_G(E))V\bigr),\qquad
     1\longrightarrow\langle t\rangle\longrightarrow D
               \longrightarrow S_6\longrightarrow1 .
$$
Indeed $V$ is invariant as the span of orbit differences,
$C_G(E)/O(C_G(E))=E$ for at most one spare letter, and the
remaining kernel of order two is central.

Over the stabilizer of $t$ in the six-letter action, which
preserves the unordered partition into the two triples,
the square of every lift of an internal transposition is
$t$. A transposition of letters on one four-set induces
just such an action and squares to $t$ by the nonsplit
structure of $X$. Lifts through the odd kernel may be
adjusted to normalize $E$, and this square test descends
to $D$, as in [NonSplit §3](NonSplit.md). The product of
one internal transposition on each triple has an involutive
lift, since the two letter transpositions lift from the
pure alternating factor. The interchange of the triples
also has an involutive lift, from the permutation
interchanging four matched pairs of letters.

Every transposition of $S_6$ therefore has lifts squaring
to $t$, while every product of two disjoint ones has
involutive lifts. Conjugacy in $S_6$ and the central kernel
justify both assertions for all lifts. Hence lifts of any
two disjoint transpositions commute, since the square of
their product equals the product of their squares. A product
of three disjoint transpositions must then lift with square
$t$. This contradicts the interchange of the triples,
proving TF.

## 4. Additional scope of the commuting argument

[PairFusion](PairFusion.md) also holds at $m=8,9$. In its
first section, for three active pairs replace the first
double by the other pairing on its four letters, and
independently replace the third transposition by a spare
fourth transposition. This gives the required four different
commuting permutations with product one without a fifth
pair. In the transposition-only case the basis then has
five members, so every involution of its permutation
group fixes at least one member. The rest of the two
transfer argument is unchanged.

For later use note a further consequence in the inner case
$m=10$. If no double occurs, the same action on six labels
is all of $S_6$ since here two spare letters realize the
full plane group. The lift contradiction of §3 is specific
to a cyclic quotient of order four. In this case all
three square tests have involutive lifts. That distinction
is an actual limitation of the present argument.

All maps on the two planes act on at most $32$ elementary
vectors. The normalizers, quotient kernels and lifts are
computed in the given table and its sections as in
[I.1](../../OddOrder/01-arithmetic.tex).
