# The three-generator comparison at index 12

**Theorem.** The literal group $P=P_{12}$ is simple of order
$145926144000$. The proof below uses a four-element subset of the
seven conjugates of the last generator under the first two.

## V1. Reduction to four conjugates

Write $a,b,c$ in the literal order, with $A=a^{-1}$. The positive
squares of $b,c$ allow replacing their inverses by themselves as in
[A1](Cosets.md). The first two runs of [rudvalis.mjs](rudvalis.mjs)
use A1 with the following alphabets.

| Alphabet | Subgroup alphabet | Allocated | Live |
|---|---|---:|---:|
| ab | empty | 178 | 168 |
| abc | ac | 109762 | 8120 |

Thus $[P:\langle a,c\rangle]\le8120$. On the seven symbols
$0,\ldots,6$ set
$$
                a=1403265,\qquad b=3520416,
$$
where the digits are successive images and products act on the right.
Call this permutation group $K$. Direct closure from identity by
$a,b,A$ gives 168 elements. All four words supported on these two
letters hold, so the first run proves that the abstract two-letter
group on those words is $K$. In particular there is a homomorphism
$\phi:K\to P$ sending the two permutations to the corresponding
generators. None of the following upper bounds assumes it injective.

The words $bab,Aba$ generate the point stabilizer of 0 by closure
of size 24. Both commute with $c$ by the two literal commutators.
For $0^g=i$ define $t_i=c^{\phi(g)}$. This is well defined since
any two such $g$ differ by left multiplication by the stabilizer.
We have $t_0=c$, each $t_i$ is involutory and
$t_i^{\phi(g)}=t_{i^g}$. In particular any words used below are
actual equalities in $P$.

Push letters of $K$ to the right in each defining relation. With
current tail $g$, a new $c$ contributes $t_{0^{g^{-1}}}$ before
the tail, and a new $a,A,b$ multiplies the tail on the right. The
two commutators and $c^2$ give only $t_0^2$, up to relabeling.
The remaining five mixed words $w\phi(g)$ give this list, where
a string of indices records the corresponding $t_i$ in order.

| $w$ | $g$ |
|---|---|
| 4604604604604 | 6231054 |
| 3656535656 | 4213056 |
| 621216540405 | 4213056 |
| 2410241024 | 4213056 |
| 241241424104101410210201 | 2043165 |

Take $X=\{0,1,2,4\}$. Its setwise stabilizer $D$ in $K$ has order
24 by direct counting. It contains $a$. Let
$$
               H=\langle \phi(D),t_i\ (i\in X)\rangle.
$$
Thus $\langle a,c\rangle\le H$. We will prove
$[H:\phi(D)]\le748800$. No internal classification of $H$ is needed.

## V2. Equivariant deductions for the index in H

For each of the five entries $(w,g)$ conjugate by all of $K$, using
the same conjugator on every index and on $g$. Include the inverse in
the form $(w^{\rm rev},g^{-1})$ by cyclic rotation. For $w=uv$ use
also $(v u^{g^{-1}},g)$, by rotating the prefix $u$ to after $g$ and
moving the latter to the end again. Retain the cases where all
indices belong to $X$ and $g\in D$. Count distinct pairs within
each of the five entries. The numbers retained are $24,0,0,24,384$.
For each of the four initial indices there are 108 words. All have
been proved equal to the identity in $H$. The directed paths to
check from a coset $q$ are
$$
                         q w=q\phi(g^{-1}).
$$

Represent right cosets of $\phi(D)$ in $H$ by blocks of 24 labels.
A block with initial coset $q$ has interpretations $q\phi(h)$ for
$h\in D$, in the order inherited from closure in $K$, with identity
first. Here are all operations additional to A1.

1. Identify the whole initial block with its first label. At any
   block, right multiplication by $\phi(h)$ on **labels** is given
   by the multiplication table of $D$. This remains a valid
   interpretation when different labels describe a common coset.
2. An edge $q t_i=r$ justifies all 24 edges
   $(q\phi(h))t_{i^h}=r\phi(h)$ by V1, including their reverses.
   Enter all into the slots, identifying targets in any conflict.
   Every identification of two labels propagates by right
   multiplication by generators of $D$. Use the first element
   outside the subgroup generated so far, in inherited order, until
   all are generated. Two generators suffice.
3. For an installed edge scan the retained paths from that first
   index in both directions of the edge. For the end of the scan use
   the precomputed label for right multiplication of its start by
   $g^{-1}$. All full or one-gap deductions hold on actual cosets.
   Deductions on other translates need no separate scans.
4. When the stacks empty, choose a missing edge on an initial
   label of a block in row and index order, using the first label
   of a new block for the target. This is the chosen interpretation
   of the new block. Check at completion that all live labels have
   every edge with the correct reverse and that every identification
   respects both generating right translations.

The procedure allocates 58103 blocks or 1394472 labels. It installs
89981 edge sets and leaves 748800 labels. Every element of $H$ is
a word on these indices and $\phi(D)$. Completeness of the slots and
translations therefore proves the required upper bound by induction
on such words. No equality between distinct labels was inferred by
consulting a proposed lower model. The total upper bound is now
$$
        |P|\le8120\cdot748800\cdot24=145926144000.
$$

## V3. A simultaneous lower bound and simplicity test

Use the binary matrices in [B6 BinaryActors](../../B6/BinaryActors.md)
and [binary-data.json](../../B6/binary-data.json) under Ru. The
[rulower.mjs](rulower.mjs) replay uses the three generator arrays
in literal order with column zero in the least significant bit.
It checks inverses and **all twelve** signed words. Write $M$ for
the generated group. To exhibit a subgroup of order $2^{14}$ use
the same product registers as in B6. Start with the two recovery words
evaluated on the given three matrices. Append products in program
order and use the entries under q. Enumerate from identity by right
products in the specified order comparing complete matrices. This gives
16384 elements. Exactly two commute with all three chosen elements.
Call the nonidentity one $z$.

Take twelve conjugates of $z$ by the following zero-based registers,
in order, with $z^g=g^{-1}zg$,
$$
                  0,1,3,5,7,10,20,25,30,33,37,39.
$$
Use these as the first list in the nested orbit prescription
of [H2](Held.md), on binary columns with transporters acting on
the left. Use $j=1,\ldots,89$ instead of 99 there, stopping at
seven distinct new nonidentity elements at each level. The results are

| Column | 1 | 87581437 | 24181201 | 203366506 | 111403798 |
|---|---:|---:|---:|---:|---:|
| Orbit length | 4060 | 2304 | 300 | 13 | 4 |

The product is $145926144000$. Each next list consists of elements
of the preceding stabilizer, so this lower bound holds already for
the subgroup of $M$ generated by the twelve conjugates. The V2 upper
bound gives equality throughout and $P\simeq M$. The group of order
16384 is Sylow by the odd cofactor, and its central involution thus
normally generates $M$.

The orbit of length 4060 spans all 28 dimensions by binary elimination.
Its action is therefore faithful. The next list fixes the initial
column and has three orbits on this set of lengths $1,1755,2304$.
Neither 1756 nor 2305 divides 4060, so the action is primitive. Every
nontrivial normal subgroup is transitive and has even order. Its
intersection with the Sylow subgroup is nontrivial and normal there,
and hence meets the center nontrivially. It contains $z$ and is all
of $M$.

All slot, subgroup and orbit checks here have the displayed finite
bounds. Each successful merge in V2 decreases the number of labels
by one and creates at most two translated identifications plus at
most four edge conflicts. Each of the 89981 scans is on the fixed
list of words, with the same endpoints argument as A1. Thus
[L2–L4](Catalogue.md) applies directly. A nontrivial generating tuple
satisfying the twelve literal relations suffices for the full output.

## V4. Provenance

For comparison the auxiliary subgroup in Leonard Soicher's
[tcenum Ru data](https://github.com/lhsoicher/tcenum/blob/fb9dd89130fca8ad7dc4a92537c96ce7b30b62f1/presentations/Ru)
suggested examining the subgroup on $a,c$. I used only those two of
the three suggested words. The original reference is J. D. Bradley,
R. T. Curtis and M. A. Malik,
[*Symmetric generation of the Rudvalis group*](https://doi.org/10.1112/jlms/jdq039),
Journal of the London Mathematical Society **82** (2010), 643–662.
The proof above depends on no presentation theorem from that paper.
The seven letters, choice of four, relations and fresh enumerations
were obtained directly from the signed words. The source of the binary
data and conversions is detailed in [B6 §3](../../B6/BinaryActors.md#3-data-and-replay).
