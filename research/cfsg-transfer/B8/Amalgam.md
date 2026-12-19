# Uniqueness of the local isomorphisms

This note compares two instances of the local picture in [Frames](Frames.md). Denote the second instance by hats. The hypotheses here are only the **local conclusions** of [Geometry](Geometry.md) through Frames. We use neither simplicity nor generation of the second group in this note. A frame $J$ through $x$ and a sextet $V$ of $J$ containing $x$ determine
\[
           M=C_G(x),\qquad N=N_G(J),\qquad D=N_G(V).
\]
Each of these groups is finite. By an isomorphism of the local groups we mean separate isomorphisms of the three groups agreeing on all pairwise intersections.

**Theorem.** Identify $N$ and $\widehat N$ using the split Golay descriptions, taking the octad $x$ and the sextet $V$ to their designated counterparts. This isomorphism extends uniquely to isomorphisms of $M,D$ as above. The same map on $M$ works simultaneously for all 35 sextets in $J$ containing $x$.

## 1. Intrinsic recovery of the extraspecial subgroup

Write $R=M\cap N$, $Q=O_2(M)$, $A=J\cap Q$, and $W=A/\langle x\rangle$. The given identification of the normalizers takes $R$ to $\widehat R$. It takes $A$ to $\widehat A$ since its 32 elements are zero, $x$ and the 30 octads disjoint from $x$. We show it takes $Q$ to $\widehat Q$.

The description of the parabolic on $W$ in $M/Q$ gives $QJ=O_2(R)$, with $R/(QJ)=\mathrm{GL}(W)$. Indeed $J/A$ supplies the full group of alternating shears, and the linear group has no normal 2-subgroup by its irreducible action and the fixed vector lemma. The group $QJ/A$ is elementary, since the two factors commute modulo their intersection and each quotient is elementary. The summands are $Q/A\simeq W^*$ and $J/A\simeq\bigwedge^2 W$. They have dimensions four and six.

Both modules are irreducible. For the exterior square, write a bivector in a basis adapted to its rank as $e_1\wedge e_2$ or $e_1\wedge e_2+e_3\wedge e_4$. In the latter case adding the transform by $e_1\mapsto e_1+e_3$ yields a nonzero decomposable. The orbit of a nonzero decomposable spans. Thus $Q/A$ is the unique invariant four-space in $QJ/A$, since any such space has zero image under the projection to the six-space. This proves the assertion.

## 2. Extending the isomorphism to $M$

The kernel of the action of $M$ on $Q$ is $\langle x\rangle$ by the local hypotheses. The image in $\operatorname{Aut}(Q)$ is exactly the inverse image of $\Omega_8^+(2)$ under the map induced on $Q/\langle x\rangle$. In fact every automorphism inducing the identity there adds a linear sign functional and therefore is inner by nonsingularity. All inner automorphisms occur, and the quotient image has already been proved to be the even orthogonal group. The identification of the two $Q$'s preserves the square forms, hence also the rank-parity kernels. Consequently it identifies $M/\langle x\rangle$ and $\widehat M/\langle\widehat x\rangle$ with a single group $L$, compatibly with $R$ and $\widehat R$.

For clarity, the extension argument uses a coset sum. Form
\[
 B=\{(m,\widehat m):m,\widehat m\text{ have the same image in }L\}.
\]
Let $B_R$ be the inverse image in $B$ of $R/\langle x\rangle$. Its index is 135. On $B_R$ the given isomorphism $f:R\to\widehat R$ gives the homomorphism $\epsilon$ to $\mathbf F_2$ determined by $\widehat m=f(m)\widehat x^{\epsilon(m,\widehat m)}$. Choose representatives $r_i$ for the cosets $r_iB_R$ of $B$. Write $g r_i=r_{gi}h(g,i)$. Then
\[
                          E(g)=\sum_i\epsilon(h(g,i))
\]
is a homomorphism, by the product rule for $h$ and permutation of indices. On the central group $\langle(x,1),(1,\widehat x)\rangle$ it agrees with $\epsilon$ by oddness. Thus $E|_{B_R}+\epsilon$ factors through $R/\langle x\rangle$.

There is no nonzero homomorphism from that quotient to $\mathbf F_2$. First its restriction to $Q/\langle x\rangle$ vanishes since the two successive linear factors $W,W^*$ have no invariant functional. Next the alternating-shear factor has none by §1. Finally every elementary generator of $\mathrm{GL}_4(2)$ is a commutator of two others, so the map vanishes. Hence $\ker E$ is the graph of an isomorphism $M\to\widehat M$ extending $f$. Each projection is bijective because the central involution in its kernel has $E$-value one.

For uniqueness, the difference between any two extensions is central since they agree on $Q$. The resulting homomorphism to $\mathbf F_2$ vanishes on $R$ and so is zero by odd index.

## 3. Extending to a sextet normalizer

Put $C=C_G(V)$, $S=O_2(C)$ and $T=C\cap N$. By [FourSpace](FourSpace.md) and [Frames](Frames.md), $C/S$ has order 18 and $[C:T]=3$. The normal 2-group $S$ fixes all three frames through $V$. Indeed its orbit sizes on this transitive $C$-set are equal, divide three and are powers of two. Thus $S\le T$.

We need the following exact centralizer inside $C$.
\[
                            C_C(S)=Z(S)=V .
\]
Use $y\in V$ as in FourSpace §1 and its moved plane $P$ in $Q/\langle x\rangle$. Any element centralizing $S$ fixes $P^\perp$ pointwise since $S$ contains its full inverse image in $Q$. The pointwise stabilizer of $P^\perp$ in the orthogonal group has only the identity and the image of $y$. This follows from the two-dimensional alternating shear description. After multiplication by $y$ if needed the element is in $Q$ and centralizes the inverse image of $P^\perp$. It is therefore over $P$, so belongs to $V$. Conversely $V\le S$ is central in $C$.

The map on $M$ already identifies $C$ with $\widehat C$ since $x\in V$. It identifies $S$ as well and agrees with the map on $N$ throughout $T$. Put $U=N\cap D$. Then $D=CU$ since $C$ is transitive on the frames through $V$. For $u\in U$ compare on $\widehat C$ the transported conjugation by $u$ with conjugation by its image in $\widehat U$. These automorphisms agree on $\widehat T$, and hence on $\widehat S$. Their difference fixes $\widehat S$ pointwise. For any $c\in\widehat C$ its image under the difference automorphism thus differs from $c$ by an element centralizing $\widehat S$. The displayed equality puts this factor in $\widehat V$, central in $\widehat C$. The factors define a homomorphism to $\widehat V$ vanishing on the subgroup of index three $\widehat T$, so they all vanish.

Consequently the maps on $C,U$ combine on the product $D$. Agreement on $C\cap U=T$ gives well-definedness, and the conjugation check gives multiplicativity. The inverse comparison gives bijectivity. To check compatibility on $D\cap M$, write its elements $cu$. Since $C$ fixes $x$, the factor $u$ then lies in $R$, where the two maps already agree. Uniqueness follows from $D=CU$.

The proof uses only bounded subgroup formation and coset sums. It yields simultaneous compatibility on each of the indicated triples of groups. It does not impose relations between arbitrary words alternating the local groups. A separate argument is required for that step.
