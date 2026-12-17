# PGD working argument on derivatives

Edited mathematical record, first developed in draft 01. The proof text in [direct.tex](../direct.tex) supersedes this note.

## Orientation and what the scalar retains

The comparison needed in the degree descent is with \(|h|^2\). If \(U\) is the old array and \(A\) is the fresh increment, the multiplicative derivative on a retained set \(X\) is
\[
 F_U(A\cup X)\overline{F_U(X)} = F_U(A)
       \prod_{\emptyset\ne I\subseteq X}
       \prod_{\emptyset\ne J\subseteq A} U_{I\cup J}.
\]
Use this identity before the final conjugation and phase adjustment in R37 Theorem 15.1. Its scalar \(z=F_U(A)\) has conditional second moment \(h_{U^2}\), which would require a separate adjustment after rotation. Marked placement inside the enlarged set changes the cylinder test by an error tending to zero in the pairing. What survives is the invariant projection of the cylinder. The remaining convergences are weak against fixed tests. In particular change one factor to its limit while the other is fixed, never two weakly converging factors at once.

With \(a=1-2t\), put \(b=h_V-2t\) for the derivative array \(V\). On the joint law
\[
 \mathbb E[\Re(zb)\mid\mathcal J_U]=|h_U|^2-2t\Re h_U .
\]
The point of keeping the square is that
\(a^2-|b|^2+|zb-a|^2=2a(a-\Re(zb))\).
The second term is indispensable when the derivative is a sign array but \(z\) has nontrivial imaginary part. If only singleton squares in \(U\) are nontrivial their exchangeable empirical mean cannot be one on that event. The translated power test then gives \(\mathbb E[z^2\mid\mathcal J_U]=0\). The imaginary term costs \(a^2/2\), giving \(D_m\ge a/4\). At \(m\ge3\), \(a\ge3/4\) and \(2t^2\le1/32\).

## One law for the whole argument

A naive iteration would build the law of one derivative, then a derivative of that law, and so on. Even if each law is arithmetical this does not by itself give one arithmetical definition at varying degree. Instead take a distinct type of auxiliary sites for each increment. At every depth the entries are products over original cells, one nonempty subset from each of the first pools. Empty retained index means the scalar. In a mixed monomial, combine all occurrences with the same nonempty pool set \(S\). The original retained subset at each occurrence is fixed by the monomial and the set of types met by \(S\) determines which occurrences participate. Hence the resulting coefficient array is typed, exchangeable and of degree bounded by the original \(d\). Terms with no pool index form an invariant extra test. This argument works unchanged for conjugates and repeated cells. At the last depth \(d-2\) one retains degree at most two.

Each independent Bernoulli pool count has translation distance the largest mass. For even size \(2n\) this is \(\prod_{j=1}^n(1-1/(2j))\), bounded by \(1/\sqrt{n+1}\) by squaring each factor and comparing to \(j/(j+1)\). Odd counts do no worse than the preceding even size by convolution. For any fixed vector of shifts use the sum of the coordinate costs. Testing all translated directions is thus uniform in the sense of one formula on number vectors, without a rate over the laws. R37 yields a common limit for all paths with each pool tending to infinity. If a monomial in the last two stages is tested, fix the last pool first. The remaining placements then have only a finite enlargement of the retained list. Their limit with this finite enlargement is the preceding joint marginal by reindexing. Approximate each such limit within \(1/n\) by earlier sizes at least \(n\), where \(n\) is the last size. This diagonal comparison verifies the required adjacent laws while using only one compact table.

## What can be detected by one bit?

Take a largest \(r\ge2\) with a nonsign entry. A spectral assertion that the parent has a nontrivial square at some size would not suffice without finding the entry on the appropriate split. For each rational distance threshold and size the test indicator has a positive invariant projection almost surely where it occurs. Average using \(r-1\) retained positions and one fresh position. The disjoint-pool formula gives the same projection. Thus the witness is available before the Bernoulli choices. Above this size all factors have square one. Toggling the fresh bit therefore multiplies the tested derivative square by exactly the witnessed ratio or its inverse. At least one arm stays a distance at least half the separation from one. A nonmaximal witness could be cancelled by a higher coefficient involving the toggled bit and another selected position. The [small control](../checks/chain.py) includes this failure. The liminf assertion needed in the proof uses a bounded continuous minorant of nonsignhood on the finite retained list, rather than assuming discontinuous events pass to weak limits.

The probability \(1/2\) and the change from \(t\) to \(2t\) leave the recurrence \(c_{m-1}/a\) after division by \(2a\). The sign argument imposes a ceiling of two, sufficient for the R38 stability application.

## Signs and the exceptional event

For a prefix on \(n\) sites consider all \(2^n\) subsets. The sign pattern is a binary polynomial with constant term zero. The support bound applies also when \(m>n\). If there are positive values outside the period subgroup of density \(\rho\), there are at least two positive cosets. The derivative test gives \(D\ge4t(b-\rho)\ge2t b\ge2t^2\) for positive density \(b\). For an exact positive subgroup all nonconstant intermediate codimensions obey \(b\ge2t\), \(1-b\ge1/2\). This isolates exactly two exceptional prefix types. Infinitely many positive-subspace prefixes of codimension \(m\) force subspaces on every earlier prefix by restriction. The codimension cannot fall afterwards. A uniform choice of a quotient identification at the first full prefix is invariant in law under finite permutations, since it gives the uniform distribution on all identifications. This constructs labels on all original sites. On the remaining event, the finite means eventually belong to a fixed closed interval. Projecting a pointwise assertion about infinitely many exceptional sizes without this stabilization would not give the stated gap. Testing the eventual bound on each invariant event and using bounded convergence supplies the conditional assertion.
