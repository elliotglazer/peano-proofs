# Research notes on one actual priced leaf

The entry point is `leaf-axial.tex`, Theorem `b29lo:joint`. All the component proofs are local article fragments. This record explains several choices in the proof and the unsuccessful shortcuts.

## The boundary problem

On a width \(d\) tape put \(K=K_d(P)\), \(t=d-\mu(P)\), \(b=\nu(P)\), \(E=r|q|^2\). I am trying to recognize the pressure after centering by \(b\). It is costly to recover every subspace on every marginal before forming the product. In particular an upper offer near \(K\) need not be an upper offer for an arbitrary intersection of \(K\) with an old mask. A singly evaluated interval estimate gives enough information after spreading the couplings.

Here is the calculation I used. Place a low scalar mask \(D\) of mass \(m<t\) and make \(a=t-m\). Cover the whole parent by low boxes of total mass \(d\), beginning with the mask. On every box take finitely many overlapping angular neighborhoods and impose their buffered conditions. Their joins cover the box to small error, without requiring the witnesses to be disjoint. The prices tend to zero as the bands move left. Let \(Z\) be the intersection through the initial boxes. Use this one list for \(K\) and for the two added opposite profiles. A list reaching the comass \(b\) almost exactly gives, with \(f(X)=c(X)-b|X|\),
\[
 f(X)\ge -\Lambda|X:K|-\zeta,\qquad
 f(X\cap Z)\le f(X)+\Lambda|X:K|+\zeta.
\]
The second estimate is the same excess calculation stopped early. Starting a fresh construction for the smaller mask would lose the common operand in the next two joins.

Let \(C_i=K(P+Q_i)\) for the two opposite additions and \(A_i=C_i\cap D\). The maximum of \(P+Q_0,P+Q_1\) is \(P+Q_0+Q_1\) because the additions are disjoint. They can overlap \(P\). Rank gives \(A_0+A_1=A=K\cap D\). If \(Y_i\) are the two zero-moment offers, set \(V_i=Y_i\cap Z\). Starting at \(X_0=X\cap Z\), successively add \(V_0,V_1\). The floor on each \(X_i\cap V_i\) controls the cost of the new increment by its rank times \(b+T\) plus the error of its own upper offer. The old lower test is used just at \(X_2\). Thus
\[
 c(X)-b|X|+L_0|X:K|\ \ge\
      \max(0,E-Ta+T|X\cap A|)-\mathcal E.
\]
The two upper charges enter with coefficient one. An extra upper offer at \(P\) supplies the endpoint of the new interval. This is why the experiment uses only three upper offers. The phrase “one old test” counts the mixed price increment. It does not count the elementary estimates needed on the successive intersections or the auxiliary coefficient calculations.

The old profile in that last increment may contain rectangular scalar pieces. The bound \((1+\min(L,|I|))/L\le 2/\sqrt L\) is sufficient for a unit piece but false at arbitrary \(|I|\). I included \(1+|I|\) in the old amplitude bound for this reason. The skew calculation sees no new angular entry.

## Pricing an affine vertex with one scored batch

The initial success probability has an unwanted age factor. In a single signed direction its mean indicator \(P_v\) approximates
\[
            (b-2\alpha/M_0)(B+v(\gamma))/S.
\]
The obvious correction multiplies by \(S/(b-2\alpha/M_0)\), increasing with age. Only initial age segments are known to have easily controlled prices. Taking a complement or subtracting an event from a price inequality would leave a gap.

Put \(\beta=2/M_0,\ f(s)=\beta/(b-\beta s)^2,\ E_s=\{\alpha<s\}\). Pointwise
\[
        P_v/(b-\beta\alpha)=
        P_v/b+\int f(s)(P_v\vee E_s)-\int f(s)1_{E_s}.
\]
Here the middle join is taken on each of the underlying indicators and the results averaged. The deterministic negative term can be paid out of \(h(1-\alpha)\), which is present in every vertex needed for a wave level. With \(M_0\ge2^{38}\) its coefficient is at most \(1/256\) even at \(\sum c_i=2\), while \(h\ge1/64\). This leaves positive terms with bounded total variation in time and bounded total price over the age levels. The discontinuity at the observed age costs at most one mesh step. There is no anti-concentration condition on the age.

This removes the need to match scores at the two different threshold ranges. The selected first threshold must still work on all its own positions. There are two options for the reference. With the fourth or fresh bound on that batch one can normalize its own average. With a separate reference one needs only cross pairs between the priced and reference positions and the higher test on the reference. The independent positions needed in the crossing of a formula with the opposing masks are a separate issue.

## A single initial determinant, and the effect of shortening

For a new row use the actual preimage \(U=X\cap g^{-1}Z\) and image \(J=gX+Z\) on ordinary ambient flags. The determinant gives the increment \(d_n(J)-d_n(Z)\). Its upper bound by \(d_n(Y)-d_n(Z)\) would be circular if justified by assuming the simultaneous evaluation onto all the slots. Instead use one independent neutral tape per slot, mapping into the same flags. These independent maps give nonnegativity of \(d_n(Y/J)\). The possible simultaneous deficit is measured by \(m-m'\) and multiplied by the sum of the full durations. This is the reason to insist on the width check for each reference box.

For a crossing using a duration that varies with the observation, the kernel at the shorter quotient interval has the length of the corresponding cokernel, and that cokernel is a quotient of the full one. The error of the finite pressure estimate uses the sum of the maxima, rounded up, even if the eventual durations use a small fraction of that sum. I initially budgeted just the latter duration. The maximum-duration correction does not cost a new price hypothesis.

## The late challenger

A difficulty remained. After choosing an angular sample, one can test a fixed \(K,B\) on it, but a new \(X\) that nearly maximizes the interval call need not be a member of the same sample. Adding all competitors first would require a uniform extension theorem. Using only the mean image length also loses the information that a longer crossing is used where the short image is particularly small.

I used the following ordinary invariants. Write \(I_j(A)\) for the image of the specialization of \(A\) modulo \(B\) at duration \(d_j\), with \(d_j-d_{j-1}=\delta_j\). Let \(v_j\) be the increment of \(|I_j(K)|\) divided by \(\delta_j\) and \(z_j=1-v_j/w\), where \(w\) is the parent rank. The outgoing reduction gives monotonicity of image increments under subspace inclusion by comparing kernels. For the other estimate one needs the incoming shift. It gives
\[
    \Delta_j |I(X)|\le \Delta_j |I(X\cap K)|+\delta_j |X:K|.
\]
The same comparison with \(X\cap B\) bounds the increment by \(\delta_j |X:B|\). Merely manipulating kernels of quotient maps does not prove this second assertion. They can jump at a new elementary divisor.

Set \(c=(|X:B|-|X:K|)_+\). The full excess in an ordinary reading is at least
\[
 \sum_j\delta_j(c-v_j)_+
 \ \ge\ c\sum_j\delta_j z_j^m-\frac{Dw}{m+1}.
\]
The last inequality is \(x(1-x)^m\le1/(m+1)\) after rescaling. Here \(m\) is an integer exponent unrelated to the earlier mask mass. Conversely if at the angular observation we can use duration \(d_j\), the sum of these powers is at least \(d_j-m|I_j(K)|/w\). This bound uses ordinary \(K,B\) and no \(X\).

Products of two ordinary length coordinates can be read as linear combinations of second lattice displacement moments. Iterating gives finite linear combinations approximating each \(z_j^m\), by the argument behind `b06:yexpect`. Thus their means agree to the requested accuracy in two different sets of product readings with the same old lengths. Use the angular one first and another ordinary one, containing \(X\), after the challenger is chosen. The old terms in these two calculations are the same. This removes the angular extension to the late competitor. The old ordinary interval operations on \(X\) and the stated product comparisons are still essential.

Although the integer exponent can be large, it can be fixed before the low boxes move. The full duration bound is at most \(24(1+\sup R)(3+|J|)\) in physical units for a given high range \(J\). It is independent of the low translation. Set \(m\) from that bound and the final error. The price of the low boxes and the directed error on them can subsequently be made small compared to \(1/m\).

## Adjacent powers and the stock of centers

Composing two or more adjacent one-height tests at the full first rate would lose the required thickness. If the first frequency is \(V_i\), use \(\eta_i=(1-1/p)\log(p)V_i\). Through the last position \(s\) the actual sum of adjacent increments is at most
\[
       \frac{d}{\eta_i}(1-p^{-(s-i)}).
\]
Every step can have a strict gap. This uses up the allowed prime-weight loss. For incomplete component weights the further loss is absolutely summable and was budgeted separately. Insert zero heights at skipped positions to transport across a gap. When a single old position is between two new ones, a relation among the three dual packets projects injectively to the new source. The kernel of this projection would live on just one embedded old packet. Taking two old positions in that same argument could destroy injectivity.

For a bounded experiment we need many good centers, not a threshold beyond every bad one. First take an upper bound on the number of first colors. The quota and gap attached to a color depend on the first occurrence of that color, so there is no fixed pigeonhole bound using a single common quota selected before seeing the times. The recursion in `b29li:fixed` computes a long enough list using only earlier candidate indices and the quota bounds. To make the resulting pulse laws good against their own supports, use a fixed cover with \(N\) cells. In \(N+1\) expansions of the tested prime bound, some expansion adds no heavy cell. This handles the apparent self-reference of the good-translation hypothesis.

For the price contacts the low bands may be chosen from this stock. The scalar and four linear pulse tests suffice for the variable durations. On the individual high row all nonzero coefficients lie on the line of \(q\). Thus \(\langle vk^j,v\rangle=\operatorname{Re}k^j\) for the unit direction \(v\), and both lags lose every skew term. There is no reflection test for this application. The alternative proof with reflected short hats covers the general case of prescribed low placements.

## The corrected single column and the negative test

Shorten the high interval by four at both ends, keeping the same integrated angular coefficient. Both scalar integrals are now below half their nominal values, including after doubling the amplitude. Two positive constant boxes at opposite ends of the log line can fill the exact deficits in mass and comass. Their quadratic price allowances tend to zero. Thus the level choices need not be common across all possible later columns, and the physical width is unchanged. The profiles themselves change. The comparison to (9.7) is a numerical value comparison through the same positive part. A small rank difference would not justify replacing a profile in a test with an arbitrarily large holding penalty.

I looked for a way to get the fixed high-order interior from just the boundary estimates. The two models of `leaf-boundary.tex` keep the three upper prices and all the generic lower comparisons, including every subspace as a challenger. The extra line \(J\) contributes \(1/12\) to the interior call in only one model. The two intermediate spaces \(D=C_0+J\) and \(S=D\cap C_1\) are required to close the sublattice. Omitting them would invalidate the extension proof. The example rules out that proposed inference on submodular costs. It does not exclude an additional geometric test distinguishing the models. For the spread application the independent truncated losses have variance bounded by a quarter of the sum of squared cutoffs, which vanishes in the stated schedule. This is how the actual terminal application avoids that interior computation.

## A fixed quotient that removes the second mixture

There is a better version of the argument in “The late challenger.” Keep it at the level of lengths of actual objects. Write
\[
 P=(\bar T/\bar B)\oplus\bar B,\qquad Q=P/I(K),\qquad h_j=L(Q^{\otimes j})/w^j.
\]
The direct sum makes the enclosing rank exactly \(w\), independently of the size of the low cut. On a DVR, if the elementary lengths of \(Q\) are \(a_i\), its tensor power has elementary lengths \(\min(a_{i_1},\ldots,a_{i_j})\). Thus the old integrated power of \(z\) is exactly \(h_j\). This observation suggested keeping one length from the early sample. It also suggested a misleading step in the late calculation.

Given \(X\), it is tempting to use the excess of \(X\cap K\) in place of that of \(X\). This can fail. Over a DVR let \(B\) be the first coordinate of a two-space, \(K\) the line generated by \((1,p)\), and \(X\) the full space. The latter has zero excess with \(B\). At duration one the line has excess one. The right filtration of \(P\) uses
\[
 J'=I(X\cap K)\le J=I(X)\le A=\overline{X+B}/\bar B .
\]
The rank of the cover of \(J/J'\) is \(z=|X:K|\). The middle piece \(A/J\) has length precisely the desired excess \(e\), and the last piece is a bundle interval of rank \(w-x\), \(x=|X:B|\). Bounding \(J/J'\) by total length first loses \(Dz\) in the final estimate. Keeping its covering bundle until after tensoring gives the much better recursion
\[
 L(Q^{\otimes(j+1)})\le (w-x+z)L(Q^{\otimes j})+w^j e .
\]
The first step costs at most \(m r_d(K)/w\) in \(h_m\) at a short reading by replacing the factors individually. Hence one fixed mean of \(h_m\) suffices. The argument even dispenses with the DVR decomposition. It uses only right exactness, additivity and the rank multiplier for tensoring by a bundle, the same on the original length and the early readings. In this version the scalar moment route and the second sample are optional. See `b29ll:direct` and `b29ll:single`.

## The projected basis has all the cutoffs at once

In the unmarked case the needed lower comparison for \(W\le U\) is affine on each side of the kink and depends only on the rank of \(W\) and its height. On the actual ordinary product I can choose the projected basis before deciding which subspace to challenge. The only subspaces used to bound the two tails of the decreasing block means are prefixes in this flag. Selecting the worst prefix to a prescribed tolerance is enough. The missing incidence with the measured high offer follows from its endpoint, by inclusion. The same observation would fail without further work for two genuine predicates on the same factor.

The primitive change-of-basis construction in `b29q:flag` can retain the projected shortest basis. First use the proximal bounded indicator of `b27gr:indicator` to get a well-conditioned description of the new endpoint. Apply `b29q:flag` with this single intermediate level. Its first block is exactly the successive shortest projected flag of the endpoint in the rational case. The block rounding changes no projected length or prefix. Hence all needed comparisons can use cutoffs of this one matrix. A second comparison to a raw angular label would be wasteful.

## Ordinary witnesses inside a measured calculation

The question behind `b29lq:real` is whether one may start by using ordinary competitors, even when the target is a measured expression. One cannot infer this from an upper price in a larger class. The direction of the inclusion of search domains would give a lower bound instead. I therefore reran the pressure estimates with the ordinary witnesses built into the price.

For the determinant error, local intersections can gain at most \(T|X:\widehat A|\) over the witness when \(X\) replaces it. The subtracted generic term can lose \(T|\widehat A:X|\). These are opposite directed errors. Together they cost \(T\Delta(X,\widehat A)\), paid by the initial penalty. This proves the right coefficient even when the target specialization fails to preserve meets.

For the grid there is a second difficulty. A bound for a tensor rectangle obtained by multiplying upper estimates is insufficient when a dual interval price is calculated by subtracting two values. Choose a small total increment from \(p\) to \(4p\). Sort the \(2p\) witnesses. Each adjacent quotient has both its positive tail above \(2p\) and negative tail below \(-2p\) controlled on projected block prefixes. Grading the whole product by these flags costs at most a computable dimension error. All changed lines relative to a lower set cost at most \(4p\) per rank after clipping. That is exactly the output penalty. The two-sided comparison is `b29lq:grid`. It needs no convolution theorem for tilted predicates.

Finally the ordinary intersection of two bounded flags may have a large basis. I keep its exact height in a signed subtraction and use a rank-close bounded substitute only as an upper competitor. Pair tests suffice for the distance of the substitute to a measured meet. For instance the two directed losses into the given inputs add to an upper bound on its loss into their meet. The rank of the latter is already given by the pair. Decreasing block prefixes used to test a sorted quotient have preimage height bounded by the larger endpoint height, since their mean degree is at least that of the whole interval. These observations fix the larger matrix norm parameter before the auxiliary subspaces are known. A mixed measurement containing the bounded ordinary indicators and the elementary upper witnesses is still necessary. In particular a pairing of a generic angle table with an unrelated list of ordinary lattices cannot pass for this input.

## Averaging the signed graph tests

The horizontal energy is only needed after summing over the selected bad cells. As a result one can pay the sum of all horizontal energies. Use positivity of each normalized form at a net of rows to bound \(|b_i|^2\le p+e\). Then
\[
 2(p+e-b_0\cdot b_i)
   =(p+e-|b_0|^2)+(p+e-|b_i|^2)+|b_i-b_0|^2 .
\]
All three terms are nonnegative. One upper bound for the average over the pairs \((0,i)\) pays each with a factor equal to the number of pairs. Even the self pairs can be omitted when there is at least one such pair with \(i\ne0\). The mixed quantity in the bound is the average of products on the same observation. A product of the two averages would miss the very alignment being tested.

The trace needs another idea. A signed error in the average trace could cancel between opposite observations. On the reference alone put \(s_\pm=p+1\pm2z\), \(z=\operatorname{Re}b_0\), \(l_\pm=p+1\pm a_p\). Use the signed values \(A_\pm\ge s_\pm\) from the actual affine tests. The nonnegative expression
\[
      A_+^2/l_+ + A_-^2/l_- -2(p+1)
\]
bounds the squared trace error times \(4/\max(l_+,l_-)\), by completing the two squares. Thus ordinary upper bounds on the two tensor squares with the right leading rates suffice. Over a discrete valuation ring the required second moment inequality follows from \(\min(x,y)\ge xy/b\) for elementary lengths in \([0,b]\). The orientation is important. A lower rank estimate on reduction of another matrix cannot supply this test.

For initial systems consisting of actual restrictions and their compatible kernels, cokernels and tensor products, one can compute the short variation bounds from the restrictions themselves. At each place the simultaneously diagonalized exponents of a tensor pair are all sums. Quotient exponents of a tensor are all minima. These give the required products using the actual places as the observations. A different coupling of the places in a tensor, or an arbitrary list of new matrices unconnected across durations, would invalidate the calculation.
