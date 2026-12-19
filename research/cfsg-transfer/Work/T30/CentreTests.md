# Testing the displacement condition for centre comparison

## 1. Passing between a cover and its simple quotient

Write $M$ for a quasisimple group with centre a $2$-group, $S=M/Z(M)$. This applies to any component of an $X_i$ in [Z1](Centres.md). The action of $\operatorname{Aut}(M)$ on $S$ is faithful by perfectness. For any involutory automorphism $f$ the image of $C_M(f)$ is normal in $C_S(f)$. Indeed the map sending $s$ to $h^{-1}h^f$ modulo $[Z(M),f]$ for a lift $h$ of $s$ is a well-defined homomorphism from $C_S(f)$ to $Z(M)/[Z(M),f]$, with precisely that image as its kernel. Hence $O(C_M(f))$ maps into $O(C_S(f))$. Each odd-order element of $C_S(f)$ has a unique odd-order lift, fixed by $f$, by the central $2$-kernel.

Here is a useful sufficient test for (A) of Z1. Suppose for a four $F\le\operatorname{Aut}(M)$ and an odd prime $p$ that

1. the $p$-elements of the $C_S(f)$, $f\in F^\#$, together generate $S$,
2. for each $f$, $O(C_S(f))$ is a $p'$-group centralizing all $p$-elements of $C_S(f)$.

If $[C_M(f),F]\le O(C_M(f))$ throughout, each such $p$-element $x$ has $x^a=xy$ with $y\in O(C_S(f))$ for $a\in F$. Since $x$ and $y$ commute and $x^a$ has $p$-power order, $y=1$. Condition 1 would make $F$ trivial.

## 2. Odd classical groups

**Z2.** Condition (A) holds for every cover as in §1 of the following simple groups over odd $q$.

* Linear and unitary projective special groups in natural dimension at least three.
* Projective symplectic groups in natural dimension at least six, and in dimension four for $q\ge5$.
* Projective orthogonal groups in natural dimension at least seven.

Use $p$ the defining characteristic. Condition 1 is [FixedGeneration §1](../../HighRank/outer/FixedGeneration.md). We check the precise odd-core requirement of condition 2. In the split eight-space use a point family invariant under the given four by [OrthogonalGeometry](../../HighRank/balance/OrthogonalGeometry.md), as in FixedGeneration. This choice is in the simple quotient only.

Write $C=C_S(f)$ and $J=O(C)$. We use a subgroup $D$ of $C$ satisfying

* all $p$-elements of $C$ lie in $D$,
* $J$ normalizes $D$,
* $O(D)$ is central of order prime to $p$.

Then $[D,J]\le O(D)$. For a $p$-element in $D$ the displacement by $J$ is trivial by coprime orders and centrality. Every $p$-element of $J$ lies in $D\cap J\le O(D)$ and so is trivial.

We give the choices of $D$ explicitly. They are projective images of products of special linear, special unitary, symplectic, or derived orthogonal groups on the indicated summands. Use the trivial group on a line, and on a quadratic plane. At dimensions at least two for the linear, unitary and symplectic groups, and at least three for the orthogonal groups, the odd-core tests are [Linear (1)](../../HighRank/balance/Linear.md), [Unitary §4](../../HighRank/balance/Unitary.md), [Symplectic (1)](../../HighRank/balance/Symplectic.md) and [Orthogonal §1](../../HighRank/balance/Orthogonal.md). They apply over all the odd fields used below, including the special linear and special unitary planes at three. They put the odd core in the scalars, of order prime to $p$. To pass through a scalar kernel, first remove its odd part. Across the remaining central $2$-kernel the preimage of a normal odd subgroup has a unique odd complement by coprime complements and centrality. This complement is normal. Thus projective images and products have the asserted odd-core property. A quadratic plane contributes no $p$-elements by its dihedral isometry group of order $2(q\pm1)$.

Use the automorphisms and matrix decompositions of [FixedInvolutions §§2–4](../../HighRank/outer/FixedInvolutions.md) and the individual centralizer tests cited below. A $p$-element in the projective group can always be represented by a $p$-element in the natural special or derived group, by lifting through the scalar kernel and taking the $p$-part. Its representative is unipotent. In a projective identity between unipotents the extra scalar is one by eigenvalues.

* A nontrivial field action without linear-type duality descends to a fixed basis by norm scaling. A projectivity in $C$ has a representative over the fixed field, by normalizing one nonzero entry to one. For linear groups take the descended special linear group. For symplectic or orthogonal groups the descended form is defined up to a common scalar and take its symplectic or derived orthogonal group. For unitary groups the descended form is symmetric or a scalar times alternating, giving respectively special orthogonal or symplectic isometries, using the derived orthogonal group in the former case. Each of these groups embeds before projection by extending its matrices. In the orthogonal ambient group use extension of commutators. The fixed projectivities act on the descended form by similitudes and normalize the chosen group. A unipotent representative fixed projectively by the field change is fixed exactly. Its multiplier and determinant are one. In orthogonal type it is in the derived isometry group by reflection generation and odd order. See [Linear §2](../../HighRank/balance/Linear.md), [Unitary §5](../../HighRank/balance/Unitary.md), [Symplectic §2](../../HighRank/balance/Symplectic.md) and [Orthogonal §2](../../HighRank/balance/Orthogonal.md).
* Linear-type duality, possibly combined with field conjugation, has fixed projectivities the similitudes of a symmetric, alternating or hermitian form by [Linear §3](../../HighRank/balance/Linear.md). Take the derived orthogonal, symplectic or special unitary group respectively. Its image is contained in $C$ by the isometry and determinant conditions. Again all $p$-elements lie in it by multiplier, determinant and orthogonal abelianization, and the fixed projectivities normalize it.
* Otherwise $f$ has a linear representative $T$ with $T^2=dI$. A fixed projectivity can only conjugate $T$ to $\pm T$. Thus representatives of odd-order projectivities commute with $T$. For square $d$, in linear type use the product of special linear groups on the eigenspaces. For perpendicular nondegenerate eigenspaces in the formed types, use the corresponding products on those spaces, extending by identity on the other space. For paired totally isotropic eigenspaces take the special linear group on the first with contragredient action on the second, conjugate contragredient in unitary type. In the paired orthogonal case the special linear group lies in the derived isometry group by perfectness in dimension at least four. All $p$-elements lie in these choices by restriction of a unipotent representative, using again the exponent-two orthogonal abelianization. Commutation with $T$ preserves the two summands, so $J$ normalizes the choices.
* For nonsquare $d$, ordinary linear type gives the special linear group over the quadratic algebra $k[T]$, now a field. Unitary type has no such case by the norm square-class calculation of [FixedInvolutions §2](../../HighRank/outer/FixedInvolutions.md). In symplectic or orthogonal type use the extension-field form in [Symplectic §3](../../HighRank/balance/Symplectic.md) or [Orthogonal §5](../../HighRank/balance/Orthogonal.md). For self-adjoint $T$ it is alternating or symmetric respectively, giving the extension-field symplectic or derived orthogonal group. For skew-adjoint $T$ it is hermitian after scaling, giving the special unitary group. In each case commutation with $T$ gives extension-field linearity and preservation of the displayed form by the original isometries. Conversely its isometries preserve the original form by taking the appropriate coefficient. The special unitary group in the orthogonal case is perfect in the required extension dimension at least four, and extension of commutators suffices in the symmetric case. The extension-field determinant of a $p$-element is one and orthogonal $p$-elements are derived. This proves both containment of the $p$-elements and normalization by $J$.

This establishes condition 2, and proves Z2. No use is made of a hypothesis that every involution centralizer has trivial odd core.

## 3. Alternating groups

**Z3.** Condition (A) holds for a nontrivial perfect central $2$-cover of $A_n$, $n\ge8$.

By [Covers §2](../../HighRank/standard/Covers.md) the centre has order two, every double transposition lifts with square the central involution, and lifts of different double transpositions on the same four letters have commutator that involution. There are noncentral involutions in this cover, since a product of lifts of double transpositions on disjoint four-sets has square one by the disjoint commutation there.

Suppose $F$ is a counterexample. It acts faithfully on the letters by [Alternating §1](../../HighRank/balance/Alternating.md). For $f\in F^\#$, write $k$ for its number of transpositions and $l=n-2k$ for its number of fixed letters. By §1 the displacement by $F$ on any odd-order element of $C_{A_n}(f)$ belongs to the odd core of that centralizer.

If $l\ge4$, this odd core centralizes the alternating group on the $l$ fixed letters, since that normal subgroup has trivial odd core, including at four. Displacement of a three-cycle on these letters therefore belongs to its intersection with the odd core and is trivial. The four fixes these letters pointwise by the supports of all their triples.

For $k\ge3$, the even flips within the $k$ pairs form a normal elementary group of order $2^{k-1}$ in $C_{A_n}(f)$. Its action by pair permutations is faithful since all two-subsets distinguish permutations. Thus the odd core, centralizing this elementary group, acts trivially on the pairs and hence on all their letters by odd order. In particular $F$ must centralize on the moved letters each order-three permutation simultaneously cycling three pairs, preserving the corresponding chosen orientations. These are even permutations. The action of $F$ on the pairs centralizes every three-cycle, so is trivial for $k\ge4$ by supports and also for $k=3$ by coprime orders. Thus each member of $F$ acts by flips on the $k$ pairs, and these flips are constant across all pairs by commutation with the simultaneous cycles. Some nonidentity member fixes all $2k$ letters individually. The preceding fixed-letter argument for that member forces $f$ to fix them too, impossible.

It remains that each $f\in F^\#$ has $k\le2$ and hence $l\ge4$. Therefore $F$ is supported on the moved letters of each $f$. Two letters cannot support a four. Hence all three involutions have the same four moved letters, and they are the three double transpositions there. Their automorphisms on the cover are inner since this is so on the quotient and central displacement is trivial. Taking a lift of $f$ in $C_M(f)$, another member sends it to its product with the central involution by the commutator calculation. This is impossible for displacement in the odd core, proving Z3.

The arguments use only the listed internal finite matrix calculations, permutations and central quotients. Changing coordinates on a given indexed simple type uses bijections of the certified finite carrier. Extension-field bases, matrix entries, scalar kernels and supports are bounded arrays as in the cited proofs. The two tests are invariant under a transported isomorphism. They require no uniform central-extension classification beyond the alternating calculation used at $n\ge8$.
