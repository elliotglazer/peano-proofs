# Order at the even Lie models

**Claim.** For a finite table $X$ satisfying `Blueprint.LieModel X t n 2 f` the value of $|X|$ is the integer `evenLieOrder t n f` of `LocalAnalysis/SeitzReduction/F4PilotCatTypeDet` 89–106. This is the even-characteristic restriction `card_eq_evenLieOrder` at 234–273, used for example by `A/CatA/YS1011LabUniq` 671–674 and by [Inputs §4](Inputs.md). All names and the revision are as in [T25](../T25.md). The assertion is about actual finite models and their transported isomorphisms. It does not characterize the models by order.

Write $q=2^f$. The supplied model fixes the field size, type and rank, with admissibility. Work over the supplied field tables or transport them by a field isomorphism, preserving the particular Frobenius on a twisted model. The claimed calculation uses only finite fields, integer matrices, finite group actions and polynomial identities, with the fixed group calculations cited below. All positive-size uses of `Nat.card` imply the corresponding finite domain. On the arithmetic interpretation that domain is explicitly a table. Quotients use relation masks and a transversal. A cardinal ratio is used only after the appropriate kernel or coset identity supplies divisibility.

## Classical and Suzuki cases

Use `LocalAnalysis/SeitzReduction/F4PilotCatTypeDet` 160–195, `GH74/Orders/LieType` 15–20, 54–62 and `Timmesfeld/Orders/Classical` 19–57. At the classical tags these are the finite basis counts in the stated coordinates, division by the determinant image where required and passage through the scalar kernel. In particular use the field of size $q^2$ for the unitary model, and retain the two coefficients and irreducibility of the anisotropic block for the minus form.

For clarity the products in dimension $s$ for the two linear tags are
$$
 q^{s(s-1)/2}\prod_{j=2}^s(q^j-\epsilon^j)/\gcd(s,q-\epsilon)
$$
with $\epsilon=1,-1$, respectively. In symplectic rank $a$ the product is $q^{a^2}\prod_{j=1}^a(q^{2j}-1)$. In orthogonal rank $a$ it is $q^{a(a-1)}(q^a-\epsilon)\prod_{j=1}^{a-1}(q^{2j}-1)$. The orthogonal central denominators are one by oddness. The source excludes the separate odd-dimensional orthogonal tag at this characteristic. These counts use frame-extension and form tests on lists of vectors in the given spaces. Any induction on the remaining dimension can range over all matrices of the smaller dimensions and their bases with the induced form recorded, by I3a. Kernel factors are obtained on finite cyclic multiplicative groups. Thus a variable rank causes only bounded lists of vector spaces, dimensions and prefixes.

For the Suzuki case `LieType/Ree/SuzukiOrder` 20–44 the two disjoint types of Bruhat representatives have parameter lists $K^2\times K^\times$ and $K^2\times K^\times\times K^2$ with $q=|K|=2^{2a+1}$, $a\ge1$. The normal form argument uses equality of matrices and multiplication by generators on these finite sets. For a generated group, verifying closure under the letters extends to any product by induction on word prefixes. This gives $q^2(q-1)(1+q^2)$.

## Exceptional Chevalley models

Apply `Timmesfeld/Orders/Exceptional` 25–40. In `ExceptionalUntwisted` 14–30, 39–82, 91–164 the count used before simplification is
$$
  |\mathcal T|\,q^{|\Phi^+|}\sum_{w\in W}q^{\ell(w)}.
$$
Here the positive roots use the fixed Cartan matrices, the torus is the actual image in the adjoint matrix group, and the sum counts disjoint Bruhat cells. Keep the Bruhat bijections with the products of the indicated root slots. This is the ordinary finite Bruhat argument on the model, with products of the positive root groups collected by height, and reduction by simple reflections in the Weyl group. Root tables are fixed, as in [T30 R1 §2](../T30/Marks.md). Acting by the reflections on the list of roots gives a subgroup of a permutation table. An element fixing the entire list fixes the simple root basis. Minimum expression length is thus a breadth-first distance in this table. Root collection uses partial products on that list and commutator factors of strictly higher height. There is no need for an order bound on a group defined solely by relators. All unimodular changes in torus exponents are integer matrix identities at fixed rank and are applied in $(K^\times)^r$. The kernel comes from the diagonal powers, counted by gcd with $q-1$. These are the calculations of `ExceptionalWeylData` and `ExceptionalTorus` used in lines 91–120. The positive root counts are $6,24,36,63,120$ for $G_2,F_4,E_6,E_7,E_8$. For the adjoint central quotient the center is trivial, as used in 122–140. The integer manipulations are products of geometric sums with denominators cleared using the torus kernel identities.

In `ExceptionalTwisted` 20–163, 232–308, 319–348 use field sizes $q^2,q^3$ for ${}^2E_6,{}^3D_4$. The automorphism is $z\mapsto z^q$, a bijection on the table. The orbit fields are its power fixed sets. Every orbit representative supplies the full tuple of conjugate coordinates, with the last constraint tested by the fixed-set equation. The counts in `ExceptionalTwistedOrder` and `ExceptionalTwistedWeylData` use the graph-fixed root group, compatible torus and fixed Weyl elements with the displayed relative lengths. For the torus intersect the ordinary exponent-matrix kernel with compatibility. In triality the powers of two in the Smith data contribute kernel one. In twisted $E_6$ the last exponent 3 gives $\gcd(3,q+1)$ after compatibility, exactly the denominator in the order formula. The two positive root counts in the field powers are $36,12$. The passage to the stated derived central quotient uses the commutator identification with the graph-fixed root group and the center computation in lines 319–336. In particular this identifies the precise group whose elements the cell count enumerates. These calculations require the finite perfectness and center arguments of `LieType/Chevalley/GraphFixedFinitePerfect` and `GraphFixedCenterTrivial` on this field and graph. Both the generating root matrices and all fixed-set equations are on the finite field. A derived subgroup is computed by the join of commutators.

## Ree and Tits

Only the transport in `LocalAnalysis/SeitzReduction/F4PilotCatEvenExcOrders` 296–318 is needed from the larger Schreier result. Apply `LieType/Ree/LargeReeModelSchreier` 19–41 directly for $f=2a+1,\ a\ge1$. The finite fixed group is perfect with trivial center, so its derived central quotient is isomorphic to that very table. This neither requires nor supplies a result on arbitrary outer automorphism groups.

For `RankThree/SteinbergR3ELargeReeOrder` 435–486 use only the first conclusion. The computation takes products over root orbits at 249–339 and counts the torus and Borel at 386–428. The Borel has size $q^{12}(q-1)^2$. The disjoint fixed cells multiply this by the sum with coefficients
$$
 (1,1,1,2,1,1,2,1,1,2,1,1,1)
$$
in degrees zero through twelve. The index here is the finite list of fixed relative Weyl elements, and the field is the original $K$, with the Ree powers evaluated by squaring. Multiplying out gives $q^{12}(q^6+1)(q^4-1)(q^3+1)(q-1)$. All uses of such a polynomial identity can be checked by a fixed finite coefficient comparison. This leaves the Tits tag. `F4PilotCatEvenExcOrders` 320–325 uses the fixed model comparison `Sporadic/Schreier/TitsOuter` and its derived subgroup order `card_titsD`, a fixed finite permutation and group calculation. The derived subgroup is essential at $a=0$.

Thus the cited ordinary order calculations transfer by the finite interpretation, with the same dependence on the fixed finite model computations as the source. They do not require an arithmetical assertion of soundness for Lean or a classification of arbitrary groups of those orders.
