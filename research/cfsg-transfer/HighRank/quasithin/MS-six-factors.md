# A low-rank involution in the six-point row

This note is an elementary module test for a perfect group $D$ with odd center and $D/Z(D)\simeq A_6$. It will also be used on the middle pairing quotient at longer distance. In this note all ranks on a binary module mean ranks over $\mathbb F_2$.

## 1. Automorphisms and the central extension

Use $A_6\simeq\mathrm{PSL}_2(9)$ and $\operatorname{Aut}(A_6)=\mathrm{P}\Gamma\mathrm{L}_2(9)$ from [Classical §2](../../B6/Classical.md) and [OddLinear §1](../../B6/OddLinear.md). The first identification uses only the index-six subgroup check recorded at the end. Write $\sigma$ for cubing in the nine-element field. Outer classes are given by determinant square class and by the field component.

There is no involution of nonsquare determinant with field component. Indeed if $a\sigma$ has projective order two, $a\sigma(a)=cI$ forces $c\in\mathbb F_3$ by commuting with $a\sigma$. Then $\operatorname{Norm}(\det a)=c^2=1$, so $\det a$ is a square. Since a Sylow 2-subgroup of $A_6$ is dihedral of order eight (take the Sylow group on four letters and correct its sign on the remaining two), it follows that
$$
             r_2(\operatorname{Aut}(A_6))\le3.                    \tag{367}
$$
Every outer involution is the first factor of a product of two inner-conjugate involutions giving a nonidentity inner involution. In the linear case a projective involution of nonsquare determinant has a representative with trace zero of square $b I$, $b$ nonsquare since $-1$ is square. A basis change gives the matrix with off-diagonal entries $b,1$ and zero diagonal. In the field case scale the representative to square one by the norm map. Its fixed vectors span over the field, since any linear functional vanishing on them vanishes on all $\lambda v+(a\sigma)(\lambda v)$, hence on $v$ by independence of $\lambda,\lambda^3$ as functions. Thus a basis change gives $\sigma$. In either basis conjugate by $\operatorname{diag}(s,1)$ with $s$ of order four. This is inner because $s$ is square, and multiplication of the two involutions gives the projective class of $\operatorname{diag}(-1,1)$.

Let $P$ be a Sylow 3-subgroup of $A_6$, elementary of order nine. For each odd prime $r$ the central $r$-subgroup of $D$ lies in the derived group of a Sylow $r$-subgroup by transfer. Indeed on a central element the transfer to the Sylow abelianization is the index power, and the power is coprime to $r$. At $r\ne3$ the projected Sylow is cyclic or trivial. At three the commutator pairing in the central preimage of $P$ is alternating and factors through $P$, so its image has order at most three. Consequently
$$
                 |Z(D)|=1\quad\text{or}\quad |Z(D)|=3.             \tag{368}
$$
In the latter case the commutator pairing is nondegenerate. Every automorphism inducing an outer involution on $A_6$ inverts the center. To check this, adjust by an inner automorphism to normalize $P$ and use the translation group on the projective line for $P$. A linear multiplier $s$ acts on it with determinant $\operatorname{Norm}(s)$ over $\mathbb F_3$, and cubing acts with determinant $-1$. These determinants give the action on the commutator pairing. Both possible outer involution classes therefore invert it.

All involutions of $D$ are conjugate. In the projection they are the double transpositions, and over each of these there is a unique involution by odd centrality. A representative $t$ inverts $P$ modulo the center, using $P=\langle(123),(456)\rangle$ and $t$ over $(12)(45)$. In the triple case cubes in the preimage of $P$ are trivial. In fact cubing to the central kernel gives a linear map on $P$ since commutators are central of order three. This map is invariant under inverting $P$ and so vanishes.

## 2. The small-rank test

Suppose $A$ is a binary $D$-module with nontrivial action and
$$
                              d_A(t)\le3 .
$$
It has exactly one nontrivial binary simple factor. Its rank at $t$ is two and the factor is one of the following.

1. A six-point heart, the quotient of the even vectors in $\mathbb F_2^6$ by the constants, through a suitable isomorphism of $D/Z(D)$ with $A_6$.
2. A three-space over $\mathbb F_4$ on which $D$ acts faithfully as a subgroup of $\mathrm{SL}_3(4)$ with its center of order three scalar.

Here the assertion that the rank is two concerns the factor. We first prove the classification for a nontrivial simple factor $A_0$, since ranks add as lower bounds on layers.

If the center acts nontrivially, a generator $z$ has minimal polynomial $T^2+T+1$ and supplies the field $\mathbb F_4$. Choose lifts $x,y$ of a basis of $P$ with $[x,y]=z$. On $A_0$ the three eigenspaces of $x$ have equal dimension since $y$ cycles them. Moreover $t$ inverts $x$ up to a central multiple and therefore interchanges two of these spaces. If the common field dimension is $m$, the binary rank of $t-1$ is at least $2m$. This forces $m=1$. A nonidentity involution on a three-space has rank one over the field. The action is faithful by quasisimplicity and the determinant is one by perfection. This proves the second alternative.

Now let $A_0$ factor through $A_6$. Decompose over a splitting field for $P$. Its normalizer on $P$ contains a quarter-turn interchanging the factors and inverting one, by interchanging the two triples and correcting sign by one transposition. Its two orbits of nontrivial weights have length four, the axis and the two-coordinate weights. Each pair of opposite weights is exchanged by $t$. Thus the rank bound allows exactly one orbit with multiplicity one. Nontriviality follows from generation by conjugates of $P$.

It follows that for one of the two classes of order-three elements the binary displacement rank is two. We can identify this class with the single 3-cycles. For completeness the required automorphism is induced by the two-row minor construction of [EvenFour §2](../../B6/EvenFour.md), formula (46) over the binary field. In $S_6=\mathrm{Sp}_4(2)$ on the six-point heart, transvections correspond to transpositions by [MS-binary §1](MS-binary.md). The exterior change squares to the identity and interchanges the involution classes of size fifteen by its action on a root transvection. For the squaring identity one uses the two upper and lower triangular groups and their generation, as proved there also over the binary field. The other class is the fixed-point-free involutions. The product of two such involutions of order-three product must consist of two 3-cycles, by the alternating cycle decomposition of two matchings. Thus the change interchanges the two classes of order-three elements and restricts to the derived subgroup $A_6$.

## 3. Gluing five-letter subgroups

Consider the subgroup $H_i=A_5$ fixing letter $i$. Its absolutely simple binary-characteristic modules after splitting are the trivial module, the two Frobenius twists of the two-dimensional column of $\mathrm{SL}_2(4)$, and the four-dimensional even vectors on five letters. Indeed $\mathrm{SL}_2(4)$ acts faithfully on the five projective points and has order sixty and even permutation image by its elementary generators. The two columns are absolutely simple by the matrix units and distinguished by their traces, for example using a determinant-one companion matrix with trace outside $\mathbb F_2$. The four-space restricted to a Sylow four-group is regular by deleting the fixed coordinate. Its fixed line is the sum on the other four letters and the translates of this vector span the four-space. Every nonzero submodule contains a fixed vector of the Sylow group, giving absolute simplicity. The four modules exhaust the list by the simple-module count of [ThreeModules §1](../../B6/ThreeModules.md), since $A_5$ has four odd-order classes, the identity, one class of 3-cycles and two of 5-cycles.

The two-dimensional columns would occur together by binary scalar descent and each has rank two on a 3-cycle. Thus the restriction of $A_0$ has only one nontrivial factor, the binary even four-space. This last descent can also be seen by descending the linear equations for homomorphisms to the known binary four-space from any nontrivial binary simple factor. The factor splits off. Indeed the regular module of a Sylow four-group is projective by freely lifting one basis vector, and injective by the dual calculation. Average the splitting over cosets of the Sylow group to split over $H_i$, since the index is odd. Thus for the four-space given as a subquotient we can first split it off inside its upper term and then extend a projection to the whole module. The remaining summand has only trivial factors and is fixed by perfection.

Write $W_i$ for the even vectors supported off letter $i$. There is consequently a unique $H_i$-isomorphism
$$
                          W_i\to[A_0,H_i],
$$
because the endomorphism ring is binary scalars by absolute simplicity. The maps agree on $W_i\cap W_j$. In fact each maps it to $[A_0,H_i\cap H_j]$: after deleting the common fixed letter on the five-point module, this is the augmentation space on the four moving letters. Its $A_4$-automorphism group is trivial. To verify this, the normal four-group fixes just the constants on that three-space and its differences into the constants separate the cosets of that line. Indeed on a two-set a double transposition either fixes the set or takes it to its complement. A commuting automorphism therefore fixes the line and induces the identity on the quotient. Its remaining difference factors through a homomorphism from the quotient to the constants, zero since a 3-cycle permutes its three nonzero vectors.

The maps now define an equivariant map from the even vectors on six letters onto $A_0$. Use the vectors of weight two as generators. Their values are independent of the omitted letter, and the triangle relations hold by omitting a letter outside each triple. These relations suffice by choosing a star of five generators. Equivariance follows from uniqueness at each letter, and the map is nonzero. It kills the constants by simplicity of $A_0$. The resulting heart is simple by transitivity on its fifteen nonzero classes represented by pairs. A double transposition has rank two on it, since its fixed pairs are the two swapped pairs and the pair of fixed letters. This proves the first alternative and the lower bound of two for every nontrivial factor. Such a factor exists by perfection, and at most one occurs by the hypothesis of §2.

## 4. Bilinear forms

The heart has an invariant nondegenerate alternating pairing, the dot product modulo the constants. This is its unique nonzero invariant binary bilinear form, because its restriction to the five-letter subgroup is absolutely simple. Thus its linear normalizer of the alternating action lies in $\mathrm{Sp}_4(2)$, which in these coordinates is $S_6$.

The triple-cover three-space is **not** self-dual over the binary field. Otherwise a nonzero invariant binary bilinear pairing on this simple module is nonsingular. Take a generator $z$ of the center and an element $g$ of order five. Use the eigenspace of $z$ with eigenvalue $\omega$ over a splitting field, identified with the given three-space, and the other eigenspace, its Frobenius twist. The pairing has to identify them as duals, by $z$-invariance. The eigenvalues of $g$ on the three-space are $1,\zeta,\zeta^{-1}$ for some primitive fifth root $\zeta$, because the nontrivial fourth-power orbits have size two. Those on its binary Frobenius twist are $1,\zeta^2,\zeta^{-2}$, different from those on its dual. This proves the assertion.

## 5. Input checks

* The labelling of the six letters is free up to the graph change. It need not be the original labelling on a given group. The rank at a double transposition and the absence of self-duality for the second alternative are independent of this choice.
* A rank bound of three counts opposite weight pairs and does not by itself bound the multiplicity of the trivial weight. The five-letter restriction and gluing in §3 dispose of that potential extra space.
* The factor through $A_6$ can occur when $D$ itself has nontrivial center. The classification makes no assumption of a split lift of $A_6$ in this situation.
* The only auxiliary numerical input is the subgroup of index six in [Classical §2](../../B6/Classical.md). The permutation generators are JCBDHIGEFA and EFDHIGBCAJ in the labelling of [OddLinear §4](../../B6/OddLinear.md). The order-60 closure assertion and the replay command on Node are recorded in [Lie-review](Lie-review.md) under numerical evidence. The rest uses spaces at most the original module in binary dimension, scalar extensions for finite splittings, and finite operations on tables. The weight multiplicity tests need roots of order three and five and the simple-module count uses the bounded common splitting of ThreeModules.
 
SHA-256 of the inputs follows.


```
OddLinear.md 52A031FEFC4E64DDD295D1ADCD6124CFB2EC32CFCD381BE06EE31405E98E1C62
Classical.md F543DEC534B42D249FF55DB328732E609D2414F36535E28FDDC406EEC766A7DD
oddlinear.mjs 64378A4EDD33C144ACDE2E9645BEC0339A2F89DA0B71F58C8D56E2EFB1C4C136
Lie-review.md 4A5AC204CCAA10371DE523271D44A360932076D02C42458963579105D700DEDC
EvenFour.md 02B7CB00232CF07071F2E9DD03DEBF0247FE96786760AA7633EACC93D615535F
ThreeModules.md 82F6760BBFC2A6F19F272B7AE18245941A06DF361756A395D54AC91A90EC09D0
MS-binary.md E6B154EB6F3A2325FFD63F5A3FD6798079139DA312D6BE9026553EE6B4D9C968
```
