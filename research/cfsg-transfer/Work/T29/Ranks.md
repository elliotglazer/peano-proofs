# Two tests for small local ranks

Throughout let $X$ be nonabelian simple with a full literal tag-3 witness.
All positions refer to [Table L](Catalogue.md). Simplicity and the signed
derivations are essential to transporting a property from any one generated
image. No assumption of a presentation comparison in the reverse direction
enters the tests.

## R1. Exact order and fixed rank at index 8

Use [the seven double cosets](../../HighRank/quasithin/J4.md#1-a-transfer-lemma-for-subgroup-indices),
in particular §§1–4 and the [fixed certificate](../../HighRank/quasithin/j4/certificate.json).
In the binary image of dimension 112 there is a proper subgroup $K$ of
order $501397585920$ with a normal translation subgroup $E$ of order
$2048$. Properness follows already from the two orders, the normality in
$K$ and simplicity of $X$. The weight identity in §1, before dropping
its second factor, says
$$
 [X:K]\left(1+\sum_{i>0,\ w_i\in K}m_i\right)=173067389,
 \qquad (m_1,\ldots,m_6)=(15180,3400320,32643072,28336,54405120,82575360).
$$
For clarity, the identity counts weighted representatives of each right
coset of $K$. The adjacency counts $a_{ij}$ of §3 have row sum $15180$
and $m_i a_{ij}=m_j a_{ji}$ with $m_0=1$. Thus the counts are stationary
under averaging by right products $t k$, $k\in K$, where $t$ is the
additional involution. A maximum propagates to all cosets because
$tK$ generates the group. At $K$ itself the count is $|K|$ times the
displayed parenthesis. Summing the constant count gives the equality.
There is no presumption that the seven labels represent different double
cosets.

Test all $2^6$ subsets by summing the selected weights with 1 and
taking the remainder of $173067389$. Only the empty and full subsets
give zero. The latter forces $X=K$. Hence
$$
 |X|=501397585920\cdot173067389=86775571046077562880.
$$
This strengthens the divisibility consequence used in
[45 §2](../../HighRank/projective/45-orders.md). An upper bound on
$P_8$ is proved separately in [J1–J4](JankoFour.md). The matrix
verifier also directly tests $t\notin K$, so [J5](JankoFour.md)
applies the same subset argument without a simple-table hypothesis.

By [J4 §4](../../HighRank/quasithin/J4.md#4-the-characteristic-subgroups)
$E$ is characteristic in a Sylow 2-subgroup. Indeed the projection $B$
of a normal elementary abelian subgroup of $E\rtimes Q$ is normal
elementary abelian in $Q$. Its order times $|C_E(B)|$ bounds the
original subgroup order. Every nontrivial $B$ in the exhaustive table
gives a product strictly less than $2048$. Thus $E$ is unique of its
size among normal elementary abelian subgroups there. Conjugating gives
such a characteristic subgroup in every Sylow 2-subgroup.

For every automorphism $\tau$ of $X$ of order two, including outer ones,
$r_2(C_X(\tau))\ge6$. The number of Sylow 2-subgroups is odd, so one
is fixed by $\tau$. On its characteristic elementary subgroup of
dimension 11 the operator $\tau-1$ has square zero, hence kernel
dimension at least 6. This bound survives quotienting the fixed group
by its normal odd subgroup. In particular the fixed quotient cannot be
$A_s$, $S_s$, $C_2\times A_s$ or $C_2\times S_s$ for $s\le9$.
Indeed a faithful permutation action of an elementary group of rank
$r$ on $s$ points has $s\ge2r$. An orbit of size $2^j$ contributes
at most $j$ to the rank since the induced abelian transitive action
is regular, and $2^j\ge2j$. The direct factor adds at most one.
An enlarged eight-letter condition allowing additional 2-power index
requires its own check.

## R2. Cyclic odd Sylows

**Theorem.** All odd Sylow subgroups of $X$ are cyclic if and only if
its supplied index is 5. Every other index forces an elementary
subgroup of rank at least two at some odd prime.

At 5 the [computed order](../../HighRank/balance/SmallImages.md)
is $175560=2^3\cdot3\cdot5\cdot7\cdot11\cdot19$.
At 7, 10, 13–25 the literal diagrams and assignments of
[B6, SporadicRank §§1–3](../../B6/SporadicRank.md) supply at least
three commuting independent threes already on the simple group.
In the four diagram arguments a collapse of an edge forces equality
by propagation down the tree, incompatible with generation. In row 20
the extra generator $a$ of order dividing three must be nonidentity by
the displayed end relations there. The commuting products $a,de,gh$
have distinct nontrivial characters for conjugation by $d,g$, so are
independent. The ten matrix tests give four threes and at 7 the three
entries $x,y,c$ give three. None of the extra assertions about lifts of
these groups is needed.

For the other indices the following are independent additional checks.
At 0–4 use the assignments of [SmallImages §1](../../HighRank/balance/SmallImages.md),
writing the positive letters in their given order as $a,b$. The two
words on each line commute, cube to identity and give nine distinct
products with exponents 0,1,2. Products act rightmost first.

| Index | First word | Second word |
|---|---|---|
| 0 | bbaab | abbba |
| 1 | aaabaaab | bbbabb |
| 2 | bbbabbbbbbb | abbbbaabbba |
| 3 | babbbababbabbbabab | abbbababbabbbababb |
| 4 | ababbabbabbabababbababababba | bbabbababbabababbababbabab |

At four other indices consider a purported cyclic Sylow of order $m$
on the indicated faithful representation over $\mathbf F_q$. The
orders of the groups are those of [Table L](Catalogue.md), including
R1. The representations are those of [B5 §2](../../B5/Sporadic.md)
and [BinaryActors §1](../../B6/BinaryActors.md).

| Index | $m$ | $q$ | Dimension | Order of $q$ modulo $m$ |
|---|---:|---:|---:|---:|
| 6 | 27 | 5 | 14 | 18 |
| 8 | 1331 | 2 | 112 | 1210 |
| 9 | 125 | 2 | 20 | 100 |
| 12 | 125 | 2 | 28 | 100 |

Here $m$ is a prime power coprime to $q$, so the generator is semisimple
and has a primitive $m$-th root as an eigenvalue. Indeed $t^m-1$ is
separable and a least common multiple of proper divisors of $m$ cannot
equal $m$. The distinct successive $q$-powers of that root are also
roots of the characteristic polynomial. The final column exceeds the
dimension, a contradiction. One can equivalently use the factor
degrees of $t^m-1$ in the bounded field tables of Part I.

Finally at 11 the [order](../../B6/Held.md) has 7-part $343$. On the
[50-dimensional assignment](../../B5/eights.json) over $\mathbf F_7$,
the upper left two-by-two minor of $b-I$ has determinant 1. Thus $b$
is nonidentity of order seven by its relator. If a cyclic Sylow
containing it had generator $g$, then $b=h^{49}$ for some $h\in\langle
g\rangle$. Now $(h-I)^{343}=0$, so $(h-I)^{50}=0$ by descent of images.
In particular $b-I=(h-I)^{49}$ has rank at most one, contrary to the
minor.

To see that noncyclicity gives the asserted rank, suppose an odd
$p$-group $S$ has no elementary subgroup of rank two. Every abelian
subgroup is cyclic. Take an abelian normal $A$ of greatest order.
It is self-centralizing, since otherwise the nontrivial normal
$C_S(A)/A$ meets $Z(S/A)$ in a subgroup of order $p$, whose inverse
image is abelian normal. If $S>A$, some $x$ acts on $A$ with order
$p$, with $x^p\in A$. Writing $|A|=p^d$ forces $d\ge2$. The acting unit
is $1+k p^{d-1}$ with $k$ a unit. Indeed it is 1 modulo $p$ and
raising $1+up^j$ with $p\nmid u$ and $j\ge1$ to the $p$-th power raises
the valuation of its difference from 1 by exactly one, by the binomial
formula for odd $p$. Thus $x^p\in C_A(x)=A^p$. Choose $y\in A$ with
$y^p=x^{-p}$. Then $(xy)^p=x^py^p=1$, as the geometric sum of the
acting unit is $p$ modulo $p^d$. This gives an order-$p$ element outside
$A$ commuting with $A[p]$, a contradiction.

**Application.** The two-factor case of [B6, Socle](../../B6/Socle.md)
requires cyclic odd Sylows on both isomorphic simple factors. Thus if
one carries a sporadic witness, its index must be 5. The conclusion
concerns that factor, with the odd-kernel statement still coming from
Socle §3. No ambient identification follows.

## Checks and arithmetic

[ranks.py](ranks.py) verifies both signs and all literal relators at
0–4, the nine products, the indicated minor in the supplied He
assignment, the three residue orders by direct modular powering, and
all 64 divisors in R1. It rejects repeated words in each pair,
a false relator on every permutation model, a corrupted weight set
with the same total, and each proposed order shortened by one.
The upstream subgroup and matrix tests remain as specified above.
These fixed integer calculations use [L4](Catalogue.md). Variable
Sylow groups, abelian normal subgroups of greatest order and fixed
orbits are found by finite subgroup and element tests. All valuation
steps and powers are bounded by the orders of the finite groups
involved, and the descent of images has length at most 50.
