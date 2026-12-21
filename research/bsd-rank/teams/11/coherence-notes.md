# Research notes on the common arithmetic diagram

Proof (`teams/11/coherence.tex`) · Author review (`teams/11/coherence-review.md`) · Exact checks (`teams/11/coherence-check.py`)

## What has to fit together

At the input there are two scales. The residue tape has modulus of logarithmic size \(nw+o(n)\) and multiplicity \(M_n\). The graph experiment has a larger scale \(L=tU\) with the \(t\) limit taken at fixed tape parameters. Identifying \(L\) with \(n\) would destroy the inner growth condition on the comparison matrices. A useful closed constraint on numerical observations is the closure of all the finite tables at a *common* admissible scale, imposed beyond every threshold. The same vector contains ranks, support bits, elementary-divisor lengths, scalar coefficients and any actual matrix observations used later. An omitted common-scale condition could let different primes use incompatible graph families.

A second lift must move the arrays to later dyadic levels. The observations at level \(r\) have to be movable together. An irregular matrix family need not have the same rank at a shifted value. I used an auxiliary integer \(B\) approximating \(L\) and allowed all arguments \(2^{j/2}B\) in the closed numerical constraint. Restrictions of the shifted list still satisfy this constraint. The ability to reconstruct a finite table to every accuracy by strict search avoids an assertion that an arbitrary limit matrix has a pre-existing name.

The two ranks seen at the lifting step differ. The predicate in a group label is an indicator for the emitter lattice, with rank given by the longitudinal coordinate in dual order. Its image in the ambient system has a centered normal score of the same variance. An ambient integral graph is an actual bounded indicator. It would be incorrect to transfer every emitter meet by treating the Gaussian image as an array indicator. The basic predicate comparisons are zero displacement of an action on a product. After the lift these give the predicates again by sorting and grading on the state spaces.


## A width argument that remains uniform as fields grow

Suppose \(F/F_0\) is a Galois tower step and \(r=[F:F_0]\). Keeping each upper color separately gives the cost \(r\omega(w+tR_F/2+\cdots)\) for the extensions of one lower color. Dividing by \(r\) leaves the wrong root discriminant. The discriminant subtraction in **b19r:refund** repairs this at large width. Its proof takes width above the thickness threshold at every discriminant prime of \(F\). If \(F\) changes, that threshold need not be bounded.

The local identity enabling descent is that the product of the \(r\) upper branch ideals is the extension of the single lower branch ideal. Reducing the matrix of relative embeddings modulo a ramified prime and assuming it invertible would be false. Instead apply the adjugate at precision \(k+c\), where \(c\) exceeds the valuation of its determinant. This shows the product is a multiple of the lower generator at precision \(k\). The full products of the upper and lower generators are associates of the same scalar generator. Reduce their equality at a horizontal depth strictly larger than the generator valuation, modulo the vertical radicals. Every cofactor must then be a unit. The comparison can be made before taking powers of the branch ideal. The arithmetic lifting of the Eisenstein calculation into the Witt rectangles is **b19r:witt**.

Carrying a relative basis through a residue label is possible even when the integral index is not a unit at the prime. Coordinate floors of the rational inverse suffice. A possible error is large in the coordinate norm, but the number of different errors is bounded per copy at fixed field and basis. The graph calculus only uses the logarithmic rate of the range. Both inverse compositions are identities there. A direction can therefore be restricted to the lower coefficient label without inverting a ramified matrix inside a finite valuation ring.


The grouped predicate, pulled back by a relative basis, is invariant under every sign change and permutation by **b19r:pinbound** at the places over 2. We use only two exact predicates of finite height. Multiplication by 2 acts bijectively on the ambient tape and hence on every predicate by equality of ranks. Thus \((1-S_i)/2\), where \(S_i\) changes sign on just coordinate \(i\), preserves the predicate. This forces the decomposition into a sum of identical lower predicates.

At a small width \(w>t\log 2\) generic rank still follows without an unramified prime below the threshold. At any duration the image in the product station lies in the kernel of the map to the separate colors. This bounds its length independently of duration by the sum of contacts. Cutting a duration \(kD\) into \(k\) pieces gives an image length at least \(k\) times that at \(D\). Hence the image vanishes. This argument only uses the individual containments. At 2 surjectivity now gives the required rank even in the ramified case.

The remaining price argument needs the same state system for several widths. Take a temporary \(W\) beyond all the discriminant thresholds of \(F\) and \(t\log3\). Refund and descend there. Reduce the lower predicate to the given width by a power of 3, saving \(\omega(W-w)\). This auxiliary cut is exact over 2. It agrees with the small-width cut by the pinning estimate. Thus the price learned from the auxiliary cut holds for the original cut, with its already proved containment at 3 as well. This is **b11c:low**.

Charge each rational prime once. At a field component use the conditional measure on its prolongations. In a tensor comparison choose a prolongation once for the whole test. For reference weights, the product of the choice probabilities over distinct components rewrites a sum of disjointly weighted charges as an average of charges of assembled references on one prime. This operation changes neither the norm penalty nor the generic references.


## Why the jet comparisons apply to these particular cuts

The integer coefficient maps have size \(\exp(ns+o(n))\) and move from width \(w\) to \(w+s\). Since the number of coordinates is polynomial at fixed \(g,R\), the discarded multipliers have only \(\exp(o(n))\) choices per coordinate. The small-carry graph result thus identifies both the coefficient maps and their actions on the digit diagrams.

For a pair of points per axis a basis adapted to the two chains exists by lifting successive intersections. Its entries may be very expensive. Use this basis solely for computing ranks. A price test uses the adapted basis at the individual point, and the tensor product of those bases adds the row bounds. The grouping by last age gives an integral map from smaller source slots of the exact number of rows needed. Each step down set pays the same scalar shift once per surviving row. This supplies the old simplex estimate used in the rank matching comparison.

At a good prime choose a basis locally adapted there for recognizing the reduction. It gives the identical generic cut because all proper prefixes have the same spans. A larger temporary width identifies the local maps in the slots. An invertible radix at a different prime transports the calculation back. The evaluation of an old slot on the receiving tape at the original width may have a local kernel. Its length is bounded uniformly in the duration by the old slot price divided by the place weight. This is enough for the comparison of the old and new lifted flags. It is not an assertion that a generic image specializes exactly at a nonzero-cost map.

The comparison of the digit flag with one period is exact. A two-prime splitting makes a radix kernel a direct factor. The period supplies local independence, and the depth bound gives the containment across levels \(s>t\) through time \(W e^x(s-t)\). On a fine time grid the join of the two specialized flags can have at most the length of either one. Passing to the Gaussian lift preserves this equality.


## Recovering a saturated reduction from local equations

A tempting shortcut is to evaluate the same matrix modulo the requested precision and identify its kernel with the reduction of the generic kernel. Even one scalar \(p^k\) at modulus \(p^k\) disproves that rule. On a common interval let \(N_t=\ker P[t]\), let \(X=\ker P\) generically and let \(Y=\pi X\). Then \(N_t\) contains \(X[t]\) with excess at most \(c(\Gamma_P)/n_v\). Also \(\pi X[t]\) lies in \(Y[t]\) with deficit at most \(c(X)/n_v\). The second comparison is the intersection excess of \(X\) with the discarded coordinate axis.

The first inequality improves by projecting from a long duration \(JLh\) to its last quotient of duration \(Lh\). All \(J\) consecutive grades of the original kernel have length at least that of this projection. For the second inequality the order is opposite. Project \(X[Lh]\) to the requested coordinates and intersect that image with the initial interval of duration \(h\). This first grade is the largest of the \(L\) grades since the images project onto their shorter suffix images. Thus the errors are bounded by \(c(\Gamma_P)/(n_vJ)\) and \(c(X)/(n_vL)\), respectively.

This improves on a raw comparison of ranks by a global cost independent of duration. It can also be used for many projected cuts simultaneously. Put every final variable in the same interval position, specifically the prefix of the last quotient. The lift of its membership test to the large interval is
\[
      (\pi N_{JLh}+A[JLh-Lh])\cap A[JLh-Lh+h].
\]
Use powers of one scalar for the prefix tests. Then ordinary Smith lengths of a single block presentation compute any projected output by subtracting the free witnesses and lift kernels. Reduction of the generic whole solution is now compared with actual saturated finite arithmetic reduction by the same two estimates. The argument is internal to the arithmetic system. It needs no classification of all generalized coordinate endomorphisms.


## Distributive conditions and polynomial comparisons

A spectator may carry two neutral flags with no chosen simultaneous complement. In a distributive chart, filter the spectator by the sums of its join-irreducibles. For antitone coordinate subspaces \(S_i\), the new layer of \(\sum_i S_i\otimes T_i\) lies between \(S_i\otimes(T_i/T_i^-)\) and \(S_i\otimes(V_i/V_{i-1})\) by integral generic isomorphisms. This bounds the degree error by the sum of the spectator modularity defects times the corresponding coordinate ranks. On clear flags the defects vanish. Tensoring a local calculation by any one bundle is exact, and tensoring an exact sequence of bundles by a local quotient is exact by the presentation of the quotient. Consequently the local chart is also computed componentwise. A pair of flags can be used per comparison even if the union of the masks in several different comparisons is not distributive.

The restricted comparison with polynomial sections uses only integral sums of fixed nonnegative rational prime-power monomials with subexponential coefficient size. Select \(d=a!\mid K\) tending to infinity slowly and use degrees \(d\lfloor d\log p\rfloor\) at scale \(d^2\). The degree upper bound follows directly from the largest exponential and from counting sections. For one prime the block coefficient matrix at a smaller step of \(p\) gives the lower bound on Smith length. Independent columns with a bounded digit alphabet yield distinct outputs because the column sums are too small to permit a carry. For many primes the argument instead uses the additional hypotheses in **b12:manysmith**.

Two issues do not disappear in this comparison. Arbitrary old positive-height arithmetic scalars cannot simply be treated as neutral coefficient constants. The finite obstruction in **b09:polyfailure** rules out the unrestricted growing rational scalar family for this polynomial model. Also, the two systems have their own tilted tensor laws. Comparing ranks and local lengths on the shared numerical tests does not identify the degree supremum over every competitor in both systems.

## Uniformity of the charge across prime and field choices

The auxiliary width for a finite set \(S\) of primes can be \(W=u\log 2+t\sum_{p\in S}\log p\), from the modulus \(N'_n=2^{un}\prod_{p\in S}p^{\lceil nt\rceil}\). There is no reason for a prescribed modulus \(N_n\) to divide this product. Fix the last, unretained prime \(p_*\), and use the largest \(d=p_*^e\) with \(d N_n\le N'_n\). Multiplication of centered representatives by \(d\) stays in the wide interval. Its discrepancy from addition is a per-coordinate three-valued carry before reducing in the new interval. At every retained prime \(d\) is a unit. The residual after paying the width difference at \(p_*\) is controlled by
\[
          1\le N'_n/(dN_n)<p_* .
\]
This contributes at most \(\rho\omega\log p_*/n\) to the height. All limits here fix the prime segment before \(n\).

The more delicate issue is the survival of the constant multiplying \(t\log(2/\lambda)\). A convergence claim uniform in all number fields would not follow from the given angular estimates. In **b01:thin** the sector error after a field is chosen is bounded by a fixed field term plus a logarithm of \(n\), times a quantity of order \(n\). Dividing by \(n^2\) removes both. The coefficient left over comes from the absolute estimate **b10:osharp**. In **b01:gfull** the packet budget and ordinary calibration are made for the entire comparison, including the split testing a potential support violation. This is needed at each top field separately. The mark tree then retains only the lower-field charge, the exact cut tests and the numerical observations with their original bounds. The heights in different ordinary top-field systems never have to agree point by point.
