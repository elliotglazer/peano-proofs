# Working notes on the coefficient price

## Starting from the failed implication

The large-join example in search-audit rules out a proof from
path and group laws on arbitrary coefficient flags. The lost
information concerns how an old flag can move to the new one.
I first considered independent copies tagged by a scalar
physical response. That would transport a single scalar price
onto a product, but it gives no reason for the necessary lower
drop on intersections of many labels. I instead vary the actual
shape of the rational column model. Keep the whole old spaces
over the rationals and take jets at each rational offset point,
with the order of the derivative equal to the age. All prefixes
of total dimension at most d are independent by Hermite
interpolation. In particular every search trial can still be
performed.

## Valuation proposal

To estimate a rank of a join of old rational subspaces extend
the scalar field to Q(X). Keep the old positions constant and
take a terminal band at X. Work entirely with degrees of primitive
Pluecker coordinates of the new family. No rank of a constant
matrix changes on extension. At an old offset plus a relative
translation, z=X-a is a uniformizer. Taylor expansion of the
old jet of order j in the moving basis has coefficient divisible
by z to the k-th power on the new jet of order j+k. Thus one
unit of valuation can lose at most one age step. This is false
for the unrelated independent columns used in the earlier
counterexample.

Take the complete terminal witness flag, ordered by decreasing
score with increasing derivative at fixed offset. Every prefix
of size i has height i(d-i), since the minor on powers from
zero through i-1 is constant and the minor on powers from
d-i through d-1 attains this degree. The one-step height is
d+1-2i. On a tensor lower set the height is the sum of these
one-step heights over all words. Any subspace has height at least
the corresponding sum on its chosen pivot words. The expectation
of the one-step height is zero and its correlation with the
first score is close to d times the mean of the first score.
This gives both upper and lower comparisons for the new high
level after repetition. The lower comparison on every subspace
of that level is the part which allows adjoining many bands
on a common array.

The column width matters twice. Each local transition sees only
the height in one column, so a single translated band gives too
small a drop. Use all shifts on a common fine grid over the
terminal interval of centers. Their number cancels the small
width. Each intermediate translated band is paired with its nearest
actual center. A slight increase of the strike makes the directed
loss of this replacement much smaller than the reciprocal of the
old witness count. This is where the overlap calculation of
b25:phscalar enters. The auxiliary variable is one proof of an
inequality on the original rational ranks. It is not an
identification with any of the original prime-gate prices.

## Additional objectives on moving levels

For an old test at threshold u use its constant level Z at
every step. The relevant price is h(P' + Z), with P' the moving
new join. At each place translating the test to cover the new
rectangle, use a nested chain of test levels on P', at thresholds
u + j/(s v). A single determinant counts their simultaneous
orders. One loses at most the largest order times the dimension
of P' intersect Z. This term is covered by starting the upper
price calculation at that intersection. The averaging over
positions is independent of the Gaussian threshold. The
terminal prediction is near one because the test band covers
the whole terminal rectangle and its age range contains the
small witness. Thus the RP difference proof should recover
test calls on the very same original join.

There is also direct late-test uniformity. At a history, each
central increment is a single added jet. Against a test flag
it sees the reverse quantile of the preceding occupied mass,
except at common jets or an earlier overlap delaying the pivot.
An earlier overlap can only delay the pivot if the actual new
jet is outside the test prefix. Its expected total cost is
bounded by N^6 divided by the available label count, even for
a test with many rational points, since each named test jet
belongs to at most one available search rectangle. Direct
collisions at the winner have a better weighted bound. Summing
over all central cells and dividing by the test normalization
costs at most 2(D+1)!/(label count times v_i). This is independent
of the first grid denominator.

For arbitrary late tests near such flags, the key seems to be
the scalar convex curve Phi of bottom-rank charges. At every
history the reference cost of a multiset is between Phi of its
mass and that value plus N^6/(label count). For a larger test
u with total excess Delta at this history, repeat a maximizing
entry over a further mass t. Divide by t before averaging over
the uniformly chosen block. The bound is the mean of the
forward difference quotients of Phi, plus errors of size
(Delta+small)/t. Convexity bounds the first mean by the
full reference mean plus t. A lower comparison directly on
the added central atom gives the reverse reference estimate.
This suggests a square-root modulus at each axis without any
exceptional set, improving the dependence of the adaptive
algorithm in this special chart.

## From the search statistic to arbitrary restricted flags

Against an arbitrary scalar flag the exceptional rank is
controlled by a determinant of evaluation on an annihilator
of the preceding probes plus the first few test indices.
Expanding the determinant at a deficient point counting
distinct new derivative orders costs at least r²/C for
deficiency r at C offsets. On a sufficiently sparse grid
this already gives the sharp upper mean on the success
statistic for any score diagonal in a tensor basis.

It was tempting to push this to vector-valued polynomial
evaluations, perhaps by choosing a basis of the spectator.
This is false for the actual statistic. Use the subspace
W of pairs of polynomials (P,D^[p] P) on a positive axis,
where p is the number of initial winning ages. Probe
observations up to this depth see two independent classes of
jets. After occupancy reaches half they span the whole dual
for generic rational labels, but on a full winner each new
jet after p repeats one of the two earlier classes. Thus the
indicator of the annihilator of W has mean one half, yet
the central success law has mean at least three quarters
up to the block errors. Generic labels can be made good
for every policy by simultaneous nonzero minors. This
test depends on the scale. It invalidates the proposed
all-scale upper bound on the success statistic even for
one original rational spectator, but it proves no such
failure on the actual restricted join.

A change in the use of the price appears to overcome this.
Keep the first (band) axis finite and use all positive
positions. Use positive replacements FIRST and the band
replacement LAST. The positive contacts are exact. There
are therefore no errors counted per old level. The new
price would normally cost an exceptional error per new
tuple, which is prohibitive. Instead split the join into
the words of the positive axes already replaced. This is
a decomposition by indices in their common bases and signs
with residual coefficient subspaces. The price becomes the
true sum of the height increments with these multiplicities.
Carry through the propagation extra nonnegative weights,
products of exp(Y_i-(1+theta)Lambda) for subsets of the
already replaced positive axes. The next step can always
use the bound Y_i/Lambda <= 1+theta+exp(Y_i-(1+theta)Lambda).
Just before the band step the weighted estimates for every
nonempty subset are tiny by one exponential tilt and the
original count of first-axis labels. A single backwards
shift per step propagates the tiny errors. The unweighted
ranks then obey the usual RP comparison.

The all-positions construction is finite. Interpolate the
jet columns on n d_i+1 points. The resulting span contains
every rational point and is invariant under all nonzero
rational dilations of the positive variables. The same
is true for a spectator diagonal action. Choose powers so
the weights distinguish all positive-axis indices and
spectator indices on the first space. Under a single
parameter tending to zero the leading basis of any first
flag separates these indices. Intersections with the
enlarged join can only grow at the special value. What
remains is one arbitrary scalar flag of the first axis
per later index. Add a fresh finite family of band labels
chosen for these scalar flags to avoid every exceptional
determinant. This extension still fits the estimated
first-axis count. Apply the search only on that family,
using the enlarged join in its grading inequality. The
original join and all enlarged joins have the same rank
within the prescribed error. This route does not try
to force the original success statistic below the trace.

## Checking the enlarged argument

I tried first to include the full polynomial family on every
axis, then realized why the band axis should be last and
finite. Its temporary comparison loses the mass of a nearly
coincident band, and this loss was paid per old witness.
For a positive axis that temporary band is exactly nested
in its single successor. This is true even after specifying
the earlier words and every sign. It is what lets the number
of old positions disappear. On the new side the price splits
over a moving jet basis although the residual coefficient
spaces for different words need not form a distributive
lattice. A triangular change of basis is legal because each
coefficient subspace is included in the one at every earlier
comparable word. The test with a plane and three incomparable
lines below the top of a threefold product was designed to
check this distinction.

Give a slice the rank in its own dimension before averaging.
The weighted cost inequality for L has the extra term for
L union the new index. Since that subset is nonempty, we
only ever need a cheap pointwise propagation for it and its
successors. One kernel atom of weight Delta exp(-Delta) is
enough. Starting one step to the left at each use costs
16/Delta per step. After D such steps the safety margin
between N^(-3P) and N^(-2P) suffices. The band-axis terminal
sum counts at most twice the original number of labels times
the number of bands, because we add only one fresh family
per inequality. The original denominator in the conditional
call calculation is kept until the last line. Using the
larger join in place of the original without the factor for
the ratio of their ranks would be an error.

At the specialization step an individual leading coefficient
basis must be adapted to the WHOLE FIRST FLAG, not chosen
at each lifted threshold independently. Insert the first
basis in order of decreasing score, eliminating earlier
pivots and keeping the first available coordinate in
mixed-radix order. Taking the initial forms keeps the
triangular table of pivots. Dilation by a common nonzero
rational acts simultaneously on the lifted levels and
preserves the positive-position enlargement, so it cannot
change these intersection dimensions. At zero the dimensions
can only increase. The proof needs only scalar positions
on the first axis after this specialization. It permits
different scalar flags for each later index. The new labels
for a given inequality are certificates in rational linear
algebra. They never have to be loaded on the physical tape.

## A direct proof of pair calibration

My first proof compared the two positive-part calls of
X+tY and X−tY, subtracted the matched mean of the second
term in the difference calculation, integrated both
inequalities and used the parallelogram identity. Equality
of the two squared marginal sums removes the one-sided
error in the sum law. From there one can interpolate
mixed moments and use Bernstein polynomials. I dropped
this as the main argument after finding a smaller direct
comparison, which also works with just one matched marginal
in one direction.

On the pair table a maximum of p positive-slope affine
forms is below its lifted maximum with directed error
3 alpha + (p+3) nu, after checking the two lower tails
and the sign scalar. One may use a separate auxiliary
difference flag to compare each form with the upper
test. For an arbitrary Lipschitz function phi, add
m times each of the two marginal squares and approximate
by the maximum of the affine functions with values
phi(a,b)−m(a²+b²)+2ma x+2mb y. Subtract the matched
marginal squares. For a nonnegative observer against a
function of one matched coordinate add only m y², using
slopes psi(b) on x. This gives the upper estimate without
knowing the first marginal. Subtracting from the first
mean gives a lower estimate with just that mean deficit.
This last distinction matters for a spectator. Its full
call calibration can fail by a fixed amount even though
the scalar mean is recovered. A direct sign calculation
still gives the required mean.

In comparing to IX, a fixed upper clipping bound alone
does not control the second moment of scores far below
zero on the normalized join. Use the same exponential
inequality at each additional alpha of depth, gaining
exp(-alpha Lambda) each time. The resulting second-moment
bound uses a finite geometric sum of polynomial weights
and has no factor of sqrt(n). This was unnecessary for
the double-clipped pair calculation, but is useful for
the one-sided clip in the statement of IX.

## Horizontal rows and color sampling

For rows at varying rational points the high cut is an
intersection with the fixed join. Its dimension can jump
up under specialization in the point, so choosing labels
one at a time to maximize each first union is not enough.
Use independent indeterminates for the rows and the
ordinary rational rank on the full construction. Keep
every minor needed to specialize each kernel and image,
including all the permuted tests. In the function field
permuting variables preserves every such rank. The
simultaneous grid specialization therefore preserves
the permutation assertions on both actual arrays.

The difficulty with an arbitrary color pattern is accounting
for the number of colors when adjusting random counts. I
first repeated the usual exchange with independent colors
and restored the prescribed counts. This leaves a sum of
square roots of the multiplicities. Instead at time t
activate each prescribed color independently with probability
t in its own position, and use b² extra whole rows, each
active with probability (1−t)/b. The derivative is a difference
of marginal gains, with the background omitting one row.
Replace the row in each gain by the same unused row. The
positive gains only decrease upon restoring all rows.
The negative ones debit the probability of that omitted
whole row, at most 1/b. One can then grade the intersection
with the single fresh row one scalar coordinate at a time
and obtain a pressure inequality on actual rational
subspaces of the color space. There is no area tolerance,
and no restoration of prescribed multiplicities at t=1.
The rank error no longer depends on the number of colors
or the number of tests. The number of positions, degree
of the specialization polynomial and physical scalar checks
still do depend on the finite requests.

## Numerical checks and changes

The first check script tried to call len on a generator
after converting its contents to a list in the finite
difference routine. This was repaired by returning the last
difference index in the nonvanishing case. The script then
passed the primitive minor, interpolation, nonsplit tensor,
conditional affine and sampling tests. I added nested
determinant losses, weighted propagation on reduced two-word
systems, multiple site erosion and the two ramp directions
for the binary charge. The final run is recorded verbatim
in priced-results.txt. The few-dimensional runs exercise
the algebra and signs. They are not estimates on the huge
parameters needed for the Gaussian approximations.

The names b12:prank and b12:pmesh were already in the point
descent. The new names for the section and the offset bound
are b12:pranksect and b12:poffsetmesh. The scalar age
rounding description was also corrected. A uniform sample
is rounded to a run of e cells, not first to a single
cell center, to give m distinct age values on the exposure.
