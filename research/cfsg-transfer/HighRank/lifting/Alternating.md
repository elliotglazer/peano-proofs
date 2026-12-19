# Lifting a single active alternating component of degree at least eight

## 1. Result

Assume a finite nonabelian simple $G$ and the setup of
[FixedFour](FixedFour.md). At a nonidentity maximum of
[Defect](Defect.md) suppose there is only one active lift and
its image is $A_m$, $m\ge8$. Here $m$ denotes the degree,
so the maximum simple quotient order is $m!/2$.

We prove the following.

1. No two distinct conjugates $K_i,K_j$ commute.
2. No four in $C_i$ normalizes $K_j$ for $j\ne i$.
3. If $r_2(C_i)\ge2$, the only possibility left is the
   crossing of [Cross](Cross.md), with all its additional
   restrictions. Thus any exclusion of that configuration
   suffices to remove the present case.

The argument through assertion 2 requires only Parts I–III,
[FixedAction §8](../outer/FixedAction.md) through Universal, and
the elementary alternating-group arguments cited below.
In particular it has no hypothesis of odd-core centrality.
No assertion is made here for a double cover, a smaller degree,
several active lifts at the maximum, or the absence of a
four in $C_i$.

## 2. Finding fours in the opposite factors

Suppose $K_i,K_j$ do not commute and $U\le C_i\cap N_j$
is a four. Use the letters of $M_j=A_m$. Put
$$
       D=\operatorname{im}(C_i\cap K_j\longrightarrow M_j),
       \qquad T=\operatorname{im}(N_i\cap K_j\longrightarrow M_j).
$$
Then $D\triangleleft T<M_j$. Indeed $I_j\le N_i$ by
[FixedFour (1)](FixedFour.md), and that result excludes
$K_j\le N_i$. It also makes the action of $U$ faithful on
$M_j$. We identify $\operatorname{Aut}(A_m)=S_m$ by
[B5 Alternating §1](../../B5/Alternating.md).

The following are precisely the inputs to
[standard/Alternating §§2–3](../standard/Alternating.md)
through its affine-eight calculation.

* $C_{M_j}(d)\le T$ for each involution $d\in D$. Lift $d$
  to an involution in $C_i\cap K_j$ by taking an odd power
  of a representative. Its centralizer in $K_j$ covers the
  indicated centralizer by parity.
* For $a\in U^\#$ one has $H=C_{M_j}(a)\le T$ and
  $[b,H]\le D$ for each $b\in U$. Indeed lift $H$ into
  $C_{K_j}(a)$, which lies in $N_i$. Commuting with $b$
  now gives elements of $C_i\cap K_j$.

Thus if $D$ contains a double transposition, all its doubles
are on one four-set $B$ and $D\le A_B$. The orbit argument
there gives one of the following alternatives.

* $D$ contains $V_B$, the regular four on $B$ supported
  there. In particular $V_B\le D\le A_B$.
* $m=8$ or $9$ and $D$ contains all translations $E$ of a
  binary three-space on eight letters. Its affine group
  $W=E\rtimes\mathrm{GL}_3(2)$ is in $T$ and $D\cap W=E$.

For clarity, the argument uses an orbit of length two of $U$
to make a double by commutators on the letters fixed by its
kernel or by a corrected pair flip. With only regular and
singleton orbits there are doubles on distinct supports
unless there is just one regular orbit or there are two
with at most one spare letter. In that last case differences
of translations under the linear point stabilizers give
$E\le D$. The proof cited above treats the short fixed sets
and the overlapping supports at degree eight. It uses no
faithfulness of the *opposite* letter action up to this point.

In either alternative a Sylow lift gives a four
$V_i\le C_i\cap K_j$ projecting onto $V_B$ or a plane in
$E$. We have $C_j\le N_i$ by centralizing $V_i$. If $C_j$
contains a four, as it does here by conjugacy, apply the
same result with the points reversed. Thus there are
reciprocal fours as in FixedFour (3).

## 3. Commuting factors cannot occur

Suppose $K_i$ commutes with a different $K_{i'}$. Its mate
is unique since any involution of $K_i$ centralizes that
mate and belongs to just one $C_h$. Consequently
$N_i=N_{i'}$, and the indices are partitioned into
conjugate pairs. The two groups in a pair intersect in
their centers at most, so intersect oddly, since $M_i$
is centerless and $I_i$ odd. There is more than one pair.
Otherwise simplicity forces the action on the two indices
to be trivial.

If $j$ is outside the pair $i,i'$, no four in $C_j$ can lie
in $N_i$. Otherwise §2 gives a four $V_j\le C_j\cap K_i$.
We have $K_{i'}\le C_i\le N_j$, and $V_j\le N_{i'}$.
FixedFour (1) applied to $j,i'$ forces $K_{i'}$ to commute
with $K_j$, contradicting uniqueness of its mate.

Every automorphism of order dividing two of $A_m$ fixes a
four in $A_m$ pointwise. If its permutation has at least
three pairs, take the even flips on three of them. Otherwise
at least four letters are fixed and their regular four works.
For the corresponding involution acting on a lift $K_h$,
parity and Sylow lifting give a four in its actual fixed
subgroup. Thus an involution $x\in K_i$ cannot preserve
an individual factor $K_j$ in a different pair. The fixed
four in $K_j$ would belong to $C_{j'}\cap H_x$ and
$H_x\le N_{i'}=N_i$, contrary to the preceding paragraph.

Suppose $x$ interchanges $K_j,K_{j'}$. Then
$$
          \{kk^x:k\in K_j\}\le H_x\le N_i
$$
is a perfect group with an odd kernel over $A_m$, by
commutation and odd central intersection of the mates.
It acts trivially on $M_i$. Otherwise its image in $S_m$
is perfect, contained in $A_m$ and of order at least
$|A_m|$, as a nontrivial perfect image of $K_j$. The
whole inner group cannot commute with the nonidentity
inner action of $x$.

Take an involution $a\in K_j$ and set $y=aa^x$. This is a
nonidentity involution commuting with $a,x$, and $x^a=xy$.
It acts trivially on $M_i$ and normalizes $K_{i'}$. Take
a four in $C_{K_{i'}}(y)$ by the preceding fixed-four
observation. The image of $C_{K_i}(y)^{(\infty)}$ in $X_y$
is a single component isomorphic to $A_m$. As in
[FixedFour §3](FixedFour.md), apply Universal at the three
involutions of this four in $C_i$, or use the conclusion
directly if $y\in C_i$. A paired support would have to be
interchanged by all three. Moreover $x$ belongs to this
perfect subgroup since $C_{K_i}(y)$ has odd quotient by
it, by the full image in $M_i$.

Conjugating by $a\in H_y$ puts the image of $xy$ in a
second, possibly equal, centerless component of $X_y$.
Their product contains the central involution $yO(H_y)$.
But the product of one or two such components is centerless,
an impossibility.

We have proved that each involution in a factor fixes only
its own pair. Now [B5 Crossings §9](../../B5/Crossings.md)
applies verbatim, with a pair as a block. To check the
precise dependencies, involutions in the two commuting
mates have unique expressions for their full products.
Equality of two expressions makes the two entries on either
side differ by a central odd element, necessarily trivial
on squaring. Each factor involution has a second commuting
one by the rank and Sylow-center argument there. Any
conjugation stabilizing a pair acts on two actual subgroups,
and a perfect diagonal in its stabilizer preserves the two
individually. These, odd central intersection and uniqueness
of the fixed pair are all that proof needs. It first forces
odd products for factor involutions at distinct pairs, then
shows that a full product fixes exactly its own pair, and
obtains a contradiction by multiplying a full product with
a factor involution from another pair. This proves assertion 1.

## 4. Equality of the odd cores

Suppose now that $U\le C_i\cap N_j$ is a four for distinct
indices. By §3 the groups do not commute. Apply §2 in both
directions. We verify the test in FixedFour §2.

On a four-set $B$ the groups $C_{A_m}(v)$ for
$v\in V_B^\#$ generate at least $A_B\times A_{B^c}$.
In fact two different centralizers on $B$ generate its
symmetric group and parity can be corrected on $B^c$.
Let $\Gamma$ be any odd subgroup of $S_m$ normalized by
those centralizers. If it moves $B$ to a different four-set
then the two corresponding pairs of alternating groups
generate $A_m$, unless $m=8$ and the four-sets are
complementary. Indeed intersecting sets of size at least
three generate the alternating group on their union as in
[standard/Alternating §2](../standard/Alternating.md).
The only way there is no link between the original two
sets is that the new partition is the same. Complementary
interchange is impossible for an odd element. Thus movement
would make $\Gamma$ normal in $A_m$, impossible since
$\Gamma\le A_m$. If it preserves $B$ it has trivial
projection on each part. Its projection is odd and normalized
by the full symmetric group of that part, from the
centralizers with their parity corrections. Both parts have
size at least four and their symmetric groups have trivial
odd core by the alternating simplicity or the normal
subgroups of $S_4$.

In the affine case the centralizers of a plane of translations
generate at least $W$. They contain all translations and
the linear transvections, since the fixed plane of each
transvection meets the given plane nontrivially. An odd
group $\Gamma$ normalized by $W$ and preserving the eight
letters must be trivial. Its orbits there form a partition
preserved by a doubly transitive group, and cannot be a
single orbit of size eight. If there is a ninth letter and
$\Gamma$ moves it, $\Gamma W$ is doubly transitive on nine
letters since $W$ is transitive on the other eight. A
minimal nonidentity normal subgroup inside the solvable
$\Gamma$ is elementary abelian and transitive by primitivity.
It is regular by commutativity and faithfulness, hence has
order nine. The point stabilizer then embeds in
$\mathrm{GL}_2(3)$ since a permutation fixing a point and
centralizing a transitive group is trivial. This is
impossible even for the subgroup $\mathrm{GL}_3(2)$.

Consequently
$$
                  R_i=R_j=R,\qquad Y=N_G(R)/R.              \tag{1}
$$
Note $1\ne B(K_i)\le R$ since $I_i\le R_i$. The group
$N_G(R)$ is proper by simplicity. Write $L_i,L_j$ for the
images of $K_i,K_j$ in $Y$ and $W_i=C_Y(L_i)$, and use
analogous notation for their conjugates there. The
stabilizer of $L_i$ in $Y$ is $N_i/R$ by FixedFour §2.
It induces permutations of the letters of $L_i$. Throughout
what follows an attachment to $h$ in $Y$ means an
involution image from $C_h$, with $R_h=R$. It determines
$h$ uniquely and its centralizer in $Y$ preserves $L_h$,
by FixedFour (5). Each conjugation by $Y$ transports
attachments since it lifts to $N_G(R)$. We do not
identify $W_h$ with the image of $C_h$.

## 5. Faithfulness on the common complement

On the $j$ side the groups $D,T$ of §2 now satisfy
$$
                  T=L_j\cap (N_i/R),\qquad D\le W_i.
$$
We use the following observation. If $P$ is the four
of §2 in $L_j$ attached to $i$, a conjugate $P^l$ by
$l\in L_j$ attached to a different index $h$ cannot
centralize $L_i$.

In fact if it does then $L_i\le N_h/R$ by the centralizer
of any of its nonidentity members, so $K_i\le N_h$.
Take the actual four lifting $P$ in $C_i\cap K_j$ and
conjugate it by a lift of $l$ in $K_j$. The resulting
four lies in $C_h\cap N_i$ by $P^l\le W_i$.
Also $h\ne i$ if $P^l\not\le D$, since a conjugation
preserving the index preserves $C_i$. Thus FixedFour
(1) would contradict §3.

First exclude the affine case in either direction. If
$W=E\rtimes \mathrm{GL}_3(2)$ acts trivially on the letters
of $L_i$, take a plane of translations $P$ as in §2.
Write the eight letters as $(x,t)$ with $x$ in the binary
plane and $t\in\mathbb F_2$, so $P$ adds to $x$. Take a
linear map $a$ of order three of the plane. Let $l$ act
by $a$ on the letters with $t=1$ and fix those with $t=0$.
This is a three-cycle, so $l\in L_j$. The conjugate plane
$P^l$ consists of
$$
             (x,t)\longmapsto(x+v+t(av-v),t).
$$
It lies in $W$ but meets $E$ only in the identity. In
particular $P^l\not\le D$ by §2. This contradicts the
observation. Using a three-cycle here matters. Conjugating
one orbit by a single transposition need not give the
required alternating conjugacy.

Thus the affine group would have nontrivial image on the
letters of $L_i$. Its kernel contains $E$ and the quotient
by $E$ is simple of order $168$, so the image has order
$168$. It centralizes the four or eight obtained by §2 in
$L_i$, since that group lifts into $C_j$. A regular eight
has centralizer just itself on the eight letters and at
most one spare letter. A regular four on a four-set has
centralizer $V_4\times S_{m-4}$, where $m-4\le5$. Neither
contains the proposed simple image. This excludes the
affine case.

We now have four-sets $A$ in $L_i$ and $B$ in $L_j$ with
$V_A$ attached to $j$ and $V_B$ attached to $i$. Consider
the action of $Q_j=A_{B^c}$ in the normalizer of $L_i$
on its letters. Any nontrivial kernel contains a regular
four on some four-set $B'$ in $B^c$, by alternating
simplicity or the normal subgroups of $A_4$. The four on
$B'$ is $L_j$-conjugate to $V_B$ and lies outside $D$.
The observation again gives a contradiction. Thus the
action of $Q_j$ is faithful, and similarly for $Q_i=A_{A^c}$.

## 6. The alternating group in the odd quotient

We give the checks needed to apply
[standard/Alternating §§4–5](../standard/Alternating.md)
in $Y$. The action of $Q_j$ on $L_i$ centralizes $V_A$,
so lies in $V_A\times S_{A^c}$ and hence in $Q_i$ as it
is generated by three-cycles. It fills $Q_i$ by §5 and
orders. The same holds in reverse, so
$$
                   Q_i'=[Q_i,Q_j]=Q_j'.
$$
This gives $Q_i=Q_j$ except possibly at degree eight.
There the common derived group is the regular four and
$Q_j$ is the graph of a homomorphism from $Q_i$ to $W_i$
trivial on that four. An element of $L_i$ transposing two
letters in $A$ and two in $A^c$ preserves $V_A$ and hence
normalizes $L_j$ by attachment. It preserves the common
regular four, hence its support in $L_j$, so normalizes
$Q_j$ too. It centralizes $W_i$ and inverts $Q_i/Q_i'$.
The homomorphism is therefore trivial, proving equality
in this case as well.

Every member of $A_B$ normalizes $L_i$ by the attachment
of the members of $V_B^\#$. It centralizes the common
$Q_i=Q_j$ and $V_A$, so the induced action lies in
$V_A$ and is trivial by generation by three-cycles. On
the other hand $W_i\cap L_j$ centralizes $Q_j$, giving
$$
               W_i\cap L_j=A_B,\qquad W_j\cap L_i=A_A.       \tag{2}
$$
This uses triviality of the centralizer of $A_d$ on its
own $d$ letters for $d\ge4$.

All doubles in $L_i$ are now attached to an $L_i$-conjugate
of the index $j$, and conversely. This is a statement about
the actual attachment from (5) of FixedFour. Indeed each
is conjugate to a member of $V_A^\#$ which has an
involution lift in $C_j$. Equation (2) and the equality
of complements transport under these conjugations.
Thus the relabelling argument of §4 of the cited proof
applies. In the possible exceptional common degree six a
double of the common group has the same attachment $k$
on the two sides, and (2) for $W_k$ recovers the same
four-letter alternating group inside the common group.
Three-cycles therefore correspond to three-cycles, as
needed for relabelling.

For completeness, the remaining input list to §5 of that
proof consists of the following.

* On disjoint labels $A,B,D_0$ with $|D_0|=m-4$ we have
  $L_i=A_{A\cup D_0}$ and $L_j=A_{B\cup D_0}$ with matching
  $A_{D_0}$. A member of $L_i$ preserving $A$ normalizes
  $L_j$ by attachment and acts on $D_0$ as its own
  permutation, fixing $B$ pointwise by (2).
* The conjugate $L_s$ attached to any double $s$ of $L_i$
  has exactly the transported description with common
  complement, and $C_Y(s)$ normalizes it by FixedFour (5).
  Thus the simple $A_{B\cup T}$ there, centralizing $s$
  and meeting $L_s$ in at least $A_B$, lies in $L_s$.
* At $m=8$ the orientation contradiction uses twelve
  distinct five-letter groups containing $A_B$ and lying
  in one $L_s$. Their distinctness uses the equality
  $W_i\cap L_j=A_B$ and its conjugates, precisely (2).
  At most four such groups are possible by the
  three-cycle embedding test.

Consequently the common-pair generators satisfy the cubic
and pair-product relations there. The coset bound and the
projection to the alternating table in that proof yield
$$
                   H=\langle L_i,L_j\rangle\cong A_{m+4}.
$$
As the normalizer of $L_i$ in $Y$ permutes its doubles
and hence the family of their attached groups, it
normalizes $H$. By [FixedFour (6)](FixedFour.md),
$C_Y(H)$ has odd order.

## 7. Exhaustion through an odd kernel

Let $P$ be the preimage of $N_Y(H)$ in $N_G(R)$ and let
$J$ be the preimage of $C_Y(H)$. Then $J$ is odd and
$P/J$ is $A_{m+4}$ or $S_{m+4}$. Choose an involution
lift $s\in C_i$ of a member of $V_B^\#$. It induces a double in
this permutation action. Its centralizer in $G$ lies in
$N_i\le P$. All involutions of $P$ inducing doubles are
conjugate in $P$, by conjugacy in the alternating image
and Sylow conjugacy over an order-two group through the
odd kernel.

These are precisely the hypotheses of
[standard/Overgroup, Theorem O′](../standard/Overgroup.md)
with $b=m+4\ge12$. Its two choices of half the pairs in
§4 handle both the nonsplit odd kernel and degree twelve.
These points matter. A product projecting to two pair
flips need not belong to a particular Sylow lift, and on
four spare letters doubles generate only the regular four.
The theorem gives $P=G$, impossible since $P\le N_G(R)<G$.
This proves assertion 2.

## 8. Remaining hypotheses

The center of $K_i$ has odd order and the quotient $A_m$
contains a four, giving noncentral involutions upstairs.
If $C_i$ contains a four,
[standard/Four §6](../standard/Four.md) now gives the
commuting cross with trivial actions on the opposite
quotients. The proof of [Cross](Cross.md) uses the full
canonical-lift conclusion at every involution centralizing
$K_i$, obtained here from Defect. Its transfer through
Universal §§1–3 uses only maximal simple quotient order
for the projection argument. This gives assertion 3. It
does not by itself exclude a crossing on an arbitrary
simple section of an involution centralizer. That is
the separate balance problem.

The constructions have the bounds of FixedFour and the
two alternating arguments cited above. In particular
$m\le |G|$ by the table order. The paired permutation
calculation uses a subgroup of a table of order at most
$|G|(m+4)!$, and all odd-fiber lift choices are searches
in the given groups. There is no search over an unbounded
list of possible ambient simple groups.
