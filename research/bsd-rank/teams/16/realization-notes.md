# Working notes on the common arithmetic diagram

These notes concern `teams/16/realization.tex`. The earlier `teams/16/proof.tex` uses a common section diagram as input. The new calculation separates the part that can already be built from integer lattices from a specific obstacle to building all the section arrows that way.

## Why the restrictions have two different normalizations

At an ordinary frequency \(s\), a slot of order \(a\) in a small log interval of mass \(\gamma\) has length \(a\gamma/n\). Its horizontal length is \(a\gamma/(ns)\). The local station of index \(m\) ought to be free of rank \(am\) over the coefficient ring before digit truncation. To make this useful globally the total number of power positions must therefore be \(B/s\), for a common multiplier \(B\). The bar by \(X^H\) should forget this number. It has length \(aH\), whereas the lens by \(p^e\) has length \(ame\). This difference suggests the following two operations.

* Use the \(1/s\) weighting for the log covolume and the ordinary rank of the integer lattice. Scale log covolume by another factor \(1/n\), since a vertical matrix has cost \(\log\|M\|/n\).
* Compute the rank in the cold object by taking one copy of its coefficient subspace, before inserting the \(B/s\) copies. Require every cut to be repeated on the inserted coordinates. A local block of \(m\) copies can then be treated as the powers of one auxiliary variable.

A first model used a distinct polynomial \(p-X^m\) at each prime, then attempted to prescribe subspaces by lifting all local bases simultaneously. That charges a height involving \(\sum e_p\log p\) even for nominally identical flags. An improvement is to use the same global nilpotent \(U\) and let the polynomial variable act differently at each prime. On \(m\) copies, shift forward with wrap \(p-U\). Now \(X^m=p-U\) exactly. Any rational \(U\)-invariant cut repeated \(m\) times is stable under this particular \(X\). It is carried onto itself over the field since \(p-U\) is invertible there. Saturating the integral lattice before applying \(X^H\) gives the full bar length on this cut. It is unnecessary to ask for \(X_p\) and \(X_{p'}\) to commute in characteristic zero. They belong to different tests.

The price of the argument is genuine. General subspaces of the extra power coordinates do not enjoy these length identities. For example a subspace in positions \(0\) through \(m-2\) does not usually meet the image of \(X\) in its own image under \(X\). Also the normalization of global rank depends on frequency. This makes it straightforward to impose radial splitting, and leaves a problem for maps between an undivided space of sections and several slots.

## Matching the frequency coordinate

Exact representations of all shifts on a bounded finite set encounter the incommensurability of different primes. One preliminary solution was to take a finite box of exponent vectors \(z_p\), use the translates \(\prod p^{z_p}\) of a common logarithmic net, and abandon the outer faces under the shifts. The boundary ratio for a step \(i\) in one direction is at most \(i/(2R+1)\) on the box of radius \(R\). The number of translated nets is exponential in the number of primes.

The simpler alternative used in the article permits a different grouping of the same copies at each prime. Write \(q=1+1/Q\) and \(d_p=\lceil\log_q p\rceil\). The global grid is \(q^k\), with \(k=j d_p+r\). In the test at \(p\) give this atom the frequency \(p^j q^r\). The ratio of the two readings has absolute log at most \(|j|\log q\). To keep one global lattice, use \(C_{p,j}=D_0(p/q^{d_p})^j\) identical blocks at the indicated shift. The block size \(B_0/(p^j q^r)\) now varies by the correct prime power exactly, and the product of sizes is independent of \(p\). Clearing the finitely many denominators does not affect the normalized heights or lengths. In particular, each additional power used just for clearing a denominator contributes the same factor to the normalizing denominator.

The blocks at large \(j\) are an initial segment of the blocks at smaller \(j\). For several shifts from one index at the same prime their common portion has the size of the highest requested shift, provided all intermediate indices are retained. The loss for an arbitrary list is bounded by the sum of the individual losses. This count is needed in comparisons involving several shifted or marked flags. Forming a fresh net after the shift has been chosen would not give the required uniform choice.

## Arithmetic of the two lattices

Taking \(K\) both for the horizontal splitting coordinates and the vertical field gives \(K\otimes_{\mathbb Q}K=\prod_\sigma K\). Over the unramified primes one can untwist the whole \(\sigma\)-coordinate by the inverse \(j\)-th power of residue Frobenius and then lift the same automorphism through the digits. Untwisting only the entries of a matrix while leaving the vectors fixed would fail to intertwine multiplication. The vertical coefficient module of \(K\otimes V\) then reads as the image of the same lattice \(L_V\) via \(\kappa\) on both sides of the bridge.

The ordinary tensor lattice and the separated lattice differ by the embedding determinant. With baseline \(R=\log|\operatorname{disc}K|/[K:\mathbb Q]\) per rational dimension, the canonical full degree vanishes at zero offset. Separate coordinates increase it by \(\nu R/(2n)\). For any cut, independent split-coordinate projections bound its covolume below. For quotients a first approach bounded the index using the denominator of the whole inverse embedding matrix. That loses a factor comparable to the field degree. A better argument projects generators onto the orthogonal complement of the cut. The projected lattice has a full set of independent generators of norm at most the largest generator norm of the original lattice. Their product controls the quotient covolume with the codimension in the exponent.

The same idea with a matrix fraction \(G=C^{-1}B\) gives its degree estimate. On the numerator side use \(B\) on the subspace. On the denominator side use \(C\) on the quotient by the transformed subspace. This avoids a bound for \(\|C^{-1}\|\). It is important here to use lattice inclusions with their correct direction. A lattice of larger index has larger covolume.

## When specialized linear systems can acquire solutions

For vertical lines generated by \((1,x)\) and \((1,y)\), the digit quotient has normalized intersection \(\min(e,v_p(x-y))/(2e)\) when \(x\ne y\). Checking each line separately gives none of this information. One needs the index of their sum in its saturation. On a station bar the quotient by \(p\) has length \(\min(H,ma)\) while the whole bar has length \(aH\). This gives the per-exponent suppression factor \(\min(1/a,m/H)\) for any sum or projection with a vertical coefficient lattice. It can be much smaller than a bound using just the ambient rank. The lens factor is \(1/e\).

These local estimates use actual coefficients of the individual systems. For a large list repeated at many primes there is a different estimate. The log index of the sum or projected lattice pays for the total deficit over distinct places. The volume inequalities supply the same index with the correct sign. For a PP system take the sum of the meet and projection charges. The intermediate degree then cancels. Both methods need the list of all reused predicates, with multiplicity or a proved sharing bound.

## Obtaining the variational estimate

For a full low-band pool put \(D_*=\operatorname{length}(\text{pool})/\mu\). The mixed-moment loss is the weighted sum of intersection increases with coefficients equal to products of score gaps. The two degree rebates contribute at most
\[
  [o_Z\mathcal H(Y)+o_Y\mathcal H(Z)+2o_Zo_YC_*]/D_* .
\]
The target coefficient of the competitor height is \(\alpha=u/\lambda\). Thus a sufficient inequality is \(\alpha D_*\ge o_Y\). With this choice, an upper bound on the competitor height is unnecessary, because its coefficient left over after the rebate is nonnegative. This is a statement against every competitor in the cut class even if the list of competitors was never specified. The loss from varying depth across the grid is controlled before looking at the flags, by the absolute error of the effective depth weights.

For coefficient flags the center of the local objective is literally the image of the proposed low return, on every paired block. The same proof applies to a measured mismatch \(\delta_1\) after changing the center. Comparison to the common intersection of two indicator cuts bounds the change of their pairing with any third flag by the third score bound times the symmetric length difference. Integrate this inequality over all thresholds. Changing the center on the competitor thus costs \(2A_*\delta_1\). At the candidate \(Y\), the original cost is zero and the new cost is bounded by \(A_*\delta_1\). In this approach one never postulates a joint probability distribution of three flags.

The result still needs the actual prime mass and a height small on the scale of \(\alpha\). For example the estimate for a fixed input list improves with \(n\), since the coefficient heights are divided by \(n\). This improvement need not hold when the coefficients also vary with \(n\). Lifting unrelated high-depth residue flags by the Chinese remainder theorem can easily use up the entire budget. The fine mesh has no effect on that expense.

## Why the section side resists an additive realization

The most immediate failure in a rational model is that multiplication by the integer \(2^j\) on the same one-digit space produces a multiple of the prefix. Its sum with the prefix has at most one digit of rank. This alone only rules out literal exact actions. A naive error argument would add one error for each of \(j\) successive digit shifts, which gives no useful bound at the scales of the manuscript.

The improvement is to compare the actions of \(2^{2t}\) and \(2^t\) by squaring. For actual maps at adjacent widths write \(P,J\) for the \(2^t\) action and the prefix, and \(P',J'\) for the next such pair. In the presence of the commutation \(P'J=J'P\), the defect of the doubled action factors as
\[
   P'P-2^{2t}J'J=(P'-2^t J')(P+2^tJ).
\]
Thus its rank is controlled by one shorter defect. The argument uses the defect at the later starting width. The necessary schedule always ends at the final doubled width. There are only \(\log_2 j\) doublings if \(j\) is dyadic.

The stronger subgroup statement avoids choosing a linear approximation to any relation. A multivalued relation on a finite abelian group need not split. In the doubled computation retain both intermediate outputs and make them eligible for the opposite arrows. This costs the two domain defects. The first and second terms in the rearrangement of the doubled difference lie in one subgroup, including their arbitrary integer multiples. The remaining term is a multiple of the output discrepancy in the naturality square. Restricting to the common part of the compared relations bounds it by the symmetric difference and their multivalued part. This yields the seven-error recurrence.

The proof therefore applies to ambient diagrams of actual additive relations that have small rank errors on the listed actions. It does not apply to bounded sets of integer points with a height cutoff, for which the subgroup of all multiples can be much larger than the permitted image. It also does not use or refute induction over a class of externally legal arrows. The binary argument identifies exactly where an arithmetic substitute needs more care. It is possible to work with finite scalar tests of lengths and costs without asserting that all the corresponding legal arrows are simultaneously ordinary subgroup relations.

## Questions left for a broader model

* Can the no-duplication programs producing calibrated flags be represented on the repeated coefficient spaces while retaining their stated metric and height estimates? The construction permits arbitrary vertical subspaces and their finite linear calculations. It imposes no Gaussian law on that data.
* Can a restricted calculus of section presentations have both the critical evaluation property and the required quantitative closure under prefix and radix changes without the ambient integer-multiple property used in the obstruction?
* Can one verify the height, depth, per-prime discrepancy and selection inequalities on the same \(n\)-dependent family with the full number of marker, level and shifted requests? The bounds explicitly state which tests need to be met before moving to the next comparison.
