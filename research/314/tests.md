# Chromatic Smith · Finite tests and cyclic groups

[Main proof and chapter guide](../314-chromatic-smith.md) · [Next part](nilpotence.md)

## M. Finite input, Morava tests and the cyclic upper bound

This chapter specifies the first-order theorem for #314 and proves its upper-bound half. It also supplies the coefficient calculation for sharpness. The topological inputs used here from [the Smith–Toda argument, §§2, 3 and 5](../308-smith-toda.md) are just the ordinary cellular calculus of spectra, positive commutative algebra cells, and the calculation of $MU$ and the universal formal group law. Those arguments work at **all** primes, including 2. No Smith–Toda existence assertion enters the proof.

### M.1. The first-order problem

A finite group is given by its multiplication table, and a subgroup by a bit mask. Check primality, the group axioms, the $p$-power order and the subgroup test by finite arithmetic. Compute $\ell(G,H)$ by minimizing over strict subnormal chains with cyclic successive quotients, allowing the empty chain. There is a chain of length at most $|G|$. Indeed for $J<G$, the action of $J$ on $G/J$ has at least one fixed coset and its fixed count is divisible by $p$. Thus $N_G(J)>J$, and the inverse image of a subgroup of order $p$ in $N_G(J)/J$ gives a step.

Quantify over finite pointed simplicial $G$-complexes $Z$ with specified actions by permutations. Subdivide once so a setwise fixed simplex is pointwise fixed. The subcomplex $Z^J$ is then computed by finite tests. For a pointed input use reduced homology throughout, or equivalently apply the tests to the based suspension spectrum. Write
$$
 \mathcal V(p,i,Y,b,w)
$$
for the primitive-recursive certificate in M.6, with $b\in\{0,1\}$. It has a certificate for exactly one bit, with bit one meaning nonzero height-$i$ homology. The theorem is the conjunction, for all the indicated $p,G,H,n$ with $n\ge0$ and $d=\ell(G,H)$, of

* there are no $Z,w,w'$ with $\mathcal V(p,n+d,Z^H,0,w)$ and $\mathcal V(p,n,Z^G,1,w')$,
* for each $0\le r<d$ there are $Z,w,w'$ with $\mathcal V(p,n+r,Z^H,0,w)$ and $\mathcal V(p,n,Z^G,1,w')$.

These are universal exclusion and existential sharpness, respectively. The combined sentence is $\Pi^0_2$, by coding the second list for all $r<d$ together. In particular it does not ask for a decision over all possible $G$-complexes before certifying any one witness. The case $G=H$ has no sharpness conditions.

Here is why the quantification suffices also for **genuine** finite spectra and compact retracts. Write $\rho_G$ for the real regular representation. A finite cell representative can be written $(A,a)$, denoting $S^{-a\rho_G}\wedge\Sigma^\infty A$ with $a\ge0$. Maps before $p$-localization are computed by equivariant pointed maps
$$
 S^{(s-a)\rho_G}\wedge A\longrightarrow S^{(s-b)\rho_G}\wedge B
 \qquad(s\ge a,b)
$$
to represent a map $(A,a)\to(B,b)$, up to further suspension and homotopy. After localization allow denominators prime to $p$ and clear them for the finite homotopy witnesses. This is the finite genuine suspension calculus. Every real representation embeds in sufficiently many regular summands by the orbit-coordinate embedding. The sphere of the regular representation can be taken as a permutation cube modulo its boundary. For an invariant rational subspace use its intersection with a centered cube, barycentric face subdivision and radial projection. These spheres, finite cell cones and the operations on them have finite polyhedral models. Equivariant simplicial approximation follows by subdividing and choosing vertex images orbit by orbit. At a vertex with stabilizer $J$, the image lies in the stars of $J$-fixed vertices after the target subdivision. The star condition on the entire small source star is achieved simultaneously by the finite family of fixed-subspace covers and uniform continuity. Relative homotopies use the same argument on cylinders with collars. Orbit cells $G/J_+\wedge S^i$ and their shifts have these models. On attaching another stable cell, take a common suspension realizing the attaching map and use its ordinary equivariant cone. Conversely these constructions are finite cell constructions. Local attaching maps are fractions, and clearing a denominator in a cone amounts to a self-equivalence on the source. Thus the calculus applies to all finite genuine cell objects, uniformly under finite induction.

For clarity, after a common suspension and subdivision let $f:A\to B$ be a pointed simplicial $G$-map. A finite model for its cone uses the posets $P_A,P_B$ of nonempty faces. In their disjoint union put $b\le a$ for $b\in P_B$, $a\in P_A$ exactly when $b\le f(a)$. The order complex contains the subdivision of $A$. Sending $a$ to $f(a)$ and fixing $P_B$ is a retraction to $P_B$. The other composite is pointwise below the identity and is equivariantly homotopic to it by the order relation. Attach the cone on the subdivided $A$ using a new fixed apex as basepoint. On every fixed set the retraction identifies this construction up to homotopy with the ordinary mapping cone by the cofibration comparison. The map on the order complex is homotopic to the original map by interpolation inside image simplices. Collapsing the interval on the old basepoint gives the reduced cone up to homotopy, since this interval is a contractible fixed subcomplex. This gives the required finite input by operations on finite tables. The same construction applied to a subcomplex inclusion handles quotients.

In this description the geometric fixed points at $J$ take $A$ to $A^J$ and the shift to $-a(\rho_G)^J$. This is exactly the geometric fixed-point prescription on representation suspensions and orbit cells. It commutes with cones, smash and stable homotopies. For $J\trianglelefteq D\le G$, $(\rho_G)^J$ is a direct sum of $[G:D]$ regular representations of $D/J$, by the action on the $J$-orbits. Thus the prescription retains genuine quotient symmetry, and taking geometric fixed points again is transitive.

A compact retract is coded by a stable idempotent $f$ with a witnessed equality $f^2=f$. Suppose $f=a/b$ on a finite representative, $p\nmid b$, with $a$ integral. Take the actual cone of $b\,1-a$ at a sufficiently high common suspension. After **every** fixed-point functor and height test, the cokernel on the graded vector space is the image of $f$, and the kernel is also that image. This follows by splitting the idempotent and using invertibility of $b$. The cone therefore vanishes under the test exactly when the retract does. Its common desuspension is immaterial. This converts any nonimplication on compact retracts into one on actual finite complexes and proves the converse applicability of the upper bound.

### M.2. Finite genuine comparisons

We record some further uses of these models. In the finite stable calculus restriction and induction are computed on orbits and their attached cells. For a finite-index inclusion $D\le G$, induction is also right adjoint to restriction. To extend a $D$-map out of a restricted $G$-object into an induced target, first use the transfer to its induced restriction. Embed $G/D$ as distinct equivariant points of a multiple of $\rho_G$ (coset sums suffice). Collapse outside disjoint small balls around those points, using translation and a common rescaling in each ball. This realizes the stable transfer. Follow by the induced map. The inverse is restriction and projection to the identity coset. In the two composites the collapse in the selected coset has degree one with its specified equivariant homotopy to the identity, by expanding the ball after translating its center. On each induced summand only the matching coset is selected. The identities on the summands are equivariantly related by translation. This proves both adjunction identities. The same coevaluation on the diagonal of $(G/D)^2$ and the evaluation collapsing off the diagonal give duality of a finite orbit. Duality passes to cones by the dual fiber sequence, and to retracts by the transposed idempotent. Thus all finite objects used here are dualizable. For any finite $G$-set, applying $\Phi^J$ to its transfer counts the fixed elements, by the same balls.

For $N\trianglelefteq G$, write $W$ for the orthogonal complement of $\rho_{G/N}$ in $\rho_G$. Then
$$
 \dim W^J=[G:J]-[G:JN] .
$$
For finite genuine $A,B$ there is a comparison
$$
 \operatorname*{colim}_{b}[A,S^{bW}\wedge B]^G
      \ \cong\ [\Phi^N A,\Phi^N B]^{G/N}.
 \tag{M1}
$$
The transition uses the inclusion of the origin in $S^W$. To lift a map on the right, first represent it after enough quotient regular suspensions and choose the corresponding common regular suspension on the left. Realize the map on the $N$-fixed subcomplex. The remaining cells have isotropy $J$ with $N\nleq J$. Their target fixed spaces after smashing with $S^{bW}$ have connectivity growing at least as $b\dim W^J-1$. One $b$ suffices for all cells to extend. For injectivity extend a nullhomotopy in the same way relative to its endpoints, first clearing denominators. This proves (M1), including relative versions with a finite simplex parameter. It gives the usual normal-family localization sphere $S^{\infty W}$ and the formula for its right adjoint by smashing inflated objects with this sphere, on compact tests. For $N=G$ the kernel of this localization is generated by proper orbit cells. Indeed the cone of the map to each stage is a shift of the smash with $S(bW)_+$, whose cells have proper stabilizers.

If the identity dies in (M1), one transition out of the object is null. The triangle of that transition then expresses the object as a retract of the corresponding shifted cone. This is the finite form of the kernel assertion.

In particular all geometric fixed points jointly detect zero on finite objects. Induct on $|G|$. If all restrictions to proper subgroups are zero, smashing with $S(bW)_+$ for $N=G$ gives zero by its orbit cells and induction adjunction. Hence the maps to $S^{bW}\wedge A$ are equivalences. If $\Phi^G A=0$, apply (M1) to the identity. The same reasoning on compact tests applies to cellular unions, using finite support for the maps and homotopies. Formula (M1) then uses the corresponding two filtered indices, with one finite stage for each observation. This argument concerns the compact-test calculations and does not interchange fixed points with an arbitrary inverse limit.

### M.3. The coefficient objects

Let $M=MU_{(p)}$ and $L=\pi_*M$. Use the polynomial coefficient calculation and finite orientations in the Smith–Toda proof. In homological convention the coordinate $z$ has cohomological degree two. Put
$$
 x_0=p,\qquad x_i=[z^{p^i}][p](z)\in L_{2(p^i-1)}\quad(i>0),
 \qquad I_h=(x_0,\dots,x_{h-1}),\qquad I_0=(0).
$$
Here $[p]$ is the $p$-series of the universal law. Choose polynomial generators $a_m$ of degree $2m$ with $a_{p^i-1}=x_i$ for $i>0$. This is triangular since the leading indecomposable coefficient of $x_i$ is a $p$-unit. For other $m$ use the Bézout generators from the coefficient calculation. Modulo $I_j$ the $p$-series starts in order at least $p^j$ with coefficient $x_j$ there, taking $p^0=1$. This follows also by comparing the first possible term of the formal-group endomorphism with the additive law in that degree, and using the middle binomial coefficients. All formulas needed about series below are identities of finite truncations.

For $h\ge0$ let $S_h$ be the homogeneous elements outside $I_h$. Put
$$
 R_h=S_h^{-1}M,\qquad Q_h=R_h/(x_0,\ldots,x_{h-1}) .
 \tag{M2}
$$
Quotients here are tensor products of the one-element module cofibers over the indicated ring. In particular $Q_0=R_0$. Distinguish this ring at height zero from the degree-zero part $(R_h)_0=\pi_0 R_h$. For any $h$, $\pi_*Q_h$ is a graded field, and for $h>0$ its formal group has height exactly $h$. In what follows $R$ means $R_h$ at the height in use. A periodic unit $u$ of homological degree two can be chosen as $a_{m+1}/a_m$ with $m=p^2+1$. Neither $m+1$ nor $m+2$ is a $p$-power. Thus $\pi_*R=(\pi_0 R)[u^{\pm1}]$.

For clarity about this local ring, normalize each $a_j$ to degree zero by $u^{-j}$. The normalized $a_m,a_{m+1}$ coincide, and this is the only dependence after omitting the periodic variable. Indeed the inverse substitution recovers all the old variables after adjoining $u^{\pm1}$ and inverting the common normalized value. For $h>0$ let $t_i=u^{1-p^i}x_i$ for $1\le i<h$ and $t_0=p$. Let $\mathbf b$ denote all remaining normalized variables, keeping just one of the coincident pair. Then
$$
 D_0=\mathbb Z_{(p)}[\mathbf b]_{(p)},\qquad
 \pi_0R=D_0[t_1,\ldots,t_{h-1}]_{(p,t_1,\ldots,t_{h-1})}.
 \tag{M3}
$$
Indeed a degree-zero fraction is inverted exactly when its numerator is outside that ideal. The ring $D_0$ is a discrete valuation ring. Strip the minimum $p$-valuation of the coefficients of a nonzero polynomial, leaving a unit. Thus $\pi_0R$ is a noetherian local ring with maximal ideal generated by the displayed regular sequence. Its residue field is the rational function field $\mathbb F_p(\mathbf b)$. At height zero the same normalization gives a rational function field over $\mathbb Q$ directly.

To check the change of variables in (M3), at every prime $p^2+3<p^3$, so the two indices $m+1,m+2$ used in the normalization indeed lie strictly between consecutive powers of $p$. Invert $a_m,a_{m+1}$ first. The change of variables is an isomorphism of Laurent polynomial presentations, with inverse $a_j=u^j y_j$ for the normalized variables $y_j$, identifying $y_{m+1}=y_m$ and inverting this common value. In particular the inverse returns $a_{m+1}/a_m=u$. The ideal $I_h$ becomes the extension of $(p,t_1,\ldots,t_{h-1})$ for $h>0$. Each homogeneous numerator is a power of $u$ times a degree-zero polynomial with the common value inverted. Conversely any such degree-zero expression outside the ideal is a fraction with homogeneous numerator outside $I_h$, by clearing powers of $a_m,a_{m+1}$. This verifies the displayed localization, and the same argument at $h=0$ inverts every nonzero degree-zero polynomial. Membership of a homogeneous scalar in $S_h$ is a finite polynomial test in the triangular generators. Thus the entire enumeration for the commutative localization can use the representative searches of [§5 of the Smith–Toda argument](../308-smith-toda.md) before the localization is constructed.

Here and below the noetherian arguments concern countable rings and arithmetic submodules. One elementary justification of their uniformity is to use leading monomials ordered by total degree then lexicographically, with an extra finite component index for a free module. For coefficients in $D_0$, adjoin the valuation as a further natural coordinate for divisibility. The leading data of a submodule have a finite divisibility basis by Dickson's lemma. In a coded infinite sequence of potential counterexamples, extract a nondecreasing subsequence in each coordinate by selecting an infinitely repeated value or greedily selecting ever larger values when none repeats. To keep the uniform induction arithmetic, describe the subsequences by finitely many fixed coordinate values and lower cutoffs, requiring the sequence index and every growing coordinate to be simultaneously arbitrarily large while the fixed coordinates have their chosen values. When adjoining a coordinate, either some fixed value still permits arbitrarily large previous coordinates, or every finite range is excluded at sufficiently high previous bounds. In the latter case add it to the growing coordinates. This is induction on a finite list of numbers with a fixed quantifier pattern. Taking two terms with all growing coordinates increased proves the required comparable pair, using one component index occurring unboundedly often in the free-module case. Failure of a finite basis would give a sequence with no such pair by choosing at each stage the first uncovered datum. Subtracting a multiple of a basis element cancels a leading term since the divisor has no larger valuation. Leading-term reduction terminates by the monomial order. For localization contract the submodule first and then clear denominators. This proves the finite-generation assertions for (M3). Graded modules over $\pi_*R$ reduce to two parities over $\pi_0R$. This argument does not assert that $L$ with all its variables is noetherian.

**The localized ring and its coherences.** There is a countable strictly commutative model of $S^{-1}M$ for each multiplicative set here. This supplies the coherent permutation and unit maps used later. For modules the localization is the telescope obtained by inverting the enumerated homogeneous elements, suspending each target down by the corresponding degree. List each element cofinally often. On homotopy it is ordinary homogeneous localization, by finite supports. Tensoring this telescope over $M$ with a module computes its localization and preserves triangles.

Here are details producing the commutative model with the same homotopy. Use the positive free cell construction in the Smith–Toda proof, with $K=S^2$ as suspension coordinate and a flat positive local commutative model of $M$. For $s\in S$ of degree $d$, choose a representative $F_1 S^{d+2}\to M$ at a positive level. The positive local adjoints and the actual simplicial representatives with subdivisions give these maps. Equivalently allow a subdivided sphere as the finite free label throughout the test. On $M$-modules take, for each $b>0$, the test
$$
 M\wedge F_{b+1}S^{d+2}\longrightarrow M\wedge F_b S^0
$$
given by that representative and multiplication. Include its mapping cylinder inclusion and pushout-products with all simplicial boundaries, alongside ordinary positive stable local tests. Both ends are positive free modules with finite simplicial labels. The induced test of mapping spaces into a positive local module is the action of $s$ from the $b$-th level to the $(d+2)$-fold loops on level $b+1$. It tests the homotopy-group action in all integer degrees as $b$ and the test dimension vary. Its relative quotient is killed by the module telescope.

Starting under $M$, use the free commutative $M$-algebra attachments of these tests. The filtration by arity $j>0$ has successive cofiber
$$
 B\wedge_M ((W/U)^{\wedge_M j}/\Sigma_j)
$$
for old algebra $B$ and test inclusion $U\to W$. This is the same disjoint positive spectral-support filtration as for the ordinary filling tests. Each new factor occupies a nonempty disjoint ordered block, so the orbit comparison from the free action resolution is a level equivalence even if $p\mid j!$. The cell calculation preserves relative flatness. Localizing as modules kills these layers, by exactness, tensor and the free bar filtration. The comparison from $M$ to the output is therefore a module-local equivalence. The underlying output is positive local and inverts all $s$, since every finite free test eventually has its required lifts. Thus its homotopy is $S^{-1}L$ with the indicated unit map. All tests, subdivisions and choices of finite representatives can be enumerated by the ordinary calculus. In particular the resulting ring offers actual symmetric multiplication on a finite indexed family, including the coherent operation on its unit. No commutative multiplication on a residue field is required.

**Products on quotients.** For a commutative coefficient ring spectrum $B$ as above with even homotopy and a regular homogeneous element $a$ of even degree $d$, write $U=B/a$ and use a cellular cofibration $B\to U$, making the target fibrant by additional filling cells. A multiplication $U\wedge_B U\to U$ agreeing with the unit on both faces exists. Indeed the quotient by those faces is $\Sigma^{2d+2}B$ and the obstruction is in $\pi_{2d+1}U=0$. This means first extend in the homotopy group of module maps and then use relative homotopy extension to retain the face values. The two associativity composites agree on the three unit faces. Their homotopy relative to these faces has obstruction in $\pi_{3d+3}U=0$, using the quotient by all three faces. This proves the homotopy-associative, unital assertion, in the spirit of [Strickland, *Products on MU-modules*](https://arxiv.org/pdf/math/0011122). For several elements, use the external products over $B$ of these individual maps and homotopies. For an increasing sequence of quotients take the union of their cellular models along the unit maps. The products restrict compatibly, and the associativity paths restrict compatibly since they are relative to the unit faces. The unit cofibrations ensure the union computes the sequential homotopy colimit. The homotopy calculation for a regular sequence follows by the individual cofiber sequences and finite support. The product on coefficients is the ordinary quotient product by bilinearity and the unit. The same reasoning gives the ordinary complex orientation and the projective and Thom calculations by extension of scalars on finite cell modules.

The construction is uniform even though a cellular spectrum can have infinitely many cells. For the elements used here, take $d\ge0$ and attach the cone via the positive free $B$-module on $F_1S^{d+2}$, using a relative cylinder if the representative uses subdivisions. On deleting the old $B$ face this leaves the suspension of that free generator. Products of the generators have disjoint free levels, so the relative obstruction groups above really are the groups calculated by shifted free $B$-module adjunction.

Here is a strict relative description of the unit faces. Let $C$ be the cone module before the filling extension $C\to U$. Use a positive free attaching label $F_1 S^{d+2}$ and take the corresponding disk, with subdivision if needed. In the inclusion
$$
 (B\wedge_B C)\cup_{B\wedge_B B}(C\wedge_B B)
    \longrightarrow C\wedge_B C
$$
the only additional product disk is free on two spectral slots. Its boundary has dimension $2(d+3)-1$ on those slots, hence obstruction degree $2d+1$. The given maps to $U$ agree literally on the intersection by the $B$-action. A vanishing obstruction gives a filler with the prescribed boundary, since the target at the two slots is Kan and restriction along a finite boundary inclusion is a fibration. Now include the unit faces containing $U$ and extend over the remaining products having at least one filling factor. Use the pushout-product lifting rule for positive free module tests. This gives a product with strict two-sided unit. On the union of the three unit faces of $U^{\wedge_B3}$ the two composites are now literally equal, including on intersections. Prescribe the constant path there. For the three original disks crossed with the path interval, relative also to the two ends, the boundary has dimension $3(d+3)$ at three slots, giving obstruction degree $3d+3$. The remaining filling factors are treated as before with the interval boundary included. This proves the relative associativity assertion without choosing homotopies separately on overlapping unit faces. In a finite tensor of quotients use the diagonal of the interval for the tensor of these paths. Inserting another unit then restricts the path to the previous one.

For the one original cell in each calculation, obstruction zero is the existence of a finite filling on the free label in the local model. Choose the first such filling and then apply the cellular lifting algorithm. In particular there is no induction choosing a new oracle for each quotient.

We use the following field consequences for $Q_h$ and any of the graded-field quotients just described. If $B'$ denotes one of them, a homogeneous basis of $B'_* X$ gives a map from a wedge of suspensions of $B'$ to $B'\wedge X$. On each summand insert the represented class and multiply on the left. This induces the basis isomorphism on homotopy by associativity and the unit. For finite $X$ the basis is finite. For a countable cellular input, choose a basis by testing successive elements for membership in spans of finite predecessors. These are arithmetic tests in one table of finite representatives and equality witnesses. Equivalently the claims on homology can be checked by the cell induction for the external product
$$
 B'_*X\otimes_{B'_*}B'_*Y\xrightarrow{\ \cong\ } B'_*(X\wedge Y).
 \tag{M4}
$$
The coefficients are central because they come through $B$ by the unit. Tensor over the graded field is exact, so the map is an isomorphism on spheres, then on successive cofibers and unions. In particular two such fields with nonzero smash have identical acyclics. Apply (M4) using each field in turn to the triple smash with $X$. No assertion of homotopy commutativity at 2 is being used. When extending the orientation to a quotient with the indicated unital product, the Thom and Euler classes are the images of those over $M$. Products of classes coming from $M$ agree with their original products followed by the unit, by $M$-bilinearity and the unit condition. In particular the projective basis, the Gysin Euler multiplier and the $p$-series are obtained by the relative cell proof with the new coefficients. This uses only the images of the even orientation classes. It requires no commutativity assertion about arbitrary classes over the quotient at the prime two.

A useful permutation version of (M4) holds for finite $X$. Filter $X$ by skeleta and $X^{\wedge r}$ by total cell degree. For the finite filtration spectral sequence in $B'$-homology, the external product identifies the term for $X^{\wedge r}$ with the graded tensor power from the first page on. On the first page this is the cross product of the relative cells. On each successive page it follows by taking homology over the graded field.

For the filtered product, write $X_s,Y_t$ for the two filtrations, put $D_v=\bigcup_{s+t\le v} X_s\wedge Y_t$, and use the zero object below the filtration. Use homology and write $E_*$ for the chosen field test. For $j\ge1$ the cycles at page $j$, regarded in $E_*(X_s/X_{s-1})$, are the image from $E_*(X_s/X_{s-j})$. The boundaries are the image of the connecting map from $E_{*+1}(X_{s+j-1}/X_s)$ followed by projection to the cell quotient. Both descriptions follow by the exact sequence of three stages. Multiply two relative lifts by the ordered external product and map into $E_*(D_{s+t}/D_{s+t-j})$. Its image on the cell quotient depends only on the two initial cell classes. Its connecting map, projected down to the stage $s+t-j$ cell quotient, is
$$
 (\partial x)y+(-1)^{|x|}x(\partial y)
$$
with total homological degree $|x|$. Indeed the two boundary faces are $X_{s-j}\wedge Y_t$ and $X_s\wedge Y_{t-j}$, whose intersection goes to $D_{s+t-2j}$. Collapsing that intersection separates the two faces. Projecting to either face gives the ordinary boundary for that factor smashed with the other relative class, with the indicated suspension sign. For a boundary in the first input take a lift from $X_{s+j-1}/X_s$ and multiply by the second cycle lift modulo $Y_{t-j}$. The other face goes to $D_{s+t-1}$, so the product on the cell quotient is again a boundary. The same argument treats the other input. Thus the product is well defined on the pages and obeys the differential formula. This proves the page induction using exactness of tensor over the graded field. On the first page all coefficient degrees are even, so the permutations are precisely signed tensor permutations. Equivariance then persists simply by passage to homology.

Consequently a finite-filtration idempotent acting trivially on the associated graded is zero, by iterating the filtration decrease. All permutation tests below can be made in homology. For a finite $X$, evaluation gives a perfect graded pairing between $E^*(X)$ and $E_*(X)$. One proof takes the product followed by evaluation, checks the comparison with the graded linear dual on a sphere and uses the exact cell sequences and exactness of graded field duality. Scalars on both sides lift from the coefficient ring before quotient, so the pairing is balanced. This proves naturality also on stable idempotents, with the transpose on duals. Thus the homology calculation detects exactly the required cohomological vanishing or nonvanishing without a symmetry assumption on multiplication at the prime two.

For example let $L^s(p)=S(\mathbb C^s)/C_p$ for the scalar action. Its circle bundle over $\mathbb CP^{s-1}$ has Euler class $[p](z)$. The homology of $L^s(p)_+$ in the field of height $h$ has rank $\min(s,p^h)$ in each parity. In cohomology the Gysin kernel and cokernel are those of multiplication by $[p](z)$ on the truncated polynomial basis, since that series has order $p^h$ with unit leading coefficient. At height zero use order one. Dualizing over the field gives the homological statement. Periodic degree shifts in this description preserve the indicated parity.

### M.4. Comparison with Morava $K$-theory

For $h>0$, let $K$ first denote the quotient of $M[x_h^{-1}]$ by $p$ and all the $a_j$ except $a_{p^h-1}$. Its coefficient field is $\mathbb F_p[x_h^{\pm1}]$ and the first nonzero term of its $p$-series is $x_h z^{p^h}$. One can choose a different homogeneous parameterization of the remaining generators with the same height. We show that $Q_h$ has exactly the acyclics of $K$ and of the conventional Morava $K(h)$. For the latter one may use the regular-quotient $M$-module model of [Hovey–Strickland, *Morava K-theories and localisation*, §1.1](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/kn.pdf). In that model the coefficient substitution to $\mathbb F_p[v_h^{\pm1}]$ kills the lower $x_i$ and takes $x_h$ to a unit times $v_h$. In particular the kernel after inversion is generated by $p$ and the other polynomial generators minus their values in the surviving variable, a regular sequence. The proof below works for **any** such substitution. The use of the conventional model identifies terminology externally. All arithmetic calculations can use the explicit quotient above or (M2).

We give the coordinate calculation in detail since it will also control compact modules at the telescopic height. Write $C=\pi_*(M\wedge M)$ with left and right maps from $L$. Then
$$
 C=L[b_1,b_2,\ldots],\qquad z_R=f(z_L),\qquad
 f(Z)=Z+\sum_{j\ge1}b_jZ^{j+1}.
 \tag{M5}
$$
Here $z_L,z_R$ are the two orientations, and coefficients from the right classify the original law written in the new coordinate. To verify (M5), take the left Thom isomorphism on the finite carriers of the second $M$. In each fixed degree this gives the stabilized $M$-homology of the Grassmannians with product by direct sum. The coefficient $b_j$ is the image of the class of a line dual to $z^j$ on projective space. Indeed pair $z_R$ with the class dual to $z_L^{j+1}$, and use the right zero section followed by the left Thom isomorphism. The zero section caps by the left Euler class. Products of the line classes give a basis. In ordinary homology the pairing with the monomial symmetric polynomials in the Chern roots gives the dual basis, indexed by partitions. The flag splitting, elementary symmetric polynomial theorem and the Grassmannian even cells give these classes integrally. More explicitly restriction to a sum of universal lines pulls the Chern polynomials to the corresponding symmetric polynomials, and each monomial symmetric orbit sum has coefficient one at its ordered exponent list. The number of lists of the specified total weight in stable rank equals the number of cells by the pivot indexing. This gives a unimodular pairing. In $M$-homology the even-cell basis lifts by the same pairing or by the cell filtration, since all coefficient and cell degrees are even. In each fixed degree the filtration is finite by connectivity. This proves (M5) with the indicated coordinate and no denominators from symmetric group orders. Exchanging factors gives freeness for the other leg.

We need the following elementary consequence. Give the left coefficients a map to a field $F$ of height $j$ in characteristic $p$, meaning the first nonzero $p$-coefficient is at $q=p^j$, $j\ge1$. The right coefficients then map to $F[b_1,b_2,\ldots]$. The kernel on **homogeneous** elements is exactly $I_j$. To see this, all coefficients below order $q$ still vanish and $x_j$ maps to the original leading coefficient $c\ne0$. For $m+1$ not a $p$-power the image of $a_m$ is a polynomial in $b_1,\ldots,b_{m-1}$ plus a unit times $b_m$. Indeed the change in total order $m+1$ from the new coordinate term alone is the additive coboundary $(X+Y)^{m+1}-X^{m+1}-Y^{m+1}$ up to sign. Applying the Bézout functional gives, up to sign, the gcd of the middle binomials, prime to $p$.

For $i>j$ the image of $x_i$ involves the new variable $b_{p^{i-j}-1}$ with a nonconstant polynomial and otherwise lower indices. For an endomorphism of formal groups in characteristic $p$, zero linear coefficient forces zero derivative by differentiating the homomorphism identity in the second variable. The series then factors through Frobenius and the resulting map is a homomorphism from the Frobenius twist. Repeating shows that the old $p$-series is $H(Z^q)$ with $H'(0)=c$. In $f([p](f^{-1}(Z)))$, the terms involving the last available coefficient $b=b_{p^{i-j}-1}$ at order $p^i$ are
$$
 b\,c^{p^{i-j}}-c\,b^q .
$$
This is nonconstant, and the list of these new indices is disjoint from those used for the non-$p$-powers. Triangular substitution, in order of the new indices, thus gives algebraic independence for all remaining variables over $F$. Setting $x_j=c$ cannot kill a nonzero homogeneous polynomial in these generators and $x_j$, since each monomial in the other generators allows at most one exponent of $x_j$ in a given degree. This proves the claim. In characteristic zero use all the original Bézout generators before triangular substitution, since every middle-binomial gcd is invertible. The kernel there is zero, corresponding to $I_0$.

By freeness for the left leg, $K_*M=K_*\otimes_{L,\mathrm{left}} C$ as a module with the indicated right $L$-action. Indeed a basis of the free $M$-module calculation gives a wedge equivalence from copies of shifts of $M$ onto $M\wedge M$ and one may extend scalars. This uses only the left module structure of $K$. We take all subsequent cofibers on the $R_h$ side. No uniqueness of products on quotient models enters this calculation. The calculation just proved, applied in the ordinary fraction field of $K_*$, shows that all $s\in S_h$ act by nonzero polynomials on the right, and all $x_i$, $i<h$, act by zero. Thus $K_*R_h$ is nonzero after the localization. Pass to the quotients one at a time. Each remaining $x_i$, $i<h$, acts nilpotently on the current homotopy groups, initially with exponent one. This property survives a cofiber by the kernel–cokernel sequence, with at most twice the old exponent, since the other scalar actions commute. A nilpotent action cannot be invertible on a nonzero graded group. Consequently $K\wedge Q_h\ne0$, as desired. By (M4) this proves equality of the acyclics. For $h=0$, $Q_0$ has a nonzero rational unit and rational homotopy groups, so is equivalent for detection to $H\mathbb Q$ by rational stable homology. One can also apply the left-coordinate argument with ordinary rational homology and the additive law.

### M.5. Finite support and scalar annihilation

For finite spectra $V$, including retracts, we have proved enough to establish the useful criterion
$$
 K(h)_* V=0
 \quad\Longleftrightarrow\quad (R_h)_*V=0
 \quad\Longleftrightarrow\quad S_h^{-1}M_*V=0.
 \tag{M6}
$$
Indeed $(R_h)_*V$ is finitely generated over $\pi_*R_h$ by (M3) and the cell sequences. The same holds after successive module cofibers defining $Q_h$. If the last group is zero, multiplication by the last element was surjective, so the preceding group is zero by the finite local Nakayama lemma in each parity. Here one may multiply the scalar by the appropriate power of the periodic unit. Descend through the sequence and use M.4. The converse follows by exactness. This proves (M6) also on cohomology using the finite dual. A field detects a finite object precisely when it detects its dual. Indeed a dualizable object is a retract of its tensor product with its dual and itself, in either order. Criterion (M6) in particular shows the nesting of the finite acyclic ideals since $I_i\subset I_{i+1}$.

Here is a stronger fact used with compact probes. If $V$ has zero $K(i)$-homology for every $i<h$, then
$$
 I_h^N\text{ acts by null maps on }R_h\wedge V
 \quad\text{for some integer }N .
 \tag{M7}
$$
The maps in this assertion are maps of $R_h$-modules. We include a proof so that no classification of all comodule supports is required.

For any spectrum $V$ under consideration there is an identification of the two modules
$$
 C\otimes_{L,\mathrm{left}} M_*V
   \ \cong\ 
 C\otimes_{L,\mathrm{right}} M_*V .
 \tag{M8}
$$
Both compute $\pi_*(M\wedge M\wedge V)$, by the respective free splittings in (M5). The maps are $C$-linear, since they send a tensor to the product of its first entry with its second inserted on the chosen leg. Let $F$ be any field receiving coefficients from $L$ at height $j<h$, using characteristic zero for $j=0$. Extend the left-coefficient map to $C\to F(b_1,b_2,\ldots)$ by independent indeterminates. Then all homogeneous elements outside $I_j$ have nonzero right images by M.4. The right side of (M8) specializes to zero by (M6) at $j$, and hence $M_*V\otimes_L F=0$. A vector space embeds in its extension by the independent indeterminates. Here we forget the grading for this field specialization.

Let $N_V=(R_h)_*V$. If $N_V[1/x_i]\ne0$ for some $i<h$, this nonzero finitely generated module has a nonzero fiber at a field of the localized ring. For instance choose a nonzero element, put its proper annihilator in a maximal ideal and apply Nakayama after localizing there. This field has height at most $i$, since $x_i$ is a unit, and the fiber contradicts the preceding paragraph. The maximal ideal can be constructed in the countable presentation by enumerating elements, adjoining each in turn if the enlarged ideal remains proper. Membership of one in the starting ideal plus a finite list is an arithmetic test. The procedure uses a single arithmetic table for that test over all finite lists. Thus the argument entails no general prime existence principle. It follows that a power of each $x_i$ kills $N_V$, by a finite generating list. A common ideal power kills it.

Finally a composite of $d$ maps inducing zero on homotopy groups out of an object with $d$ successive free cell layers, or a retract thereof, is null. For a free sum the first map is null on the summands. For a longer filtration kill the bottom layer and factor through the quotient. The next map after this factor is again zero on homotopy, and induction applies. The object $R_h\wedge V$ has a finite such presentation, with the ordinary cells of $V$. Applying the argument to successive scalar actions, and writing a high monomial as a product of $d$ monomials in the annihilator power, proves (M7). This proof permits arbitrary suspensions of $V$ with the same $N$. Consequently in any unital $R_h$-module $B$, every $[V,B]_*$ is killed by that power. One can see this by free adjunction, or by inserting the unit and action to express scalar multiplication using the null on $R_h\wedge V$. The assertion remains true after passing to a monoidal local category. It is useful there even for a coefficient object described only by its values on compact probes. At $h=0$ the assertion for $I_0$ holds directly with exponent one.

### M.6. The finite checker and its totality

For $i=0$ use rational reduced cellular homology. For $i>0$ use $Q_i$. Its coefficient ring is $F[u^{\pm1}]$, $F=\mathbb F_p(\mathbf b)$ as in (M3). All its scalar and matrix operations are finite, since a rational function has finite polynomial support.

Use a separate generator of the relative cell quotient for each cell. For an inclusion $Y\subset Y'$ adding a $d$-simplex take the **stable boundary**
$$
 S^{d-1}\simeq\Sigma^{-1}(Y'/Y)\longrightarrow Y
$$
obtained by rotating the pointed cofiber sequence. This convention matters when the attaching sphere does not map any vertex to the basepoint. For example the boundary of an edge gives the difference of its two endpoint inclusions. The boundary for a new disjoint vertex is zero. One explicit calculation uses $Y'\cup_Y CY$, its projection to $Y'/Y$ and the collapse to $\Sigma Y$. The projection is a homotopy equivalence since this is an inclusion of subcomplexes. Compute its inverse with the two comparison homotopies by a finite simplicial search after subdivision, and then compose with the collapse. Use the corresponding cell orientation in the identification with the sphere.

For the searches use the functorial positive local **module** replacement over $R_i$ of each $Q_i\wedge Y$ and of the relative quotients. Even when a finite tensor of quotient modules has not itself been made fibrant, these replacements provide the positive levels for evaluating representatives. A representative in degree $k$ at $b>0$ has sphere dimension $k+2b$ there. Increase $b$ until that dimension is positive. The structure adjoints allow comparison at a common such level. Addition uses a sphere pinch. A scalar representative at another positive level acts by the module action at the union of the two ordered sets of slots. All degree shifts and suspension comparisons can thus be checked on finite labels. The unit used to start the sphere calculation comes from $R_i\to Q_i$ followed by the replacement. A scalar of the residue field can be lifted by lifting a numerator and denominator, the denominator being outside the homogeneous prime after restoring degrees. Two lifts give the same action because the unit followed by the product realizes the $R_i$-action and their difference is zero on that unit.

The following algorithm outputs the bit in M.1. Its complete finite computation trace with the indicated representatives is $w$.

1. Give the complex its canonical finite pointed cell filtration by ordered nondegenerate cells, using the basepoint as zero. Suppose a basis of the graded $Q_i$-homology of the old part is represented by actual sphere maps into its smash with $Q_i$. To evaluate the next attaching map on the sphere generator, enumerate the finite homogeneous linear combinations of this basis of the required degree and the stable homotopies to their representatives. Use $R_i$-action for scalar multiplication, with representatives of homogeneous fractions and their inverses. This is a search for positive witnesses with a unique coefficient vector.
2. Compute kernel and cokernel of this matrix over the graded field by parity and ordinary field elimination. The cell sequence describes the next group as an extension of the suspended kernel by the cokernel. Use the images of the old representatives for a cokernel basis. For each kernel basis element find a lift of its suspension by enumerating representatives and finite comparisons along the quotient to the relative sphere. The representative and comparison are included in the trace. Their existence follows by exactness. The two lists together form a basis, by the short exact sequence. Start with the empty list and set the final bit to one if either parity has a basis element.
3. All the searches in these rules are ordinary dovetailed enumerations. To fix the meaning of a representative, take the underlying ordinary local cellular calculation of the Smith–Toda proof for each countable spectrum used in (M2). A representative from a sphere of arbitrary degree is a finite map at one sufficiently high free level into its simplicial local model. A homotopy is another such finite map with prescribed endpoints. The classes in $L$ used in the programs are given uniformly by the formal-group operations on finite Thom representatives. More explicitly, through degree $m$ the coefficients of the law can be obtained by expanding the tensor-product Euler class over $\mathbb CP^m\times\mathbb CP^m$ in the line bases. Search for the finite maps and homotopies witnessing that finite expansion, using the projective and Thom comparisons. Their existence and uniqueness follow by the projective formula. The Bézout combinations and finite $p$-series computations then provide the required polynomial generators. One can choose inverse scalars in $R_i$ by the corresponding finite witness that their product is one, since localization makes multiplication invertible. Representatives in finite cofibers and the structural comparison maps are computed by the same free-cell and cylinder formulas.

The operations used by the checker have uniform algorithms. In particular $S_i$ is enumerated by polynomial arithmetic. Positive representatives of its elements are computed in the original $M$ before constructing $R_i$, and the module cones for $Q_i$ only require the corresponding positive representatives in $R_i$. Actual unital products on a field quotient need not be computed to evaluate an attaching class, since all graded field scalars lift to $R_i$.

Only the indicated finite maps, computations of label data, and paths are checked. If a test object has infinitely many cellular stages, a computation on a finite tuple of output labels uses only the finite tree of earlier boundary data of the free-cell construction. Full histories of all successful finite searches and coefficient checks can be required. Thus the one-step verifier is primitive recursive, and so is checking the supplied finite history with its result. Its correctness and totality follow by number induction over the finite cell list, with the fixed calculations of M.3–M.5. In particular the checker needs no oracle for failure of a stable nullhomotopy test. The existence of a basis is proved by the cell sequences, which is what makes the positive searches suffice.

The predicate that a finite list is a basis can be expressed by independence and spanning over finite representatives, finite scalar lists and witnessed paths in one fixed vocabulary. In the induction on the cell list, existence of such a basis follows from the preceding list and the exact sequence. The checker does not have to verify a universal independence or spanning condition as an extra step. It verifies the elimination, the old basis comparisons, the new lifts and their specified paths. Correctness of those operations proves the invariant for every accepted trace. The positive search for an attaching vector dovetails comparisons for all candidate vectors.

### M.7. The cyclic step by finite lens spaces

We use the Borel and Euler argument of [Balderrama and Kuhn, *An elementary proof of the chromatic Smith fixed point theorem*](https://arxiv.org/pdf/2303.02022). We give the coefficient argument with one finite lens space at a time. In particular the argument below does not require a completed coefficient ring or a cohomology theory on an infinite Borel construction.

Let $C$ have order $p^a$ and be cyclic, $a\ge1$. Let $X$ be a finite pointed $C$-complex with $F=X^C$ and $K(h)_*X=0$, where $h\ge1$. We prove $K(h-1)_*F=0$. Use $R=R_h$ and write $N=\widetilde R^*F$. By (M6) the reduced $R$-cohomology of $X$ is zero. For any $s\ge1$ let $P_s=S(\mathbb C^s)$ with the free scalar action, and set $L_s=P_s/C$. The spaces here have finite equivariant cell models, for instance by writing $P_s$ as a join of $s$ circles with polygonal actions. The free-cell filtration of $P_s$ shows that the reduced cohomology of $P_{s+}\wedge_C X$ is zero. The fixed part $P_{s+}\wedge_C F$ is $L_{s+}\wedge F$.

The projection to $\mathbb CP^{s-1}$ realizes $L_s$ as the circle bundle of the $p^a$-th tensor power of the tautological line, by sending $v$ to $v^{\otimes p^a}$. Use degree-zero coordinate $y=uz$ and, for the rest of this step, denote the normalized series $u[p](u^{-1}y)$ by $[p](y)$ and its iterates accordingly. On $L_s$ the pullback of the tautological line is associated to a faithful character of $C$. Thus
$$
 e=[p^{a-1}](y)
$$
on $L_s$ is the normalized Euler class of a character of order $p$. It is zero after pullback to $P_s/J$ for every proper subgroup $J<C$, since those subgroups lie in the kernel. The diagonal to the base gives all the Borel cohomology groups here a module action of $R^*(L_s)$. This includes relative groups and the action commutes with the exact sequences. Each proper orbit cell of $X$ relative to $F$ gives a suspended copy of $(P_s/J)_+$, on whose cohomology $e$ therefore acts by zero. By the cell sequences a power $e^D$ kills the relative cohomology, for any $D$ at least the number of these cells. Since the full Borel cohomology with reduced $X$ is zero, the same power kills $\widetilde R^*(L_{s+}\wedge F)$. Crucially, **the same $D$ works for every $s$**.

The finite circle bundle sequence smashed with $F$, the Thom class and the projective basis give an injection
$$
 N[y]/\big(y^s,[p^a](y)\big)N[y]
 \ \longrightarrow\ \widetilde R^*(L_{s+}\wedge F).
 \tag{M9}
$$
Here one uses the cokernel term in the sequence and the indicated pullback action of $y$. The projective basis with these coefficients follows also by finite induction on the cells of $F$ from the basis on the sphere. Consequently $e^D$ kills the left module in (M9).

Suppose $K(h-1)_*F\ne0$. By (M6) the further localization of $N$ at $I_{h-1}$ is nonzero. After reduction modulo $I_{h-1}$, the resulting localized module is still nonzero by Nakayama. In each parity before the further localization we are looking, after reduction, at a finitely generated module over
$$
 B=(\pi_0 R)/(t_0,\dots,t_{h-2}).
$$
For $h=1$ this is the ring $D_0$ of (M3) with parameter $p$. For $h>1$ it is $\mathbb F_p(\mathbf b)[t_{h-1}]_{(t_{h-1})}$ by (M3). In either case it is a discrete valuation ring with parameter $t=t_{h-1}$, and the further localization after reduction is its fraction field. Some parity therefore has a free summand over $B$. This last assertion is just elimination over a valuation ring, using an entry of minimum valuation as pivot in the finite presentation. Reduce (M9)'s annihilation assertion modulo $I_{h-1}$ and project to this free summand. We get
$$
 e^D\in\big([p^a](y),y^s\big)\qquad\text{over } B
 \tag{M10}
$$
for every $s$. Only the annihilation of the source of (M9) is reduced here. There is no need for injectivity to survive reduction. Indeed $x_{h-1}$ belongs to $S_{h-1}$, so the indicated localization inverts $t$ itself. For the projection use right exactness on the presentation by multiplication by $[p^a](y)$ on $N[y]/y^s$. Reduce and project to the same summand in every copy of $N$.

To contradict (M10), put $q=p^{h-1}$, $P=p^h$ and increase $D$ if necessary to have $D\ge q$. Modulo $I_{h-1}$ we have
$$
 [p](z)=z^q\big(t A(z)+z^{P-q}U(z)\big),
 \qquad A(0)=1,\quad U(0)\in B^\times,
$$
by the leading coefficients modulo $I_{h-1}$ and $I_h$. Thus $[p^a](y)=e^q g$ with $g=tA(e)+e^{P-q}U(e)$. In the domain $B$ the initial order of $e$ is $q^{a-1}$, including the case $q=1$. Since initial orders of nonzero series add, cancelling the common $e^q$ in (M10) yields
$$
 e^{D-q}\in(g,y^{s-q^a}) .
$$
For this cancellation it suffices that the leading coefficient of $e^q$ in the domain $B$ be nonzero. If $e^q H=0\bmod y^s$, a first nonzero coefficient of $H$ in an index less than $s-q^a$ would give a nonzero coefficient of the product below $s$. Take
$$
 b=(D-q)P^{a-1}+1,\qquad s=q^a+b .
$$
In the local ring $B[y]/(y^b,g)$, every $y^r$ with $0\le r<b$ is nonzero. Indeed if $y^r=gH\bmod y^b$, comparison of coefficients successively below $r$ forces all those coefficients of $H$ to vanish because $g(0)=t\ne0$. At $r$ we get $1=tH_r$, impossible.

Write $z_i=[p^i](y)$, $z_0=y$, $z_{a-1}=e$. For $0\le i<a-1$ we have $e=z_i w_i$ with $w_i$ in the maximal ideal of this local ring. This follows by iteration since $[p](Z)/Z$ has nonunit constant term and all $z_i$ are multiples of $y$. The relation $g=0$ then gives
$$
 t=-e^{P-q}U(e)/A(e)=z_i^{P-q}\beta_i
$$
with $\beta_i$ in the maximal ideal. Substitution in the series for $[p]$ shows
$$
 z_{i+1}=z_i^P\big(\beta_i A(z_i)+U(z_i)\big)
$$
with the parenthesis a unit. It follows by finite induction that $e$ is $y^{P^{a-1}}$ times a unit, including $a=1$. Hence $e^{D-q}$ is $y^{b-1}$ times a unit and is nonzero. This is the contradiction. Each invocation of a series here uses only a finite polynomial truncation, with the initial coefficient computations made before reduction modulo the power of $y$. In particular for $D=q$ one has $b=1$ and the surviving class is the unit of the residue field. For $h=1$ the initial order was computed over the characteristic-zero valuation ring before the passage to the local quotient.

This proves the cyclic step. On a minimizing chain $H=H_0\trianglelefteq H_1\trianglelefteq\cdots\trianglelefteq H_d=G$ apply it to $Z^{H_i}$ for the action of $H_{i+1}/H_i$ at height $n+d-i$. The resulting vanishing on $Z^G$ at height $n$ proves the universal exclusion in M.1. All the inductions here are finite number inductions with a fixed arithmetic vocabulary of codes, operations on those codes and finite witnesses.

## L. Finite lens witnesses

This calculation works at every prime, including 2. It gives two witnesses used below. Write $K(0)=H\mathbb Q$. For $l\ge0$ they are as follows.

* For $G=C_p$ there is a finite based $G$-complex $Z$ and a $p$-local permutation idempotent $u$ on its suspension spectrum. Its image on underlying $K(l)$ is zero and its image on $K(l)$ of the fixed complex is nonzero.
* For $G=(C_p)^a$ with $a>l$, there is such a pair with underlying $K(l)$ zero on the summand and rational homology of the fixed summand nonzero.

Here $Z=(Y_+)^{\wedge m}$, with the same $G$ acting on all factors, and $u\in\mathbb Z_{(p)}[\Sigma_m]$ uses only permutations of the factors. Thus on full geometric fixed points it is exactly the same expression on $((Y^G)_+)^{\wedge m}$. This is a version of [Kuhn–Lloyd, *Chromatic fixed point theory*, §§6–7](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-kuhn-lloyd-FINAL.pdf). Using four preliminary smash factors makes the required estimate on tableaux particularly simple.

We will also get the following stronger form for spaces. If $I\le L$ surjects onto $(C_p)^a$ with $a>l$, there is a finite based $L$-complex $X$ with $\widetilde K(l)^*(X)=0$ and $\widetilde H^*(X^L;\mathbb Q)\ne0$. For $L=C_p$ there is such a complex with nonzero $\widetilde K(l)^*(X^L)$ in place of nonzero rational cohomology.

### L.1. Lens spaces and tensor powers

For the arithmetic argument one can use the graded fields $Q_i$ from (M2) at all positive heights in this chapter. The mechanism below tests only the vanishing of a finite summand or of a finite mapping cone. Thus M.4 identifies its conclusions with the assertions for $K(i)$. We keep the notation $K(i)$ for the chosen field test.

Let $L(b)=S(\mathbb C^b)/\mu_p$ for the scalar action. This is the circle bundle of the $p$th tensor power of the tautological line over $\mathbb{CP}^{b-1}$. For $i\ge 0$ the even and odd ranks of the unreduced $K(i)$-cohomology are both $\min(b,p^i)$. Indeed the projective space calculation is $K(i)^*[x]/(x^b)$ by the complex orientation and the finite cell filtration. The Gysin sequence identifies the ranks with the cokernel and the kernel of multiplication by $[p](x)$. Its initial power is $x^{p^i}$ times a unit, also for $i=0$ where the leading coefficient is $p$. Only the finite truncation modulo $x^b$ is used. Graded field duality on finite complexes gives the same homology ranks.

For $G=(C_p)^a$ use $b=p^a d$ and take the direct sum of $d$ copies of every complex character of $G$ as the representation on $\mathbb C^b$. The resulting space $Y=L(b)$ has $G$-fixed set the disjoint union of $p^a$ copies of $L(d)$. A fixed scalar orbit must be in a common character space, and every point in such a space has fixed orbit. Finite equivariant cellular models are given by joining $b$ polygonal circles with rotations by $p$th roots of unity, taking a face subdivision and the scalar quotient. Further equivariant subdivision, or the finite simplicial set of orbits, gives the indicated models for fixed points. In particular a simplex stabilized after quotient has a lift stabilized up to a scalar rotation, and the face ordering prevents inversions.

In the cyclic case use $a=1$, $d=p^l$, and test the fixed set at $i=l$. In the second case use $d=1$ and test at $i=0$. In both cases the underlying total rank at height $l$ is $2p^l$, and the fixed total rank at its test height is at least $p(2p^l)$. Both ranks are divided equally between parities. For $W=(Y_+)^{\wedge4}$ put $R=(2p^l)^4$. Its underlying rank is $R$ and the even rank of its fixed set is at least $p^4R/2$.

We use the homological permutation calculation of M.3 with the product filtration on these smash powers. In particular the associated graded carries the signed tensor permutation representation even at $p=2$. An idempotent acts by zero on the original finite filtration if and only if it acts by zero on the associated graded. Graded field duality gives the corresponding cohomological test.

### L.2. The idempotent and its denominator

Put $r=2R+1$ and $\lambda_i=(p-1)(r+1-i)$ for $1\le i\le r$. Write $s=\sum_i\lambda_i$. Number the boxes of this Young diagram in row order. In $\mathbb Z[\Sigma_s]$ put $A=\sum_{\sigma\in R_0}\sigma$ for its row group and $B=\sum_{\tau\in C_0}\operatorname{sgn}(\tau)\tau$ for its column group. Then $(AB)^2=c\,AB$ for a positive integer $c$ prime to $p$.

Here is a finite verification. The subspace of the rational group algebra invariant on the left by $R_0$ and alternating on the right by $C_0$ is one-dimensional. A double coset can contribute only if no row meets a transported column twice, by the sign of a transposition. In such an incidence matrix the first row must meet every column, and after deleting that row the same rule determines each subsequent row. This is the original incidence matrix, which determines the double coset by matching the entries within rows and columns. Thus $AB$, whose identity coefficient is one, spans. This proves the proportionality and integrality. Right multiplication by $AB$ has trace $s!$ in the regular representation, so $c\ne0$ and $c=s!/\operatorname{rank}(AB)$.

For the rank one may transpose to $BA$. The left ideal spanned by its translates lies in the space of row tabloids (lists of row sets), realized by the translates of $A$. The translates of $BA$ are the alternating column sums of these tabloids, one for each numbering. The sums for tableaux increasing along rows and columns form a basis. For independence, the original tabloid of an increasing tableau is the least one in its column sum in lexicographic order of successively sorted rows. Indeed, the first changed row can only replace some of its entries by larger ones from below. These least terms are distinct. For spanning, sort the columns using the alternating sign. If an entry in row $u$, column $i$ exceeds its right neighbor, take the tail from row $u$ downwards of column $i$ and the head through row $u$ of column $i+1$. Alternation on their union kills the column sum, since these labels occupy at most the height of column $i$ rows in every term and there is one more label than this height. The subgroup of permutations separately within the two parts acts on the sum by the sign. Expanding full alternation by left cosets of this subgroup gives the signed coset sum multiplied by the product of the two factorials, which we may divide out over $\mathbb Q$. The identity term is thus a combination of the terms exchanging nonempty subsets between the parts. All entries of the head are smaller than all entries of the tail. After sorting columns each resulting column word is strictly earlier. This is a finite induction.

Count the increasing tableaux by adding one box at a time. The associated paths start at $(r-1,r-2,\ldots,0)$ and end at $h_i=\lambda_i+r-i$, adding a coordinate unit at each step and remaining strictly decreasing. In the alternating sum over permutations of the starting vector, reflect the initial segment through the first equality of coordinates, canceling all paths with collisions. The first colliding pair is unique since just one coordinate has increased. Thus the number is
$$
 s!\det\left(\frac1{(\lambda_i-i+j)!}\right)_{1\le i,j\le r}
   =s!\frac{\prod_{i<j}(h_i-h_j)}{\prod_i h_i!},
$$
where negative factorial reciprocals mean zero. The second equality follows by multiplying rows by $h_i!$ and using the monic falling-factorial Vandermonde determinant. Now $h_i=p(r+1-i)-1$, so $v_p(h_i!)=r-i+v_p((r-i)!)$. The sum of these valuations is exactly $\sum_{i<j}v_p(p(j-i))$. This proves $v_p(c)=0$. All divisions in the rank computation were rational. The resulting idempotent $u=c^{-1}AB$ is $p$-local.

### L.3. Applying the idempotent

Apply $u$ to $W^{\wedge s}$, so the permutations belong to $\Sigma_{4s}$ by block permutation. For a tensor on the underlying associated graded, write $e,o$ for the numbers of even and odd basis elements. A column alternation kills any repetition of an even symbol in one column. In every surviving term after column permutations, row symmetrization kills any repetition of an odd symbol in a row. The two equal odd letters cross the intervening letters twice, so only their mutual crossing contributes a minus sign. Both cancellations are pairings of terms, valid also in characteristic two. The required number of entries for a surviving term would therefore satisfy
$$
 s\le (p-1)r e + r o\le(p-1)r R ,
$$
whereas $s=(p-1)r(r+1)/2$ is larger. Hence the underlying image is zero.

On the fixed associated graded there are at least $p^4R/2\ge8R>r$ even basis elements. Fill each row constantly with a different even basis element. Over $\mathbb Q$ the coefficient of the same tensor after $AB$ is $|R_0|$, since a nontrivial column permutation cannot be undone by a row permutation. To transfer nonvanishing to characteristic $p$, use the whole matrix of $u$ on the signed tensor basis with the given parity pattern over $\mathbb Z_{(p)}$. It is idempotent and nonzero over $\mathbb Q$. If all its entries were divisible by $p$, its powers would make every entry divisible by arbitrarily high powers of $p$. This is impossible. Thus we need no assertion about survival of the particular coefficient $|R_0|/c$. The reduction of the idempotent is therefore nonzero over the graded field as well. The same conclusions hold for $BA$ by transposing signed permutation matrices, so either convention for cohomological actions works. This proves both assertions by finite computations uniform in $p,l,a$.

### L.4. Passing from a section to a finite complex

Suppose $I\le L$ and $I\twoheadrightarrow G=(C_p)^a$ with $a>l$, and inflate the action on $Z$ to $I$. For the cyclic assertion use $I=L=G=C_p$ and the cyclic choice of $Z$. Write $v=cu=AB$. Realize $v$ by an actual $I$-map of $\Sigma Z$, using the pinch to a wedge of suspensions, the indicated permutations, reversal of the suspension coordinate for negative terms, and the fold. On $I$-fixed points this realizes the very same integral sum for $Z^G$.

Form the based $L$-space and its $L$-map
$$
   Y'=\bigwedge_{L/I}\Sigma Z,\qquad w=\bigwedge_{L/I}v .
$$
With representatives $g_t$ for the cosets, $g_I=1$, the transport by $\gamma\in L$ sends the $t$ factor to the $\gamma t$ factor by $g_{\gamma t}^{-1}\gamma g_t$. A fixed nonbasepoint is determined by its identity coordinate in $(\Sigma Z)^I$, and every such coordinate gives a fixed point. Thus $(Y')^L=(\Sigma Z)^I$ under this identification, and $w^L=v^I$. The diagonal into the smash gives a continuous bijection from the compact fixed space to a Hausdorff space, including at the basepoint. This is a finite construction with ordinary spaces. In particular it uses no norm functor on stable maps.

On one more trivial suspension realize $c\,\mathrm{id}-\Sigma w$ by pinch and fold, and take its based mapping cone $X$. These are finite equivariant constructions, using common subdivisions of the finite products and wedges and piecewise linear pinch maps. In a mapping cone the fixed points are the mapping cone of the fixed map, directly from the cylinder description. Underlying $K(l)$ sends $w$ to zero by the ordered external product isomorphism, since it sends $v$ to zero. Even vanishing on the associated graded suffices, since a nilpotent endomorphism subtracted from $c$ is invertible here. Thus $\widetilde K(l)^*(X)=0$. On fixed points the map on the test cohomology is $c(1-u)$ after suspension, with nonzero kernel by the preceding calculation. The cohomology exact sequence of the cone gives the required nonvanishing.
