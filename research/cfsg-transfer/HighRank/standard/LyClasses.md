# The forty-two classes meeting the first five primes

## 1. Scope

Suppose $G$ finite nonabelian simple with
$H=C_G(t)=2.A_{11}$. Use [D11](DoubleEleven.md)
and [L5](LyFive.md). The additional input (A) is the
order $898128000$ of the smaller simple group
$M=C_G(r)/\langle r\rangle$ at the odd lift $r$ of
a single three-cycle. In particular it is enough to
supply the order result for the eight-letter problem.
No statement on the order or the character table of
$G$ is assumed.

Take $\pi=\{2,3,5,7,11\}$. We will prove that exactly
$42$ conjugacy classes of nonidentity elements have order
divisible by some prime in $\pi$, that all their centralizers
are $\pi$-groups, and that
$$
               |G|_\pi=2^8 3^7 5^6\cdot7\cdot11.              \tag{1}
$$
The tables give the centralizer orders, ordinary powering
and the number $n(g)$ of factorizations of a fixed element
$g$ as an ordered product of two involutions. The count
proofs are in [LyProducts](LyProducts.md). The congruence
applications are in [LyPowers](LyPowers.md).

In the tables a cycle shape describes the projection in
$A_{11}$ of a representative in $H$ when such a
representative is specified. Fixed letters are suppressed.
At odd order take the unique odd lift. At even order use
the lifts whose cyclic subgroup contains $t$. A double at
three or five means two disjoint cycles of the stated
length. Class names within a pair can be interchanged
subject to the links at the end of §6.

## 2. The eleven brought in by an inverter

First we give the smaller prime calculations, also
obtainable from [McL §4](../balance/McL.md). In $M$,
[D8](DoubleEight.md) shows that no element of order
three centralizes a seven or eleven. A seven in the
eight-letter involution centralizer has centralizer there
of order $14$ and line normalizer of order $42$.
The involution is Sylow in the full centralizer by
normalizer growth. Consequently its line automorphisms
are already realized at this involution, by Sylow
conjugacy. Thus the normalizer has order $42d$ with
$d\mid5^3\cdot11$ by (A). The congruence for the number
of Sylow groups gives $d\equiv1\bmod7$. The residues of
$1,5,25,125$ are $1,5,4,6$, and multiplying by $11$
gives $4,6,2,3$, so $d=1$.

An eleven in $M$ centralizes no involution by the
eight-letter centralizer, and no seven by the preceding
paragraph. Write its centralizer order as $11d$ and its
line automorphism order as $e$. Then $d\mid125$, $e\mid10$,
$e>1$ by transfer and $de\equiv5\bmod11$ by (A) and
Sylow counting. The residues of the four candidates for
$d$ are $1,5,3,4$, giving $d=1,e=5$. Thus
$$
       |C_M(7)|=14,\quad |N_M(\langle7\rangle)|=42,\qquad
       |C_M(11)|=11,\quad |N_M(\langle11\rangle)|=55 ,         \tag{2}
$$
where primes in the argument slots designate elements
of that prime order.

To determine the effect of inverting $r$ on these
centralizers, take
$$
       r=(1\,2\,3),\qquad d=(1\,2)(4\,5)(6\,7)(8\,9)
$$
using either involution lift for $d$. We claim
$$
                    K=C_G(r,d)\ \text{has order }7920.       \tag{3}
$$
Here $t\in K$. First $C_K(t)$ is $\mathrm{GL}_2(3)$.
In the eight-letter factor on letters $4,\ldots,11$
one has to commute with the action of the three indicated
pairs of $d$. Indeed the separate factor $\langle r\rangle$
in $C_H(r)$ is inverted, and the eight-letter group is
normalized. The even permutation centralizer on those
eight letters consists of flips with vector
$\lambda\in\mathbf F_2^3$, a permutation $\sigma$ of the
three pairs and the spare flip $(10\,11)$ with exponent
$\sum\lambda_i$. The commutator with $d$ on lifting
is $t$ to the power
$$
                    \sum\lambda_i+\operatorname{par}(\sigma).
$$
For a single coordinated flip this follows from the
commutator of doubles sharing one pair. Group the
four pairs of $d$ into two doubles, with the pair
in question in the first. For a parallel interchange
of two pairs use the different double on their four
letters. The remaining factors commute on disjoint
supports. We use here and below the elementary lift rules
of [DoubleCover §§1–2](../outer/DoubleCover.md).

Thus the image of $C_K(t)$ is the order-$24$ affine
group on the four even vectors in $\mathbf F_2^3$.
Explicitly replace $\lambda$ by
$\lambda+\operatorname{par}(\sigma)(1,1,1)$ for the
translation, leaving the coordinate action as given.
A nontrivial translation lifts with square $t$.
The parallel interchange with the remaining pair
and spare pair flipped represents a transposition
on these four vectors, lifting to an involution.
Hence this is the cover $\mathrm{GL}_2(3)$ by the
adjacent-transposition calculation in
[DoubleNine §5](DoubleNine.md). Its Sylow group is
semidihedral of order $16$, Sylow also in $K$ by
normalizer growth at its unique central involution.

Every involution $s$ of $K$ is conjugate to $t$ there.
Indeed $s$ commutes with $d$ and differs from $d$.
In $C_G(d)$ all such involutions are conjugate by
the four-pair description of DoubleCover. Sending $s$
to $t$ there carries $r$ to another single three-cycle
in $H$, inverted by $d$. The support must be one of the
four pairs and a spare letter. The even flips on those
pairs, their parallel alternating permutations and the
spare three-cycle all lift to $C_G(t,d)$. They are
transitive on the choices, including orientation.
A further adjustment thus restores $r$. This argument
also says that all involutions inverting $r$ are
conjugate under $C_G(r)$. In detail, such an inverter
fixes an involution of $C_G(r)$ since the number of its
involutions is odd. All these fixed-point candidates
are conjugate in $C_G(r)$ by D11 §2. After moving one
to $t$, a projecting four-pair inverter at $t$ exchanges
two of the letters of $r$ and has three pairs outside.
The image of $\langle r\rangle$ acts transitively on
the possible pairs from the three letters of $r$.
The spare $A_8$ acts transitively on the choices of the
other three pairs since a flip of an unused pair or
one of the three selected pairs corrects parity.
The two lifts interchange by an element of the
eight-letter cover as computed above.

The odd core of $K$ is trivial since $C_K(t)$ has
trivial odd core and all involutions would act by inversion
on $O(K)$, impossible on a nontrivial group in the
presence of a four. A minimal normal subgroup cannot
be a $2$-group, since then its center would contain
all involutions, which do not commute. Hence it is a
product of nonabelian simple groups and contains all
involutions. It has only one factor by conjugacy of
involutions, comparing elements with one and with
two nonidentity components. It contains $C_K(t)$,
generated by involutions since the transpositions
generate downstairs and products of lifts of disjoint
transpositions square to $t$. In this normal subgroup
the involutions are already conjugate. Indeed if $s$
is a noncentral involution in $C_K(t)$, that centralizer
interchanges $s,st$. At $s$ the same argument
interchanges $t,st$, since $s,t$ have conjugate
centralizers and $t$ is noncentral in $C_K(s)$.
Both centralizers lie in the normal subgroup. This
fuses the involutions of the common Sylow group there.
It follows by adjustment at $t$ that $K$ equals this
simple group.

Now [IV.1, f01:quotient](../../FinalRank/01-fusion.tex)
gives $48=2q(q^2-1)|\Gamma|$, so $q=3$.
The two orders in
[IV.10, f10:three](../../FinalRank/10-three.tex)
are $5616$ and $7920$. The factor $13$ in the first
is impossible since $K\le C_G(d)=2.A_{11}$. This
proves (3) without a smaller semidihedral hypothesis.

## 3. Seven and eleven in the ambient group

Choose $z$ of order $11$ in $K$ by (3). It commutes
with $\langle r,d\rangle=S_3$, and $|C_G(z,r)|=33$
by (2) since $r$ is central in its own centralizer
and the lift of order $11$ in each appropriate fiber
is unique. The centralizer of $d$ at $z$ has order $22$
by its letters. Thus $d$ is Sylow in $C_G(z)$ by
normalizer growth and $C_G(z)$ has a normal odd
complement $U$ by transfer. On $U/\langle z\rangle$
the involution inverts, by fixed-point lifting.
An inversion automorphism forces the group abelian.
Consequently $r$ centralizes this quotient. Its
displacement in $\langle z\rangle$ vanishes by the
coprime orders. Thus $U\le C_G(r,z)$, giving
$$
           C_G(z)=\langle z\rangle\times\langle r,d\rangle,
           \qquad |N_G(\langle z\rangle)|=330.                 \tag{4}
$$
For the normalizer, Sylow conjugacy in the centralizer
shows that all powers are realized in $C_G(d)$, where
the allowed powers form the squares modulo $11$.
The $11$-part of the normalizer is $11$, so
$\langle z\rangle$ is Sylow by normalizer growth.
There are two classes of generators, interchanged by
nonsquares.

Take next a seven-cycle $z$ in $H$ with a spare
three-cycle $r$. Its centralizer there is
$\langle z\rangle\times 2.A_4$, with $t$ its only
involution. By
[III.1, r01:isolated](../../RankTwo/01-isolation.tex),
$C_G(z)=U C_H(z)$ with $U=O(C_G(z))$. We have
$C_U(t)=\langle z\rangle$ since $2.A_4$ has trivial
odd core. Also $|C_G(z,r)|=42$ by (2). Its subgroup
$\langle z,r,t\rangle$ already has this order, so
$C_U(r)=\langle z\rangle$ since $r\in C_H(z)$ and
$r\notin U$. In particular $U$ has no factor at three.
Otherwise $r$ would act on an invariant Sylow three-group
of $U$ with a nonidentity fixed point.

Take on the seven letters the order-three permutation $v$
powering $z$ by two. Its odd lift normalizes $U$, commutes
with $r$ and has two triples. Each $vr^i$ has two or
three triples. Its ambient centralizer has order $174960$
by D11. Hence $C_U(vr^i)=1$. Indeed there are no factors at
three, no seven in this centralizer, and no five in
$C_G(z)$ by the two centralizers in L5. Generation by
the four fixed groups of the elementary nine
$\langle v,r\rangle$ now gives $U=\langle z\rangle$.
Thus
$$
           C_G(z)=\langle z\rangle\times 2.A_4,\qquad
           |N_G(\langle z\rangle)|=1008.                       \tag{5}
$$
The normalizer fixes the unique involution $t$ and
all powers are available by parity correction among
the four spare letters. This again gives the full
Sylow group and a single class. Together with D11, L5
and the Sylow assertion at $t$, this proves (1).

## 4. Odd order

Here and below double letters in one row mean two
classes with the given numbers for **each**. The column
headed by a field gives the square root generating
the quadratic field. An empty entry gives rational
values.

| Class | Description | Centralizer | $n(g)$ | Field |
|---|---|---:|---:|---|
| $3A$ | $3$ | 2694384000 | 340200 | |
| $3B$ | $3^2$ or $3^3$ | 174960 | 2970 | |
| $5A$ | $5$ | 2250000 | 11250 | |
| $5B$ | $5^2$ | 3750 | 500 | |
| $7A$ | $7$ | 168 | 84 | |
| $9A$ | $9$ | 54 | 36 | |
| $11A,B$ | $11$ | 66 | 0 | $\sqrt{-11}$ |
| $15A$ | $5\,3$ | 2250 | 450 | |
| $15B$ | $5\,3^2$ | 90 | 90 | |
| $15C$ | $3A$ with $5B$ | 75 | 75 | |
| $21A,B$ | $7\,3$ | 42 | 42 | $\sqrt{21}$ |
| $25A$ | fifth power $5A$ | 25 | 25 | |
| $33A,B$ | $3A$ with $11A,B$ | 33 | 0 | $\sqrt{-11}$ |

We explain completeness and fusion. D11 and L5 give
the prime powers at three and five. No other odd prime
can accompany an element of order nine or twenty-five
by its centralizer. Elements of order nine in $H$
cube to three triples, hence belong to the indicated
class with cube $3B$.

The seven and eleven cases reduce to (4) and (5).
For order $33$ the centralizer of an eleven fuses
the two choices of an element of order three in its
symmetric factor. The three is a single by construction.
At order $21$ the seven-normalizer lies in $H$ and
the odd lifts of type $7\,3\,1$ form two classes
under $A_{11}$. Indeed the permutation centralizer
has only even permutations. A simultaneous powering
by $e$ preserves the two classes exactly when
$(e/7)(e/3)=1$ in Legendre symbols, from the signs
of the powering permutations on the two supports.
For an odd prime length those signs follow by taking
a generator of the units, a cycle on the nonzero
letters. This also proves the sign rule at eleven.

At order $15$ first take the $3$-part to be $r$.
Each five-element in $M$ lifts uniquely to a five-element
in $C_G(r)$. By L5 §9 the five-Sylow group in $M$
has order $125$ with center of order five, the line
of a five-cycle in the spare eight letters. All its
other elements off this center fuse and lift to
doubles at five in $G$. Thus the two possibilities
are $15A,15C$ and the first centralizer has order
$3\cdot750$ by L5 §2. For the second, use the double
centralizer of L5 §8. It has normal subgroup $S$
of order $5^4$ with center of order $25$ and quotient
by $S$ isomorphic to $S_3$. An element of order three
in that centralizer centralizes $Z(S)$ and has no
nonzero fixed vector on $S/Z(S)$, as proved there.
Thus its centralizer has order $25\cdot3$.
With $3$-part a double, the centralizer $Q\rtimes B$
of D11 has a Sylow five-group of order five on the
spare letters. All generators fuse there by the
symmetric action in $B$. The centralizer order $90$
was computed in L5 §3. These three classes are
distinguished by their primary classes, which are
rational, so they too are rational.

This exhausts odd multiples of $2,3,5,7,11$ in the
sense of odd orders divisible by any of these primes,
since the centralizers listed at each prime have
no other prime divisors.

## 5. Even order

| Class | Projection | Centralizer | $n(g)$ | Field |
|---|---|---:|---:|---|
| $2A$ | $1$ | 39916800 | 34650 | |
| $4A$ | $2^2$ | 20160 | 840 | |
| $6A$ | $3$ | 120960 | 2520 | |
| $6B$ | $3^2$ | 2160 | 330 | |
| $6C$ | $3^3$ | 324 | 108 | |
| $8A$ | $4\,2$ | 480 | 120 | |
| $8B$ | $4\,2^3$ | 96 | 48 | |
| $10A$ | $5$ | 3600 | 450 | |
| $10B$ | $5^2$ | 50 | 50 | |
| $12A$ | $3\,2^2$ | 288 | 108 | |
| $12B$ | $3^2\,2^2$ | 72 | 48 | |
| $14A$ | $7$ | 168 | 84 | |
| $18A$ | $9$ | 18 | 18 | |
| $20A$ | $5\,2^2$ | 40 | 40 | |
| $22A,B$ | $11$ | 22 | 0 | $\sqrt{-11}$ |
| $24A$ | $4\,2\,3$ | 24 | 24 | |
| $24B,C$ | $4\,6$ | 24 | 24 | $\sqrt6$ |
| $28A$ | $7\,2^2$ | 28 | 28 | |
| $30A$ | $5\,3$ | 90 | 90 | |
| $30B$ | $5\,3^2$ | 90 | 90 | |
| $40A,B$ | $4\,2\,5$ | 40 | 40 | $\sqrt{10}$ |
| $42A,B$ | $7\,3$ | 42 | 42 | $\sqrt{21}$ |

Every even-order element is conjugate to $g$ whose
unique involution power is $t$. Its centralizer and
all conjugacies between such elements are in $H$.
Let $w$ be the projection of $g$ and $m=|w|$.
The test on the lift is $g^m=t$. For odd $m$ take
$t$ times the odd lift. All classes and centralizers
then lift from $A_{11}$, with orders doubled.
The odd cycle lengths at hand are $1,3,5,7,9,11$.
A cycle of length $9$ or $11$ can only have fixed
points in addition. At seven one can add a three.
At five one can add another five or up to two threes.
Otherwise there are at most three threes.
The only splittings of classes of permutations of odd order
from the symmetric group to the alternating group
are at distinct odd lengths including the ones,
namely $11$ and $7\,3\,1$. To see the criterion,
centralizers are generated by the cycles and by
interchanges of equal cycles.

For even $m$ a lift passes precisely when the involution
$w^{m/2}$ has two transpositions. The parity is even
and four transpositions would lift to involutions.
There is therefore no cycle of length eight. If
$4\nmid m$, the lengths with full $2$-part contribute
two pairs altogether, forcing two cycles of length two.
The remaining odd lengths fit on seven letters.
If $4\mid m$, exactly one four-cycle occurs and an
odd number of twice-odd cycles occupy at most seven
further letters. The latter are a single two, a single
six, or three twos. This gives precisely the even
projections in the table. Here and in the previous
paragraph the relevant length lists are exhaustive
among permutations of eleven letters.

For even $m$ each permutation class remains unsplit
on passing to $A_{11}$ since there is an odd cycle
permutation in the centralizer, meaning the permutation
of an even-length cycle. The two lifts over this
class are conjugate whenever a commuting permutation
in $A_{11}$ displaces a lift by $t$.

* With exactly two even cycles both of length two,
  use another pairing on the same four letters.
* With one four-cycle and three twos, use the
  interchange of two of those twos. The remaining
  four-cycle times a two is disjoint and even.
* At $4\,2$ or $4\,2\,3$ use the product of the
  two-cycle and a transposition on spare fixed letters.
  Its commutator with a lift is $t$. For example
  write the four-cycle as $(1\,2)(3\,4)(2\,3)$
  after labeling. The first two flips give a disjoint
  double and the last combines with the two-cycle
  into a double sharing just one flip with the
  conjugator. The three-cycle when present is disjoint.
* At $4\,6$ and $4\,2\,5$ the alternating centralizer
  is generated by $w$ itself, by the order. Its
  preimage is cyclic, so both lifts give separate
  classes.

For arithmetic, if there are $m_j$ cycles of length
$j$, including $j=1$, then the symmetric centralizer
has order $\prod_j j^{m_j}m_j!$. Take half when passing
to the alternating centralizer unless all lengths
are odd and distinct. Multiply the alternating order
by two in the lift, except in the first three bullets
where it is unchanged. This gives every order in §5.

## 6. Powering and fields

For either table a power prime to the order acts
trivially on a singleton entry and by the sign of
the indicated quadratic root on a pair. Here are
the two signs still to verify. In the split cases
$4\,6$ and $4\,2\,5$ write $g$ for one lift.
Inversion preserves its class. On a cycle numbered
by $\mathbf Z/j$ use the reflection $i\mapsto a-i$.
On an odd length this has $(j-1)/2$ flips and on
an even length either $j/2-1$ or $j/2$ according
to the parity of $a$. Multiplying the reflection
by the cycle changes the parity of $a$. On
$4\,6$ take two and two flips, respectively. On
$4\,2\,5$ take one, one and two. Both the resulting
permutation $v$ and $vw$ have four flips. Thus
an involution lift $s$ of $v$ satisfies $(sg)^2=1$,
which gives inversion on the lift.

At $24$ the power $13$ interchanges the classes
since $g^{12}=t$. For the power $17$ one keeps
the $2$-part and inverts the $3$-part. Invert
the six-cycle by the reflection with two flips
and leave the four-cycle fixed. This inverts the
odd part, but displaces the lifted $2$-part by
$t$. Indeed on the three opposite pairs of the
six-cycle the reflection fixes two opposite letters
pointwise, and on the other four letters acts as
a different double from the two opposite pairs.
The four-cycle times the untouched opposite pair
is disjoint and even. Thus powering by $17$ also
interchanges the two classes. The three powers
$-1,13,17$ generate the units modulo $24$.

At $40$ the power $21$ interchanges the classes
by $g^{20}=t$. Power $17$ fixes the $2$-part and
squares the five-cycle. The powering permutation
on five letters is odd, so it must be corrected
by an odd permutation on the other six centralizing
the four-cycle times the two-cycle. Take the two-cycle
itself. As in §5 this correction displaces the
lifted $2$-part by $t$, so $17$ interchanges the classes
again. Now $-1,21,17$ generate the units modulo $40$.

These give exactly the signs of $\sqrt6$ and
$\sqrt{10}$ respectively. Indeed the quadratic
root signs for $\sqrt 2$ follow from
$\zeta_8+\zeta_8^{-1}$, those for $\sqrt3$ from
$\zeta_{12}+\zeta_{12}^{-1}$, and those for $\sqrt5$
from $1+2(\zeta_5+\zeta_5^{-1})$. For the other
two fields the signs at eleven, and the product
of the signs at three and seven, were proved in §4.
For instance the difference of the sums over squares
and nonsquares modulo $p$, each sum of $p$-th roots,
has square $(-1/p)p$. Conjugation multiplies this
difference by $(-1/p)$ and its squared absolute
value is $p$ by summing the geometric series after
grouping pairs by the ratio of their exponents.
Thus the fields are indeed the ones displayed.
Ordinary irreducible columns distinguish the two
members of every pair, so the field of the full column
is exactly the indicated field.

For a power of smaller order decompose it into a
projection to its retained primary factors, possibly
reducing their orders, and a power by a unit at
the resulting order. For the even rows one can
simply power the permutation using §5 as long as
the result has even order. For odd order take its
odd lift and read §4. In particular the $2$-primary
projections of $24A$ and $40A,B$ have type $8A$,
and those of $24B,C$ have type $8B$. The order-$12$
projections by squaring the respective order-$24$
elements have types $12A$ and $12B$. The odd powers
of order nine cube to $3B$ and those of order
twenty-five have fifth power $5A$. For $15A,B,C$
the primary choices are precisely those of §4.
For the pair labels, index $22$ and $33$ by their
$11$-primary projection, and $42$ by its odd-order
projection. A projection retains exponent $1$
on its primary factors and exponent $0$ elsewhere.
Thus, for example, a literal cube of a $33$-element
is the third power of its indexed eleven, and the
square of a $42$-element is the square of its indexed
twenty-one. This specifies every power.

## 7. Comparison

The two tables are independent of any enumeration of
a large matrix or permutation image. In particular
the only smaller ambient order used here is (A).
The [$\mathrm{ATLAS}$ Lyons class list](https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/Ly)
gives a useful comparison for names, orders of centralizers
and the class interchanges by specified powers.
The labels within pairs are free choices until linked
by projections as above. Neither the ambient order of
that list nor the number or orders of the classes
disjoint from $\pi$ have been used in the proof.
