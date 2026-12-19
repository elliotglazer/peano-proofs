# Removing the odd index restriction in the split linear case

## X1. Statement

Keep the hypotheses of [A1](LinearRoots.md), including the B8 domain and condition (3) of [L1](LinearNormalizer.md), but drop oddness of $[N:H]$, where $H=\langle L,J\rangle$ and $N=N_G(H)$. Instead assume the $S^*$ clause that every $p$-subgroup of $C_G(L)$ is cyclic. Then $G=H\simeq\mathrm{PSL}_d(q)$ and the same indexed answer holds. We organize the proof of X1 after A5 using the following two tests.

1. Every $2$-subgroup normalized by $E=\langle x,y\rangle$ is contained in $N$.
2. For each $e\in E\setminus\{1\}$ and $g\in G$, $e^g\in N$ implies $g\in N$.

The second implies the first by the generation argument of L2. We separate them because the first alone has useful consequences below. The same conclusions from these tests apply to conjugate planes under $N$.

### X2. Faithfulness from the first test

By A5 the subgroup $H$ is a central image of $\mathrm{SL}_d(q)$ with center of odd order. In particular $O_2(H)=1$ since a proper normal subgroup is central by A2 and $H$ is not a $2$-group.

Let $D=C_G(H)$, so $D\triangleleft N$, $D\le C_G(L)$, $x\in C_G(L)\setminus D$ and $x$ normalizes $D$. If $p\mid |D|$, the element $x$ normalizes a Sylow $p$-subgroup $P$ of $D$. Indeed the number of Sylow $p$-subgroups is one modulo $p$, by the action of one of them on that set. A fixed Sylow subgroup contains the acting one by taking their product, so is equal to it. Apply the orbit count for $\langle x\rangle$. Now $P\langle x\rangle\le C_G(L)$ is a $p$-group containing two distinct subgroups of order $p$, impossible by cyclicity. Hence $p\nmid|D|$.

If $D$ has even order, $E$ stabilizes a Sylow $2$-subgroup $R\ne1$ of $D$ since the number of these subgroups divides $|D|$. Then $H,E\le M=N_G(R)$. Its core $Q_M=O_2(M)$ is normalized by $E$, so lies in $N$ by test 1. Thus

$$
              [H,Q_M]\le H\cap Q_M\le O_2(H)=1.
$$

Characteristic two in the full $2$-local $M$ gives $H\le Q_M$, a contradiction. This proves oddness of $|D|$.

Take the transvection $r$ of L3 on two coordinates outside the support of $E$, relabelling as there, and use the images in $H$ of the displayed matrices. We have $D\le C=C_G(r)$ and $Q=O_2(C)\le N$ by test 1. Normality in $N$ and in $C$ gives $[D,Q]\le D\cap Q=1$. By characteristic two at $C$, $D\le Q$. Thus

$$
                      C_G(H)=1,\qquad Z(H)=1 .
$$

By A5 we now have the actual projective special linear model for $H$, and conjugation embeds $N$ in $\operatorname{Aut}(H)$. This deduction used neither test 2 nor oddness of the normalizer index.

## X3. Automorphisms needed here

Here is an elementary proof of the needed description. Every automorphism of $H$ is induced by

$$
      h\longmapsto A h^\sigma A^{-1}
      \qquad\text{or}\qquad
      h\longmapsto A(h^\sigma)^{-{\mathsf T}}A^{-1}
      \tag{9}
$$

projectively, for an invertible matrix $A$ and a field automorphism $\sigma$, with the superscript on entries. The two types are distinct, and in each type the field automorphism and the projective matrix are unique.

Indeed the transvections are exactly the nonidentity elements of centers of Sylow $2$-subgroups. The upper unitriangular subgroup is Sylow by L6 and has center $\{1+cE_{1d}\}$ by commuting with the adjacent matrix units. All transvections are conjugate by A2. For two transvections $1+vb,1+wc$, their product is a transvection or the identity exactly when the image lines $\langle v\rangle,\langle w\rangle$ agree or the kernel hyperplanes $\ker b,\ker c$ agree. The product minus the identity is $vb+(w+b(w)v)c$. It has rank two if both pairs are independent, and in the other cases has square zero and rank at most one. Projective ambiguity is removed by the common fixed space of dimension at least $d-2$.

The maximal sets of transvections pairwise satisfying this test are exactly the full sets with one prescribed line or one prescribed hyperplane. Two distinct pairs of line and hyperplane sharing one coordinate force every further pair to have that coordinate, and a set with only one pair of coordinates can be enlarged. Distinct sets of the same kind are disjoint. Intersections between kinds encode incidence because a transvection with given image line and kernel hyperplane exists exactly when that line lies in the hyperplane. The incidence graph is connected, since any two lines lie in a common hyperplane and every hyperplane contains lines. Thus an automorphism preserves the two kinds or interchanges them. Composing with inverse transpose in the second case reduces to an incidence permutation preserving both kinds.

For completeness, spans of lines are preserved since a span is the intersection of the hyperplanes containing it, with empty intersection the full space. By a linear change make the coordinate lines fixed. The line of the sum of the basis vectors has image with every coordinate nonzero, so a diagonal change fixes that line as well. In the affine patch with last coordinate one, the permutation fixes the origin and preserves each family of lines parallel to one coordinate axis. Thus each coordinate of the image depends just on that coordinate, by changing the others one at a time. The bijections $\sigma_i$ so obtained fix zero and one. In any two coordinates the diagonal line through the origin and $(1,1)$ is preserved, giving a common $\sigma_i=\sigma$. Its point at infinity is fixed, so parallel lines give $\sigma(a+b)=\sigma(a)+\sigma(b)$. The line through the origin and $(1,a)$ gives $\sigma(ab)=\sigma(a)\sigma(b)$. This determines the permutation on the affine patch and on all points at infinity by directions of lines. We have obtained a semilinear map.

The line action of $H$ is faithful by the scalar test in A2. On the sets just reconstructed, the action of an inner automorphism is the projective action on image lines. Therefore the action on lines determines a type-preserving automorphism of $H$, by transporting conjugations. This gives (9). A semilinear map fixing every line is scalar linear, by the coordinate lines, their pairwise sums, and the lines of $e_i+t e_j$. This gives the uniqueness assertion. In particular the quotient by the projective linear subgroup maps isomorphically to the product of the field group and the inverse-transpose group. The field group is cyclic of order $f$ since the Frobenius powers are distinct by root counting and a multiplicative generator has at most $f$ possible images by its minimal polynomial, as in A6.

## X4. A replacement for odd index in L3–L5

Keep the symbols $U,Z,X,L_0,C,Q$ of L3. Let $R$ be any $2$-subgroup of $N\cap C$ normalized by $L_0$. Then $R\le U$.

First, $R\cap H$ is normalized by $L_0$ but need not be normal in $C_H(r)$. Its image on $X$ in the block description of L3 is a $2$-group normalized by $\mathrm{SL}_m(q)$, where $m=d-2\ge3$. The same fixed-vector proof as there gives $R\cap H\le U$. Thus $[R,L_0]\le U$. An automorphism (9) fixing $r$ preserves its flag of image line and kernel hyperplane in the linear type, or does so after removing the graph automorphism $h\mapsto P_{1d}h^{-{\mathsf T}}P_{1d}^{-1}$, which fixes $r$. Its linear matrix in these coordinates is block upper triangular with equal first and last diagonal entries, as in L3, even when the determinant is unrestricted.

The action of an element of $R$ on $L_0$ modulo $U$ must be trivial. On its middle block transvections this is conjugation by an invertible $m$-matrix after a field map and possibly inverse transpose. In comparing such unipotent matrices modulo projective scalars, the first diagonal entry is one on both sides. The graph case is impossible. For a fixed $i$ and two different $j\ne i$, the matrices $1+E_{ij}$ have the same image line after subtracting the identity, while their inverse transposes have different such lines. In the other case the matrices with parameter one force the middle conjugating matrix to be scalar by commuting with all off-diagonal units. Arbitrary parameters force the field map to be trivial. The remaining block scalars have odd order modulo the upper radical, so an element of $2$-power order lies in $U$ projectively. The faithful action from X2 gives $R\le U$, as asserted.

Apply this first to $Q$, which lies in $N$ by test 1. Then $Q\le U$ and the rest of L3, including (5), holds verbatim. In L4 the kernel of $Y=N_C(U)$ on $X$ is a $2$-group normalized by $E$ and $L_0$. Test 1 and the result above put the kernel in $U$, hence it equals $U$. In the zero-pairing case of L4, the preimage of the pointwise isometries is needed only in $N$, given directly by test 1 for a conjugate plane. The nonzero-pairing case and the final use of $L_0$ use test 2. Thus $Y\le N$ without any odd index assumption. Finally the kernel $K$ in L5 is normalized by $E$ and $L_0$, since both normalize $Q$ and $Z$. It is again in $U$ by test 1 and the new result, and contains $U$. The maximal intersection argument of L5 applies unchanged. We have proved

$$
                              C_G(r)\le N .
                              \tag{10}
$$

## X5. All involutions of the normalizer

Every involution $s\in N$ commutes with a nonidentity element of some $H$-conjugate of $E$. Work in the faithful description (9). It suffices to find a decomposition into lines in which a diagonal matrix with at most two varying $p$-entries commutes projectively with the given action. The determinant correction of L2 is still valid, and an equality of the two induced conjugations gives equality in $N$ by X2.

* In the projective linear case use a two-dimensional Jordan block as in L6. Invertible lifts of projective involutions can be scaled to have square one because the squaring map on $\mathbf F_q^\times$ is bijective.
* In the field case with nontrivial $\sigma$ of order two, $AA^\sigma=\mu I$ with $\mu^\sigma=\mu$ by reversing the product. Divide $A$ by the unique square root of $\mu$, also fixed by $\sigma$. The resulting semilinear involution $\tau$ has a basis of fixed vectors. Indeed $v+\tau v$ and $cv+c^\sigma\tau v$ are fixed and span $v$ between them when $c^\sigma\ne c$. If $\lambda^\sigma=\lambda$, scale just one fixed basis vector. Otherwise $\lambda^\sigma=\lambda^{-1}$ since the action on the cyclic order-$p$ subgroup has order dividing two. Replace two fixed vectors $u,v$ by $u+cv,u+c^\sigma v$, which $\tau$ interchanges, and scale them by $\lambda,\lambda^{-1}$. This commutes with $\tau$.
* In the graph case write $D=A^{-1}$. Squaring (9) gives $\sigma^2=1$ and $D^{\sigma\mathsf T}=\mu D$ with $\mu\mu^\sigma=1$. Multiplying $D$ by the unique square root of $\mu$ makes it symmetric or Hermitian, because that root has $\sigma$-image its inverse. A matrix $T$ satisfying $T^{\sigma\mathsf T}DT=D$ commutes with the graph action in the sense that its inner conjugation commutes with (9).

  There is a nondegenerate hyperbolic plane for this form. In the symmetric case, the kernel of the linear functional $v\mapsto\sqrt{v^{\mathsf T}Dv}$ has codimension at most one, and its restricted radical has dimension at most one by nonsingularity. Two vectors in it have nonzero pairing since $d\ge5$. In the Hermitian case take an orthogonal basis with diagonal entries one. A nonsingular space contains a vector of nonzero norm, for otherwise expansion at $u+c v$ with nonzero pairing gives a nonzero trace for a suitable $c$, since $\sigma\ne1$. Scale its norm to one using square roots in the fixed field and proceed in its orthogonal complement. In three coordinates the sums of the first and second, and of the second and third, give the two isotropic vectors with pairing one. On the resulting hyperbolic pair take multipliers $\lambda$ and $(\lambda^\sigma)^{-1}$, acting identically on the orthogonal complement. This preserves the form.

Now $r^g=s\in N$ implies $e^{g^{-1}}\in C_G(r)\le N$ for such an element $e$ of a conjugate plane. Test 2 gives $g\in N$. Thus $r$ fixes only $N$ on $G/N$. It is central in some Sylow $2$-subgroup of $N$. Indeed, for $T\in\operatorname{Syl}_2(N)$ the intersection $T\cap H$ is Sylow in $H$ by normality and the index formula. The action of $T$ on $Z(T\cap H)\setminus\{1\}$ fixes a point by parity. This point is a transvection by X3 and so is $H$-conjugate to $r$. Applying [N2](Normalizer.md) now gives $N=G$. Simplicity and the nontriviality of $H\triangleleft N$ finish X1. The witness is the one constructed in A6, with no change in its parameter range.

## X6. Uniformity

All arguments use the finite operations in [N4](Normalizer.md) and [A6](LinearRoots.md). In X3 the two kinds of sets are enumerable by subgroup or subset masks, and the reconstructed projective space has at most $q^d$ lines and at most $q^d$ hyperplanes. A point or hyperplane can be represented by its first normalized vector or covector. In X4 each block computation is a matrix test, including the normalizer flag. X5 only needs bases of dimension at most $d$, choices among $q$ scalars and permutation actions on finite sets. The listed proofs involve induction on the number of coordinates or finite generated sets, so the deductions and witness formation are uniform in $I\Sigma_1$.
