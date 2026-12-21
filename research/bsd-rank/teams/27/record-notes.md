# Research notes on the finite shifted test

## The criterion that survives the changes of realization

I worked backwards from the signed upper inequality in
the earlier comparison (`teams/27/shifted-charge.tex`), especially
b27sh:halves (`teams/27/shifted-charge.tex`). At the main strike zero
there is an especially transparent obstruction. For one
integral, generically onto evaluation of Euclidean lattices
\(f:X\to Y\), write \(K=\ker f\), \(\Gamma=\Gamma_f\), and
use height and rank normalizations \(t,R\). With
\(\mathcal L(f)\) the entire logarithmic index and
\(\Lambda\) the measured part at the selected primes,
\[
 \Lambda \le \mathcal L(f)\le d(Y)-d(\Gamma/K).
\]
The second inequality follows by projecting the quotient
graph to its second coordinate. It is a contraction even
when the original map has huge norm. Consequently one
needs a small **negative quotient degree** on the same
graph as the receiver estimate. A small negative section
degree alone loses the graph cost. The exact identity is
\[
 -d(\Gamma/K)=-d(X)+
 \log\det(1+f^*f)/(2tR)+d(K).
\]
A convenient strictly finite certificate is one integral
list mapping to a basis over the rationals modulo the kernel.
Project away from the kernel by the rational Gram Schur
complement. An upper bound on its volume is sufficient
even before saturating this list. Equality is available on
a lifted lattice basis. See
b27rec:quotient (`teams/27/record-comparison.tex`).

This separates two questions. What can be realized at the
receiver and on its actual local reductions? What controls
the graph quotient of that realization? I can solve a
numerical version of the first and show an obstruction to
this particular construction solving the second. The
additional graph estimate is a genuine theorem still
needed for a different, joint realization.

## Clearing the old polynomial restrictions

The elementary but useful issue in a homogeneous presentation
is surjectivity after imposing the masks. Writing \(X,Y\)
for the two width radices, the high lift gives the same
preimage rule for both. Comparing coefficients in
\(Xz=Yz'\) then gives
\[
 XK_{n-1}\cap YK_{n-1}=XYK_{n-2}.
\]
As soon as the smallest width covers the mass, the simultaneous
ranks force \(XK_{n-1}+YK_{n-1}=K_n\). A primitive row of
degree \(b>0\) sees every monomial of degree \(2b-1\) by the
two-generator calculation. Iterating the sum identity
therefore proves surjectivity on the masked module itself.
A primitive column only needs one combination producing a
power of \(X\). Arbitrary linear inverses need not preserve
the masks. The counts at both endpoints and the exact
preimage of the high mask are in
b27rec:ends (`teams/27/record-rows.tex`).

On the receiving quotient the useful identity is \(RL=X^a\)
for the column \(L\). Its alternate \(SL=Y^a\) gives an
invertible scalar at the prime of \(X\). Applying the
determinant to the first identity at long duration pays
\(a\delta M\), exactly cancelling the increase of width in
the price bound. The error from regularization does depend
on the size of the presentation. The principal price
bound does not. The proof uses the actual preimages for
the receiving intervals. Replacing these by nearby cuts
without a fixed Lipschitz price could change the height.
See b27rec:receiver (`teams/27/record-station.tex`).

For general relations the defect of the kernel rank is
the signed quantity \(u-v-b_1+b_2\), with the domain and
vertical defects having opposite signs. I used this in
b27rec:one (`teams/27/record-identity.tex`), including the actual
loss at each prime. This is the form that can also be used
with proper image or arbitrary domains under the neutral
price hypotheses. It would be unsafe to replace an image
of small rank defect by the entire target with no slope or
price estimate.

## Low contacts and a rank-preserving replacement

The first method in record-physical (`teams/27/record-physical.tex`)
uses repeated groups of low boxes on the whole presentation.
The excess of \(B+H\) over the sum of its specialized parts
is compared only once on the disjoint union of primes.
Averaging over groups pays for this excess even if the
high cost has a very large cap. The terminal identity at
low mass exactly \(u\) is
\[
 |A_0|-(q+1)u+qu-|B|=0.
\]
No containment of \(B\) in the tested cut is needed. The
result reduces to a single incidence with
\(R=A_0\cap(B+H)\). The cylinder transfer in
b27rec:lift (`teams/27/record-transfer.tex`) can use a single
spectator strike zero on its strip data.

There is a stronger direct calculation when actual charged
determinants are available on the product. It is better
to put one group of lows of total mass \(u\) on the
parameter tape, then pull the predicates back by the
clear map \(f_n\). Adjoin \(A_0\) itself as the first
predicate. The resulting \(Y_i\) have intersection \(B\)
and their codimensions sum to its codimension, including
the contribution of \(A_0\). A clear complement \(C\) of
\(B\) exists before the placements.

For a mixed cut \(Z\) intersect successively, retaining
also all the sums \(S_i\) of the previous cut with the
next cylinder. Put \(P_*=\bigcap_i S_i\). The replacement
\[
 W=Z_{\rm last}+(P_*\cap C^\uparrow)
\]
has precisely the rank of \(Z\). The successive top sums
are full by transversality. Supermodularity bounds all
the degree errors by \(d(W)\) and the cylinder combination
\[
 (k+1)d(V)-d(C^\uparrow)-\sum_i d(Y_i^\uparrow).
\]
The spectator degree cancels from this combination.
The needed upper test on \(W\) is unmarked and is paid
once. A first attempt bounding each discarded sum by the
whole positive call paid that call \(k\) times. The new
identity avoids that loss and gives explicit errors even
when the transversality and complement are approximate.
It also avoids assuming any product formula on \(Z\)
itself. See b27rec:plainlift (`teams/27/record-tensor.tex`).

## How to transport the low test at the original duration

In emitter order a candidate above the high emitter
should pay for its entire remaining codimension.
Transporting the high support by amplifying a simplex
near zero multiplies the duration by the inverse of the
strip width. This is acceptable for a predetermined
error in generic overlap. It is unacceptable in the
coefficient of the unknown intersection in the low
telescope. A different reference resolves this.

For a low box of height \(h\) let \(U\) be its emitter.
At a prime translating this box into high band \(j\),
form on the low box the taller simplex \(F\) of the
high thickness \(H_j\). Then
\[
 \langle U,F\rangle\ge(1-h/H_j)|U|.
\]
The two local simplex measurements for \(F\) and its
translate agree to small relative error at precisely
\(d_p=H_j e^y\log p\). The translate is under the actual
high simplex. Thus the high simplex itself is a permitted
local argument, giving nearly \(d_p|U|\) on the low term.
Choose \(h\) small first, then choose the translation
accuracy after the number of low rows is fixed, and take
the low positions last. The finite prime input lets the
total \(t_i\) lie strictly between \(t\) and \(M\).

On the restricted carrier the same response has
\(h_2(W_i)+t_i|W_i|-Q_i(W_i)\) small. At an arbitrary
tested \(X\) the lower charge uses
\(\min(x,y)-xy\le y(1-y)\), so only the defect of the
high reference and its directed gap to \(X\) are needed.
Telescope over joins with the measured low terms. They
fill the carrier. This proves
b27rec:rampuse (`teams/27/record-ramp.tex`),
\[
 M(1-|X|)-h_2(X)\le kM[E:X]+\rho.
\]
In particular fractional restriction has not created
an obligation to lift a sharp optimizer or a predicate
of unknown height. The argument is conditional on the
charged comparisons on that very finite list of terms.

## Keeping a single loss at each prime

At the old prime, all active branches read the same
polynomial in the digit variable. For the branches
\((p-Z^{e_i})^{q_i}\) on one cell the exact long index
in base \(p\) after a displacement by \(p^k\) is
\[
 \sum_{i<j}\min(e_i,e_j)q_iq_j+\sum_i ke_iq_i.
\]
The kernel of the displacement lies in the simultaneous
image at the chosen long duration. This is why the
two losses add on the very same branch computation.
See b27rec:branches (`teams/27/record-crossing.tex`). The second
radix moves an inactive source to active width without
destroying the common-image test at the first radix prime.

There is a second issue after selection. The local sum of
several reductions may be much smaller than the reduction
of their saturated sum. At one short duration, summing
intersections with saturated earlier sums overestimates
the loss. For example take three lines generated by
\((1,0,0),(1,p,0),(0,1,p)\). Modulo \(p\) the second
line contributes loss one and the third contributes zero
against the local sum. Replacing that sum by the saturated
earlier plane gives another one. The determinant of the
three columns is \(p^2\), and the extra length appears
at the next depth. More generally projection away from
the last short interval charges the mismatch to the
increase of the earlier deficit. This gives the valid
lower bound at the **sum** of the short durations,
b27rec:windows (`teams/27/record-prefix.tex`).

On scores one uses \(B[D]=R_p(DB)\), without assuming
that this operation commutes with generic joins.
The chord defect bounds the difference between the
charge against a bounded reference and a meet at the
short duration. The useful bound costs
\(O(Te(B)+D^2|B|/T)\) rather than \(D^2\) times the
ambient rank over \(T\). This matters after division by
the possibly tiny carrier rank. Projection by
\((X-d)\vee0\) preserves joins while decreasing towards
the shorter specialization. This is the favorable
direction for the same cumulative length proof. See
b27rec:accumulated (`teams/27/record-duration.tex`). The reverse
charge bound against the long prefix now gives the
actual determinant estimate on the same scores in
b27rec:frdet (`teams/27/record-squeeze.tex`).

## A two-sided value and the individual errors

Use the high terms in the low tests and the local loss
calculation simultaneously. At full active width \(W=w+s\)
adjoin the digit emitter of the shift. Its high join
\(P_n\) has rank \((s+f_*)/W\), with \(f_*\) the sum
of the band masses. The two-sided conclusion is
\[
 (w-f_*)M\ \lesssim\ W h_2(P_n)
 \ \lesssim\ \sum_iD_i-\sum_p X_p
 \ \lesssim\ wM+\sum_i C_{I_i}-\mathcal C.
\]
Here the errors can be prescribed, \(D_i=W h_2(W_i)\),
and each \(X_p\) is the actual measured one-window loss.
The shift disappears because the digit costs zero but
contributes \(sM\) at the first prime. For one band
tested separately, its price lies between
\((W-b_i)M_i'\) and \(W M_i'+C_{I_i}\).
This is also a useful lower price certificate independent
of the absolute terminal height of an optimizer.

For the individual prime errors I included all subsets
of the observed places among the objectives of each
high term. The price and ranks are common. Calling the
first and second charges \(Q^0_{ip},Q_{ip}\), this
bounds the sum of positive differences \(Q^0-Q\)
by the sum of the price drops. The determinant estimate
and lower price of the high join bound the opposite
error with those very price drops subtracted. This
cancellation is recorded in
b27rec:shared (`teams/27/record-residuals.tex`). It would fail
if one could use a new priced row for each subset.

For the balanced calculation I went back to the product
distribution before extremizing a single signed score.
Delete the bad set preserving the one- and two-cell
marginals. Keep the expected signed prime form fixed,
and move probability weights on triples without
increasing the expected scalar form. Two lists suffice.
Nonzero prime-power lags never pair a cell with itself.
Independent signs in the four coordinates, reversed on
the second half of a cell, give exactly the common mass
in each column and zero mean angular product at these
lags. Thus the mean scalar value is near \(k_*\nu\), and
the individual absolute errors are small on average.
This is an aggregate calculation. It is not a pointwise
recovery of the elliptic prime rotations. The original
single-list angular version remains in
b27rec:marked (`teams/27/record-points.tex`). The two-list version
and its limitations are in
b27rec:two (`teams/27/record-levels.tex`).

## Ordinary points and the remaining graph discrepancy

A positive point-line reading of \(\tau\|v\|^2\) is
obtained by actual primitive two-entry rows at multiples
of the given points. A signed linear reading is the
degree difference at \(v+\chi e_\ell,v,e_\ell\).
This gives the mixed term \(-2\tau I\) after averaging
with the same masks. The coefficient choice uses a
single list of point multiples before the last height
scale. Positive-row contacts survive by the simultaneous
doubling bound. A primitive generator identifies the
underlying integral groups after a line change, so all
ordinary finite ranks and local counts are preserved.

For the balanced profiles the coefficients of each
crossing are bilinear in the two band masses. Split
each quadrature node into two constant pieces and a
positive variable piece. This also realizes the *linear*
radix term by products, using a constant piece as the
partner of every piece. The price correction \(m_0\)
uses two constant pieces with the same frequency and
homogeneous integer pairs \((N,N+1),(N+1,N+2)\).
Their determinant is a unit. Thus the finite index does
not increase. In particular the ordinary depths can be
chosen to match the same nominal prime windows as the
fractional measurements. These comparisons use common
coefficients for the eight masks. See
b27rec:both (`teams/27/record-joint.tex`).

The ordinary contribution of one node pair to the first
node has fraction \(R_x/(R_x+R_y)\). On summing within
a band and dividing by its mass, the deviation of the
pure price from its nominal value is an affine function
of the signed frame vector. A further scalar and one
fixed point vector per band therefore match the measured
station values as well, to the stated average absolute
error. The new metric need not preserve the cost of any
arrow between two frames. This is an optional construction
in b27rec:bandfinal (`teams/27/record-bands.tex`).

I tested the tempting inference that the mixed point
lines could be put on the old evaluation while keeping
its graph estimate. In the sparse ordinary model the
graph cost is, up to small error, the sum of the negative
parts of the twists times their ranks. Almost all mass
can be placed on singletons, where this follows from
the Gram determinant of a single orthogonal quotient.
At level nine the average cost is at least
\(13\tau I/4\) to tolerance. Large pressure parameters
cannot erase this, by the two endpoint clamp and norm
comparison in b27rec:sharp (`teams/27/record-loss.tex`).

There is an exact answer to changing the metric of the
source to compensate. Keep the kernel metric and use
\(\|\pi_K x\|^2+\|fx\|^2\) as the new squared norm.
It maximizes the section degree among contractions and
makes the residual graph cost arbitrarily small.
The negative section degree is now \(2\tau I-m_0\)
to tolerance, rather than the required trace-scale
upper bound. Even allowing the kernel metric to move
does not change the lower bound on the negative degree
of the graph quotient. The proof uses only its map to
the integral image. See
b27rec:optimal (`teams/27/record-repair.tex`) and
b27rec:commonbudget (`teams/27/record-budget.tex`).

The arithmetic gap is therefore concrete. The separate
degree and incidence tests above need a construction that
also bounds the *same* graph quotient from the mixed
section action. A fresh realization would have to
retain the receiver comparison. The failure of this
particular realization is conditional on the numerical
inputs. It is not a counterexample to U or a proof of
its weak arithmetic formulation.
