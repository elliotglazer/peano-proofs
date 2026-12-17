# CP-N1. Unrestricted readings and a second auxiliary letter

17 December 2026. Edited mathematical extract of development work, before and during [the first extract](../drafts/01/extract.tex) and [the first reduction](../drafts/01/reduce.tex). This note records failed paths and transitions. The manuscripts carry the assertions used.

## Why a ray on one active section is insufficient

At a word with active list $O$ of $\beta$ sites the observable has coefficient table $c$ on $H^O$. In the proper direct summand case $H=D\perp E$ the fourth Weyl sum on $D$ gives a large projection on a pure ray. A projection selected at one prescribed active word can be very large there. It need not have the right law under prescriptions of the *other* singleton letters. Recording only a pair of outputs on $E$ can also cost $|E|^2$ instead of $|E|$ in an edge-order argument. Neither argument gives the required induction.

The useful direction is to retain the whole state before taking the small charts. In a large chart choose the maximizing ray once per active orbit, with all older entries and all relevant exterior edges fixed. Its transport in the edge variables is exact, since multiplication by a quadratic phase and Fourier transformation preserve pure rays. A projection at one fixed edge word is the conjugate of that at every other word under this transport. A ray here is a phase on an affine support, with biadditive polar after translating to the origin. Removing the phase exhibits the projection as a conditional average on a subset and zero extension. Its norm is at most one in every $L^p$.

A useful monotonicity check first fixes the entire edge word. On deleting sites the restricted optimum at the old size becomes a candidate product with a pure first factor or zero. Its gain in squared error under the new target dominates nothing pointwise. The required inequality goes the other way. Optimal energy at the new size is at least this candidate gain, since the new fit is an orthogonal projection. Averaging the gain over omitted coordinates gives the previous energy. Taking expectations over charts proves monotonicity and turns a subsequence of high-overlap sizes into a lower bound on all the random active sizes.

The probability of a fixed letter list can be very small. Use many disjoint copies of its exact prescription indicator. All have the same pairing with any bounded test of the reading by permutation symmetry, and their raw inputs are independent. Consequently the change in expectation tends to zero as chart size grows at each *fixed* list length. Taking this limit before any higher-dimensional applications avoids uniformity in the length. An equivariant finite tie law and exact consistency of the older restricted charts suffice.

The proper-summand case is also accessible through the random-edge concentration calculation in the companion proof `en:proper`. The extraction here is most useful for $D=H$, when reducing the order by dropping that entire ray has no immediate justification.

## Descending to prime exponent

For a pure coefficient table on $a_*+S$ with polar $b$, the Fourier sum after the fair coded-edge word $C$ has support of inverse fraction $|\operatorname{rad}(b+B_C)|$. Averaging its squared modulus over letters in $A$ leaves the same formula with this radical intersected with $(A^\perp)^n$. One would like to force this averaged square to be nonconstant. Nonzero subgroup $tH$ supplies a new nondegenerate form by
\[
                 B_t(tx,ty)=tB(x,y).
\]
The coefficient subgroup and polar on $tS$ descend the same way. Its radical is exactly the original radical intersected with $tS$. The random-edge moment lower bound on this new problem applies since the projection estimates give frequent generation and uniform integrability for the new moments. Thus $A=H[t]$ cannot be nonisotropic by partial flatness. Applying this with $t=e/p$ for exponent $e$ and prime $p\mid e$ eliminates all exponents except $p$ and $p^2$, and in the latter forces $H[p]=pH$. This argument uses the full character extension for finite groups. Multiplication by $t$ need not split.

One contemplated route for $p^2$ was to regard the limiting partial square as a lower response and attach pin labels, leading to a bounded sum of transported pure waves indexed by isometries. Even if the list has fixed length, cancellations can make individual contractions small. For finite stabilizer lists there is a possible gap argument using the fact that squared pairings of rays are zero or the ratio of an intersection size to the stabilizer size. Along a sequence, clusters with nonvanishing pairwise chains have common bounded-index intersections and hence small quotient tables. The cross-cluster terms vanish. This might control the nonzero Gram spectrum, but still requires an attainment argument at every singleton setting. No Gram gap is assumed in this work.

A direct calculation avoids the entire extra comparison. Take $A=H[p]=pH$ and $Q=H/A=\widehat A$. In label fiber $r$ the squared partial transform $f_r(z)$ equals one height $\delta$ on an affine subspace in $(r,z)$. The height is $R|K_0|/|pS|$ with $K=S\cap A^n$ and $K_0=\operatorname{rad}(b|K)$. Since $pS\subseteq K_0$, $\delta\ge R$. Add one letter $u\in A$ and form
\[
            \delta^{-1/2}\sum_r f_r(y+Cr)\,\mathrm e(r(u))
\]
only where $R\ge\kappa/2$, using zero elsewhere. Averaging its squared modulus in $u$ gives the partial square on that event. The bound by $\sqrt{2/\kappa}$ times the partial square is uniform in the active list. The single new observable is a pure wave over $Q\oplus A$. This operation keeps $d$ unchanged. The proof uses an affine section inside the vector-space support of $f$ only. Arbitrary auxiliary letters that map onto the intended group need not have an additive section. A general isotropic subgroup without the inclusion $pS\subseteq K_0$ would not give this height bound.

## Centering

A pure wave can have nonzero mean before imposing extremality. The full letter average of the wave and of its square modulus become constants in the raw limit by off-mark independence. Apply the coarse-label contradiction to the centered difference. If the original mean were nonzero the surviving label at zero would force every other label to vanish with high probability, by equal amplitude on each affine support. The limiting variance would vanish. Therefore centering of the original nonconstant pure wave follows from the earlier coarse-label result. The mean is used only in estimates.

