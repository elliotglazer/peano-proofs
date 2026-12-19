# Maximal tori, powers in their centralizers and characteristic polynomials

Working argument, 18 December 2026 UTC. The claims below are for $k=\overline{\mathbf F}_p$ and groups given by finite presentations. The rank, field characteristic and matrix size may vary. This is a paper translation of selected steps of [AxiomMath/CFSG](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90), with [its specified TauCeti version](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/lake-manifest.json#L14-L21). It does not certify an arithmetic formalization of CFSG.

**Conclusions.** Let $G\subseteq\mathrm{GL}_n(k)$ be a constructible subgroup. Every torus in $G$ lies in a maximal one, and any two maximal tori are conjugate by a point of $G^\circ$. For a maximal torus $T$, write $C=Z_G(T)^\circ$. For any $p$-power $Q\ge n$ with $Q\ge1$,
$$
 c^Q\in T\qquad(c\in C).
$$
The conjugates of a nonempty open subset of $C$ contain a nonempty relatively open subset of $G^\circ$. Every $g\in G^\circ$ has the same characteristic polynomial as some $t\in T$. One $t$ works simultaneously in any specified finite list of regular representations. On any single projective $G$-orbit the $T$-fixed lines form at most one $N_G(T)$-orbit.

The argument uses neither reductivity nor hypotheses on good primes. It also works in rank zero. We can assume $n\ge1$ by adding a trivial summand. All connected components below concern geometric points with the Zariski topology.

## T1. The finite dimension calculation

Use [L1–L2](bounded-words.md) for finite-field arithmetic, projection and dimension by independent coordinates, [C1–C4](components.md) for irreducibility, constructible subgroups and their components, and [the two projections in §1](../structure/variable-rank.md) for constructible families. In particular a constructible subgroup is closed in $\mathrm{GL}_n$, with an explicit finite list of equations. Its identity component is irreducible and its finitely many cosets are the components. A connected subgroup containing $1$ lies in that component. We write equations on $\mathrm{GL}_n$ in the matrix entries and inverse determinant.

Here are details connecting the dimension conventions. For a constructible set $A$, $F$ deletes a coordinate by asking whether the fibre is nonempty, and $I$ asks whether it is infinite, equivalently cofinite. Both tests are constructible and preserve finite unions. The dimension is the largest number of $I$ steps among words that return true, with $-\infty$ for the empty set. Permuting the coordinates preserves this maximum by the adjacent interchange argument in §1. To compare with L2, move every $F$ earlier in the order of deletion. If infinitely many first-coordinate values work for one value of a second coordinate then infinitely many work for some value, allowed to depend on the first. This interchange preserves success. All $I$ tests on the remaining projection succeed exactly when it contains a principal open of the ambient affine space. Indeed a nonzero polynomial cannot vanish on such an iterated cofinite set, by taking a nonzero coefficient in the first deleted variable and continuing on the others. The same argument makes the complement of that zero set pass every test. L2 gives the dichotomy. Conversely an independent coordinate list gives a successful word by first projecting onto it. Thus the dimension equals $d$ of L2.

If $A\subseteq Y\times k^b$ projects onto $Y$ with all fibres of dimension $r$, then
$$
 d(A)=d(Y)+r.
$$
For each deletion word $w$ on the $b$ coordinates let $Y_w$ be the constructible locus where that word succeeds. Deleting these coordinates first gives the maximum of $d(Y_w)+\#I(w)$. No word of weight greater than $r$ succeeds anywhere. The loci of weight $r$ cover $Y$, hence one has dimension $d(Y)$ when $Y$ is nonempty. In particular graphs preserve dimension in either direction of a constructible bijection. Products add dimensions.

A constructible subset $A$ of full dimension in an irreducible constructible $X$ contains a nonempty relatively open subset of $X$. In a disjunctive normal form choose a nonempty conjunction of full dimension. Every equality in it holds throughout $X$ by the equal-dimension argument of L2 with cancellation by [C3](components.md). Its inequations then define the desired open. Conversely a nonempty relatively principal open in $X$ has the same polynomial identities as $X$ by cancellation, hence the same dimension. Finitely many such opens meet by irreducibility.

## T2. Uniform equations and explicit tori in a diagonal group

Let $D$ be the full diagonal group. For $u\in\mathrm{GL}_n(k)$ put
$$
 H_u=D\cap u^{-1}G u .
$$
Substitute $u\operatorname{diag}(z)u^{-1}$ and $(\prod_i z_i)^{-1}$ into the equations of $G$. Choose $B\ge1$ bounding absolute coordinate differences between exponents in the same Laurent polynomial, using the formal supports before specializing $u$. For instance twice the largest total degree in entries and inverse determinant, raised to at least 1 if necessary, suffices. Write $H=H_u$.

In each polynomial group its terms according to equality of their characters $z^a$ restricted to $H$. This partition is computable by L1 testing for a point where the two differ. Distinct characters on a group are linearly independent as functions. Indeed from a shortest nonzero dependence translate by a point distinguishing two characters and subtract a multiple of the original relation to cancel one of them while retaining the other. This takes at most the given number of terms, and the one-term case is excluded by evaluation at 1. Each class therefore has coefficient sum zero. Replacing each class by the equalities of its monomials cuts out exactly $H$ inside $D$. This gives equations
$$
 z^a=1,\qquad |a_i|\le B .
$$

Let $s$ be the rational rank of the matrix of these rows, $r=n-s$. After a coordinate permutation choose $s$ rows of the form $[P\ U]$ with $P$ an invertible $s\times s$ minor. Set $d_0=\det P$, with the empty determinant 1, and put
$$
 L=n!B^n,\qquad
 E=\begin{pmatrix}-\operatorname{adj}(P)U\\ d_0 I_r\end{pmatrix}.
$$
Every row annihilates $E$ by rational linear algebra. The entries of $E$ and $|d_0|$ are at most $L$ in absolute value by the determinant expansion with one column replaced. Let $\Phi_E:(k^\times)^r\to D$ have the rows of $E$ as its exponents. Then
$$
 H^\circ=\operatorname{im}(\Phi_E)=H^{|d_0|}.
$$
Indeed $\Phi_E$ lands in $H$, and for $h=(v,z)\in H$, taking the multiplicative combinations of the selected equations given by $\operatorname{adj}(P)$ yields $h^{d_0}=\Phi_E(z)$. Every point of the image has a $|d_0|$th root in that image, by taking roots of its parameters. Thus the last two groups agree. The image is an irreducible constructible subgroup, closed by C4. Every coset in $H$ has a representative killed by $|d_0|$, by dividing $h$ by an image point with the same $|d_0|$th power. There are at most $|d_0|^n$ such points. This proves the component assertion. The last $r$ coordinates of the image range freely and all fibres there are finite, so its dimension is $r$. Inseparability causes no problem since only existence and an upper bound on the number of roots were used.

For clarity, this component is a split torus as an algebraic group. Reduce the first nonzero exponent row by invertible integral column operations to $(a,0,\ldots,0)$, $a>0$, by pairwise gcd. In the remaining rows work on the columns after the first, repeating for at most $n$ pivots. The earlier rows keep their zeros. Each step is a monomial coordinate change with a monomial inverse, using the two-by-two Bézout matrix of determinant 1 for each gcd. In the resulting triangular system, only the first $s$ coordinates occur, and they have finitely many possible values by solving successive nonzero power equations. The component of 1 therefore has these coordinates 1 and the remaining coordinates free. This also exhibits a regular inverse for a split parametrization even when $\Phi_E$ itself has inseparable degree. Euclidean steps for a pair of integers are bounded by the sum of their absolute values plus one. At most $n^2$ pair reductions with iterated input-size bounds suffice.


## T3. Finding maximal tori and comparing the two formulations

For any regular representation of $(k^\times)^a$ write its matrix as the finite Laurent sum $R(z)=\sum_\alpha P_\alpha z^\alpha$. Comparing $R(z)R(w)=R(zw)$ in independent variables gives $P_\alpha P_\beta=0$ for distinct indices and $P_\alpha^2=P_\alpha$. Their sum is the identity. Bases of the images of the nonzero $P_\alpha$ yield simultaneous diagonalization, with diagonal entries monomials. Equality of functions here is equality of Laurent polynomials by the finite grids in L1. Conversely any monomial image in $D$ is an irreducible constructible subgroup and hence a split torus by T2 applied to its own equations.

Given a torus $S\le G$, diagonalize it by $u$. It lies in $uH_u^\circ u^{-1}$. Consequently there is a torus containing $S$ of the bounded type in T2, and the same holds starting with **any** larger torus. Enumerate exponent matrices with $n$ rows, $0\le r\le n$ columns of rational rank $r$ and entries in $[-L,L]$. For each, test by L1 whether some $u$ puts the image inside $G$ and makes it contain $S$. These are field formulas with the basis, torus parameters and points as variables. Invertibility and negative powers are expressed by inverse variables or clearing denominators on the indicated open sets. Universal tests use complements. Such an image has dimension $r$ by restricting to a nonzero $r$-row minor. The adjugate shows the corresponding projection is surjective and has finite fibres. Choose largest successful $r$ and a witness $u$. Strict inclusion of closed irreducible subgroups strictly increases dimension by T1. The chosen torus is therefore maximal by inclusion. Starting at $S=1$ proves existence. For a supplied maximal torus the bounded enlargement already equals it. This avoids a search over unbounded cocharacters.

The point formulation matches TauCeti's [torus property](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/AlgebraicGroup/Torus/Basic.lean#L84-L120) over the given algebraically closed field and [minimality of the defining Hopf ideal](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/AlgebraicGroup/Torus/Maximal.lean#L49-L61). A split torus has reduced Laurent coordinate ring. For a closed torus subgroup, pointwise vanishing therefore detects ideal membership by [F1](../editor/08-isogenies.md). In the other direction the triangular parametrization and inverse in T2 extend to regular matrix-coordinate formulas, using inverse determinant to invert diagonal entries. The image thus has the reduced closed subgroup presentation given by the kernel of substitution into Laurent polynomials, computed by [H3](../editor/04-integral-closure.md). The inverse supplies the Laurent generators. The group identities hold in that ring and on its product by the grid test. Inclusions of the torus subgroups reverse inclusions of the Hopf ideals, and conjugacy of torus points implies equality of the conjugated ideal with its target. This argument does not infer equality of arbitrary nonreduced subgroups from points.

For a finite affine Hopf presentation one can first obtain the faithful matrix realization directly. For each algebra generator $a$ and for $1$, decompose $\Delta a=\sum_i b_i\otimes c_i$ with the $c_i$ independent. Coassociativity and comparison of these third-factor coefficients give $\Delta b_i\in\operatorname{span}(b_j)\otimes H$ for that list. The counit puts $a$ in its span. Take the sum of the finitely many spans, with basis $v_j$. Writing $\Delta v_j=\sum_i v_i\otimes m_{ij}$ gives a representation with inverse from the antipode, and $v_j=\sum_i\epsilon(v_i)m_{ij}$. The entries therefore generate the entire algebra. Relations among any finite list here are computable by reducing to standard monomials with F1 and using linear algebra. H3 eliminates the original generators from the graph, giving the presentation in matrix coordinates. If the input coordinate algebra is a domain, its points are irreducible by F1 and the product test.

These are finite substitutes for [the extension and existence statements](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/AlgebraicGroup/Torus/Existence.lean#L75-L102) and [the connected diagonal criterion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/DiagonalSubgroupTorus.lean#L49-L63), restricted to the specified field.

## T4. A common power, then a pure $p$-power

Fix a maximal torus $T$ in $G$ and work in a diagonalizing basis. Let $\mathcal B$ be its distinct weight blocks, of dimensions $m_i$. Each block is the simultaneous eigenspace of one character, including all copies of that character. Put $Z=Z_G(T)$ and $C=Z^\circ$. A point of $G$ lies in $Z$ precisely when it preserves every block, since distinct characters differ somewhere. In particular the equations for $Z$ are finite, and $T\le C$.

Take $Q=p^a\ge n$ and $N=L!$. For every $c\in Z$, $c^Q$ is semisimple. On each generalized eigenblock of $c$ the nilpotent part is killed by the $Q$th power and the binomial cross terms vanish. This can be checked by splitting a polynomial of degree $n$ in a finite extension and taking kernels of the $n$th powers of the factors $c-\lambda$. Diagonalize $c^Q$ separately in the $T$-blocks. Now $T$ and $c^Q$ are in the same conjugate of $H_u$ from T2. Its identity component contains $T$ and hence equals $T$ by maximality. The determinant bound in T2 is independent of the chosen basis. Thus
$$
 c^{QN}\in T\qquad(c\in Z).
$$

For $c\in C$ let $A_i(c)$ be conjugation by $c^Q$ on the endomorphisms of block $i$. It is semisimple, as seen in a diagonalizing basis of $c^Q$, and $A_i(c)^N=1$. Its characteristic polynomial belongs to a list of at most $N^{m_i^2}$ polynomials, by listing eigenvalues with multiplicity among the roots of $X^N-1$. Repeated roots when $p\mid N$ do no harm. The characteristic coefficients are regular functions of $c$, since the inverse matrix is regular on $\mathrm{GL}_n$. A finite-valued regular function on the irreducible set $C$ is constant by the product test. Evaluation at 1 gives characteristic polynomial $(X-1)^{m_i^2}$. Semisimplicity gives $A_i(c)=1$. Commuting with every matrix unit makes $c^Q$ scalar on that block.

Write $D_{\mathcal B}$ for the group of all invertible block scalars. The image of $C$ under $c\mapsto c^Q$ is irreducible containing 1, even though the power map need not be a homomorphism. It lies in $G\cap D_{\mathcal B}$. By T2 the identity component of that intersection is a torus containing $T$, hence is $T$. We obtain
$$
 \boxed{\ c^Q\in T\quad(c\in Z_G(T)^\circ)\ } .
$$
For such $c$, choose $t\in T$ with $t^Q=c^Q$, using divisibility of $k^\times$ on the parameters. Since $c$ commutes with $t$, $(t^{-1}c)^Q=1$, so $t^{-1}c$ is unipotent. If $c$ is semisimple it follows that $c=t$, by simultaneous diagonalization.

This proves the geometric specialization of [`mem_of_mem_cartan_of_isSemisimplePoint`](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CentralTorusSolvable.lean#L494-L539), providing the hypothesis `hss` of [`quotientPointsSubgroup_cartan_le_of_semisimple`](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CartanCentralizer.lean#L386-L400). Compare the source's [weight projections](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CartanCentralizer.lean#L190-L213) and [finite characteristic polynomial argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CartanCentralizer.lean#L322-L352). For the weaker semisimple conclusion one can also specialize $T$ central in connected $G$, so $C=G$, bypassing [the Krull dimension induction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CentralTorusSolvable.lean#L226-L242) used on the way to [the central case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CentralTorusSolvable.lean#L475-L482).

The additional reductive conclusion $C=T$ needs a separate argument to remove unipotents. The source calls [`CentralizerUnipotent.eq_one_of_reductive`](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CentralizerUnipotentFixed.lean#L672-L689) at [this point](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/CartanCentralizer.lean#L535-L542). Without such a hypothesis the additive upper unitriangular group in dimension two has $T=1$ and $C=G$. T4 suffices for the following arguments.


## T5. The generic conjugation map

Let $C_*$ consist of those $c\in C$ for which $c^Q$ has distinct scalars on the distinct blocks of $\mathcal B$. This is relatively open. It is nonempty because the product of the differences of the distinct characters is a nonzero Laurent polynomial on torus parameters, and $T^Q=T$. Empty products are 1. Thus $d(C_*)=d(C)$.

Let $P\le G$ be the subgroup permuting the blocks as subspaces. It is constructible by taking at most $n!$ permutations and testing their matrix constraints. Its action has kernel $Z$, so $d(P)=d(Z)=d(C)$. It normalizes $C$ by conjugacy invariance of the identity component. It also normalizes $T=(G\cap D_{\mathcal B})^\circ$. Conversely any normalizer of $T$ permutes its weight blocks, giving $P=N_G(T)$. In particular the normalizer acts on the whole character and cocharacter data through at most $n!$ block permutations, as every point of $Z$ acts trivially. This gives the finiteness in [`finite_setOf_conj_cocharacterOfAddHom`](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/TorusNormalizerOrbit.lean#L210-L230) in this setting.

First take $G$ connected. Consider
$$
 f:G\times C_*\longrightarrow G,\qquad (g,c)\longmapsto gcg^{-1}.
$$
The fibre at $gcg^{-1}$ is exactly
$$
 \{(gh,h^{-1}ch):h\in P\}.
$$
Indeed if $g'c'g'^{-1}=gcg^{-1}$, equality of $Q$th powers identifies their eigenspace decompositions, giving $h=g^{-1}g'\in P$. Conversely $P$ preserves $C_*$ by conjugation. This fibre is constructibly isomorphic to $P$ by reading the first coordinate and multiplying by $g^{-1}$. Thus T1 gives
$$
 d(f(G\times C_*))=d(G)+d(C)-d(P)=d(G).
$$
The image is constructible by L1 and contains a nonempty relatively open subset of $G$.

Repeat for any other maximal torus $T'$ with the **same** $Q$. The two images meet by irreducibility. Take a point $y$ in the intersection. For each presentation of $y$, the decomposition into eigenspaces of $y^Q$ is the corresponding transported decomposition into torus weight blocks. The identity component of $G$ intersected with the group of scalars on these eigenspaces recovers each transported torus by T4. Hence the transported tori coincide. For arbitrary $G$ apply the connected result to $G^\circ$, which contains every torus. The connected centralizer used there equals $Z_G(T)^\circ$, by the component containment in both directions. L1 supplies witnesses throughout. The same conjugacy proof works using the common exponent $QN$ alone, if the pure $p$-power conclusion of T4 is deferred.

This gives [`TorusConjugacy.exists_conjugate_eq_of_isMaximalTorus`](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/MaximalTorusConjugacy.lean#L205-L220) over the chosen field, including conjugacy of ideals by T3. It bypasses [the auxiliary induction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/MaximalTorusConjugacy.lean#L142-L163) and its closed orbit input. For the constructible subgroups here, C4 replaces [the domain assertion for a component](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/ClosedSubgroupComponent.lean#L112-L128) and [the finite-index step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/ClosedSubgroupComponent.lean#L353-L366).

## T6. Projective lines

Suppose $\ell'=g\ell$ and both lines are $T$-stable in a regular linear action of $G$. The stabilizer $S=G_{\ell'}$ is a constructible subgroup by the two-column minor test. Both $T$ and $gTg^{-1}$ lie in $S^\circ$ because they are connected. Both are maximal there by maximality in $G$. T5 gives $h\in S^\circ$ with $hgTg^{-1}h^{-1}=T$. Thus $hg\in N_G(T)$ takes $\ell$ to $\ell'$. In the cone formulation the target zero is immediate using the identity. This proves [`NormalizerFixedScalar.exists_mem_normalizer_mem_span`](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/NormalizerFixedScalar.lean#L134-L148), matching [the conjugacy in a stabilizer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/NormalizerFixedScalar.lean#L176-L206). No orbit-closedness assumption is needed for this implication.

For existence of such a line in a **closed** nonzero $T$-stable cone, take any nonzero vector in it. Use T3 to decompose the vector into nonzero weight components. Choose an integral functional separating their exponent vectors, for instance dot product with successive powers of a base greater than 1 plus the largest coordinate difference in absolute value. For each nonzero pairwise difference the highest nonzero term dominates the others. Apply the corresponding one-parameter torus and multiply by the inverse of the lowest occurring parameter power. This is a polynomial curve in the cone for nonzero parameter, hence also at zero by the grid test. Its value there is a single nonzero weight vector. This proves [the torus fixed-line assertion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/MaximalTorusQuotient.lean#L109-L117). Applied to a closed orbit cone, it gives [the conjugate contained in a line stabilizer](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/MaximalTorusConjugacy.lean#L98-L116). Existence of a closed orbit cone is a different step.

## T7. Every characteristic polynomial occurs on the torus

Let $\rho_1,\ldots,\rho_h$ be regular representations of $G$ of dimensions $b_1,\ldots,b_h$. Write $\chi(g)$ for their tuple of monic characteristic polynomials. Choose bases diagonalizing $T$ in every representation. Let $S\subseteq\prod_j(k^\times)^{b_j}$ be the image of $T$ in these diagonal entries. It is a constructible subgroup and closed by C4. Its equations on the open torus can also be taken binomial by T2. Then
$$
 \chi(T)=\left\{\left(\prod_{i=1}^{b_j}(X-z_{ji})\right)_{j=1}^h : z\in S\right\}
$$
is closed relative to the coefficient space of monic polynomials with nonzero constant terms. Here are two finite proofs, including the case of repeated roots in small characteristic.

**Rank test.** For proposed monic $P_j$ of degrees $b_j$ and nonzero constant terms, use the algebra
$$
 R=k[z_{ji}:1\le j\le h,\ 1\le i\le b_j]/
            (P_j(z_{ji}):j,i).
$$
It has the monomial basis with exponents individually below $b_j$ by monic division in separate variables, of size $m=\prod_{b_j>0} b_j^{b_j}$. Each $z_{ji}$ is a unit. Impose the equations for $S$ with denominators cleared and the coefficient equations $\prod_i(X-z_{ji})=P_j(X)$ for every $j$. The latter enforce multiplicities. The ideal they generate in $R$ is spanned as a vector space by multiplying each equation by the $m$ basis monomials. All entries of this row matrix are polynomial in the proposed coefficients by monic reduction. A solution exists precisely when the row rank is less than $m$. Indeed a solution annihilates the ideal and conversely a nonzero quotient has a geometric point by F1. Equivalently one may simultaneously triangularize the commuting multiplication matrices of the nonzero quotient, taking a common eigenvector by successive restriction to eigenspaces. Its eigenvalues give the required point. Vanishing of all $m$-row minors therefore cuts out the required closed set.

**Symmetric polynomial test.** If a proposed tuple fails, order its roots in each block. Every point of the finite orbit of these ordered roots under $\prod_j\mathfrak S_{b_j}$ is outside $S$. Choose a linear combination $F$ of the cleared equations vanishing on $S$ but nonzero at every orbit point. Each point excludes one proper linear hyperplane of coefficients, so a grid with more values per coordinate than the orbit size suffices. The product over all permutations of the translates of $F$ vanishes on $S$ because of the identity factor, and is nonzero on the chosen orbit. It is separately symmetric. Express it in elementary symmetric polynomials block by block. For a lexicographically highest monomial with exponents $a_1\ge\cdots\ge a_b$ in a block, the product $\prod_{i=1}^b e_i^{a_i-a_{i+1}}$ with $a_{b+1}=0$ has this leading monomial with coefficient 1. Subtract its multiple and continue, bounded by the number of monomials through the original total degree. This gives a separating polynomial in the characteristic coefficients. There is no division by a permutation-group order.

For $c\in C$, choose $t\in T$ as in T4. In each representation $\rho_j(t^{-1}c)$ is unipotent because its $Q$th power is 1, and it commutes with $\rho_j(t)$. On every eigenspace of the latter the product therefore has just that eigenvalue with the same multiplicity. Thus $\chi(c)=\chi(t)$ for this one $t$. Characteristic coefficients are regular and invariant under conjugation. By T5 the preimage of $\chi(T)$ contains a nonempty relatively open subset of $G^\circ$. It is relatively closed by the preceding tests, hence contains all of $G^\circ$. This proves
$$
 \forall g\in G^\circ\quad\exists t\in T\quad
 \forall j\le h\qquad
 \operatorname{charpoly}\rho_j(g)=\operatorname{charpoly}\rho_j(t).
$$
The witness $t$ can be obtained either from a successful diagonal tuple and its monomial preimage or by L1 on these coefficient equations. This assertion concerns characteristic polynomials. It gives no conjugating element of $G$ for a general $g$, and it does not oblige $t$ to be rational over the original finite field.


## T8. Odd-characteristic $E_7$

The [adjoint group in the Blueprint](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Chevalley.lean#L82-L129) is generated by the fourteen one-parameter letters. It is an irreducible constructible subgroup by [LW](bounded-words.md). Use the [integer matrix check](../editor/e7-check.py) and [its receipt](../editor/e7-check.txt) for the following finite data. The weights are seven zeros and the 126 roots in the [specified Cartan coordinates](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Blueprint/Chevalley.lean#L23-L65). The torus words give the root diagonals with parameters in the image of the Cartan monomial matrix, also expressed by [the product formula](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/Chevalley/GraphFixedD4TorusWords.lean#L36-L53). The determinant is 2, so the image contains every parameter tuple by the adjugate and existence of square roots. Thus the group $T_0$ of all root diagonals is a seven-dimensional torus, with parameters recovered from the simple root lines.

Here is a direct maximality check using the same certificate. Let $D:V\to\operatorname{End}(V)$ be the certified intertwiner, where $V$ is the 133-dimensional module with basis $h_i,e_\alpha$. The identity $D(gv)=gD(v)g^{-1}$ for the letters holds throughout $G$. The seven $D(h_i)$ are signed diagonal Cartan rows on the roots, zero on the seven-dimensional zero-weight space. They are linearly independent by evaluation on the simple roots and $\det=2\ne0$. An element $g$ centralizing $T_0$ preserves this space and each root line, hence commutes with all $D(h_i)$. The identity forces $gh_i=h_i$. Write $ge_\alpha=r_\alpha e_\alpha$. The simple $D(e_i)$, where $e_i$ denotes the vector of the $i$th simple root $\alpha_i$, are up to sign the linear coefficients of the positive letters. Applying their covariance to $e_{-\alpha_i}$ gives $r_{\alpha_i}r_{-\alpha_i}=1$. Applying it to $e_\beta$ when $\beta+\alpha_i$ is a root gives $r_{\beta+\alpha_i}=r_{\alpha_i}r_\beta$, since the coefficient is 1 up to sign on these strings of length two. The signed simple roots and these steps reach all roots. Indeed simple reflections away from $\pm\alpha_i$ either fix the root or add or subtract $\alpha_i$, by the simply laced pairings $0,\pm1$. These pairings also follow immediately from the root table. Hence $g$ is the root diagonal of $(r_{\alpha_i})_i$. This proves $Z_G(T_0)=T_0$, in particular maximality.

T7 applies to any $x$ with $x^2=1$. Its eigenvalues are signs, so the matching tuple on the simple root lines consists of signs too. For $\epsilon\in\{0,1\}^7$ the multiplicity of $-1$ is the number of roots $\alpha$ with $\epsilon\cdot\alpha$ odd. The receipt gives

| Multiplicity | 0 | 54 | 64 | 70 |
|---|---:|---:|---:|---:|
| Number of tuples | 1 | 28 | 63 | 36 |

For commuting $x,y$ of square 1, simultaneous diagonalization gives integer dimensions
$$
 \dim V^{x,y}=133-\tfrac12\bigl(m_-(x)+m_-(y)+m_-(xy)\bigr)\ge28 .
$$
Indeed each joint sign pair except $(+,+)$ contributes two minus signs to the sum. This computation uses multiplicities over the integers even when $p$ divides a displayed dimension. There is no need to match $x$ and $y$ simultaneously by a single conjugation.

For the tangent formulation use [the dimension and basis identification](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E7AdjointTangentFixed.lean#L61-L82) and [the action of the torus](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E7AdjointTangentFixed.lean#L114-L133), or apply the bound to the image of the certified $D$ in the tangent space. The latter inclusion follows on simple root vectors by differentiation of the letters, on $h_i$ by differentiation of the torus words, and on other roots by differentiation of $D(gv)=gD(v)g^{-1}$ along a simple letter. This expresses the next root operator as a signed commutator of tangent matrices. For the commutator identity conjugate one tangent vector by the letter and compare linear coefficients in the defining linear tangent equations. The image has dimension 133 by the independence of the diagonal operators and the distinct nonzero root displacements, each with a unit coefficient. The bound therefore supplies [the individual and pair fixed dimension inequalities](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E7AdjointTangentFixed.lean#L271-L289). The stronger [conjugation into the torus](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/InnerInvolutionTorus.lean#L164-L179) used in [the additive curve proof](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/E7PairAdditiveCurve.lean#L24-L43) does not follow merely from a characteristic polynomial.

## T9. Arithmetic scope

The fixed procedures invoked here are L1–L2, C1–C4, the two coordinate tests of §1, and H3 and F1 for ideal presentations. For a pure matrix input H3 and F1 can be dispensed with in T1–T7 by using point formulas and the common eigenvector proof in T7. All uses of the algebraic closure consist of finite towers, monic division, grid tests or elimination of finitely many field variables. Formula length and degree growth in iterated elimination are bounded by iteration of the one-step bounds. The rank search enumerates at most $\sum_{r=0}^n(2L+1)^{nr}$ exponent matrices. A suitable $Q$ can be taken with exponent at most $n$. The finite characteristic polynomial lists, permutations, minors and graph projections have explicit finite sizes. All these bounds are primitive recursive in the given presentation. There is no induction over arbitrary closed subsets or arbitrary sets of algebraic subgroups here. The changes of representation have been justified for finite equations and the specified geometric conclusions only.
