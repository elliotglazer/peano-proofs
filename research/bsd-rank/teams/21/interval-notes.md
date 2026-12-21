# AH1 interval comparison · mathematical working notes

These notes accompany the four interval supplements to the ray-growth-v6 manuscript. All line numbers refer to the archived text. The argument uses its finite algebra, ordinary prices, local jets, packet estimates and analytic transforms. The review identifies the precise interfaces.

## What strength of interval test is consumed?

The first formulation to try was to keep arbitrary lengths and approximate all possible heights independently. This does unnecessary work for a signed order. In the averaged transform write
\[
  u_g(s)=2+\Re(\xi\phi(g)e^{-i\gamma s}),\quad
  h(x)=e^{-x/2}1_{[0,1/8)}(x),\quad
  F_g(y)=\int_0^T h(y-s)u_g(s)\,ds.
\]
There are just four choices of \(\xi\). It is enough to prove \(P(F)-Q(F)\le B_\gamma(1+T)\) in each. A larger finite \(B_\gamma\) causes no error at the germ. The contribution of its transform is \(x^3B_\gamma(x^{-1}+x^{-2})\to0\) for this fixed \(\gamma\). Interchanging the order and asking for a bound uniform over all spectral heights would hide this simplification.

A single height independent of the cell fails the elementary sampling approach. To pay for later cells, it must be at least a constant times \(e^{T/2}\). The expected self-cost contributed by retaining that height is proportional to its first power after accounting for the thinning probability, which is already too large at the first cell. Similarly doubling the height at each unit of \(s\) accumulates a growing factor \(e^{(\log2-1/2)s}\). A bounded ratio to \(e^{s/2}\) is the useful condition. For \(\beta=1/8\), the interval
\[
             (9/4)e^{j/16}\le H_j\le9e^{j/16}
\]
allows an integer power of two determined from a partial exponential. The earlier height \(3(1+\lceil P_j(j/16)\rceil)\) also lies in this range. The mean contribution at a start \(s\) is obtained by retaining \(H_j\) with conditional probability \(4\beta e^{s/2}u_g(s)/H_j\) after a zero-one bit transition. The bit transition supplies the factor \(1/4\). Every occupied piece satisfies \(1<H_j^2 e^{-s}\le81\). This converts a fixed additive error smaller than one into a permitted increase by one in the self-cost coefficient.

The decisive scale relation is \(m=\lceil8T\rceil,\ D=2^{8m}\). A crude number of shifts \(e^{T+\beta}\) and a crude main weight of the same order still cost only
\[
         126d(1+2|\gamma|)m^3 2^{-7m}\le8d(1+2|\gamma|).
\]
The cell mesh now has no additional quantifier depending on \(\gamma\) or the signed margin. Use integer cutoffs for the sampled midpoints, then extend the inequality to real \(T\) by continuity on a single enlarged compact interval. Never round a real \(T\) to an integer number of cells in a numerical record.

## A finite list before any zero or disk

An initial construction used independent bits, starts and real thinning at every label and cell. A direct list of all possible masks would have \((D+1)^{dm}\) entries before applying separation. Three reductions combine.

1. For the full group sign, the matrices \(\sum_{c\in C}L(c^{-1})\) commute and are closed under adjoint. They admit an algebraic orthonormal joint eigenbasis. On the constant vector one has the rational zeta residue. Every other eigenvalue tuple occurs on a class function. To see it, right translate a nonzero vector so its value at the identity is nonzero, then average its conjugates. This retains that value and all eigenvalues. Thus the number of required oscillatory vectors can be the class number of the group minus one.
2. For a single signed test take its character \(\psi\). The arithmetic triple test yields a nontrivial unitary module with scalar commutant. With \(n=\psi(1)\), the choice \(\phi=\psi/n\) has modulus at most one. Averaging a matrix unit under conjugation gives its scalar trace divided by \(n\), so the correlation of the normalized character with its translate is \(d\psi(c)/n^3\). In the two-row MI application it is \(d\psi(c)/8\). The unnormalized character in the separate MI calculation gives \(d\psi(c)/2\). The difference is the square of the normalization. The sign and the order comparison are the same.
3. Midpoints are \(s=r/(16D)\) with integer \(r<2mD\), so all the phases depend on \(\gamma/(32\pi D)\) modulo one. Replace this fraction by \(k/R\), \(R=128mD^2\), by rounding a rational approximation. There is no equality question at a tie on this grid. Including the final rational rounding, the inclusion probabilities change by at most \(2/D\), and the mean field by at most \(5/D\). The extra cost is at most \(180dm^2 2^{-7m}\le6d\).

Use one cubic over the field of \(2D^2\) elements. Each evaluation is a bit, a midpoint index and a thinning integer. One pair of separated sampled pieces uses at most four evaluations since each inclusion reads the predecessor bit. Pairwise independence of the evaluations alone would not justify the product of the two inclusion probabilities. For four-wise independence expand the integral into pairs of possible starts first. Disjoint pairs of indices suffice by the Vandermonde determinant. The whole evaluations of the two functions could depend on more than four indices. The expansion avoids any claim of independence of these larger collections. Inside the strip of width \(3\beta\) use the uniform size bound. Every prime shift lies outside it. Sharing the random variables between labels at a given cell is harmless. With equal rounded values on a class, every selected set of labels is a union of conjugacy classes.

For one signed test the resulting number of possible masks is at most \(8192m(mD+1)D^{10}\). No calculation of a root of a transcendental function goes into the list. One can form the entire list before the disk parameters. The arithmetic assertion about it is a numerical implication from a bad record to the existence of a mask and a failed trace, followed by the exclusion of such a trace.

## The fixed matrix and why it has its particular scales

One tempting padding is to include every potential start and simply turn off unselected rows in the order table. This fails if a row has been scaled by \(2^{m_b}\) selected for its full order. Its effective multiplier is \(\exp(-B(q_b)/e)2^{m_b}\), which can be enormous at order zero. The scaled row still enters the column norm.

Keep every carry row and its order and scale. Give the distinguished rows multiplier one, active or inactive. Their missing determinant payment is at most \(l_*W^2/e\) after division by \(sN^2\). Only selected lifts contribute. Since \(e\ge\ell-1\), the separated cross expense plus this amount is at most \(5l_*W^2/(\ell-1)<\delta\) with \(Z=NW\). Enlarging the field need not be repeated. For the carry cutoff and row norm one must instead count all \(I=s l_*D\) potential lifts. Taking \(J,N\) powers of two, \(J\mid N\), makes the interpolation integers exactly linear. Dyadic target heights do not imply dyadic intermediate orders.

At an active slot there is at most one distinguished positive row. Subtract the available consecutive unit rows from it. The differences invert the basis change. Thus pointwise sums and sums of squares are unchanged and the only nonzero distinguished pivot height is \(w_i\). In a carry the term that remains after removing \(\Delta^2\mathcal W(S)\) is
\[
 a Z\mathcal W(T)+2a\Delta\Re\langle T,S\rangle .
\]
For a deactivated distinguished row the cross term vanishes. The first term remains and needs the larger cutoff. The metric error is linear in \(Z\). The five normalized error bounds use the cyclotomic degree, the number of interpolation steps, the carry cutoff, the final integer scale and the graph test in that order. A single rational \(V\) within \(1/2\) of \(\Xi-\Omega\) suffices, checked against \(1\). For unrestricted rational data the same test, repeated at large \(N\), costs \(3/(2N^2)\) after normalization.

## The circle in the proof order to avoid

The front-of-paper constant relies on the later comparison. The final sentence of the convolution proof at 2637–2640 mentions the product comparison. It would be unsafe to import it there as an independently available theorem. The gate needs the bounded fixed-degree output on the real ordinary realization. The lower bound first holds on the positive spliced integral tap. The tap and the subtracted seed agree on the two sides. Domination then gives the geometric lower bound directly. The calculation at 16739–16845 gives this route with all gate charges still on the same list. No mixed product formula or equality of local and geometric means is needed.

Start with ordinary arrays and elementary local operations, then perform the unshifted integral adjustment. This proves the first two parts of the price theorem without its third. The empirical projection, the penalty bound and unpenalized local evaluations now enter the polynomial cascade on full conditional means. Shifted denominators cancel by the rational product formula at that stage. Only afterwards may one delete bad tap entries. Conditioning combines prolongations by \(n_w/n_v\). The denominator in a simulation loss is the base \(n_v\). A fresh extension for the simulation must not force the earlier choice of the power index through a small weight \(n_w\). Likewise the large auxiliary noise alphabet uses its own seed estimate, separately from the fixed-alphabet residue bound.

At each base place use one retained list for every dilation and charge. Eliminate nonlinear local witnesses on that entry first. Report linear comparisons with the same grid weights. Moving an extremum outside this average would change the inequality. The final calibration uses simultaneous estimates of the two discrepancies. Their lower bounds and the upper bound on the average of each allow minimizing their sum in one candidate. All candidate-specific substitute places and shifted bands must already be in the demand list. The old-place lower and global upper charges are applied to that candidate on this very system.

## Variable parameters and conservation

The order of choices matters more here than the size of their values.

* Freeze the matrix, denominators, field, gap bounds, previous lengths and maximal extension exponent. Increase the initial depth threshold for a leaf with share \(c_l\) by \(1/c_l\) before choosing the packet parameter. Ratios of widths or dimensions have no fixed external bounds.
* With \(G=2^t,\ z=\log G\), the batch is roughly \(\exp(z^2)\) and the first split prime has log roughly \(z^3\). The short-cell width is at least \(\log p_0/(8em_0)\). The CRT phase error after multiplying by the translation bound is \(\exp(A(1+z)^2-z^3)\) for data-dependent \(A\). The growth proof details how to dominate fixed powers, widths and reciprocals by one numerical threshold. Old-marker errors are already summed over \(O(G)\) types. Multiplying a growth error by the total number of possible histories would be invalid. Weighted averages and the uniform candidate estimates avoid this. Realization errors, chosen later, can be divided by the full list size.
* Enumerate histories, words, prefixes, choices of high poles and band replacements. Only now choose positive scales, shifts, the common reporting grid and all local energy ceilings. Under \((u,h)\mapsto(tu,h/t)\), the product \(uh\) is unchanged. Use a full band \([t,tp)\) and carry the extra leaf factor in a leaf band. The actual jet precision can be much larger than the number of independent digits used to construct a short representative. The arbitrary-lift clause in the tile calculation permits this distinction.
* Fix the ordinary power index after the fixed alphabets and grid. Then construct polynomial assignments, select simulation charges and auxiliary fields, and bound the inner arithmetic errors. The unshifted budget, clipped penalties and all variants belong to a common finite demand list. No future choice of a maximizing candidate is used to add a new coordinate.
* A single physical rear radius suffices. Each required adjusted geometric coordinate is bounded and convex on the rear ray, hence decreasing. The sum of its drops on disjoint adjacent geometric intervals is bounded by twice its uniform bound. One interval has small total drop for all coordinates, with a strict rational test. Moving to its geometric midpoint absorbs the common set of dilations. This avoids extracting a limit function or asserting local homogeneity. The empirical projection is chosen from the geometric arrays at this radius before the ordinary conditional lists. Entry-specific ordinary degrees are then eliminated by slope and envelope inequalities at this radius.
* Errors from supplies use two orders of attachment with all later controls retained. Charge their defects before summing inequalities. The fixed number of successive collection stages is distinct from the variable number of arithmetic operations on fixed tables. Numerical traces use induction on successful prefixes. The analytic argument is in \(\mathsf{WKL}_0+\mathsf B\Sigma^0_2\). Only the stated first-order universal exclusions, totalities and \(\Pi^0_2\) implications are conserved. No second-order assertion that all price systems or analytic functions exist has been transferred.

The small-mask argument alone yields the signed order and record exclusion, not the sharp constant for every interval list. The unrestricted corollary independently supplies the rational-list estimate, after the common graph proof. The opening constant can then be obtained from the reciprocal endpoint calculation. This is the order needed for uses of the full interval theorem outside the restricted application.

