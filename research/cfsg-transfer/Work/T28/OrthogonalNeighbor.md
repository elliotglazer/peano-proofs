# The ordinary orthogonal neighbors

## D6. Claim and conventions

Use [I1](LinearInput.md) through its first test. In place of the second test suppose some neighbor at the chosen plane has simple quotient $\Omega^\epsilon_{2r}(D)$ of rank $r\ge4$ over an even field. Then (21) holds. This includes both [ordinary $D$ and $\,{}^2D$ markings](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/GL83LieDefs.lean#L469-L484) with **no further condition** on $p$ and $D$. The separate label $\,{}^3D_4$ is outside this assertion. The ordinary split eight-space, including an action of triality order on that space's three families, is included.

Assume (27) of [R1](LinearLabels.md). Write $S=J/Z(J)=\Omega_{2r}^\epsilon(D)$ using the supplied label. The quadratic space and its isometry group are as in [O1–O5](OrthogonalFacts.md). By [OrthogonalGeometry §§1–4](../../HighRank/balance/OrthogonalGeometry.md) every automorphism is a semilinear similitude, except that for the split eight-space one first has a permutation action on three families whose point-family stabilizer consists of these similitudes. In either case the outer group is solvable. Indeed after restricting to the kernel of the family action if present, the field quotient is cyclic, scalar correction by a square root gives a linear isometry for elements of trivial field part, and the isometry quotient over $S$ has order at most two.

As in Z2, $p\mid |S|$, and O4 gives a noncentral order-$p$ lift. The component orbit and $p$-layer arguments of R3 now give nontrivial action of $K$ on $J$. Solvability just checked gives an inner action, so R2 gives
$$
                       K\le J,\qquad K\triangleleft C_J(x).
                       \tag{46}
$$
Apply [T5](Triality.md) to (46) in the split eight-space. This rules out a cycle on the families. Since $p$ is odd, the action of $x$ on $S$ is thus semilinear in every case.

## D7. Field action and nonsplit primes

A nontrivial field part gives a semilinear isometry of order $p$ fixing a nonsingular quadratic form over the field of size $D_0$ with $D=D_0^p$. Indeed scalar correction gives a semilinear isometry, faithful in this characteristic by the point action. The fixed basis of F4 makes all quadratic coefficients fixed, using the values on basis vectors and pairwise sums to read them. The fixed group in $S$ lies in the smaller isometry group and contains its derived group, which is perfect and simple by O2 since $r\ge4$. This derived group lies in the image of $C_J(x)$ by the commutator lift of R2. The perfect image of $K$ is normal in it and contained in it by the abelian isometry quotient. Hence they are equal, contradicting O2.

Thus $x$ induces a nonidentity inner action, as $\mathrm O/S$ has order at most two. We claim
$$
                               p\mid D^2-1 .
$$
Otherwise $p\ge5$, so the whole of $B$ acts on $S$ by semilinear isometries even in the split eight-space. Take $B_1$ and $A$ as in [H1](UnitaryNeighbor.md). The outer image is cyclic since the linear isometry quotient has order at most two and the field group is cyclic. If all actions are inner, O4 gives the power and commuting lifts of H1 directly. Otherwise choose $b\in B$ projecting to a generator of the outer image and use the same fixed basis argument as above for $b$. The group $A$ consists of isometries of the descended form, since these matrices commute with the field action of $b$ in the fixed basis. Its members are in the smaller derived group by odd order. The power operation of O4 over $D_0$ now yields a member of this derived group, hence in $S$, fixed by $b$. Its exponent is $D_0^{-2}=D^{-2}\ne1\bmod p$ since $D=D_0^p$. The commuting lifts are given by O4 over $D$ as before. This contradicts H1 and proves the claim.

## D8. The two possible matrix blocks

View $x$ now by its order-$p$ image $\bar x$ in $S$. Over the split field or its quadratic extension decompose the natural space by eigenspaces. The fixed space is nonsingular of even dimension. Each other summand is indexed by a reciprocal pair of eigenvalues.

If $p\mid D-1$ these are dual totally singular spaces, and the centralizer on each pair in the isometry group is the general linear group on the first acting dually on the second. If $p\mid D+1$, the two eigenvalues are Frobenius conjugate, and the centralizer on that summand is the unitary group on the first eigenspace over the quadratic extension. This follows by the Hermitian pairing in [S2](SymplecticNeighbor.md), with the quadratic form automatically preserved by the polar centralizer on the nontrivial summand as in O4.

The centralizer of $\bar x$ in $S$ therefore lies in a direct product of these groups with the isometry group of the fixed space. It contains all their perfect subgroups supported on a single summand since $\mathrm O/S$ is abelian. Their perfect factors considered in O2–O3, H2 and R4 consequently lie in the image of $C_J(x)$ by commutator lifting. The projection of $K$ on $S$ is perfect, quasisimple with simple quotient $\mathrm{PSL}_k(q)$, and normal in that image. It is one of these factors. In detail, the determinant, scalar and index-two quotients are solvable. Each small block group too small to admit a nontrivial image of $K$ can be omitted by the order comparisons in O2 and H2. The resulting image lies in the product of the perfect factors and is normal there. A nontrivial projective projection onto a factor is surjective onto its simple quotient by normality. Its commutator with the factor then gives a subgroup of the intersection surjecting to the same quotient, hence containing that factor by perfection. Quasisimplicity yields equality.

By H2 a unitary factor is impossible. O2–O3 and R4 leave the following.

1. The fixed space is a split six-space with $k=4$, $D=q$.
2. There is an active dual pair of dimension $k$ on each side, with $D=q$ and $K$ inducing the full special linear block.

In both cases $p\mid D-1$. For case 1 all moving planes are hyperbolic, so the whole space is split. By (45), $r\le4$ and therefore $r=4$. The group $B$ is generated by $E$ and $T_K$ from H1 since the latter has rank three and trivial intersection with $E=C_B(K)$, using $p\nmid4$. All its actions on $J$ are inner. Their image has rank four by the marked kernel test and is the full diagonal $p$-torus on four hyperbolic pairs by O4. An exchange on all four pairs belongs to $S$ and inverts this torus. The commuting lifts of O4 and the powering test H1 give a contradiction.

In case 2 the Witt index is at least $k$, hence exactly $k$ by (45). The only possible further space is one anisotropic plane, fixed by $\bar x$. The projection on $S$ is faithful on $K$ since the displayed special linear block has order $|\mathrm{SL}_k(q)|$. We can align $I$ with its positive positions as in I6. More explicitly one can conjugate by a general linear change on the positive space and its dual on the other, interchange the two spaces for inverse transpose, and apply the same field change to the block coordinates. Thus $K$ acts as the original $\mathrm{SL}_k(q)$ and its contragredient. On the positive space $\bar x$ is scalar with multiplier $\lambda^\alpha$ for some $\alpha\ne0\bmod p$, and it has the inverse multiplier on the negative space.

If $k$ is even or there is an anisotropic plane, we can exchange all $k$ pairs by an element of $S$, using also the reflection on the anisotropic plane when an extra reflection is needed. In case $p\nmid k$ we have $B=\langle E,T_K\rangle$ by ranks as above, and the exchange inverts its whole image in $S$. Apply [H1](UnitaryNeighbor.md) and O4. If $p\mid k$, let $z$ be the scalar $\lambda$ in $K$ on the positive block. It belongs to $T_K$. The equality of the actions of $x$ and $z^\alpha$ on $S$ gives $x=z^\alpha y^b$ in $B$ by the kernel test. Any lift $g\in J$ of the exchange normalizes $K$, since $K$ is the derived group of the preimage of its projective image. It sends $z$ to its inverse by faithful projection. Thus $gxg^{-1}\in E$, so (27) forces $g$ to preserve $\langle x\rangle$. It fixes $y$, so it normalizes $L$ and its field and graph factors have combined exponent one on $\lambda$ as in H1. This would fix $z$, impossible.

## D9. The odd number of hyperbolic pairs

There remains a split space of dimension $2k$ with $k\ge5$ odd, since $r\ge4$. Here the exchange of all pairs has not been assumed available in $S$. We use instead the projected-component test of [M3](LinearMatch.md).

First $J$ is normal in $C_G(y)$. Otherwise two distinct commuting conjugates give a local rank at least $2k>n$ by the torus lift of O4, using the normalizer of the Sylow two-subgroup above a root group of the first copy as in O5. Independence holds modulo the two component centers. Hence $C_G(E)$ normalizes $L,J,K$.

An automorphism of $S$ centralizing $K$ is induced by reciprocal scalars on the two spaces. Indeed $r=k\ge5$ gives semilinearity with no family exception by OrthogonalGeometry. In the indicated basis every parameter-one middle transvection acts on the two spaces by the ordinary matrix and its inverse transpose. The simultaneous centralizer of these parameter-one operations among linear matrices consists of separate scalars. The diagonal blocks commute with the off-diagonal matrix units. An off-diagonal intertwiner would give an invariant bilinear form for the binary elementary group on $k$ coordinates, necessarily zero. To check this, invariance under adding basis vector $e_i$ to $e_j$ forces the pairing of $e_i$ with every $e_l$, $l\ne j$, to vanish. Varying $j\ne i$ gives all entries. The argument also holds for the dual representation by taking inverse transpose. Arbitrary parameters now force the field part to be trivial. Preservation of the quadratic form gives reciprocal scalars.

It follows that $C_G(E)\cap C_G(K)$ acts through the product of two multiplicative groups on $L,J$, as in M2. Its kernel has order prime to $p$ by the cyclicity argument of X2 for $\langle L,J\rangle$. In particular its $p$-subgroups are abelian of rank at most two, and $K\triangleleft N_G(E)$ by the commuting-component argument of M2. Every element of $N_G(E)$ preserves the line of $x$ by (27) and the line of $y$ by applying the mixed-neighbor argument of M2 to the transported $J$. That argument uses only $K\le J$, normality in $C_G(y)$ and $C_E(J)=\langle y\rangle$. Thus $p$-subgroups of $N_G(E)$ centralize $E$. An element centralizing $K$ there fixes $y$ by the action on $L$ and $x$ by the just-computed reciprocal scalars on $J$.

These are exactly the three ingredients of M3 before projection, now with **every** mixed element admissible. The proof of M3 requires only the given $K=\mathrm{SL}_k(q)$, its normality in $C_G(E)$, the three normalizer assertions, the standard oddness clause (22), the local rank $k+1$ and absence of mixed neighbors. Thus (24) holds for any $e=ax+y$ with $a\ne0$ in additive notation on $B$.

The action of $B$ on $S$ is diagonal in the positive and negative coordinates. Remove the given diagonal on $K$ by extending to the dual block, then use the scalar centralizer just proved. These diagonal operations are in $S$ by odd order. Let
$$
                \chi:B\longrightarrow\mathbf F_p^k
$$
give the positive exponents. Then
$$
        \chi(x)=\alpha\mathbf1,\qquad \chi(y)=0,\qquad
        \chi(u_l)=e_l+c\mathbf1\quad(l\in I)
$$
for a single $c\in\mathbf F_p$, since $u_i-u_j$ is the usual paired scaling in $K$. Here $e_l$ denotes a unit vector among the $k$ exponents. The group $B$ has image the full $p$-torus by its kernel of rank one.

Choose $i\ne j$ in $I$. Take the signed exchange on the two pairs sending the positive position $i$ to the negative $j$ and the positive $j$ to the negative $i$, interchanging the mates accordingly. It lies in $S$ by the simultaneous pair exchange and the positive permutation with dual negative action. Choose a lift $t\in J$. This element normalizes $B$, and $t-1$ on $B$ has rank one.

Here are details accounting for the central kernel. The preimage in $J$ of the full $p$-torus is abelian by O4. For $b\in B$ choose $v$ in this preimage inducing its action on $J$. The displacement $tbt^{-1}b^{-1}$ equals $tvt^{-1}v^{-1}$ and belongs to this abelian preimage. It has order dividing $p$ because $v^p$ is central. It commutes with $B$ by the inner description of the action. Together with $B$ it normalizes the Sylow two-subgroup over a root group as in O5, so it belongs to $B$. On positive exponents its value is
$$
                     -(\chi_i(b)+\chi_j(b))(e_i+e_j).
                     \tag{47}
$$
If this value is zero the displacement is central in $J$. Conjugating $v$ twice by $t$ is the identity since $t^2\in Z(J)$. The central displacement then has order dividing two as well, so vanishes. This proves the rank-one assertion.

Take $l$ either in or outside $\{i,j\}$ so that $2c+[l\in\{i,j\}]\ne0$. Choose $a\ne0$ with
$$
                      2(a\alpha+c)+[l\in\{i,j\}]=0.
$$
Then $g=s_l t s_l$ normalizes $B$ and fixes the mixed element $e=ax+y$. Indeed $s_l\cdot e=e+u_l$ and this has zero displacement under $t$ by (47). However $g\cdot x-x=s_l\cdot(t\cdot x-x)$ has positive exponents
$$
                    -2\alpha(e_i+e_j)+d e_l
                                \quad\text{modulo constants}
$$
for some $d$, by R5. This is nonconstant since $k\ge5$. It acts nontrivially on $K$, so $g\cdot E\ne E$. Moreover $g-1$ has rank one, whereas $T_K$ acts on $K$ with rank $k-1-[p\mid k]\ge3$. Thus $g\cdot T_K\nleq E$. Both alternatives of (24) have failed. This excludes the last case and proves D6.

## D10. Bounds

The order, field and geometry bounds are those of O5, T5 and I7. The substitutions in M3 use exactly its coset and subgroup bounds with the same $k,p,q$. All choices of lifts in D9 are inside $J$. The actions are by matrices on spaces of dimension at most $2r$ over the supplied field. In particular the argument is uniform in $I\Sigma_1$ without triality class tables or an unrestricted multiplier calculation.
