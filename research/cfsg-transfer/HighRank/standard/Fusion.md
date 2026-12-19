# An involution with quotient centralizer $2\times A_m$

## 1. A fusion theorem with no balance assumption

Let $t$ be an involution in a finite group $G$ with $tO(G)\notin Z(G/O(G))$. Put $H=C_G(t)$ and $B=O(H)$. Assume
$$
                   H/B=\langle\bar t\rangle\times A_m,
                   \qquad m\ge12,                              \tag{1}
$$
where bars denote images in this quotient. We use additive notation on elementary abelian groups at two.

**Theorem CF.** For every involution $u\in H$,
$$
       u\in t^G\quad\Longleftrightarrow\quad
                         \bar u\in\bar t A_m .                  \tag{2}
$$
Moreover write $m=4k+r$, $0\le r<4$. On $k$ disjoint four-sets take the independent normal fours of $A_m$. Let $V$ lift their direct product isomorphically, and put $E=\langle t\rangle\times V$. The action of $N_G(E)$ on $E$ is exactly
$$
              V\rtimes W,\qquad
              W=N_{A_m}(\bar V)/C_{A_m}(\bar V),               \tag{3}
$$
where a vector $v\in V$ in the first factor fixes $V$ pointwise and sends $t$ to $t+v$. Thus the full translation group is realized while fixing the entire product of fours pointwise.

This theorem uses neither a splitting of (1) in $H$ nor information about centralizers outside the class of $t$. In a nonabelian simple group the required movement of $t$ is automatic. The theorem is an intermediate fusion conclusion. It does not identify the ambient group from (1).

## 2. Two elementary facts on alternating groups

First, every involution $a\in A_m$ belongs to $C_{A_m}(a)'$. If it has $l\ge4$ transposition pairs, the even flips on these pairs form a group normalized by the full symmetric group on the pairs, which acts by even permutations of letters. Their commutators produce every flip of two pairs, by taking a flip on two pairs and replacing just one of them. These generate the even flips, including $a$. If $l=2$, take a flip of one pair corrected by a transposition on spare letters and commute it with the interchange of the two pairs fixing the spare letters. This gives $a$.

Second, an elementary abelian subgroup $F\le A_m$ of rank $2k$ has no nonidentity element fixed by its whole normalizer. Here are the details, including the other actions at this rank. An orbit of size $2^d$ costs $2^d$ letters and contributes at most $d$ to the rank, since a faithful transitive abelian permutation group is regular. With a pair orbit one must subtract one from the sum of these contributions by even parity, as nonidentity translations on an orbit of size at least four are even. A single eight-orbit loses one rank from half the number of letters and any larger orbit loses at least four. Thus one could only have a single eight and no pairs. But its contribution with any number of four-orbits is odd and at most $2k$ since $m/2-1\le2k+1/2$. Hence there is no eight either.

With just fours and singleton letters, $F$ is a full product of $k$ regular fours. Independent rotations of the fours give the assertion. With $p>0$ pairs and $s$ fours, the dimension inequalities give $p+2s=2k+1$. Thus $p$ is odd, $p\ge3$, and $F$ is the direct product of the regular fours and the even flips on the pairs. The case $p=1$ would make the claimed pair orbit fixed pointwise. Rotations on each four and arbitrary permutations of the pairs again have no common nonzero fixed vector. On the even-flip space the only possible extra vector would flip all the pairs, which has odd sign.

We record also the action on the regular product $V$. The full group preserving its decomposition into binary planes is
$$
                      W^*=\operatorname{GL}_2(2)^k\rtimes S_k .
$$
The group $W$ in (3) is either $W^*$ or its subgroup of even total internal sign. Indeed block permutations are even, each linear map on a block is induced by a permutation of the same sign on its four letters, and the centralizer on a block is its regular four. An odd sign can be corrected on spare letters exactly when $r\ge2$. In both cases $W$ contains independent rotations and all block permutations. It is transitive on vectors of each weight, where weight counts nonzero plane coordinates.

## 3. Getting a nontrivial orbit under one normalizer

The inverse image of any $2$-group downstairs in $H/B$ has Sylow groups mapping isomorphically onto that $2$-group. Lifts of the same $2$-group are conjugate by $B$, by Sylow conjugacy and deletion of a final Sylow factor. This allows any normalizing action downstairs to be realized on the chosen lift. For an involution it also shows that $C_H(u)\to C_{H/B}(\bar u)$ is onto whenever $u\in H$ has order two. These facts use only the oddness of $B$. In particular the $V$ of §1 exists.

Suppose $u\in H\cap t^G$ has image in $A_m$. By the first fact of §2 and the centralizer lift, $u$ belongs to $C_H(u)'(B\cap C_H(u))$. But the conjugate of (1) at $u$ supplies a homomorphism $C_G(u)\to C_2$ taking $u$ to the nonidentity element. It kills both factors, impossible. This proves the forward implication of (2), at every conjugate of $t$.

By [III.1, r01:isolated](../../RankTwo/01-isolation.tex), some $d\in H\cap t^G$ differs from $t$. The image of $d$ has shape $\bar t a$ for a nonidentity involution $a\in A_m$. Equality $\bar d=\bar t$ would give $dt\in B$ of order dividing two. Pairing the individual transpositions of $a$ into doubles puts $a$ into a conjugate of $\bar V$, with parity corrected by a transposition centralizing $a$. The odd-kernel adjustment then lets us take $d\in E$.

Write $\mathcal A$ for the group of linear maps on $E$ induced by $N_G(E)$. Its stabilizer at $t$ acts as $W$ on $V$, fixing $t$, by (1) and the lifting observation. We claim that $t$ is moved in $\mathcal A$. At $d$, the group $E$ lies in $C_G(d)$. In its quotient as in (1), the image of $E$ is the product of $\langle\bar d\rangle$ and some elementary abelian subgroup $F$ of rank $2k$ in the alternating factor. The full normalizer action of $F$ lifts to the given $E$. By §2 its fixed subspace in $E$ is just $\langle d\rangle$, so it cannot fix $t$. This argument allows $F$ to have pair orbits. We do not assume it conjugate to $\bar V$.

From now on use just the orbit of $t$ in $\mathcal A$. Write it as $t+Y$. By the forward implication $Y\subseteq V$ and by the claim it contains a nonzero vector. It contains $0$ and is a union of weight classes by $W$. The span of the differences of this orbit is exactly $V$. Indeed at any active coordinate of a nonzero member of $Y$, varying the entry by a rotation gives differences spanning the coordinate plane. Block permutations give the rest. Thus $\mathcal A$ preserves $V$ and acts faithfully by affine maps on $t+V$, identified with $V$ using origin $t$. Its stabilizer at $0$ is precisely $W$.

## 4. The two decompositions

Let $v\in Y$ have minimal positive weight $w$. Choose an affine map $g\in\mathcal A$ taking $0$ to $v$, and denote its linear part by $T$. The original planes $P_1,\ldots,P_k$ and their images under $T$ give two decompositions of $V$. The point stabilizer at $v$ acts on differences in the new planes as $W$. Also
$$
                             v+Y=T(Y).                          \tag{4}
$$

Every original plane where $v$ has zero coordinate is a new plane as well. Indeed its internal rotation fixes both $0$ and $v$. Its linear part has order three and difference rank two, meaning rank two after subtracting the identity. An element of $W^*$ with these properties rotates only one plane. A three-cycle of planes costs at least four in difference rank, and each internally rotated plane costs two. Thus this very plane, the image of the difference, occurs in both decompositions. The complementary sum of the active planes is also common, by intersecting the fixed spaces of these rotations. This is valid for an empty list of rotations too.

For each active index $i$ choose a nonzero $e_i\in P_i$ different from $v_i$, the coordinate of $v$. Every sum of a subset of these $e_i$ belongs to $v+Y$ since adding it to $v$ preserves weight $w$. By (4) and the minimality of $w$, every nonzero vector of this binary subspace has weight at least $w$ in the new planes. But it lies in the common sum of only $w$ active planes. Projection onto any one of those new planes is therefore injective on the subspace. Its dimension is $w$, giving $w\le2$.

If $w=1$, all planes are common, hence $T\in W^*$. We postpone this case until §6.

## 5. Excluding minimum weight two

Suppose $w=2$. Label the active planes by $1,2$. In each of the two new active planes, the projections of the two sets
$$
                   P_1-\{0,v_1\},\qquad P_2-\{0,v_2\}
$$
are nonzero and disjoint. Indeed any member or sum of one from each set was just shown to have full weight on the new active planes. A binary plane has three nonzero vectors, so at least one of the two sets projects to a singleton. This means the corresponding $v_i$ projects to zero. Since $v\in v+Y$ has weight two there, just one $v_i$ does so at each plane. They cannot be the same at both planes. After ordering the new planes, $v_i$ lies in the new plane of index $i$. For $e_i$ as above its projection to the opposite new plane is the single vector $v_{3-i}$, by disjointness. Thus the new plane of index $i$ is
$$
                   \langle v_i,\ e_i+v_{3-i}\rangle .
$$

Use the alternating bilinear form on $V$ that makes the old planes orthogonal, with two different nonzero vectors on a plane pairing to one. On $V$ define
$$
                   S_v(x)=x+(1+(x,v))v .
$$
It is an affine involution taking $0$ to $v$. Its linear part sends the old planes onto exactly the new planes, by the displayed description. Thus $g=S_v h$ for $h\in W^*$. We use function composition, rightmost map first, in the rest of this calculation. Multiplying by elements of $W$ on the right, we can take $h=1$, or, if the coset is odd, any internal linear transvection. All vectors of weight two are $W$-conjugate and $W$ preserves the displayed form. Consequently the same choice of the coset is available for every weight-two vector $v$.

Choose $v,z$ of weight two on blocks $1,2$ and $2,3$ respectively with different nonzero second coordinates. Then $(v,z)=1$. We can arrange $S_v h,S_z h\in\mathcal A$ with the *same* $h$, either the identity or the linear transvection $x\mapsto x+(x,v_1)v_1$ supported in the first plane. This $h$ centralizes both affine involutions because it fixes $v,z$ and preserves the form. A direct substitution gives
$$
         (S_v h)(S_z h)(S_v h)
                 =\bigl(x\mapsto x+(x,v+z)(v+z)\bigr)h .
$$
Indeed conjugating $S_z$ by $S_v$ takes its displacement vector to $v+z$ and replaces its affine coefficient by $(x,v+z)$. The right side fixes $0$, so lies in $W$. But $v+z$ has weight three and its linear transvection is outside $W^*$. It sends a vector in the first plane pairing to one with $v_1$ to a vector with all three coordinates nonzero. As $h\in W^*$ this is impossible. The argument uses $k\ge3$.

## 6. The translation group and the conclusion

We have $w=1$ and $T\in W^*$. As before, multiplying on the right by $W$ and conjugating by it give, for each weight-one vector $v$, an affine transformation $x\mapsto h(x)+v$ with the same choice of coset $hW$. If it is the identity coset, take $h=1$. Otherwise take two different nonzero vectors in one plane and the same transvection in a different plane for $h$. Multiplying the two maps gives translation by the sum of the two vectors, again of weight one. Conjugation under $W$ now gives translations by every weight-one vector, which generate all translations. As the stabilizer at $0$ was $W$, this proves (3).

Every involution with image in $\bar t A_m$ can be moved into $E$ by the pairing and odd-kernel argument of §3. The translations take $t$ to every point there outside $V$. This proves the converse in (2).

## 7. Scope and comparison

The argument concerns just elementary abelian subgroups of the given table. Their dimensions, component planes, affine transformations, orbit tests and choice of lifts can all be made by bounded lists. For a table of size $n$, subgroups use $2^n$ masks, maps on actual subgroups use at most $n^n$ tables and the affine computation has at most $n$ vectors. The proof therefore uses only the finite interpretation of [I.1](../../OddOrder/01-arithmetic.tex). No classification theorem for linear permutation groups is needed.

The [pinned fusion statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/OddStandard/AltStdSecFuseMain.lean), blob 4948c82e2a013be22a36875edc71bcfb3403ad64, concludes the assertion called FusionAll in the inner case. The theorem here proves that assertion from the centralizer quotient and movement alone. Its affine calculation also supplies the simultaneous choices (3). It leaves the subsequent construction and exclusion of an overgroup with interchanged factors open. The boundary $k=2$ really loses the three-coordinate contradiction in §5. Neither an outer automorphism in the centralizer nor higher cyclic $2$-part in place of $\langle\bar t\rangle$ is part of (1).
