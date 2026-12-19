# The four quaternion factors and the weak core

Use the [width-four theorem](Width.md), in particular $e=e_3=4$, $\beta=\{3\}$, $M=C_G(z)$, $Q=O_2(M)$, $V=Q/\langle z\rangle$ and $\Gamma=M/Q\le O(V)$. Fix $P\in\operatorname{Syl}_3(G)$ containing $B$. Write $H$ for the rank-three generated core at $P$ as in the [pinned definition](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/GeneratedCore.lean#L9-L18). This note proves

$$
 M\le H,\qquad
 \text{weak-core-local at }3\iff H=M
 \iff (\forall g\notin M)\ r_3(M\cap M^g)\le1.                         \tag{1}
$$

It also gives a list of five possibilities for the image $\Gamma$ and a restriction on the fusion of $z$ in $Q$. The arguments use no ambient classification. A finite calculation in the fixed space of size 256 is specified below and independently repeatable with [tori.py](tori.py). The word witnesses for connectivity avoid a search through subgroups of the orthogonal group.

## 1. Decompositions

A **decomposition** $D$ is an unordered orthogonal sum of four anisotropic binary planes. On each plane there is a cyclic group of order three, rotating its three nonzero vectors, acting trivially on its perpendicular space. Their direct product is denoted by $T_D$. Its elements of rank two after subtraction of the identity are precisely its eight single-plane rotations. Their images after subtraction of the identity recover $D$. Every elementary abelian subgroup of order $3^4$ of $O(V)$ is a $T_D$, by the weight-space argument of [Width §6](Width.md). Use $T_0$ for the image of $B$, and $D_0$ for the associated decomposition.

The orthogonal group is transitive on decompositions, since every bijection of summands with chosen linear isometries extends by orthogonal sum. By recovery the normalizer of $T_0$ is $S_3\wr S_4$. There are 11,200 decompositions by §2. Hence $|O(V)|=11200\cdot6^4\cdot24=348364800$, with 3-part $3^5$. A Sylow 3-subgroup is the semidirect product of $T_0$ by a 3-cycle on three summands. An element outside $T_0$ in this Sylow subgroup centralizes rank two in $T_0$. Thus the Sylow subgroup has a unique elementary subgroup of order $3^4$. Every elementary subgroup of order nine therein extends to an elementary subgroup of order 27. If it is outside $T_0$, take one element outside and adjoin its entire fixed group in $T_0$.

It follows that in any $\Gamma\le O(V)$ containing $T_0$, all rank-four elementary abelian 3-subgroups are conjugate in $\Gamma$. Indeed every Sylow 3-subgroup of $\Gamma$ has one by Sylow conjugacy and at most one by the ambient Sylow calculation. The same argument shows that every elementary subgroup of order nine of $\Gamma$ extends to a triple, since a Sylow of $\Gamma$ is either elementary of rank four or Sylow in $O(V)$. Both assertions also hold in $M$ since the kernel $Q$ is a 2-group, and a Sylow 3-subgroup maps isomorphically onto a Sylow of the image.

Write
$$
             \mathcal F=\{D:T_D\le\Gamma\}=\Gamma D_0 .
$$
Join two distinct members by an edge if $|T_D\cap T_{D'}|\ge9$. Conjugation preserves this incidence relation.

## 2. Ten short word certificates

The following table determines adjacency and more. Encode a vector as four successive pairs of bits, starting at the low end, with $q$ equal to the parity of the number of nonzero pairs. Use XOR for addition. Enumerate in lexicographic order the triples $(u,v,w)$ such that $0<u<v<w=u+v$, with all three norms one. These are the 1,120 anisotropic planes, represented once each. An increasing quadruple of their indices is a decomposition exactly when all pairs are perpendicular, tested on the first two listed vectors of each plane. The 11,200 quadruples in lexicographic order receive indices beginning at zero. The coordinate decomposition is the first one.

Use the rotation $u\mapsto v\mapsto w\mapsto u$ given by
$$
                        x\mapsto x+(x,v) w+(x,u)u.
$$
Write a word in order of application, left to right. In the moves column the digits $0,1,2,3$ denote rotations on $D_0$ and $4,5,6,7$ those on the indicated $D$, in listed plane order. In the final word the first four digits have the same meaning and digits starting at $4$ instead denote the successive listed moves. Leading zeros, if any, count as digits.

| $D$ | orbit under $N(T_0)$ | order of $T_0\cap T_D$ | orbit of $D_0$ under $\langle T_0,T_D\rangle$ | moves | final word |
|---:|---:|---:|---:|:---|:---|
| 0 | 1 | 81 | 1 | | |
| 1 | 108 | 3 | 40 | 527 | 4141 |
| 28 | 48 | 9 | 4 | 5 | 41 |
| 41 | 243 | 1 | 11200 | 4124, 5035, 40124 | 6516054 |
| 42 | 1296 | 1 | 11200 | 4124, 5235 | 451412455 |
| 56 | 1944 | 1 | 11200 | 4124, 7127, 40124 | 4513616425 |
| 68 | 3888 | 1 | 11200 | 7, 4124 | 450043345 |
| 5756 | 216 | 3 | 40 | 4, 5 | 4053 |
| 5758 | 864 | 1 | 11200 | 4, 40504 | 524400 |
| 5890 | 2592 | 1 | 11200 | 4235, 7236, 40604 | 5666562 |

Here are full checks for the finite assertions. On decompositions apply a vector permutation to each plane and sort both levels again. For column two start the orbit at $D$ with the four base rotations, the swap of the two bits in the low pair, and the three adjacent interchanges of the four pairs. These generate the normalizer. Take images until no change. Check that the ten orbits are disjoint and cover. In column three count the 81 rotation products on $D_0$ which preserve **each** individual plane of $D$. Such an element has order dividing three, so on each plane it is a rotation or the identity. Column four uses orbit closure starting at zero under the eight listed rotations. For each move check that its image of zero has overlap at least nine with zero, using the same 81 products. Check that the final word sends zero to $D$. The script checks every entry including the sizes.

**Connectivity.** For a row with $T_D\le\Gamma$, every move belongs to $\Gamma$ and preserves the component containing $D_0$, since its image of $D_0$ lies in that component. The base rotations preserve it as well. The final word therefore puts $D$ in the same component. For an arbitrary $D$ in the normalizer orbit, conjugate the words by a normalizer element carrying the representative to $D$. The conjugating element itself need not belong to $\Gamma$. The conjugated words lie in $\langle T_0,T_D\rangle$, which is sufficient. Thus $\mathcal F$ is connected.

## 3. All possible families

An overlap of one at any $D$ gives the whole set by column four. Otherwise $\mathcal F$ lies in the 373-element set $\mathcal P$ of decompositions with nontrivial overlap with zero. Enumerate subsets as follows.

1. Start the list with the singleton containing zero.
2. For each set $S$ on the list, including those appended later, try every $d\in\mathcal P-S$. Take the orbit of zero under the rotations of all planes appearing in $S\cup\{d\}$. Discard if the orbit leaves $\mathcal P$, and otherwise append the orbit if new.
3. For each nonsingleton retained, count common planes of the decompositions and list the supports of all elements of $\bigcap_{D\in S}T_D$ by the 81-product test. A support is the number of nonzero exponents in the four coordinates.

The orbit in step 2 contains $S\cup\{d\}$ by §1 applied to the group generated by those rotations. If $S\cup\{d\}$ lies in a genuine family $\mathcal F$, this orbit is contained in $\mathcal F$. Choosing any missing member of $\mathcal F$ repeatedly shows that the procedure finds every proper family. The last loop of [tori.py](tori.py) gives the following counts.

| size | number | common planes | supports with multiplicity |
|---:|---:|---:|:---|
| 1 | 1 | 4 | all 81 exponent vectors |
| 4 | 16 | 1 | 0, 1, 1, 3, 3, 4, 4, 4, 4 |
| 40 | 4 | 1 | 0, 1, 1 |
| 40 | 8 | 0 | 0, 4, 4 |

In each nonsingleton row there is one further useful check. Start with the 54 vectors of support two in $V$ and close under rotations from the family. The result is all 135 nonzero singular vectors. This holds for the whole family as well since it contains each of the proper families.

## 4. Interpretation of the list

Write $\Omega(W)$ for the subgroup of the binary orthogonal group generated by products of two orthogonal symmetries $s_x(v)=v+(v,x)x$, $q(x)=1$. On the spaces of dimension six and eight used here it has index two. The unitary groups below use the Hermitian form $\sum_i x_i\bar y_i$ over $\mathbf F_4$ with $\bar a=a^2$. The group $\Gamma U_m(2)$ also allows simultaneous field conjugation. After a choice of axes and orientations the possibilities are

| family | lower bound for $\Gamma$ | upper bound |
|:---|:---|:---|
| singleton | $C_3^4$ | $S_3\wr S_4$ |
| four | $C_3\times U_3(2)$ | $S_3\times\Gamma U_3(2)$ |
| forty with common plane | $C_3\times\Omega_6^-(2)$ | $S_3\times O_6^-(2)$ |
| forty with no common plane | $U_4(2)$ | $\Gamma U_4(2)$ |
| whole | $\Omega_8^+(2)$ | $O_8^+(2)$ |

Here is a proof including the generation facts. Every common plane in the two middle cases with one common plane is invariant, and so is its perpendicular complement. When there are forty decompositions through that plane, these are all possibilities since each plane occurs 40 times by counting incidences. Every anisotropic plane of the six-space occurs among them. To verify the extension assertion directly, the complement of an anisotropic plane in that six-space is a nonsingular four-space of plus type. In a binary nonsingular space, split off planes with a polar-dual basis successively. A plane has either three norm-one vectors or one, and a pair of anisotropic planes is isometric to two hyperbolic planes. Indeed the diagonal two-space in their sum is totally singular. Split off a hyperbolic plane through one vector of it and the other projects to a nonzero singular vector in the remaining plane. The parity of the number of anisotropic planes is invariant since the excess of zeros over ones multiplies on orthogonal sums and is respectively $-2$ or $2$ on a plane. This proves the complement assertion, and also that every anisotropic plane occurs in the eight-space.

In dimension $2m\ge6$ any two different norm-one vectors $x,y$ with $(x,y)=1$ are interchanged by $s_{x+y}$. When $(x,y)=0$, the affine space $(z,x)=(z,y)=1$ has dimension $2m-2>m$. It cannot consist of singular vectors, since then its translation space would be totally isotropic for the polar form by taking second differences. A norm-one member gives a two-step path. Thus the symmetries act transitively on norm-one vectors. The stabilizer of $x$ acts symplectically on $x^\perp/\langle x\rangle$ with kernel $\{1,s_x\}$. Indeed each coset has a unique norm-one lift, so the kernel fixes $x^\perp$ pointwise. All symplectic transvections downstairs lift via those same norm-one representatives. Transvections generate the binary symplectic group by aligning one symplectic pair at a time. A nonzero vector can be carried to any other by one transvection on the sum if their pairing is one, and otherwise via a vector pairing to one with both. After fixing $e$, two distinct candidates $f,f'$ dual to $e$ with pairing one are aligned by the sum transvection fixing $e$. If the pairing is zero, pass through $f+e$. Continue on the perpendicular complement. This proves generation of the orthogonal group by symmetries.

For an isometry $g$, multiplication by $s_x$ changes the parity of $\operatorname{rank}(1-g)$. If $x$ is outside $\operatorname{im}(1-g)=\operatorname{Fix}(g)^\perp$, the new fixed space of $s_xg$ is the old fixed space intersected with $x^\perp$, of codimension one there. Otherwise choose $v$ with $gv=v+x$. Equality of the two norms gives $(v,x)=1$, so $s_xg$ fixes $v$ in addition to the old fixed space, and the change is at most one by the rank-one difference. Thus the even products have index two. For $(x,y)=1$ the product $s_xs_y$ is a rotation on the anisotropic plane spanned by $x,y$. For distinct orthogonal $x,y$ insert $s_zs_z$ on the two-step path above. Hence all plane rotations generate precisely $\Omega$. This proves the orthogonal lower bounds.

When the common torus intersection has order three with support four, its generator is a scalar of order three after identifying each plane with $\mathbf F_4$ in a suitable orientation. When the family has size four, the two elements of support three together with the identity instead give this scalar subgroup on the invariant six-space. These subgroups are normalized by $\Gamma$ since support is half the rank after subtraction of the identity. A normalizing isometry is linear or semilinear over $\mathbf F_4$. The norm is the given binary quadratic form. A linear isometry of that norm preserves the Hermitian form since polarization gives its trace, and varying a scalar on one input determines the element of $\mathbf F_4$ by the nondegenerate trace pairing. This proves the upper bounds.

Decompositions respecting the scalar are exactly decompositions into nonisotropic unitary lines. There are $40,12,2,1$ choices for the first line in dimensions $4,3,2,1$ respectively, by counting odd supports and dividing by three. The perpendicular complement again admits an orthonormal basis. A nonzero nonsingular Hermitian space contains a norm-one vector by trace polarization, so induction applies. Dividing by the factorial for order gives 40 decompositions in dimension four and four in dimension three. Therefore all such decompositions occur. The rotations generate the full unitary groups in dimensions three and four. They act transitively on the decompositions by §1, since the group generated by the rotations contains all their tori, adjoining the separate common axis rotations in the three-dimensional case. The stabilizer of the base decomposition consists of the independent rotations and the coordinate permutations. To interchange the first two coordinates on any three coordinates take the word 223223 in §2 notation, where digit 2 rotates the third axis and 3 rotates the diagonal line on the three coordinates. Both rotations multiply by $\omega$ on that line, with $\omega^2=\omega+1$. The word is checked on all vectors in the script by using the plane $(21,42,63)$ for this diagonal. This proves both unitary lower bounds.

Finally a $\Gamma$-invariant subspace is a sum of base planes, since subtracting the identity from each coordinate rotation isolates one coordinate by an invertible operation there. A sum of one or three gives a common plane, and a sum of two forces the singleton case. Indeed the two complementary four-spaces each have just six norm-one vectors, with the two triples uniquely recovered by pairing. The subgroup $T_D$ respects both four-spaces for every $D\in\mathcal F$, and its odd order prevents an interchange of the two planes in either. Thus the two cases with no common plane and size above one are irreducible. In the singleton case reducibility is equivalent to intransitivity of the permutation group on the four planes.

## 5. Passing to the weak core

Use the [finite graph theorem of B7](../B7/Graph.md), valid for any odd prime of rank at least three. Its vertices are triples, meaning elementary abelian groups of order 27 here, with adjacency by a common elementary subgroup of order nine. The core $H$ is the stabilizer in $G$ of the component $\Delta$ containing the triples of $P$. In particular all triples in $B$ belong to $\Delta$.

The four quaternion subgroups generating $Q$ each centralize a complementary triple in $B$, so $Q\le H$. For a decomposition in $\mathcal F$, each Sylow 3-subgroup of the inverse image in $M$ of $T_D$ is an elementary lift. Any two lifts differ by conjugation by an element of $Q$, using Sylow conjugacy in that inverse image and its factorization as $Q$ times one lift. Suppose two tori share a plane of order nine. The same argument for the inverse image of that plane permits conjugation of one lift by $Q$ so that the lifts have a plane in common. All triples within a single lift are mutually adjacent or equal. A common plane extends in both lifts, so if one lift has all triples in $\Delta$, the other does too. Conjugating back by $Q$ preserves this conclusion. By connectivity in §2, every lift has its triples in $\Delta$. Apply this to $B^m$ for every $m\in M$ to get $M\le H$.

By Sylow conjugacy in $G$, weak-core-local is equivalent to $H$ being contained in a 2-local. Since $M$ is a maximal 2-local, this gives the first equivalence in (1). If $H=M$, every triple in $M$ belongs to $\Delta$, since a Sylow 3-subgroup of $M$ containing $B$ can be taken inside $P$ after choosing $P$ accordingly. For an arbitrary initial $P$ containing $B$, all its triples are in the component of the triples of $B$, so this change does not alter $\Delta$. Here one uses the single-component property inside each Sylow from B7. A plane common to $M$ and $M^g$ extends in each by §1, yielding $\Delta=\Delta^g$ and $g\in H=M$.

Conversely, suppose the bound on intersections in (1) holds. For every plane $X$ of order nine in $M$ one then has $N_G(X)\le M$ since $X\le M\cap M^g$ whenever $g$ normalizes $X$. Thus every triple sharing a plane with a triple in $M$ lies in $M$, as it centralizes that plane. By path induction $\Delta$ consists only of triples in $M$. For any $g\in H$ a triple in $B$ is carried to a triple in $M\cap M^g$, giving $g\in M$. This completes (1).

## 6. A fusion consequence

Under the equivalent conditions (1), $N_G(B)=N_M(B)$ and $C_G(B)=\langle z\rangle\times B$ by the intersection bound and [Width §6](Width.md). For every $t\in z^G-\{z\}$,
$$
                         r_3(C_M(t))\le1.                                  \tag{2}
$$
Indeed $C_G(t)$ is a different conjugate of $M$. Any involution in $Q-\langle z\rangle$ maps to a nonzero singular vector. If the vector has support two, the remaining two coordinate rotations lift to a subgroup of order nine in $B$ centralizing that involution. Each odd rotation fixing its image fixes the lift since the fiber has size two. This contradicts (2) for a conjugate of $z$. In every nonsingleton case all singular vectors can be carried to support two by §3, so
$$
              z^G\cap Q=\{z\}\quad\text{if }|\mathcal F|>1 .
$$
In the singleton case the only possible additional conjugates in $Q$ have support four. The singleton has solvable image, since $S_3$ and $S_4$ are solvable.

These conclusions concern fusion into $Q$. They leave the possibility of conjugates in $M-Q$. They do not by themselves prove the general weak-core exclusion or recognize $G$.

## 7. Arithmetic scope

The finite checks use fixed bit masks of lengths 256, 1,120, 11,200 and at most $2^{373}$ subset indices for the family list. Each orbit computation adds a new element or terminates after testing the finite generator list. The table can be checked by bounded integer predicates with traces for the queue contents, and each vector permutation can alternatively be checked by direct binary addition. The large upper bound for the family search can be replaced by 29 rounds of processing one family followed by an empty-queue test. The remaining arguments use finite table subgroups, their masks, orbits, and paths of length at most the number of graph vertices. They admit the primitive recursive induction conventions of the manuscript. The script checks the fixed calculations and gives reproducible data for a future formal proof. No MM0 verification is claimed.
