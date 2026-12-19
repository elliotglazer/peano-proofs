# Large type A in a classical fixed group

## 1. Numerical and group conventions

Write $A_b^\epsilon(q)$ for $\operatorname{PSL}_b(q)$ if $\epsilon=+$ and $\operatorname{PSU}_b(q)$ if $\epsilon=-$. Here $q=p^f$ is odd. Use the indexed classical spaces as in [FixedGeneration](FixedGeneration.md). For a unitary group the matrix field has order $q^2$. A **sign of support $j$** is the projective image of a matrix acting by $-1$ on a $j$-space and by $1$ on a complement, taken perpendicular in the formed cases. A projective sign also has the complementary description obtained by multiplying the matrix by $-1$.

This note proves the following size restriction. Take
$$
            n=b+4,\qquad b\ge 2048,\qquad J=A_b^\epsilon(q).
$$
Let $S$ be nonabelian simple with $|S|\le |A_n^\epsilon(q)|$. Suppose $S$ is alternating, one of the indexed Lie models, or has order at most a fixed $B$ with $B!<|J|$. Suppose $\theta\in\operatorname{Aut}(S)$ has order dividing two and $J$ is a composition factor of $C_S(\theta)$. Then $S=A_d^\epsilon(q)$ with $b\le d\le n$. Either $\theta=1$ and $d=b$, or $\theta$ is induced by a split linear sign with blocks of dimensions $b,d-b$. The indicated factor is the natural large block. If $D$ is the subgroup in $S$ induced by its special linear or special unitary group, then for a sign $u\in D$ of support four in this block,
$$
                \theta\quad\text{and}\quad\theta u
                   \quad\text{are not conjugate in }\operatorname{Aut}(S).
                                                                    \tag{1}
$$
Here $S$ acts by inner automorphisms. The proof uses the elementary fixed-group calculations below, also used separately in [TypeAFusion](TypeAFusion.md). No list of subgroups maximal in a classical group is needed.

## 2. Classical calculations in odd characteristic

We detail the facts needed about natural matrix groups over an odd parameter $k$ (an odd prime power). We use $\Omega$ for the derived isometry group of a quadratic space. For linear and unitary groups take special groups, and in type C take the full symplectic group.

In the linear and unitary cases of dimension $d\ge3$ these groups are perfect and simple modulo central scalars. For the linear case use [Linear §1](../balance/Linear.md). Here is an elementary check for the other classical cases. We include symplectic dimension at least four and orthogonal dimension at least seven (Witt index at least three). On the singular lines, or all lines for an alternating form, the projective action is primitive. In the unitary and symplectic cases take the full isometry group first. A point stabilizer has one orbit on the other lines of each possible perpendicularity type, by extending a pair to a hyperbolic frame. In Witt index one the second relation is absent. In higher rank neither relation with equality gives an equivalence, by taking two perpendicular points with a common nonperpendicular point, or a hyperbolic pair with a common perpendicular point. This argument passes to the special unitary group: determinant adjustment is possible on a residual perpendicular line for a hyperbolic pair, or on a chosen hyperbolic pair through one of two perpendicular points by inverse conjugate scaling of the partner, since $a/\bar a$ fills the norm-one group. Transitivity on the points alone follows in the same way. For the orthogonal derived group correct a full isometry by reflections in a residual space. After prescribing at most two singular lines, that space has dimension at least three and contains a hyperbolic pair. Its reflections supply both norm classes, enough by [FixedGeneration §3](FixedGeneration.md).

In each case the kernel is scalar. For a unitary space each pair of orthonormal vectors spans a plane with $k+1$ singular lines. The orthogonal case follows from [OrthogonalGeometry §1](../balance/OrthogonalGeometry.md). In a line stabilizer use the abelian normal subgroup of transvections into that line, or all $T_e(z)$ of [FixedGeneration (2)](FixedGeneration.md) in the orthogonal case. The conjugates generate. For symplectic and unitary groups the transformations on each nondegenerate plane of the indicated type generate the corresponding rank-one special group by two-by-two elimination. For symplectic groups one can also factor a short elementary direction by multiplying the transvection on a sum of two perpendicular basis vectors by inverse transvections on the two summands. For unitary groups use the orthonormal coordinate pairs and [FixedGeneration §6](FixedGeneration.md). These generators are commutators. For unitary groups the transverse parameter of a line radical gives all central transvection parameters by commutation, since differences $h(z,z')-h(z',z)$ fill the trace-zero line. In a symplectic space the identity $[X_{ij}(a),X_{j,-i}(b)]=L_i(2ab)$ of [Generators §4](../../B5/Generators.md) gives the transvections. In a quadratic space use an isometry inverting $T_e(z)$ as a parameter by changing both signs on a hyperbolic pair. To ensure membership in the derived group for this argument, take $z$ nonsingular, choose the partner perpendicular to $z$, and correct on the space perpendicular to both the pair and $z$ by reflections as above. Such $z$ span the residual space, by diagonalization. Thus the generated groups are perfect. A nontrivial normal subgroup of the faithful primitive action is transitive, making all the conjugate generating groups have the same image in the quotient. That quotient is abelian and therefore trivial.

The orders of the full groups follow from the counts in [Separation §2](Separation.md), with the omitted powers as follows. For $A_d^\epsilon(k)$ the defining-prime part is $k^{d(d-1)/2}$, and the remaining factor is
$$
               \prod_{i=2}^d(k^i-\epsilon^i)/(d,k-\epsilon).      \tag{2}
$$
Indeed the determinant maps onto the scalar units or norm-one units and the scalar kernel in the special group has the indicated order. For symplectic and odd orthogonal groups of rank $r$ the defining-prime part is $k^{r^2}$, and for even orthogonal dimension $2r$ it is $k^{r(r-1)}$. These powers follow by counting the partner after the first vector or singular vector in each pair. The index of $\Omega$ in the full isometry group divides four by the two norm classes of reflections and the center has order at most two. In fact this index is four in the present dimensions. The spinor sign sending a reflection to the square class of its norm is well-defined as follows. In the Clifford algebra on an orthogonal basis write $v^2=Q(v)$ and anticommute distinct basis vectors. Increasing ordered subsets give a basis by the multiplication rule of concatenation, moving the symbols to order with sign and replacing doubles by their norms. The rule is associative since the sign on each triple counts the same interchanges modulo two and the same pairs of equal symbols are removed. Conjugation by an invertible vector followed by a minus sign is its reflection, by the polarized relation. A product of reflections acting trivially has even length by determinant. Its vector product commutes with every vector and is scalar, since in the even part a nonconstant basis monomial anticommutes with any of its entries. Multiplying by the reversed product makes the product of norms a square. This proves the sign and both classes occur. Together with determinant it gives index four. In even dimension $2r$ the central sign $-I$ belongs to $\Omega$ exactly when the form determinant is square. In particular the two orthogonal types there have different simple orders: their last factors $k^r-1,k^r+1$ have ratio strictly between one and two for rank at least three, whereas any difference in the central divisors is by a factor two.

The center of a Sylow subgroup at the defining prime has order $k$ in all the indicated ranges. See [Linear §1](../balance/Linear.md), [Unitary §1](../balance/Unitary.md), [Symplectic §1](../balance/Symplectic.md) and [OrthogonalGeometry §1](../balance/OrthogonalGeometry.md). In the unitary case the subgroup at the first point has center the trace-zero parameter line; the same description holds for the Sylow subgroup by the faithful action on the transverse parameters. Projection through scalar centers does not change these Sylow groups.

For later comparisons, for a simple group in the indicated ranges let $P$ denote the defining-prime part of its order, $r$ its absolute rank ($d-1$ for type A, half the dimension rounded down otherwise). We have
$$
    \frac{k^r}{16(d+1)}
      \ \le\ \frac{|S|}{P^2}\ \le\ 4 k^r,                      \tag{3}
$$
where $d$ is the natural dimension. Indeed the factors $1\pm k^{-j}$ from the order products with $j\ge2$ have product between $1/2$ and $2$: for the lower bound subtract the sum of the losses, at most $2\sum_{j\ge2}3^{-j}=1/3$ even allowing a repeated orthogonal factor. For the upper bound dominate each factor by $(1-k^{-j})^{-1}$. Include the scalar and isometry indices just found. The same estimates give $|A_d^\epsilon(k)|\le k^{d^2}$ and $|A_d^\epsilon(k)|\ge k^{d^2-1}/(2d)$.

## 3. The fixed groups needed here

The following table records the natural products **up to scalar kernels and solvable quotients** for the fixed group of an automorphism of order dividing two. A displayed special group on a subspace means its image, retaining the full special or derived group before central projection. For orthogonal rows use $\Omega$ and for a paired dual decomposition use inverse adjoint on the partner. Small blocks need not be perfect. Every block of the dimensions in §2 gives a quasisimple image with the stated simple quotient.
 
| Ambient space over parameter $k$ | Action | Product |
|---|---|---|
| Any | identity | the ambient group |
| Linear | linear split | $\operatorname{SL}_a(k)\operatorname{SL}_{d-a}(k)$ |
| Linear | linear nonsplit | $\operatorname{SL}_{d/2}(k^2)$ |
| Linear | pure field $k=s^2$ | $\operatorname{SL}_d(s)$ |
| Linear | graph | $\Omega_d(k)$ or $\operatorname{Sp}_d(k)$ |
| Linear | graph-field $k=s^2$ | $\operatorname{SU}_d(s)$ |
| Unitary | nondegenerate split | $\operatorname{SU}_a(k)\operatorname{SU}_{d-a}(k)$ |
| Unitary | totally singular duals | $\operatorname{SL}_{d/2}(k^2)$ |
| Unitary | field on matrix entries | $\Omega_d(k)$ or $\operatorname{Sp}_d(k)$ |
| Symplectic or orthogonal | linear split, nondegenerate | the corresponding two formed groups on the summands |
| Symplectic or orthogonal | linear split, totally singular duals | $\operatorname{SL}_{d/2}(k)$ |
| Symplectic or orthogonal | linear nonsplit, self-adjoint | the same form type in dimension $d/2$ over $k^2$ |
| Symplectic or orthogonal | linear nonsplit, skew-adjoint | $\operatorname{SU}_{d/2}(k)$ |
| Symplectic or orthogonal | field $k=s^2$ | the same form type in dimension $d$ over $s$ |

We justify the table in the dimensions used, namely $d\ge 16$ for orthogonal groups and $d\ge 8$ in the other rows. The automorphisms are those of the papers cited in §2. A linear representative $A$ of a projective involution has square scalar. In the split case any commuting projectivity permutes its two eigenspaces, with at most a swap. If a form is present the eigenspaces are nondegenerate perpendicular or totally singular duals, by the similitude relation. In the unitary case the square of an isometric representative is a norm-one scalar and hence a square in the matrix field. For a nonsplit quadratic representative its projective centralizer preserves the scalar algebra, with at most the conjugation of that algebra. The exact linear centralizer is the general linear group over the quadratic extension or its appropriate isometry group, by the trace-pairing construction of [FixedGeneration §4](FixedGeneration.md). The skew-adjoint case gives a Hermitian form after rescaling a skew-Hermitian one. In all cases determinant and multiplier adjustments leave at most solvable quotients over the displayed subgroups. On the dual linear group use the special group on the first space, whose paired action automatically has determinant one and lies in the derived isometry group if required, by perfectness in the large dimensions.

For a field involution rescale to square one and take a basis of fixed vectors by the quadratic norm and trace arguments of FixedGeneration. A commuting projectivity is represented up to scalar over the fixed field. A preserved bilinear form descends up to scalar. In the unitary case the resulting matrix is symmetric or alternating up to scalar as in [Unitary §5](../balance/Unitary.md). For a graph or graph-field involution the projective fixed group consists of similitudes of a symmetric, alternating or Hermitian form, by [Linear §3](../balance/Linear.md). The indicated special groups occur inside the ambient simple group by determinant one, or by commutation in the ambient isometry group. The remaining quotients have only scalar, determinant, multiplier, orthogonal reflection signs and possible pair interchange, all solvable. These same descriptions work inside the inner-diagonal projectivities whenever needed. Conjugation under the full automorphism group preserves the two block sizes of a split linear sign, up to exchange, since inverse transpose also preserves them.

## 4. Excluding wrong characteristic and small dimension

An elementary abelian $\ell$-section of $\operatorname{GL}_d(K)$ for $\ell$ different from the characteristic has rank at most $2d$, by the monomial argument of [LargeAlternating §2](../lifting/LargeAlternating.md). Here is a sharper version for odd $\ell$. Let $k$ be the cardinality of $K$, $e$ the order of $k$ modulo $\ell$, and $h=\lfloor d/e\rfloor$. Then the rank is at most $2h$. Indeed a Sylow subgroup is obtained from $h$ independent copies of the $\ell$-part of $\mathbf F_{k^e}^\times$ acting on $e$-spaces and a Sylow $\ell$-subgroup permuting those spaces. This follows from the linear order formula: only multiples $ei$ contribute, with valuation $v_\ell(k^e-1)+v_\ell(i)$ by binomial expansion and induction on $v_\ell(i)$. The diagonal part has rank at most $h$ on every elementary abelian section by projection to its cyclic coordinates. The permutation part has order at most $\ell^h$. Take a Sylow subgroup in the preimage of the section to use this bound even for a quotient.

The group $J$ contains an elementary abelian $p$-subgroup of rank at least $b^2 f/32$. In the linear case take arbitrary upper rectangular blocks between two disjoint sets of $\lfloor b/2\rfloor$ coordinates. In the unitary case take $\lfloor b/4\rfloor$ positive coordinates on each side of such a block and the inverse adjoint on their partners. Even ground-field entries give the stated bound. Scalar projection is faithful there. Write $R=b^2 f/32$.

If $S=A_j$ is alternating, then $v_p(j!)\le j/(p-1)$. Since $J$ is a section, (2) gives
$$
 j\ \ge\ (p-1) f\, b(b-1)/2 .
$$
Now $j/2\ge 2^{19}(p-1)$, so $(j/2)\log_2(j/2)\ge 19 b(b-1) f\log_2(p)/4>n^2 f\log_2 p+1$, proving the claim by the last half of the factorial. This excludes the alternating case.

In the exceptional and half models $S$ is a section of a matrix group of degree at most $248$ by the indexed arrays of [RootMatrices](RootMatrices.md). In odd matrix characteristic use the elementary sign group in $J$ of rank at least $b-2$ after scalar projection. In even matrix characteristic use rank $R$ at $p$. Both contradict the bound $2\cdot248$. The same argument removes all classical rows of natural dimension less than $16$ and any factors of the small dimensions left aside in §3. A residual group of order at most $B$ is excluded already by $|J|>B!$.

For a remaining classical group of natural dimension $d$ over parameter $k$ of characteristic different from $p$, let $K$ denote its matrix field, of size $k'$ equal to $k$ or $k^2$. Then $d\ge eR/2$ for $e=\operatorname{ord}_p(k')$, and $(k')^e\ge p$. In every such dimension the upper unitriangular group in the positive linear block gives order at least $k^{(d-2)(d-4)/8}\ge k^{d^2/16}$, using Witt index at least $(d-2)/2$ in the formed cases and $d\ge16$. The block survives in the indexed simple quotient by the perfect linear operations in [Generators](../../B5/Generators.md) and [Orthogonal](../../B5/Orthogonal.md); in odd orthogonal dimension in characteristic two first pass to the symplectic quotient as there. Thus
$$
       |S|\ \ge\ (k')^{d^2/32}\ \ge\ p^{eR^2/128}
                                   \ >\ p^{f n^2},
$$
where the last inequality follows from $b\ge2048$ and $R=b^2f/32$. This contradicts the order bound. Only defining characteristic $p$ remains.

## 5. Identifying the large factor

By §3 and the rank test on small blocks, $J$ must be isomorphic to one of the simple quotients of a large displayed block, since the rest of the quotient is solvable. By the Sylow center calculation in §2 its field parameter is $q$. If this block is symplectic or orthogonal of rank $r$, comparison of defining-prime parts gives $r^2=b(b-1)/2$ or $r(r-1)=b(b-1)/2$. Thus $r\le 3b/4$ for $b\ge2048$. But (3) gives
$$
      \frac{q^{b-1}}{16(b+1)}\le \frac{|J|}{|J|_p^2}
                          \le 4q^r ,
$$
impossible since $3^{b/4-1}>64(b+1)$ in this range. This last inequality follows by checking four residues at $2048$ and multiplying by three per four steps.

The block is therefore linear or unitary and has dimension $b$ by the defining-prime part. Its sign is determined as well. Before the scalar divisors, the ratio of unitary to linear orders is
$$
          \prod_{\substack{3\le j\le b\\j\ {\rm odd}}}
                        (q^j+1)/(q^j-1)
                     \ \in\ (1,\,1+1/(q-1)).
$$
Indeed the reciprocal product is at least $1-\sum_{j\ge3}2q^{-j}>1-1/q$ by a finite geometric sum. A ratio greater than one of the two scalar divisors would be at least $1+1/(q-1)$ because the linear divisor divides $q-1$. This proves the signs agree.

Inspection of §3 now leaves only a split block or the identity. In a quadratic linear scalar extension or a dual unitary decomposition the ambient dimension is $2b$ and the ambient parameter squared is $q$. For a field or graph-field change producing the linear or unitary block the ambient dimension is $b$ and the ambient parameter is $q^2$. The linear and unitary lower order bounds of §2 exceed $q^{n^2}$ in both cases. In a symplectic or orthogonal space with such a linear or unitary block the ambient dimension is $2b$ and parameter $q$, and (3) with its defining-prime part gives at least $q^{2b(b-1)}/(16(2b+1))>q^{n^2}$. In the remaining linear or unitary row $b\le d\le n$, the upper bound following from strict increase of orders at fixed sign and parameter by (2). A sign on the complementary $d-b$ coordinates changes to one on $d-b+4$ under multiplication by the indicated $u$. Neither the original support nor its complement equals this number. The automorphism description in §3 proves (1), including the identity case.

## 6. Finite scope

The numerical bounds can be used after clearing denominators or raising to fixed powers. The logarithmic comparisons are comparisons of integer powers, using $p\le 2^{p-1}$ and factorials. The natural index bounds, field enumeration and uniform reduction of the indexed models are the ones in [FixedGeneration §9](FixedGeneration.md) and the entry-specific papers there. For a group table of size $g$ the matrix operations use dimensions and field sizes bounded by the model parameters of that table. The extra linear groups for bounds have at most $(k')^{d^2}$ entries, the extension in §4 has degree $e\le d$ when used, and the Clifford multiplication in §2 uses $2^d$ basis elements. These are finite functions bounded by compositions of powers and factorials in the [I.1](../../OddOrder/01-arithmetic.tex) interpretation. The residual bound $B$ is an explicit hypothesis. It is used only on smaller sections and can be replaced by the assertion that $J$ is no section of the corresponding residual automorphism groups.
