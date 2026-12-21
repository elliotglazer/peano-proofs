# Points and vanishing, mathematical notes

## Which inequalities are actually needed

The assertion U at a short integral equation excludes a positive
independence certificate of size j+1 together with a nonzero Taylor
coefficient of degree j. I use m for the first successful coefficient
and r for the rank. The contradiction has m ≤ j < r. I worked backwards
from the comparison of scores to avoid attributing to the analytic
input estimates which are not used.

The layout calculation in `teams/13/proof.tex` has a useful asymmetry.
In −2 E Q both angular terms have *positive* coefficients, 4 and
4η²/3. Thus only a lower clipped estimate is needed. It is tempting to
keep both signs in the unclipped case for the central-strip argument
and drop the other angular cases with positive sign. This would still
require two rather different geometric witnesses, and would not
capture the strength of choosing a single numerical comparison first.

An initial idea was to apply the usual absolute triangle estimate to
the positive deficit C=A−1−∇H. It fails twice. A Laplace estimate at
real σ of order 1/σ gives a local estimate of order X when σ≈1/X.
Also the analytic domain of the power series centered at 3 certified
by positivity need not contain any fixed interval σ+i[−d,d]. The
needed repair is in `b28:uminus`. Multiply the *exact* Euler polynomial
by the moment list of C+1. The identity through degree n involves the
Euler coefficient of degree n+1. Do not project the coefficients yet.
For k≤n the unit covers the unknown sign beyond Z since the absolute
tail is at most (A+2) exp(−Z) ≤ 3^(−n−1). Team 30's finite positivity
inequalities now control moments through J at 3−σ/2. The resulting
large bound on the shorter integral from 0 to Y is independent of Y.
This bound holds on a half-plane and permits continuation on a chain
of small disks of decreasing width. The polynomial used at this
second stage *is* projected and its low Taylor terms are removed
using the known coefficient failures. Division near zero now gives
a uniformly bounded remainder after subtracting the pole. The
normalized fourth power of sinc only uses frequencies within the
short vertical interval. Positivity gives the absolute local
integral estimate needed here.

Even this does not directly control individual triangles. One can
concentrate an arbitrary integrable function on a very short interval.
Write P and Q for averages at ±s and ±2s with h/4 ≤ s ≤ h/2. Then
H−PH ≥ −A/2 and H−PH ≤ A+PH−QH by the one-sided inequality at
x,x+s,x−s. The decomposition PH−QH=P(1−Q)H+Q(P−1)H bounds the
difference by local integrals, because P,Q commute and have densities
at most 2/h. For steps smaller than h/4 use twice the second difference
identity at a=h/2 to reduce integrals to the available steps. Applying
the small-step difference to H−PH costs a constant independent of
the tested horizon. This is the reason for asking for the range
[h/4,h] instead of one fixed length.

The order of construction matters. Fix h and the vertical constant
first, then the analytic and layout constants and one permitted
trace-zero prime. Calculate the old triangle horizon, use a longer
target X, and compute σ, all disk bounds, Y, J, n, Z and the required
coefficient precision in that order. Only then maximize the rational
deficiency on a mesh using the Euler table and the spherical
quadrature. The witness at that one maximizer gives all the required
lower bounds, since the tested expression is a numerical one. The
cost of higher powers and the exceptional set must still be restored.
The constants must be uniform before the prime and maximizer. A
large allowance chosen after seeing the worst value cannot serve.

## Where lifting enters the sweep

A common-section lift to low prescribed centers is convenient, yet
the image of the evaluation after tightening other masks can be much
smaller. At a fixed slot and threshold there is nevertheless a canonical
actual return C=L+(B∩L⁺). Here B is the image subject to all the other
masks, the earlier already tightened and the later still old. The key
independence is from the draw at the slot itself. C is nested by
intersection and sum, and the relative difference of two successive
masks is seen in the interval [L,L⁺]. No independence between different
returns is available.

There are two distinct telescopes. For a comparator X restrict the
section by the inverse image of X and tighten the masks. The rejected
ranks at each threshold can be summed along residue classes modulo
2D/s to recover the layer integral of C against the low comparator.
The one-way image error counts just the excess outside that comparator.
For the second telescope take the actual masks at the *old*
threshold on each step. Summing the rejection of C against the target
at those offsets gives the other quadratic term. Using the new
threshold in both telescopes changes the endpoint term. The discrete
identity used in the second calculation is valid also at v=−D−s,
where (v+D)(v+D+s) vanishes. The signed test dispenses with this
second calculation and uses directly the linear functional on each
high grade. Both versions keep the high and low trace corrections.

One can obtain a high inequality by choosing the largest maximizers
of a supermodular objective with fresh-mask expectation. This handles
adaptivity only after a replacement payment. It also has two endpoint
errors. A positive signed prefix on a neutral chart may have a large
positive advantage at the empty endpoint even after all denials.
A prescribed chain can instead use the interval support test with
slope equal to mean denials minus degree. On combining the two
endpoint calculations the residual multiplier acts on the *departure*
of the actual grade length from (W/T) times the full grade length.
Bounding the multiplier times T before this combination can discard
the useful cancellation.

## Losing rank at the lower slots

I first tried to bound each of the lost erasures separately by the
entire duration times the missing rank. When they are all images on
one prime their joint loss costs only the common depth times that
rank. On the other hand using the remote durations in this argument
can lead to a circular choice of width. The prescribed remote
comparison uses the high and named low cuts directly. Reserve the
missing-rank payment only for ordinary reads and the signed score.

For the width increment, the local image of the radix inclusion lies
in the suffix after depth (w'−c)/b⁺. The relative image length between
C and Y is at least that of the projection onto this prefix. Thus
d_W(Y)−d_W(C) gains at least that depth times the lost rank, less the
negative part of the reference quotient degree. An estimate on each
absolute degree by a whole-slot error would fail for one lost rank.
The reference degree lower bound follows from a generating integral
map with nonnegative quotient degrees when it generates the correct
inverse image of Y. Saturating the kernel before comparing degrees is
essential. The construction still requires the named prices at the
larger width. It cannot be used to transfer a chosen inner product
on the coefficient vectors into an unrelated paired degree.

A different option is to retain the actual C throughout. The motion
test with a signed scalar tilt loses the positive part of (ζ−H) at
a missing rank, while excess outside the named center has a separate
charge. The second moment alone gives the smaller of 4r/√S and
16r²/(H S). The latter is decisive outside the first 4R of a log
band, yielding total error of order rBR/L. Discarding H at the start
would have lost a factor of order B over the full band.

## Scope

The implication in `u-main.tex` is conditional. In particular the
signed low tilt is a sufficient test requiring its own paired price
inequality. It is not a consequence of the first-power comparison.
The original motion and storage proof may use the analytic reduction
independently. A numerical collection of desirable scores does not
certify simultaneous arithmetic images or a joint distribution of
crossing readings.

## Why the second reduction changes the weight

Team 30's signed window calculation has one bandwidth, slope
−1/√2 and unit clipping radii. Its prefactor may grow like
D exp(δ x) as a function of the lag x, with h and D fixed *after*
choosing δ. Applying the earlier clipped reduction to that result
would lose precisely the uniformity needed to choose X. The fix
is to change the rank comparison as well.

At a prescribed small real ρ it suffices to estimate
F′(ρ)/F(ρ). Take δ=ρ/8, σ=ρ/2 and use the single bandwidth h
in the finite moment argument. The positive deficit is now
A exp(δ x)+V_h(x), where V_h is the elliptic triangle. The norm
for its generating function has to be taken at 3−3σ/8. At
3−σ/4 the pole of A/(3−δ−t) lies on the boundary. The propagation
error needs a further factor h² before dividing by T_h. With these
changes the possibly enormous constants enter only the required
cutoffs.

A sharp truncation of the exponential weight would not produce
exactly those triangle observations at the terminal boundary. I use
the autocorrelation of the truncated exponential convolved with a
box of length h and a second box of fixed length 1/8. The respective
box normalizations are the square roots of their triangle transforms.
The first box produces exactly V_h and the second gives well-behaved
positive cell profiles. The difference between the resulting kernel
and exp(−ρx) is bounded by 4 exp(−ρT/2) exp(−ρx/2) at every x where
V_h is nonzero. The positive moment estimate at σ controls its
absolute integral independently of T. Only after fixing this bound
do I choose T. A single numerical minimizer of the exponentially
discounted triangle suffices.

## Realizing the exponential profile

For the last cell the normalized exponential times the profile is
first increasing and then decreasing. I checked this from the
convolution of the two boxes by differentiating before and after
the smaller endpoint. On earlier cells the same function is
increasing. A uniform random upper level therefore selects at most
one subinterval per cell. Its deterministic weight is a multiple
of exp(−x/2), exactly as required for the station mass. The
expectation equals the desired smooth profile. Cells can be sampled
independently. There is no same-cell prime pair since log 2 exceeds
every cell length. For the subtractions, all same-cell products
together cost O(ρ).

I initially expected a problem with the logarithm of the shortest
slot when h is extremely small. In the actual estimate n_i already
contains the factor ℓ_i, so the product ℓ_i log(2/ℓ_i) is bounded.
The vertical height contribution of a fixed coefficient family is
damped by translating every log frequency by x₀, whereas the two
products and the branch variation term do not change. For generic
products the coordinate-grading argument improves this. The
coefficient heights can be taken to be zero at x₀=0. The
projection inequality on specialized masks is a separate result,
provided by team 17 under specific purity assumptions.

## The scalar obstruction

Mean scores on two widely separated cells can manufacture a very
large positive preimage gain by using opposite signs. In a common
scalar arithmetic model the same means occur in the crossing sum.
Removing all the means gives the exact difference
−K_Q[J times the mean]. Thus a coefficient method confined to the
mean cannot supply the missing gain. This is also why concatenating
the positive-gain block in team 18's example with a separate cheap
set of velocity labels does not work.

To control the scalar remainder without assuming a smooth sign
along the cells, I retained the residues in the Dedekind contour
calculation. Pair the second primitive with the signed jumps of
a step profile in the two arguments. The zeros then contribute
nonnegative squared Fourier coefficients. For near-zero poles
subtract both the constant and the linear Taylor terms of the
exponential before dividing by the squared ordinate. This avoids a
lower bound for the first nonzero ordinate over a variable field.
The term at the origin contributes half the square of the integral.
The remaining vertical-line estimate decays exponentially in the
distance between cells. Consequently its total price is controlled
by the sum of the *squares* of the cell variations, even for wildly
changing signs.

For cyclic ray characters, using a global quadratic bound on the
logarithm of the holomorphic function on a disk centered at two
would give a bad high-frequency integral. Instead use the finite
disk factorization of Z at a radius R much larger than the height.
Its holomorphic logarithmic-derivative remainder is O(CR). Remove
its affine interpolation at 2+it and 3+it. The error is O(C/R),
and for each pole the divided difference now has a denominator
of degree three. On the two interpolation lines the original
function is controlled by the Euler series. All zeros of the ray
factor belong to the single field product, so the unit zero count
from Z applies. For a complex profile the odd imaginary jump at
zero is retained. Its sign kernel vanishes on disjoint cell
measures of total mass zero, leaving only neighbors. This yields
the cyclic estimate independently of the original growth constant.
A difference of induced characters would reverse an inequality,
so I use only sums of the stated positive test forms.

For the original two bands this gives an actual exclusion of
balanced pure-grade configurations over abelian fields when the
cyclic discriminant costs and the extra errors meet the displayed
threshold. The calculation includes the copy band, all originally
retained directions and the scalar subtraction. It does not
exclude a nonabelian realization, a growing conductor outside that
inequality, or nontrivial subquotients in a nominally single
coordinate. The current one-band result still needs the centered
point inequality in `b28:uexppoint`. The exact leading term one
would get from copying just the two Euler velocities cancels in
this inequality. It leaves the entire 2r gain unpaid.


## Combining the two signs with the new arithmetic tape

The single-sign argument is still useful for more limited arithmetic
input. On the joint arithmetic library there is now a shorter route.
I first tried to bound the vertical loss by specializing priced visible
masks directly. Degree need not be continuous under rank approximation.
The correct comparison transports rational cuts chosen at the reference
width and compares ranks only on local intervals. In addition the
image can have a quotient of negative degree if the chosen width
is below the box mass. For the two boxes the total correction
sum of m_i M_i is at most 100 h² since h≤1/8. The new proof in
`teams/06/tapes.tex` combines this correction with the generic
rank defect, the early kernel, and a joint local comparison,
including the price at the transporting prime. In particular
`b06:tsigned` already obtains both signs with clipped radii for
arbitrary short lengths, at a bound independent of their lag.

I used the two signs in `b28:utape`. Each clipped angular term is
independent of the midpoint amplitude, so the separate independent
amplitude grids can be averaged before extracting the two inequalities.
Higher powers cost 9×76 for the scalar and 76 for the clipped angular
terms. The full bound at every mesh point then gives the rational
orthogonal mixtures of `b07:one`. This reverts to exactly the
precision of `b18:oneprecision`, avoiding the positive moment detour
in the two-band version. A larger omitted set only drops nonnegative
summands. The linear one-band variant uses the same tape at slope
−1/√2 with no higher-power crossing assumption.

The existing coverage of the source library must be checked on the
chosen joint evaluation. I have not treated positive bandwidth,
closure of that library under the requested operations, or validity
of an arithmetic implementation of a later point register as automatic
consequences of the scalar trace inequality.


## First index, lower failures and transient readings

The radius-eight condition was imported to control all Taylor errors
simultaneously. I initially thought the success at the least index
should be enough once a continuation to the center is known. It
need not be, even with an entire polynomial. The actual predicate is
a strict comparison on a Taylor polynomial whose length grows by
one at each successive precision. A success can disappear. At index
zero a factor 1−w with w=(3−z)/3 annihilates the true value while
a late added term of size 2^(1−u) gives a successful reading at u.
At index one the sparse perturbation of (1−w)² in `b28:udisk`
even keeps all the constant readings below the failure threshold.
The examples test the algebra of the predicate. They are not
Euler series.

At positive first index all constant readings fail. Subtract
successive unrounded readings. The result is exactly a single
coefficient times (−3)^K. Since their errors are at most
2^(−t−K−3), this gives a bound with radius six from the first
tail index onward, with no modularity premise. The remaining
question is whether the first successful derivative is transient.
The binomial identity [3m] a(k,m)=−[k−m+1] a(k,m−1) gives
summation by parts with the explicit combination
3m d(m,u)+(K_u−m+1)d(m−1,u). Its distance to 3m c_m is bounded
by 2^(−u) plus the small row errors. Testing this new combination
once at any suitable u is necessary and sufficient for nonvanishing
under those lower failures. The success itself forces this when
4m≥K_u+3. In the application to a true curve, I don't know how
to prevent cancellation for all remaining u. The positive-index
argument in `b28:upositive` keeps the power-of-two choices of M.

## Selecting a scale from the hinge

A separate route avoids continuation across the center even at
index zero. For U(x)=2H(x)/x² the triangular bound on all short
pairs gives uniform boundedness and controls variation between
successive log lengths. I considered using length scales indexed
by powers of two. This fails because raising a ratio of two to
the power 200 never makes the ratio approach one. Use all large
integer M instead, keeping the layout mesh H a power of two.
The ratio of successive lengths is now at most 1+1600/M.

A small value of the radial derivative ρ F′(ρ)/F(ρ) is a small
average of U against the gamma density ρ³x² exp(−ρx)/2.
Both tails can be bounded before selecting a prime. Approximate
U at each available node and choose a minimizer. The main
angular self term is −U(L)/2. The second copy term is suppressed
by P^−2, and the crossing by P^−1, so the elementary large-step
triangle bound suffices there. Uniform clipping estimates still
come from the two-sided short tests. There is no long elliptic
rectangle hypothesis in this argument.

For m=0 one sufficient check at a single inner point is obtained
by Abel averaging the exact Taylor partial sums. At ρ=3a it uses
a geometric average of the original rational d(0,t), with the
missing initial Taylor sections and all roundoff charged. Even a
lower asymptotic order strictly smaller than 1/64 for this average
would suffice. The proof of the radial implication uses the open
disk bound of `b04:open`. The synthetic traces in `04/alternative.tex`
are a reason to retain a separate hypothesis on the center.


## Matrix obstructions and the complementary subspace

The cyclic estimate bounds a real scalar quadratic form whose
Frobenius kernels are single characters of cyclic extensions.
I first applied it separately to coordinates of abelian branch
functions. The common Hilbert matrices in `b17:retmatrix` allow
arbitrary noncommuting score projections after averaging the
branch permutation over places. In parallel `b17:retmonomial`
now records the full monomial group case. In `b28:umatrix`
I retained a chosen invariant part only, with an upper estimate
weighted by the squared norm actually present at each cyclic
field cost. Orthogonality removes cross terms, and the complementary
positive products are carried explicitly. It is essential to
project before adding omitted arcs, because these omissions need
not preserve a separate projection by evaluating an individual
place. For a full conjugacy average the projected product has
modulus at most one. The scalar one pays for the completion.

The complement cannot just be discarded. If it is supported
at prime powers at most D, its whole upper cost is proportional
to sqrt(D) B²/L by partial summation and the profile norm.
For D=L this is negligible. More generally an upper bound
c(p^k)^(-1/2−ε) outside the short part adds O(c(1+1/ε)B²/L).
If Frobenius products at large separation vary on an arbitrary
unrepresented subspace, these estimates give no uniform
obstruction. All the induced tests are positive sums. A difference
of induced characters cannot be estimated by subtracting two
lower bounds.

## Overlapping high reads

In `b12:rhigh` the extra endpoint loss of optimizing against a
reduced collection of coefficients is bounded by the sum of
the ambient durations times the lost coefficient capacities.
A stepwise improvement based on expected proportional rank
would be false for arbitrary projections. What does telescope
is the increment of each full image on the actual nested high
cuts. Thus rank T times duration s_r can be replaced by b_r,
the rank of the entire image. One should keep the largest b_r
first even if these are not the longest readings. For the
joint pressure use one fresh coupling through the chain,
bounding the adaptive increment by the full joint image and
the endpoint increment by the sum of all except one full image.
The omitted member can be chosen once per active set in the
fresh calculation. The actual section draws remain independent.
In the final budget the endpoint cost alone has multiplier W/T.


## Growth, the integer scale, and one point comparison

The transient-success polynomial only disproves a purely formal
inference from the translated readings. At the actual radius-eight
bound, all terms of order at least K_t after translation cost at
most 2^(−K_t) M_8. Since K_t=bit(M_8)+t+4 this is less than an
eighth of the threshold even after the rational row errors. Every
success persists. A witness j,t still need not be at the true first
index. Instead form all the outer constants at the smallest passing
m at u=t, choose the dyadic parameter M, the eligible trace-zero
prime and the final analytic horizon, and then one v>u by the
one-row lemma. If a smaller index passes at v, start again there.
Each discard decreases the index, so j+1 trials suffice. This
removes the apparent dependence of analytic precision on a future
choice of prime. It does require either point hypotheses on this
finite stopping trial or an independent choice of a first index.

The preceding Abel proof selected M through adjacent integers
because only a central average was available. The general growth
bound gives both signs of the finite rectangle inequality at the
chosen M. With L=(M q_M)^200 it bounds the mean by
m+2B_0/L+2C_1/L². The constants are fixed before M and the
horizon-dependent Taylor row afterwards. No floor approximation of
a dyadic model is involved.

On a quotient by independent ordinary masks, take differences of
the two reductions modulo the sum of both mask images. Order the
frequencies downwards and add one source block at a time. Previously
adjoined blocks are zero on the new outgoing equations. This keeps
all first powers even if infinitely many potential incoming
equations use the same coordinates. Only the joint outgoing
deficiency costs anything. In 321 of 500 finite binary examples one
would get a false dimension bound by charging no deficiency.
A possible neutral source of the quotient is its canonical unmasked
evaluation. Its nonnegative degree gives no useful gain since its
width exceeds the output rank. The needed lower estimate pays for
the extra width and leaves the rank gain.

The separate kernel criterion avoids that surplus but still needs
genuine points. Put height (8+4 times a quaternion coordinate)
times exp(−x/2)/l on the long interval from −l to 0 and vary the
coordinate through four choices. The average product of the two
bracketed heights at a displaced pair is 64+4 Re(h_p^a).
Hence the scalar term cancels the hyperbolic volume, and the
elliptic defect is K_E itself. Choosing the widest local kernel
uses only the local ideal comparisons. Take the source width
strictly between μ+1 and μ+5/4. Then the resulting generic
kernel has rank near one and negative degree at most m+1/16.
A lower bound r−1/2 on that same kernel would suffice. I have
no proof of the latter from independent points. In particular,
neither changing the width nor using a height bound on ordinary
kernel equations establishes this lower bound.

## Direct interpretation of the chapter construction

The root concern is the difference between a numerical list
of tests and a collection of formulas whose complexity grows
with the list index. In a conservative end extension of a
countable nonstandard base M it is impossible to demand full
countable saturation. The type avoiding each member of a
bounded but externally infinite initial segment witnesses this.
What survives is the positive graph theorem on named joint
tables and all M-finite prefixes. For weak bounds on a maximized
degree, a positive lower bound can be read by one auxiliary
witness at every accuracy. For an infimum of negative degree
and distance, a strict violation of its lower bound needs one
actual representative. This turns pointwise envelope convergence
at rational centers and times into one numeric induction predicate
at each column. It does not enumerate all regular competitors.

To avoid differentiability of a limit against an unknown competitor,
first freeze the list of smooth moment directions in the column
proof. For each direction and any fixed small ball, finitely many
points on a short geodesic have sum of symmetric chord defects
bounded by twice the Lipschitz constant times the speed. Hence one
has small defect. A smaller ball preserves this estimate and every
shorter chord also works. Branch over every candidate and repeat
for each direction. The resulting finite list of centers works
for every competitor in the distance bound, though each may
require a different one. Jensen with the opposite directions
reverses the usual inequality up to the summed defects.

The optimizing flag X on the right of the barycenter inequality
must be eliminated with a positive quadratic remainder. Simply
inserting an envelope lower bound loses this remainder and leaves
an error proportional to epsilon times d(X,Y). Instead use strong
convexity to get the whole gap d²(X,Y)/(2t) at the old calibrated
center. For the law of weights proportional to |z|² take the
center at time t/S along the old gradient. Its unnormalized weight
is S. This detail gives the correct coefficient a in the moment
law. The second law uses time t and gradient b. In both applications
keep the Euclidean variance term from Jensen interpolation.
The residual error is O(t)(d(X,Y)+t) after division by t. Completing
the square leaves O(t²+t epsilon²). First fix the chord menu, then
epsilon, then t, then the common stage on the finite menu. This
avoids passing to a free filter on arbitrary sequences of competitors.

For the frame averages a determinant shell is easier than choosing
a system of invariant probability measures. Use ordinary matrix
volume on determinants in [1,2] and one canonical oriented reduced
basis. Consecutive Gram--Schmidt ratios t_i are bounded by 2 and
have density bounded by the product of t_i^{i(m−i)} in logarithmic
coordinates. Dividing a lattice count by R^m gives a dominating
product of (1+4/r_i) on the shell. The worst exponent loss in a
monomial is i(m−i)/m. The residual positive exponent gives a
uniform arithmetic cusp estimate. Unfold one primitive column x
by reducing the remaining block in dimension m−1 and the top
row modulo integers. Its two radial scaling factors cancel. This
gives a constant times R^m for the primitive mean and hence for
the whole mean. Take the large-ball limit on the truncated domain
to read off the constant. The proof requires neither a Haar coding
scheme on arbitrary sets nor an externally evaluated zeta function.

The concrete simultaneous pressure target is II a:finite 21832–22037
over the growing field and all listed shared translation graphs,
then a:app:finite-feasibility 19966–20321. One can instead prove
the latter for initial lists of length exp(d^.0007) in the given
numerical presentation. This saves the difference between the two
list exponents, without changing a single per-expression bound.
Q7 means the joint hull of the whole vector from one previous
history. Choosing separate histories for each coordinate would
allow an additional unproved operation. The theorem on selection
does not create this shared history. The geometric field costs and
fixed packet labels alone also do not create it.


## Source row and column inequality

The direct target at the output of the chapter argument is rank.tex
1748–1776, u:arith. With general G, the arithmetic short test and a
trace-zero prime available, this target is sufficient on arithmetic
names of arc laws. A possible hidden assumption in applying
b13:source directly would be the ability to read an atomic mass at
a grid boundary of a limit law. Instead use the finitely many
characteristic functions and bin products at the unrounded true
origin and lag. Take a finite approximating table from the joint
arithmetical name of an arc once its moment bound and all these
tests hold to H^(−150), rotate that very table for the other
trace-zero origin, then apply the atom rounding. In particular
it is unnecessary to postulate a measurable family of maximizers
over real cuts. The layout chosen by minimizing the resulting
rational score may be used in both source gain inequalities.
The common law must still precede this minimization.


## Recovering a growing list of costs

There is a quantifier trap at rank.tex 39390–39404. For an
ordinary finite list it is legitimate to iterate the proximal
steps and keep every output invariant under k. For a list whose
length is an arbitrary model integer, the obvious induction
predicate would assert existence of an upper witness satisfying
every scalar invariance condition. This introduces a universal
quantifier over upper parameters into a graph test.

The workaround is to ignore symmetry during that induction.
Require only simultaneous recovery of the first i costs in the
given class. This is arithmetic by the positive graph theorem.
At a successor choose one recovery of the next individual cost.
With t the larger of 1/f and the distance to it, the previous
representative moves infinitesimally on taking a proximal step
of time t for the next test. The d1 contraction against each
of the commuting automorphisms preserves the old upper bounds.
Having one joint recovery V, go back to the original invariant
representative G and take a single step for the sum of all
tests with t chosen from the distance between V and G. This
recovers the sum while preserving invariance, and each term
must attain its individual relaxed lower bound. If H is needed
and all tests have zero bound in both directions, start with
an invariant H-recovery. Nonincrease of H is needed only in
the last step.

For that initial H-recovery there is a useful distinction.
The maximizing cut for the positive square perturbation is
fixed before testing a scalar. Changing the slope by delta
costs at most delta/epsilon in length, and the transfer
inequality at half this cost forces every digit image into
the new cut. At the same delta each moderate digit expansion
can be summed as one legal array. Then send delta through
the entire base list of inverse powers. No enumeration of k
is used. The integral action, the degree comparison into the
enlarged target and the preservation by the radix remain
geometric inputs.

