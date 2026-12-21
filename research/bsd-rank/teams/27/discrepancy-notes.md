# Research notes on the common sign at a mixed center

## The obstruction that led to the calculation

The four quaternionic steps of the earlier sign comparison (`teams/27/incidence-signs.tex`) have identical outer labels. A separate estimate on each positive contribution would need a lower bound on elementary second differences at other mixed centers. The polynomial example at the end of that file survives all the unlinked real tests. Even an exact calculation at every unlinked real rank-one direction can miss the desired coefficient.

The sum has more structure. With \(A=E_{ii}\), \(B=E_{jj}\) and the other diagonal entries frozen in \(Z\), it is exactly

\[
 \sum_{\sigma,\tau}\sigma\tau F(Z+\sigma A+\tau B)-8V^0_{ij}G_{ij}.
\]

Thus I kept the tilt on the first side and separated **only** the two active horizontal positions. The original common signs correspond to the specified prices at these corners. The intermediate quaternionic matrices no longer need geometric interpretations. Their cancellation does require identical prices at repeated arguments.

## Why a mixed center is admissible

The first factor with the tilt has an unknown degree. The first determinant uses the vertical pair and three imaginary probes as rows and the two active horizontal marks and three opposite probes as columns. In a separated term of the derivative determinant there are 24 permutations and four choices of a degree factor. Of the 96 terms, 72 have a *rank* in the horizontal column. The horizontal variation of that rank vanishes after the positive-square sandwich. These include every objectionable term in which a degree of the tilted factor is paired with a probe. The needed identity is therefore

\[
 d_{44}=\sum_{b=1}^3 w_b d_{b4}
\]

up to the stated rank and degree errors. The \(w_b\) are pure vertical-probe rank contractions on a single common list. They survive unchanged when the other horizontal positions are varied, by the finite sandwich (`teams/27/discrepancy-rank.tex`). The last entry differs from the required real cross coefficient by the four-endpoint identity. The factor eight comes from the coefficient \(-1/2\) in the contraction and the four-corner derivative of a polynomial of separate degree two in the two active crosses.

One cannot first cancel the horizontal frames while retaining the tilt in that calculation. Each of the four other-coordinate tilts might give a different degree. The first determinant removes that dependence before the second one is used.

## A second determinant that avoids a positivity argument

I initially tried to prove skew cancellation from the positive perturbations of two saturated pairs. That route needs positivity on auxiliary charged intervals. The required average has a shorter calculation. Before the two links, divide the labels formally into old and new types. This is also legal on one actual elliptic type by restriction to two diagonal blocks. Each type has the signed two-vector matching representation. The product pairing has dimension four, so its determinant of order five vanishes.

Use the four quaternionic link labels and one old pair on each side. The pure two-cycle block is \(-2I_4\). Only the identity and the four transpositions involving the old component survive. The identity has coefficient \(16\). A transposition has coefficient \(8\), including its permutation sign. Hence the mean of the four contractions is \(-k/2\). Exchanging the two old probe positions leaves \(k\) unchanged. Their difference cancels even if \(k\) is large. This gives exactly the needed antisymmetrization on the common horizontal pair. A separate order-four calculation contracts away a link of label one when the first frame is an actual ordinary point.

A determinant here is a polynomial in commuting directional derivatives. It is not the determinant of a collection of independently optimized heights. For the finite version one can either interpolate the local array or resolve each crossing. In the latter calculation only four positions vary freely at once. The other paired increments are part of the fixed base. The signed error is a linear expression after this resolution. The directed calculation (`teams/27/discrepancy-directed.tex`) gives its coefficients explicitly, including the factor \(-1/64\) on the difference of the two order-five determinant sums.

## What is shared with the pair argument in the wave calculation

The wave pair (`teams/11/wave-audit-proof.tex`) converts a one-sided upper call into a two-sided first-moment estimate using the complementary direction and the trace. It concerns normalized positive laws. Its wave hypotheses would need separate justification on a point price. In this problem the complementary operation is to exchange the two old probe directions in the order-five calculation. This gives a common term with exactly the same coefficient, which is all that is needed from those old pair values. The complementary sign in the order-four problem also fixes the direction of each allowed one-sided error. The explicit signed test avoids relying on a covariance estimate for a signed price.

## How the link is paid for

For \(G:P\to T\) and \(U:P\to T'\), choose the actual induced map \(u\) on the image of \(G\). Project the tuple graph of \((G,uG)\). Its kernel is the whole old kernel. Subtracting gives \(a(u)\le b(G)+a(uG)\). On inverse lifts, apply the restriction inequality to \(G\) on \(\ker(uG)\). The forward cost in the latter expression cancels the negative forward cost in the graph formula for \(b(u)\). No section representing an inverse has been priced.

For a quotient of presentations, the naive identification of the image degree with a difference of degrees fails. Instead take both supermodular lower bounds, on the image and on the kernel. Their sum is pinned by the two graph projections. Equations for the original presentation bound the rank missed by the quotient calculation. In the small finite diagnostics the naive equality failed on 4,668 of 6,496 commuting squares.

The simple covering ray suffices to bound the single-coordinate lift cost. For a slope estimate on all tested cuts of the quotient there is a further trick. For retained width \(w\), take \(U=w+\delta\) on a higher ray and increase the link position by \(l\). The determinant of the dominating difference is

\[
 \delta(l-w)-w^2.
\]

Positive \(l>w+w^2/\delta\) gives an arbitrarily close upper slope even at a negative width. The large increase in the link position is chosen after \(\delta\). It does not multiply the error on the fixed source rank. This allows a small positive horizontal width on the containing sum, chosen before the large vertical widths. Only the source rank multiplies the resulting slope in the kernel upper bound.

## Avoiding circular thresholds

There are two potential loops. First, the product price threshold could depend on a large vertical ambient rank which is itself chosen after the desired rank accuracy. Keep the entire vertical bottom times all external parents in every preimage. When the other endpoints move, first divide by this common layer for the rank comparison. Only the rank above this bottom multiplies the error. In the degree formula the one large coefficient multiplies exactly the same degree of the whole external parent. The proof in the initial-segment calculation (`teams/27/discrepancy-anchor.tex`) also specifies the comparison needed if an old presentation chose another order.

Second, a later mixed image may have a rough lower bound only after an earlier product comparison succeeds at a trial. The trial sum need not use its unbounded readings on failures. Clamp each such endpoint to the prescribed residual bracket with an extra unit on both sides. Once the earlier tests hold at the chosen trial, one interior bound and a drop below one half show that both endpoints in that trial are already inside the clamp. Process these bounds in the order of formation. The generic objects at different trials must be identical. The final high-denominator subdivision for the link kernel is rank-only, and can therefore take place after the upper pressure bound.

## The old signed receiver input

The two consecutive old offsets of the actual link give another useful identity. Write \(O_\sigma\) for the rank-28 ordered sum in the ordinary point convention of the finite signed comparison (`teams/09/strategy-probes.tex`). On the opposite probe orientation link the second mark to \(\mu\) and retain the first. The rank-one value is

\[
 \frac12 O_\sigma-13h(U)+30H_Y-H_\mu .
\]

The term \(l^2H_\mu\) from shifting \(\mu\) cancels the pure probe square. The two signs differ by half the old ordered sign difference. A common adjustment adds \(14-13=1\) copies of the shift as required. This supplies the signed coefficient with a fixed vertical position and horizontal directions \(bs\). It requires the signed neutral-pair extension to the specified additional widths and the common ordered and link preimages. It does not assert agreement of arbitrary absolute bottom prices.

The existing four-cap comparison in [the PA chapter](../../../../releases/bsd-rank-v1.0.0/upper.tex) uses different vertical tapes with a common horizontal point and directions \(sb\). For that arrangement the first determinant and the measured mean imaginary vertical row suffice. The order-five determinant applies to the other arrangement. Matching the direction, tape and receiver on the same experiment is essential.

## Threshold and remaining boundary

The literal signed aggregate is bounded by \(1/128\) on the calculated coefficients. Changing the target real entries, using the trace and the near-identity ordinary Gram bound, still gives less than \(3/64\). A further aggregate measurement error \(1/8\) fits the requested \(1/4\). Alternatively the common-sign price itself admits a direct telescoping formula with zero later entries and only quadratically many centers. It avoids a separate estimate for independent signs.

The finite implication starts with the specified pure vertical interval measurements and the common primitive grid and controlled product data. The joint price theorem (`teams/09/jointprice-scope.tex`) is expressly about the original uninduced expressions. I have not proved that weak arithmetic always produces the induced pure vertical section inputs from those uninduced expressions, or that the selected physical evaluation satisfies the required common graph and local comparisons. The relative graph inequality (`teams/27/discrepancy-receiver.tex`) isolates those comparisons without assigning a global degree to all sections. On one realization with a common specialized intersection, a rank error on maps costs at most twice that error times the total duration. Comparisons between separate realizations still need joint local data. The result is a finite reduction of the signed discrepancy and of the corresponding source term under these inputs.
