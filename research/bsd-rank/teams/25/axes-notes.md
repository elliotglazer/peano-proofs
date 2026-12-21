# Research notes on upper ranks and mixed-axis receiving prices

The calculations below explain the choices in `axes-proof.tex`. All ranks are in the emitter orientation unless I specify a kernel on the original variables. On a coefficient field of degree $d$ the original tape has rank $dw$ per coordinate of width $w$. The probability normalization of the initial chart divides by $dW R^g$. A quotient changes ranks, but the probability normalization in the search stays the same.

## Where the upper comparison has to come from

It is tempting to put a measured copy of every candidate row in a rational coordinate register and then use the central limit comparison of each path. This gives witnesses for the lower comparison. It does not bound the rank of a join over many paths. In a nonsplit configuration a join can have substantially more incidence than is seen by a list of projections. Even exact pair histograms need not determine a triple histogram. Finite examples use the even and odd binary triples, both uniform on four atoms. The pair distributions agree and the mass of $111$ differs.

I separated three calculations.

* I used a product grid of old age cells only at one path or on one prescribed frame. Distinct prefixes at one axis are independent to the dimension count, and a pair of completed point flags has the reversed order. Three arbitrary point flags need not share such a coordinate system.
* A single high join has an upper price by adding individual upper witnesses. For its upper rank, I used a second, displaced join and subtracted a lower bound for the price of every new intersection before adding the next term. The lower bound uses an old auxiliary flag on the same comparison. For an earlier term the direction is reversed, and the price lost on adding it bounds its new rank increment.
* For the additional score I used exactly the same rank terms as for the first upper bound. The test at the new vertex occurs as the actual incidence of the new join with a single clipped score. Subtracting that incidence in the recurrence is justified by the price inequality for the join with the old test. Replacing it by a prediction on an independent copy would not justify the subtraction.

The new state count at positive step $i$ is $d_* k_N^{2(D-i)}b^6T^2$ in SS notation. The initial count has $T^2N^4$ centers and no factor $d_*$. Write $v'_0=h\ell/W$ and $v'_j=v_j$ otherwise. Then $K'_i=T^2(D+2)/(2v'_i)$, $K_0=d_*K'_0$ and
\[
 A_D=d_*p_*,\quad A_i=K'_iA_{i+1},\quad
 q\,\#_i/A_i\ll b^9\prod_j(1+s_j)^2.
\]
The right side is bounded by $N^{1/16}$ after increasing the input to SS for the fixed data, including the dimension. This is the count multiplying the $O(N^{-1/2}q)$ new-state error. The number of ordinary place rows must never multiply this count. A fee or contact error at one place carries its normalized weight and the comparison sums those weights. The exponentially small Gaussian cost of moving to a nearby band center is paid for one individual hit, including its own factor $q$.

On a common scale the path proof and the priced transition proof meet at $J=|P_0(z)|$. The chain proof uses the measured Gram argument of `physical-proof.tex` on the path with one extra argument at a time. The successful witness and the additional score can use different extensions of the same terminal chain. The SS path covariance of the additional score with a witness is $m'Q_f$. For exact rational corrections the bound on $x^2/y$ on $0\le x\le y$ is helpful. The function is uniformly Lipschitz even at the zero cell. This avoids selecting a smallest positive rank after proposing a tuple.

## Field cost on the actual carrier

An early problem was that splitting an old color into full colors of the torsion field charged the root discriminant of the latter to every old term. That is harmless for the tiny states at zero, because their thickness is $O(N^{-2+o(1)})$. It is too expensive for the first coordinate rows of a fixed progression whose coefficient must use the smaller field.

At a ramified place first calculate the map from the product station to the sum of the separate branch stations. The cokernel from adding $B=X^e-\pi$ to earlier product $C$ is the quotient by $(B^q,C^q)$ before horizontal truncation. A single layer is free on $e$ powers of $X$. The valuation of $C^q$ there is $q$ times the sum of the differences of the uniformizers in valuation units. There are $q$ layers. This gives the square of the thickness in the fee. The same formula at ages on a picture of the station would use only one power and be wrong.

At short duration a specialization of an intersection need not equal the intersection of the specializations. Here a bounded failure on a long interval has a consequence on a fixed short interval. If the specialized generic predicate had positive image in the product on a short interval, repeating the interval $k$ times bounds the long image from below by $k$ times that length. Its image is killed by every individual branch, so it lies in the bounded collision kernel. Take $k$ larger than that bound divided by the allowed error. One can now price the actual intersection successively. The missing image at each step is a lower bound on the height drop. Summing the weighted pair valuations returns $|A|(R_F-R_K)/2$ by the local Vandermonde determinant, where $A$ is the group of extensions of a color of $K$. This is the source of the smaller field term in `b25:axgroupfee`.

The next issue was a wide active source needed for local comparisons. Write the narrow predicate as the inverse image under one fixed radix $p_0$. For $w>H\log p_0$ the long loss on that prime gives exactly $s\Omega$ per color. One long test proves generic rank to the requested precision. Another fixed test spends that loss. Its duration multiplies the preceding rank error. Using the same duration for both tasks would leave an $s\Omega$ error. At an inactive width take another preimage and use the actual graph inequality with its remaining budget. This gives the bound with $\max(w,(1+\log p_0)H)$, independent of the much larger active width. In particular the narrow price and all the deficiencies of the narrow reading share one budget.

The full colored rank then follows with one period of thin distant tests, using the cyclic weighted estimate of `b16:bandcolors`. For one new color and one period piece, the inequality is
\[
   \delta r/2\le C_l b^2+e^{-y}(C_X+2\xi).
\]
Choose the period prime for the first error, then move the period for the second. The initial kernel bound $C_X$ is already fixed. No later wide width appears. The final period test has an active prime of its own. It detects nearly all the tape at once. These observations remove a recurrence in hypothetical saturated kernels.

## Integral geometry

The pole monomial basis gives small coefficients for elementary operations, but evaluating a section on a jet requires the canonical rather than the naive height with the exact coefficient. I used a lattice generated by products of the quartic duplication pair with three to six letters at each lower stage. Seven letters can be exchanged for three lower letters and one higher letter by the Sylvester matrix. The remaining pole degree is five or six. This choice treats every positive input degree large enough and avoids an assumed special sequence of widths.

For a matrix $A$ of generators the Gram form $(AA^t)^{-1}$ gives the square of the least Euclidean coefficient length. Shortest vectors in successive projections and triangular reduction already give exponential estimates for matrices both ways. To make the multiplication shift tend to zero I needed a stronger inverse. A nonzero lattice section is nonzero at some member of a dyadic torsion list of cardinality greater than the pole degree. The product formula gives a polynomial lower bound on its norm, because the local maxima of the product generators at a torsion point have total log at most $O(\log m)$. In adjacent projected blocks the box estimate for the shortest vector controls the successive geometric means. Removing the first term from a log average loses at most $\log(2\sqrt m)/(j-i)$. Summing gives a $\log^2(2m)$ bound. Triangular reduction in two half blocks preserves that order for the inverse as well.

For a moving point $P$, one never needs a small integral inverse of the whole Taylor matrix at infinity. The adapted rows of one prefix can be built with heights
\[
 m\widehat h(P)+C_E(j\log(em/j)+\log^2(2m))+O_K(1)+\log M_S .
\]
At the finitely requested good primes, $M_S$ is their product, and the basis can be taken integrally invertible there. The primes must precede the factorial index. On the quotient of last coefficients one may use ideal approximation with rounding at infinity and at these primes together.

A coarse splitting needs columns annihilating proper prefixes with a fixed relative gap. For torsion one can take powers of a fixed divisor section. For a nontorsion point I use the two-dimensional spaces $H^0((u+2)[O]-u[P])$ for a bounded list of $u$. The multiplication kernel is the Koszul pair of the two sections. The other bundle has degree at least three and the dimensions give surjectivity. A gap $\eta$ permits a bounded $u\le d$ with $d>8/\eta$. The products give small spanning columns, and then extending independent lists at consecutive annihilators gives a single adapted column basis. The rank-one homogeneous maps made from these columns and the jet rows have log maximum $O(n)$, even if a raw inverse matrix would cost $O(n^2)$. Round only the homogeneous difference between the integral splitting and the orthogonal splitting. This is why the resulting shift can be chosen on a fixed coarse grid before the list of late penalties.


## Rank projections and changes of point

The rank problem within one full box is a stack of matrix equations with different terminal ages. For a common high width choose an unramified prime of period larger than the span of all involved endpoints. Saturating the nested spans in a local basis gives the upper bound on the image. For the lower bound select independent rows in decreasing order of the last age. The cokernel on the selected full targets is bounded by the sum of the Smith orders times the cost of one power of the prime. A nonzero maximal minor bounds that sum. It is divided by $n M_n$, so the log row count is harmless. Bounding every order by the largest one and then multiplying by the number of rows instead fails to give a uniform estimate.

The important estimate for moving the labels concerns a local deficiency. At a good prime of integral invertibility, the layer equations on an adapted grid are a quotient of the full station. The deficiency of their actual image is therefore at most that of the whole source in this one station. This bound contains no height of the new label, and there is no additional charge for the number of age layers. A point change of congruence depth $j$ gives valuation at least $j(k-l)$ from the $k$th new column at the $l$th old row whenever $k>l$. For a positive age difference $\Delta$, the lower new depth minus the upper old depth, denoted by $d'$, satisfies $jd'-\Delta\ge jB_i(s-t)$ as soon as $H\le B_i$. A general test may fail this last condition. At the first band change pass to thickness $1/N$ and retain the prescribed apertures. Choosing $N$ after those apertures puts the subsequent changes inside the required regime.

For the suffix estimate I first tried to compare each priced row of the old and new score separately. That would charge an uncontrolled price of the new point. The useful direction is a single old raw row containment, extended over suffixes of the score. The resulting normalized distance is at most
\[
        2\sqrt{1/k+k^2 C_{\rm old}/\alpha}.
\]
One may choose the score mesh count $k$, then the lower bound on the excluded prime sizes and only then the new point. All final primes can be put into $S$ before the factorial index. At a further crossing, an earlier newly chosen label is now old data.

## Why the second optimizing band suffices

The reverse pressure bound must work for the sorted terms on the second side. Directly using the full secant would give
\[
       A_2(V)\ge-\langle V,P^\circ\rangle-e .
\]
An upper probability bound on the restricted level of $P^\circ$ alone does not control this unbounded tail integral. In particular the unrestricted norm has already been rescaled by a very small probability. Trying to force the failure probability below every inverse moment bound at the same search size is circular.

Take first range $[-L,L]$ and use the bounded positive call capped at $L+3$, plus the payoff $\min((s-L-1)_+,1)$ with zero prediction. Use a nearly binary optimal ramp $R$ in $(L+2,L+3)$, and the additional secant direction $V\vee R$. With $X=V\wedge R$ the submodular comparison leaves the integral of $(V-R)_+P^\circ$. This is at most the bounded positive call. The high ramp itself has small overlap with the retained carrier $P$ by the second payoff and its binary defect. Hence the uncharged lower estimate at $X$ only spends the small rank multiplied by the bounded charge. The resulting upper comparison uses the low first ramp. The other direction uses the low second ramp and a first competitor $Y$ close to its nominal support. One secant tuple can include these tests for the actual sorted outputs, since a new direction is not a new first objective.

An important normalization detail is that a negative scalar charge at the first level uses a signed anchor on the full second array. The constant in restricted units comes from its own contact on $P$. Subtracting a full-array constant before the comparison could give a different objective. Likewise the effective bound for moving a nominal bottom is multiplied by the actual penalty and score bounds. It must be paid before setting its rank tolerance.

## Walls in a finite diagram

I used one dyadic order $k$ bigger than all label differences and then $M=4^l$. A wall factor of multiplicity $d$ uses a pullback to the power $nd/(kM)$. The uniformizer-independent upper bound for the cleared matrix has shift $O(d(l+1)/(kM))$. The additive clearing choice works since the remaining logarithmic term is absorbed by the positive linear multiplicity at the common final $n$. An order at a specified Taylor center changes by at most $nd/M$. This includes labels lying precisely on the wall.

For all vertices use reserve $\sigma\sum a_i$, $\sigma=1/\sqrt M$. The difference of reserves pays for any added wall. Increment projections now compose between the enlarged widths. A projection by identity at the terminal vertex gives the requested exact width. Its kernel has rank at most $gR\sigma R^g$, which is paid separately. For nonpositive widths and exhausted axes the same estimate gives the full endpoint to the stated error. No exact isomorphism across a positive width change is needed.

The wall strip estimate must not simply count all $M$ test pieces times all $M$ points in each fiber. At each piece the normalized depths available at all ages through $2w_*$ are at least $(d-x-2w_*d_*/\sqrt M)_+/M$. These age prefixes on the pieces have total mass $w_*$. The distinct points add their depths, and the normalized rank defect has a bound with $m_d$ counting the original nonzero axis entries. This gives the accuracy order used in `b25:axreceive`. The width progression precedes the final penalty, then come the penalty steps, the bottom and profile strip demands, the wall field, the search parameter, the selected places, the large ordinary widths and the actual measurements.

## Limits of the result

The product argument still works if the axes belong to different elliptic curves. With $a$ distinct curves use the torsion compositum, whose degree over the fixed carrier is at most $k_N^{4a}$. The common exceptional set is the union of the bad-prime lists and the primes over two. The logarithm of the degree occurs in the discriminant term multiplied by the tiny thickness. The count of trial labels is still $k_N^2$ on each positive axis. A general isogeny mixing the axes would require an additional comparison on the ordinary matrices.

The earlier ambiguity was whether a rational path law and an arbitrary additional first label would suffice for all the comparisons. The actual charged upper transition, the same-plan hypotheses of SS and the two-band calculation separate the three tasks. A late chart of small first mass has the one-sided bound from AE at every eligible scale. For a nearby recovered reference one has the stronger directed estimate when the required lower splitting and first join test exist. Neither assertion assigns a price to a completely new unmeasured operator.

There are two ways to supply the initial words. One can assume the ordinary packet inequalities with their certificates. On the domain of `b29ev:source` the needed comparisons instead follow by the numerical unremoved carrier argument. This replacement requires its numerical arithmetic and simultaneous operation hypotheses. In particular a log-height bound on a matrix alone does not give a right scalar comparison at an old price. What is used here is the actual controlled permutation of the symbols, the carry calculation with an explicit width shift and the ordinary comparisons on its original occurrences.

The finite receiving statement does not perform the later second restriction, the activation, the simultaneous group placements, or the return. I do not infer W or a conservation theorem for the entire sequence from a collection of finite clauses.
