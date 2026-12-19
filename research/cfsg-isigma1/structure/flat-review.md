# Affine isogenies, central covers and the size of the centre

Adversarial review of [CF-F](../editor/08-isogenies.md) at SHA-256 `11673cf4ca46471fa52b0eb0cbf5c5306325340e445b0f0bf2f1a037e88e749e` and [CF-C](../editor/09-covers.md) at SHA-256 `186481c68e7086d3163f456a830638627c17152fcba09f63a52c373d6eaa38a1`, 18 December 2026 UTC. All statements below use explicit finite affine presentations over $k=\overline{\mathbf F}_p$. The numerical algorithms work on finite coefficient data. This is a paper argument.

**Assessment.** I found no fatal gap under the supplied hypotheses. Sections 1–3 detail the checks, including a useful explicit denominator rule. Section 4 proves a finite-dimensional base-change formula and recovers the entire centre bound when the base centre is finite. Section 5 supplies a further argument for comparing connected smooth groups with domains and transporting the semisimple assumption for presented groups. The latter additions are separate from the two drafts.

## 1. Scalar changes and the F1–F2 branch calculation

Use a single nested field tower. One can construct it by successively adjoining a root of every nonconstant polynomial up to a rising degree bound over the previous stage, using a least-degree nonconstant monic factor. Ensure growth at each stage by adjoining a root of $T^Q-T-1$ over the then-current field of size $Q$. Preserve the previous labels. Every finite coefficient list lies in one common stage. No choice of compatible embeddings for infinitely many independently supplied extension tables is required.

* **Division.** Comparing degree outside $h$ and then lexicographically works within each homogeneous degree. Dehomogenizing is injective on each such degree, preserves the leading position in affine degree-lexicographic order, and preserves divisibility of leaders. One may homogenize to an upper bound on degree and add extra powers of $h$. This allows a uniform array size even when a leading coefficient specializes to zero. For membership, lift a supplied identity in the affine ideal to a common total degree at least all product degrees, including any extra padding. The leading-divisibility test then applies. For variable elimination, use the separate block order specified in H3.
* **Scalar extension.** A certificate of membership persists after a coefficient extension. Nonmembership persists too. At any fixed homogeneous degree the matrix of generator multiples has the same pivots after extension, as its existing echelon form still works. Thus every leading-divisibility assertion persists at that degree, even for combinations with new coefficients. Equivalently one may expand those finitely many coefficients on a basis over the previous field. The standard monomials and all elimination identities extend. This matters when lifting a point after a monic step.
* **Zero theorem.** In a monic step $R\hookrightarrow U$ a proposed zero fibre gives $1\in\mathfrak m U$. Multiplication by the powers of the last variable and reduction by the monic polynomial yields a matrix $M$ over $\mathfrak m$ with $(1-M)$ killing the generator column. Its determinant kills the generator $1$. Injectivity forces the determinant to vanish in $R$, contradicting its value 1 at the chosen point. F1 uses only univariate gcd after this. If adjoining $1-Zc$ gives the unit ideal, a representation of 1 and clearing powers of $c$ give an explicit nilpotence exponent. This is valid even when $c$ is a zero divisor.
* **Symbolic branch.** Run the fibre calculation with coefficients in the current localization, storing numerator and denominator polynomials. Start with $s=1$. A nonzero branch multiplies $s$ by the nonvanishing numerator. The new denominator is therefore a unit in $A_s$, including when the old $s$ was a zero divisor in $A$. If a numerator $b$ vanishes on $D(s)$, then $sb$ vanishes everywhere, hence $sb=0$ by reducedness of $A$. Thus the zero branch records a genuine localized identity. L1 can carry an actual point of each successive open. For a nonzero polynomial in fibre variables one searches its finite list of coefficients. Function-field rank in H2 needs only minors and coefficient tests, since the injectivity assertion follows by the adjugate identities in [the H review](review.md).
* **Bounds.** Choose grid constants in advance for each possible shape, with the same deterministic order at all points. A bound on the number $N$ of scalar operations comes from the lists of shifts, sizes, possible degrees and H1 bounds in F2. With initial numerator and denominator degrees at most $D\ge1$ in the base variables, each scalar operation at most doubles the current bound. One can include multiplication of the running open polynomial in this operation count. All point searches use L1, a previously fixed primitive recursive procedure. Thus both the formula sizes and any additional field stages are controlled by primitive recursion. The path invariant is universal over point codes with a finite witness for nonemptiness already carried along. It requires no induction on the assertion that every arbitrary fibre algebra has a basis.

At the end, the monic rows give spanning over $A_s$. A finite dependence among standard monomials specializes in the **coordinate algebras** of all fibres. It forces every coefficient to vanish on the open and hence in $A_s$. This proves freeness. Testing independence by evaluating the monomials just on geometric points would fail for nilpotent fibres. Density ensures that the basis contains 1. A proper fibre has a point by F1. This step does not require a group law.

## 2. F3–F4 translations, descent and rank

If $U=D(s)$ lies in the point image of the group homomorphism, then $yU$ is a nonempty principal open. Density gives an image point there and hence $y$ in the image. Start the translation list at $a=1$ with witness $u\in U$. At every further step select an uncovered $y$ and $a=yu^{-1}$. The matrix of evaluations of the translates at these consecutive witnesses is triangular with diagonal $s(u)$. Its rank is bounded by the number of monomials in the target variable block of the fixed polynomial $s(a^{-1}v)$, regardless of dependencies modulo the target relations. If necessary all chosen coefficients and witnesses are taken to one final finite extension before computing rank. Translation of the source by a lift of $a$ gives the corresponding basis via the inverse translation on functions. These identities hold in coordinate rings, including on a nonreduced source.

Here is an effective rule for each occurrence of “clear denominators”. To certify $b/1=c/s^e$ in $B_s$, use F1 to express $s^eb-c$ in the presentation ideal enlarged by $sU-1$. Substitute the formal inverse and multiply by $s^M$ where $M$ bounds the $U$-degrees of every multiplier and product. This gives $s^{e+M}b=s^M c$ in $B$. The extra $M$ is essential when $s$ is a zero divisor. One can always increase exponents. The powers of all cover elements still generate the unit ideal by F1. For a finitely presented module the same representation test can use indeterminates for basis vectors, the linear relations and all quadratic products of the new indeterminates. The part of degree one in those indeterminates computes the module quotient.

In a paired local basis containing 1 the equation $b\otimes1=1\otimes b$ kills every coefficient of $b$ except that of 1. The previous rule and the unit identity recover $b$ globally in the image of $A$. Injectivity follows from the same local bases. For the product of two maps use $s_i\otimes s_j$ as the cover elements. Inverting this product makes both individual factors units, so the paired open really has the tensor basis. This verifies the descent step in C8.

For finite geometric kernel, L1 detects and lists the coordinate values. F1 on the monic coordinate products gives powers lying in the kernel ideal. Their pure leading powers bound the quotient basis. Let its dimension be $\ell$. On the first open a lift of one point identifies that fibre scheme with the kernel. If a variable had no excluded pure power of exponent at most $\ell$, the first $\ell+1$ powers including 1 would all be standard, impossible in that fibre. Thus the ostensibly infinite basis in F2 can be listed explicitly, and its size is $\ell$. The final finite generation argument only needs global expressions for 1 and the product of each proposed module generator with each algebra generator. A supplied monomial is then handled by a finite sequence of matrix updates. For an injective endomorphism the common-stage finite field argument works because all the map coefficients, group coefficients and the given target point can be placed in that stage before using finite pigeonhole.


## 3. C6–C10 and adverse cases

C7 needs a domain after taking tensor powers over $k$. For two nonzero tensors expand in independent first-factor monomials. Pick a nonzero second-factor coefficient from each. Specialize the second factor at a point where their product is nonzero, using F1. Both first-factor values remain nonzero. This also explains why the hypothesis must concern the ring over the algebraic closure. Over a smaller field a field extension tensored with itself can have zero divisors. The induction over the number of factors is on a universal assertion about codes for two polynomials, with normal-form equality primitive recursive. Strict losses of kernels have polynomial witnesses from finite elimination. Cancelling the last-variable power of a relation **before** specializing the last pair gives the finite bound in C7. Equality of successive kernels propagates by comparing coefficients in independent standard monomials of the final pair. Each supplied longer word has a finite list of coefficients to check.

In C8, $F=\operatorname{Frac} A$ has computable arithmetic by cross multiplication in $A$. The grids for H2 and F1 can use constants of $k$. For the generic fibre, use only the elimination and monic steps of F1 over $F$. A geometric-point search over $F$ would be invalid. Instead a step $R\subset U$ with monic degree $e$ and an already constructed nonzero quotient $E_0$ of $R$ gives a quotient of dimension at most $e\dim_F E_0$. Reduction by the monic relation works over $E_0$ even with zero divisors. The span of the reduced products with the $e$ powers and basis elements is the full ideal in the intermediate quotient since these multipliers span it as a ring module over $F$. If the result were zero, the determinant argument in §1 with $\ker(R\to E_0)$ in place of $\mathfrak m$ gives an element congruent to 1 modulo a proper ideal and equal to zero. For a bound one can even take the product of the successive positive monic degrees, with empty product 1. All quotient tables and basis representatives are computed by linear algebra, in a loop bounded by the variable count.

A later cover can use coefficients in a larger finite field stage. The base-stage fraction fields embed in the later ones by the extension of normal forms in §1 and the geometric domain hypothesis. The same finite-dimensional algebra over the enlarged fraction field retains its dimension and unit. Its being a field is unnecessary. The dimension bound is uniform over the later cover data.

For the lift in C8 the commutator coordinates agree on the fibre product as ring elements, by the centrality equation over its own coordinate algebra. The descent in §2 therefore applies. After passing to the fraction field the cover algebra $B_F$ is a nonzero finite-dimensional domain. Injectivity of the unital map into the test algebra follows by inverting any proposed nonzero kernel element via finite linear algebra.

The argument of C9 avoids circularity. Finiteness and surjectivity of the composite hold before centrality is known. The commutator word remains dominant on its source because the kernel of the word pullback misses $A\setminus\{0\}$, and every nonzero $b\in B$ has a multiple $bc=a\in A\setminus\{0\}$ by inversion over $F$ and clearing denominators. With $z$ in the universal composite kernel, $[t,z]$ lies in the central first kernel. Hence $[t_1t_2,z]=t_1[t_2,z]t_1^{-1}[t_1,z]=[t_1,z][t_2,z]$. Dominance kills this map after tensoring with the full kernel algebra. Nilpotents in that factor cause no loss of injectivity over a field. The same dominant word supplies separation on the intermediate group by F1 and the tensor-domain test.

For C10 a certificate for the domain property must be sound and complete **in the arithmetic argument**. The [separate domain construction](../lie/domain/README.md) gives a candidate. The least-number argument as stated needs only existential verification of admissible finite data and the identity cover. No numerical presentation-size certificate follows. The composite of two presented covers has a finite code and falls back into that same class by C9. Degree one is enough for an isomorphism because each local rank-one basis is exactly 1 and the unit identity patches expressions for the affine coordinate generators.

Three tests locate real boundaries of the assertion.

* The $Q$-power Frobenius of $\mathrm{SL}_2$, $Q=p^a>1$, has geometric kernel consisting of the identity. Its kernel algebra is $k[u,b,c]/(u^Q,b^Q,c^Q)$, taking $a_{11}=1+u$ and $a_{22}=(1+bc)/(1+u)$. The rank $Q^3$ is unbounded. The kernel is not scheme-central, as $1+\epsilon E_{12}$ over $k[\epsilon]/(\epsilon^2)$ fails to commute with the lower unitriangular generator. The target satisfies separation since diagonal commutators yield every upper and lower transvection, which generate $\mathrm{SL}_2$ by elimination. Its coordinate ring is a domain, for instance by the primitive linear determinant equation in $a_{22}$.
* For fixed $D$, the central projections from $D\times\alpha_Q$ have unbounded degree with nonreduced source. Projections from $D$ times a constant cyclic group of order $n$ have unbounded degree with disconnected source.
* The Frobenius of $\mathbf G_m$ gives central covers of unbounded degree from domains. Here the commutator hypothesis fails.

## 4. An explicit finite length formula

Let $A\to B$ have a finite principal cover by $s_i$, with bases of the same finite rank $\ell$ on each open. Let $C$ be any finite-dimensional $A$-algebra over $k$, of dimension $c$. Then
$$
 \dim_k(B\otimes_A C)=\ell c.
$$
This includes arbitrary nonreduced $C$. In fact the argument works for finite-dimensional modules. The case $c=0$ is immediate.

Start with $M=C$. For each $s_i$ in turn let $T$ be multiplication by $s_i$ on the residual $A$-module $M$. Kernel and image dimensions have stabilized by exponent $c$. Thus
$$
 M=\ker(T^c)\oplus \operatorname{im}(T^c).
$$
Indeed $T$ is surjective and hence invertible on the image, so its intersection with the kernel is zero. Rank and nullity give the sum. Both summands are $A$-submodules. Set aside the image $M_i$ and continue with the kernel. The final residual is killed by all $s_i^c$, hence is zero by their unit identity. Multiplication by $s_i$ is invertible on $M_i$, so
$$
 B\otimes_A M_i\simeq B_{s_i}\otimes_{A_{s_i}} M_i\simeq M_i^\ell .
$$
The inverse of the first localization map sends $(b/s_i^h)\otimes v$ to $b\otimes T^{-h}v$. Adding the dimensions proves the formula by finite linear algebra alone.

For $T\to S\to D$ take $C=k[\ker(S\to D)]$ over $k[S]$ and use the rank of $T\to S$. This proves multiplication of degrees independently of the fraction-field tower. It also recovers the stronger [centre bound of the cited source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LieType/AlgebraicGroups/UniformCenterBound.lean#L392-L419) whenever the base centre is finite. Indeed
$$
 Z(S)\subseteq q^{-1}Z(D)
$$
as schemes. Test centrality of $q(z)$ for the universal $z$ in $Z(S)$ after pulling the other input back along $q$. The map $k[Z(S)]\otimes_k A\to k[Z(S)]\otimes_k B$ is injective by comparison in independent first-factor coefficients. Centre equations can be computed by expanding the universal commutator minus 1 in standard monomials of the other variable. Now take $C=k[Z(D)]$ to obtain
$$
 \dim_k k[Z(S)]\le\ell\dim_k k[Z(D)]\le d\dim_k k[Z(D)] .
$$
In fact equality holds in the first inequality under C7–C9. Use the universal $z$ of $q^{-1}Z(D)$ and the C9 commutator calculation with kernel $\ker q$. It gives $[t,z]=1$ on $S$ after tensoring the dominant word with $k[q^{-1}Z(D)]$. This proves the reverse scheme inclusion.


## 5. Additional comparison for explicitly presented affine groups

Here is a way to handle the smoothness and connectedness conditions in [TauCeti's semisimple property](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/AlgebraicGroup/Semisimple/Basic.lean#L67-L97) without trying to enumerate arbitrary schemes. The ordinary geometric fact that a reduced group over a perfect field is smooth is [Stacks, Lemma 39.8.4](https://stacks.math.columbia.edu/tag/047P). The following finite argument for a **domain** gives the needed direction directly. For $B=P/I$, $P=k[x_1,\ldots,x_n]$, take as smoothness witness a section
$$
 B\longrightarrow P/I^2
$$
of the natural surjection. See [the split criterion](https://github.com/leanprover-community/mathlib4/blob/b19a33db3379b26e9dd8e640ee93c4f0548fca0a/Mathlib/RingTheory/Smooth/Basic.lean#L326-L336) and [the finite presentation clause](https://github.com/leanprover-community/mathlib4/blob/b19a33db3379b26e9dd8e640ee93c4f0548fca0a/Mathlib/RingTheory/Smooth/Basic.lean#L537-L544). For a polynomial presentation this section gives square-zero lifting immediately. Lift the coordinates arbitrarily, then substitute them into the section polynomials. The relations in $I^2$ vanish in any square-zero target ideal.

### 5.1 A domain coordinate algebra has a smooth open

Assume $B$ is a domain. Its subring $A=B^p$ contains $k$ since the coefficients are perfect. A presentation is obtained by replacing every coefficient of the given generators $f_j$ of $I$ by its $p$-th power and renaming the coordinates $u_i$. Indeed $u_i\mapsto x_i^p$ gives those relations, and any additional relation on the $x_i^p$ would give one on the $x_i$ after taking inverse Frobenius on coefficients and using injectivity of Frobenius on $B$.

Over $F=\operatorname{Frac}A$ the algebra $L=B\otimes_A F$ is spanned by the $p^n$ monomials with individual exponents below $p$. To compute it, reduce by $X_i^p-u_i$ first and quotient by the span of products of those monomials with the $f_j$. It is a field since it is a finite-dimensional domain. Select a subset of the original coordinates greedily by adjoining a coordinate exactly when it is outside the current subfield, starting at $F$. Each genuine adjunction has degree $p$. The minimal polynomial divides $T^p-x_i^p=(T-x_i)^p$ in $L[T]$. A divisor of degree $0<h<p$ would have coefficient $-h x_i$ in degree $h-1$ and hence put $x_i$ in the earlier field. The products of powers below $p$ of the selected coordinates therefore give a basis of $L$ over $F$. Membership in the successive subfields uses the indicated finite spans.

Clear the denominators of the expansions of all original coordinates in this basis using one $s\ne0$ in $A$. With selected indices $J$ we have
$$
 B_s \simeq A_s[T_i:i\in J]/(T_i^p-u_i:i\in J).
$$
Expansion proves surjectivity, since the coordinates generate. The displayed powers are independent over $A_s$ by their independence over $F$, proving injectivity. This calculation only uses F1, polynomial arithmetic in the source, and matrices of size bounded in terms of $p^n$ and the input list.

This chart lifts through every square-zero extension $C\to C/N$. Given $\rho:B_s\to C/N$, lift $A_s$ by sending $b^p$ to the $p$-th power of any lift of $\rho(b)$. The subring $A_s$ equals $(B_s)^p$, since $s$ is a $p$-th power. The root in $B_s$ is unique and the power is independent of the chosen lift since $N^2=0$. This rule is a $k$-algebra map by Frobenius and perfectness of $k$. Now lift the selected coordinates arbitrarily. Their relations hold by construction. All operations for the section needed below use representatives of the finitely many named coordinates and denominators.

### 5.2 Translating and patching the sections

The open is nonempty by F1. Translate it to a finite principal cover of the group by the triangular argument of §2, using translations of this group itself. Lifting on each translated chart follows by composing with the chart isomorphism and its inverse. No lift of the translation to the ambient polynomial ring as a group action is needed.

Write $M=I/I^2$ inside $P/I^2$. Lift the canonical maps of $B$ into $B_{s_i}$ through $(P/I^2)_{\tilde s_i}\to B_{s_i}$ using those sections. On a chart the lifted coordinates are $\bar x_j+\epsilon_{ij}$ with $\epsilon_{ij}\in M_{s_i}$. For every defining $f_h$ one has
$$
 \bar f_h+\sum_j (\partial_j f_h)\epsilon_{ij}=0
$$
in the localized square-zero ideal. Clear denominators as in §2. Enlarging the exponent simultaneously for the finite list gives $e_{ij}\in M$ satisfying
$$
 s_i^{N_i}\bar f_h+\sum_j(\partial_j f_h)e_{ij}=0
$$
globally in $M$. Compute $\sum c_i s_i^{N_i}=1$ in $B$. Take $\epsilon_j=\sum c_i e_{ij}$. The substitutions $\bar x_j+\epsilon_j$ now kill all $f_h$ modulo $I^2$ by the first-order formula. This gives the global section with finite polynomial data.

### 5.3 Converse and connectedness

Conversely a section implies reducedness by a finite Frobenius argument. Lift the section polynomials to an endomorphism $\phi$ of $P$ inducing the identity modulo $I$ and sending $I$ into $I^2$. If $g^p\in I$ and $I$ has $a$ displayed generators, take $h$ with $2^h>a(p-1)$. Then
$$
 \phi^h(g)^p\in I^{2^h}\subseteq(f_1^p,\ldots,f_a^p).
$$
The second inclusion follows by counting repeated factors. Expand each multiplier in an expression on the right uniquely as $\sum_{0\le\alpha_i<p}x^\alpha b_\alpha(x)^p$, using inverse Frobenius on coefficients. Comparing the residue-zero monomials gives $\phi^h(g)\in I$, hence $g\in I$. Injectivity of Frobenius implies reducedness by taking a $p$-power above the supplied nilpotence exponent. Both iterations are bounded by the given data.

A domain remains a domain on extension of the algebraically closed base $k$ to a field $K$. In two nonzero elements of $B\otimes_k K$, expand in finite independent lists of coefficients from $K$ and choose one nonzero $B$-coefficient in each. Specialize $B$ at a $k$-point avoiding their product by F1. Both images in $K$ are nonzero. This proves geometric connectedness. Conversely a connected reduced presented affine group has a domain coordinate ring by the finite component argument in [the variable-rank note](variable-rank.md). To reduce to matrices, write each coordinate coproduct $\Delta x_i=\sum_j a_{ij}\otimes b_{ij}$ with second coefficients independent by F1. The span of all $a_{ij}$ and 1 contains the $x_i$ by the counit. Coassociativity and comparison of the $b_{ij}$ show its coproduct lies in this span tensored with $B$. The resulting finite corepresentation is invertible by the antipode. Its entries generate $B$ by applying the counit on the first factor. This embeds the group as a closed matrix group by finite polynomial data. A nontrivial finite decomposition into disjoint closed components would produce a nontrivial idempotent. Separate one component from the rest by a unit identity for their joint equations and apply reducedness to the square minus the resulting function. Thus connectedness leaves a single irreducible component. A product of nonzero functions is then nonzero by F1 and irreducibility.

### 5.4 Transport of the absence of solvable normal subgroups

Suppose $D$ has the semisimple property for presented subgroups and $q:S\to D$ is admissible. The preceding arguments supply smoothness and geometric connectedness of $S$. Let $N$ be a presented connected normal smooth closed subgroup of $S$ with solvable geometric points. Its coordinate ring is a domain by §5.3. The image algebra $A'=\operatorname{im}(k[D]\to k[N])$ is presented by elimination and is a domain. It defines a closed subgroup $H$ of $D$. The group identities descend by tensoring the injections into $k[N]$ over $k$. Normality descends by testing conjugation along $S\times N\to D\times H$ in the same manner.

The algebra $k[N]$ is finite over $A'$ since the module generators upstairs still span the quotient. Every point of $H$ lifts by the determinant argument of §1 and F1. Hence $H(k)$ is solvable, as an image of $N(k)$. The domain calculation of §§5.1–5.3 supplies the other two properties of $H$. Thus $H$ is trivial. Now $N$ is contained in the finite scheme kernel of $q$. Its finite-dimensional domain algebra is a field and evaluation at the identity injects it into $k$, so $N$ is trivial. This argument applies to each supplied subgroup presentation. It uses no search over all normal subgroups.

This additional comparison presumes the finite presentations, the original semisimple input and the separation premise of C6. It does not derive separation from the abstract semisimple definition, supply missing root or matrix models, or establish an arithmetic interpretation of all categorical and lifting arguments in the classification.
