# R4 · Classical catalogue comparisons

**Claim.** The six [StatedClassicalModel](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/StatedDefs.lean#L10-L92) alternatives, on their stated domains, give actual witnesses of the indexed arithmetic $C$. In the other direction every valid [v2 classical index](../../../../../releases/cfsg-v2.0.0/cfsg.tex#L4103-L4198) gives a stated model with the parameters below. Each comparison is by a finite isomorphism. This includes [ClassicalModels.inCatalog_of_statedClassicalModel](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Adapters/ClassicalCatalogReverse.lean#L137-L155) at [ComponentType](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentType.lean#L2605-L2634) and the classical cases in the [general bridge](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne/TCB/Final.lean#L20-L34). On these inputs no conclusion of the classification theorem or stronger simplicity theorem for the catalogue is needed.

Put $q=p^f$ for prime $p$ and $f\ge1$. The $n$ in the second column is the **source** parameter. The last column gives $(j,r)$ of tag 2 with the same $p,f$ unless an exception is indicated.

| Stated model | Range | Indexed output |
|---|---|---|
| $\mathrm{PSL}$ | $n\ge2$, $q\ge4$ if $n=2$ | $(0,n-1)$ with five substitutions in §5 |
| $\mathrm{PSU}$ | $n\ge3$, $q\ge3$ if $n=3$ | $(1,n-1)$ |
| $\mathrm{PSp}$ | $n=2$, $q\ge4$ | $(2,2)$ |
| $\mathrm{PSp}$ | $n=2$, $q=3$ | $(1,3,2,1)$ via §5 |
| $\mathrm{PSp}$ | $n\ge3$, $p=2$ | $(2,n)$ |
| $\mathrm{PSp}$ | $n\ge3$, $p$ odd | $(3,n)$ |
| $\mathrm{P}\Omega_{\rm odd}$ | $n\ge3$, $p$ odd | $(2,n)$ |
| $\mathrm{P}\Omega^+$ | $n\ge4$ | $(4,n)$ |
| $\mathrm{P}\Omega^-$ | $n\ge4$ | $(5,n)$ |

## 1. Input maps

Use field transport as in [R3 §1](Exceptional.md). For the [component type models](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Assembly/ComponentTypeDefs.lean#L32-L93) the map from a matrix subgroup $D$ to its image in the projective general linear group has kernel the intersection with the scalar matrices. Thus its image is isomorphic to the prescribed StatedProj. This follows directly by testing when the two matrices have the same scalar coset. The reindexing of the odd and minus forms is just the reassociation of the two signed blocks and the extra block. It carries isometries, commutators and scalars to the same objects. The parameter tests agree by expanding negation of a pair equality. This transfers [statedClassicalModel_of_classicalModel](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/ComponentClassification/ClassicalModelStatedBridge.lean#L103-L243) with precisely the given $n,p,f$. Inverse transport uses the inverse finite field isomorphism, including on the parameters in the minus plane. For the unitary case use the field order $p^{2f}=q^2$ in both directions.

In the models, closure of the determinant-one, Gram, isometry and unitary tests leaves their solution sets unchanged. They contain identity and are preserved by product and inverse by the defining matrix calculations, using the $q$-power automorphism in the unitary case. The orthogonal model uses the derived subgroup of the full quadratic isometry group. In particular it keeps the quadratic condition in characteristic two. These assertions use the actual [matrix recipes](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Open/MatrixModelCore.lean#L1-L72).

## 2. Linear and unitary groups

[Part III.15, two matrix tests](../../../RankTwo/15-indices.tex#L215-L342) identifies the v2 fixed group $H$ with $\mathrm{SL}_n(q)$ or $\mathrm{SU}_n(q)$, including the integral relations and conversion to the identity Hermitian matrix. Its Gram reduction is a basis change, so carries scalars to scalars. The scalar quotient comparison in [Part III.15](../../../RankTwo/15-indices.tex#L344-L425) already suffices from a nonabelian simple group with a stated witness. For use in the other direction we record the following details.

The determinant-one group is perfect by elementary generation and third-coordinate commutation in dimension at least three. In dimension two the upper and lower transvections are commutators via a diagonal with nontrivial square, available at $q\ge4$. A central element commutes with all elementary matrices and hence is scalar.

For $\mathrm{SU}_n(q)$ use [Generators §5](../../../B5/Generators.md#5-unitary-groups), in a basis of hyperbolic pairs and possibly one extra norm-one vector. In even dimension the short group $X_{12}$ is in the derived group by the diagonal scaling $\lambda^2\ne1$ there, where $\lambda$ generates the multiplicative group of the quadratic field. Conjugation by pair permutations with determinant one and scaled exchanges gives all the short directions. Their commutators supply the long directions by the trace-zero calculation there. In odd dimension use $U_i$ of that section. Some determinant-one diagonal scales the first parameter nontrivially, using $(\lambda,\lambda^{-1})$ on two positive positions or $\lambda^{2-q}$ as the scaling in dimension three. Thus the derived group covers the first parameter. Commuting these lifts supplies the full long group, giving the whole $U_i$, and the remaining directions follow as in §5.2 there.

Commutation with the positive and negative long groups gives commutation with both matrix units on each hyperbolic pair and their products. Thus a central element is scalar on each such pair and preserves the last line if present. The nonzero entries of the short groups force agreement across pairs and those of $U_i$ force agreement with the last line. Consequently the projective groups specified here are exactly $H'/Z(H')$ throughout the permitted indexed ranges.

## 3. Alternating forms and the rank-two exterior row

For row 3 the integral Gram equations hold on the prescribed letters and weight diagonals. The adjacent letters and their transposes give consecutive elementary positions on the first block, acting by inverse transpose on the second. The last letters give opposite transvections of the last plane. These generate the full symplectic group by [Generators §4](../../../B5/Generators.md#4-symplectic-groups-in-odd-characteristic). Thus the integral carrier is contained in the required group by the Gram equations, and contains it by specialized words. This argument only uses the two directions of the integral prescription in [v2 §23](../../../../../releases/cfsg-v2.0.0/cfsg.tex#L4155-L4184). Its generation step is row reduction, valid also in even characteristic and with two pairs.

For row 2 at $r=2$ the four subset vectors admit the ordered choices
$$
 e_1=v_{\{0,1\}},\quad e_2=v_{\{0\}},\quad
 f_1=-v_{\emptyset},\quad f_2=v_{\{1\}}.
$$
The last insertion sends $e_2$ to $e_1$ and $f_1$ to $-f_2$ on its two arrows. The replacement sends $f_2$ to $e_2$. The transposes give precisely the reverse arrows, and complementary subset weights are opposite. This is the preceding Gram and generation argument in dimension four, over every allowed field for that row.

In the symplectic groups of rank at least two, any short direction is in the derived group if $q>2$, by scaling a single pair. For rank at least three a third index gives this in all characteristics. Long directions follow by the commutator with parameter $2ab$ in odd characteristic and by square scaling for even $q>2$. At $q=2$ and rank at least three, conjugate the long transvection along $e_j$ by a short operation taking $e_j$ to $e_i+e_j$. The resulting transvection is the product of the two commuting long ones and the short cross term $1+E_{i,-j}+E_{j,-i}$. Passing to the abelianization therefore kills the long one at $i$. The centre is scalar by the two opposite long groups on each pair and short directions connecting the pairs, as in §2. This proves the required derived central quotient comparison, also for the even-field symplectic group in §4.

## 4. The other exterior rows

Use [Orthogonal §§1–2](../../../B5/Orthogonal.md#1-the-elementary-calculation-on-a-quadratic-space) on the literal subset matrices. Here $m$ is the number of hyperbolic pairs, $m=r$ in rows 2 and 4, $m=r-1$ in row 5. All three have $m\ge3$. Write $O$ for the full quadratic isometry group. The result up through the penultimate paragraph of §2 there puts the action of $H$ by conjugation between the perfect elementary group $E$ and $O$, with $O/E$ abelian. The kernel is scalar by the first sentences of the last paragraph there. These facts precede any simplicity hypothesis on $H'/Z(H')$. To see why the exact carrier enters, we specify what they use.

1. The insertions and contractions and, in row 2, the grade sign, span a space of operators $c(v)$ with $c(v)^2=Q(v)1$. Span preservation under conjugation is an integral word identity by reconstruction at the empty and singleton entries, so holds on the carrier after reduction. The split $Q$ has the hyperbolic pairs and an extra square in row 2. In row 5 the negative graph action combined with field conjugation fixes the earlier pairs and the final norm plane, and its fixed space spans after extending scalars.
2. The letters produce the elementary operations $X_{ij}(a),T_i(v)$ of that proof. For row 5 the products $(1+b c_i c_r)(1+\bar b c_i c_{-r})$ are fixed even when the factors need not be fixed. A matrix in the kernel commutes after extension with all insertions and contractions and hence is scalar, since it preserves the common empty line of the contractions and its images by insertion products.

Thus $E=O'$ and $H'$ maps onto $E$ with central kernel. If an element of $H'$ maps into $Z(E)$ then commutation with this element defines a homomorphism of $H'$ into that kernel. It kills the kernel and factors through the perfect $E$, so it is trivial. Hence $H'/Z(H')\simeq E/Z(E)$.

The centre of $E$ is exactly its scalar subgroup. With distinct absolute indices $i,j,k$ the product $(X_{ij}(1)-1)(X_{jk}(1)-1)$ isolates the matrix unit from $k$ to $i$. Their products span all matrix units on the hyperbolic part. Commuting with them forces a common scalar there and preserves the remaining summand. Commuting with the $T_i(v)$ on the mate of $e_i$ gives that same scalar on every $v$ of this summand.

For the minus model, take a root $\alpha$ of $s^2+bs+c$ in the quadratic field. Then $x^2+bxy+cy^2$ is the norm of $x-\alpha y$, giving the source plane. Conversely use any nonbase $\alpha$ and its monic minimal polynomial to obtain admissible $b,c$. Thus rows 4 and 5, and row 2 at odd $q$, give exactly the stated orthogonal quotients.

In row 2 at even $q$ the polar radical is the extra line $kz$ with $Q(z)=1$. Every isometry fixes $z$. Reduction modulo the line identifies $O$ with the full symplectic group on the pairs. Indeed lift a symplectic transformation $A$ by
$$
 v+t z\longmapsto Av+(t+\ell(v))z,\qquad
 \ell(v)^2=Q(Av)-Q(v).
$$
The right side has zero polar form and scales quadratically, so the unique square root is linear. This gives all lifts and forces the kernel to be trivial. By §3 the symplectic group is perfect with scalar centre, trivial here. Thus $E/Z(E)$ is the stated even-field symplectic quotient.

## 5. Omitted positions and finite tests

At $(n,q)=(2,4),(2,5)$ in the linear family use [Part III.4](../../../RankTwo/04-tori.tex#L498-L533) to return tag 1 index 5. At $(2,9)$ and $(4,2)$ use [Part III.15](../../../RankTwo/15-indices.tex#L21-L116) and its [exterior-square argument](../../../RankTwo/15-indices.tex#L151-L213) to return tag 1 indices 6 and 8 respectively.

At $(3,2)$ return $(0,1,7,1)$. The [source case split](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Adapters/ClassicalCatalogLinearUnitary.lean#L62-L116) includes this change. A short independent check avoids invoking a classification of dihedral Sylow groups for this one equivalence. On the seven nonzero binary triples take
$$
 a(x,y,z)=(x+y,y,z),\qquad b(x,y,z)=(z,x,y).
$$
On the projective line over seven use $s(u)=-1/u$ and $t(u)=u+1$. Close the identity under successive multiplication by $(a,s),(b,st)$. There are 168 pairs and each projection has size 168, as in [check_binary](check.py). The full orders are $7\cdot6\cdot4$ and $7(7^2-1)/2$, and both actions are faithful on the projective groups. Thus the pairs give the graph of the required isomorphism.

For the last omitted position $\mathrm{PSp}_4(3)$, [the source adapter](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Adapters/ClassicalCatalogReverse.lean#L51-L68) converts to $\mathrm{PSU}_4(2)$ via [GH74](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Exceptional/UnitaryFourTwo.lean#L154-L273). We give a short finite replay to bind the data to the required quotients. Use the five matrices at positions $0,1,3,9,16$ in [the symplectic list](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/GH74/Exceptional/UnitaryFourTwoData.lean#L14-L60), in ordinary row order. Compare with the same positions among normalized singular vectors in [the unitary list](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Fischer/Classification/PartIII/Beta/Data.lean#L16-L31). The code for the field of four elements is $0,1,w,w^2$, $w^2=w+1$.

* Use the 45 lexicographically ordered vectors of nonzero even weight with first nonzero entry 1. For each $u$ act on the lines by $v\mapsto v+u\sum_i u_i^2v_i$, normalizing again. This is determinant one by isotropy and is unitary by expanding the form.
* Check the five matrices preserve the alternating form and square to identity. Pair the first point with the first matrix modulo sign. Close under the five simultaneous actions, using conjugation on the matrices. There are 45 assignments, one per point, all distinct modulo sign. The other four specified pairs agree and all $45^2$ conjugation identities hold.
* The five point permutations generate a group of order $25920$ by closure. This is an image of the subgroup generated by the five matrices modulo signs, and of the subgroup generated by the five unitary transformations. Counting a symplectic basis gives projective order $80\cdot27\cdot8\cdot3/2=25920$. Counting orthonormal bases gives $120\cdot36\cdot6\cdot3$ from successive odd weights. Divide by three for determinant, attainable by scaling a single vector. The special unitary scalar kernel has order one since its elements have order dividing both 3 and 4. Hence both homomorphisms above are isomorphisms with the full groups.

[check_small](check.py) performs these tests. For both replays the closure loop appends a previously absent tuple, processes each appended tuple once, and verifies the final size. The tuple spaces are finite, so the computations give fixed numeral checks in arithmetic. Inverting either of the projection bijections produces an actual witness, including the composition with §2 at $(1,3,2,1)$.

## 6. Uniformity

The variable dimension arguments use only field tables, subspaces, linear maps and cosets. In the exterior rows the largest matrix side is $2^r$, an allowed primitive recursive bound. The equations for the prescribed carriers use the v2 procedure. The span and Gram restrictions are integral identities on parameter letters, yielding polynomial identities on products by direct substitution. Row reductions shorten the remaining dimension. Generated subgroups terminate by increasing cardinality, and the maps used in central quotients are checked on every coset. One can also search the now specified target table for a bijection preserving all products, using the isomorphism just proved to guarantee success. This proves R4. $\square$
