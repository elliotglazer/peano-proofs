# Heights and high levels

## Arithmetic choices on the first system

At I (4.194) the affine majorant is already in the right
normalization. If B is the local speed-scaled Busemann function,
the pairing at infinity is the infimum of the normalized two-time
pairings. Thus A+c lies between zero and c−B(t)/t. Its weighted
absolute first moment is at most F/t for every t. This implies
constancy at every place in mean and makes each summand of Q
nonnegative. It is unnecessary to choose representatives avoiding an
exceptional subset of every countable product space.

My original plan for a composite expression in rays was to recover
the ray of each node as the limit of contractions at its parent.
Continuing naively costs one new arithmetical definition per node.
This becomes a real issue when the length of a term of integral
shears is a number in a PA model. I use the following invariant for
each raw term Z and rational s.

* Along integer t tending to infinity the contractions to time s
  are Cauchy.
* Their limit is within o(s) of Z(s) as s tends to infinity.

Both are assertions about distances of raw terms. In particular the
second is a two-limit quantifier pattern of fixed length. Replacing
the children by ideal rays costs o(t) at raw time t and o(1) after
contraction. For a join, the contractions from increasing t form an
increasing chain. Their valuations are bounded after clipping, and the
scalar-window estimate makes their distance Cauchy. The normalized
valuation defect gives exactly the second assertion. Undo clipping
uniformly along the rays using their displacements from the origin.
Use the radial mesh formula on a single term at a time, after the
profile has been taken if needed.

The comparison concerns products and tests. To reach a block sum of
monomials it is tempting to assert constancy by averaging over the
blocks, but an arbitrary test need not split. Instead tensor j copies
after centering. The mean number of replacements needed to make all
words have the same composition is at most b√j/2 on b equal blocks.
The centered product metric is decisive. It bounds the squared distance
by a constant times √j, hence after dividing the pairing by j the
substitution error is O(j^(−1/4)). Keeping the mean of each original
word as a shift makes the substituted array one monomial up to a
symmetry with a test factor.

A join can be expressed by sending (x,y) to x+y and forgetting
the other output. A meet sets x−y to zero. Accumulate the auxiliary
coordinates before doing deletions. For a retained block P and the
coordinates Q required to vanish, the output valuation in total units
is V(pr_(P∪Q) S)−V(pr_Q S). Forgetting the complementary block can be
computed by subtracting the restriction to that block, hence by
pairing with a coordinate indicator. This reduces all distances via
the directed calls. It uses subspace rules on the scalar windows.
One cannot get these rules from constancy of a list of numbers.

## Two height domains

A maximal admissible family is an optimization problem over all point
labels at once. Put u_i=exp(−h_i). Zero is available for a point
initially without bounds. A tensor challenge gives

    product_(i in list) u_i ≤ exp(−Q)

with repetitions. Pool prescribed lower bounds before taking their
suprema at equal points. All constraints are weak on the resulting
box. The upper tail after reading L coordinates in the objective
sum_i 2^(−i−1) u_i is at most 2^(−L). The largest objective value and
a path realizing it can be obtained by numerical bisection and choosing
children with arbitrarily long continuations. Any improvement at i
would make a strict positive difference, even when i is a nonstandard
number. This is where replacing arithmetic reals by standard parts
would invalidate the proof.

The formula for h as the supremum of the witness values now has one
domain of numerical auxiliaries. Use all places when adding witnesses
for different points, since every extra term is nonnegative. A witness
can be repeated up to a common multiplicity. Shifting before taking
powers keeps its test norm to order √j. This gives both inequalities
in averaging over centered blocks by the same balancing substitution.

For sorting the obstacle was an unbounded score. In the bounded case
a shear of a pair, followed by a sufficiently large multiple of the
direction D=(1,−1), has exactly the same cone sum as the sorted pair
with this direction. I first tried to truncate the prices themselves.
That uses the desired sorting inequality against constants and would
be circular. Instead the distance γ_N of the shifted pairs for the
original inputs tends to zero by clipping only for metric estimates.
The Busemann increment estimate needs a loss D_0 with D_0/L small. The
bound c/n_min + Lνγ_N works. The cyclic permutation of each odd spacer
has at most two exceptional classes. The further loss after dividing
by L is at most 4ν²/K per spacer. No height continuity was required.


The closure of the numerical price is

    h_*(X) = sup_a inf { h(Y) | d(X,Y)<1/a, Y numerical }.

Its infimum for the strongly convex objective can be computed over the
numerical labels. Approximations with error 2^(−2a−6) are fast Cauchy.
This covers every competitor in that metric completion for this
objective. There is a different extension obtained by including all
programs relative to each successive finite jump at successive standard
stages. Old witnesses force retention of the old prices. This second
construction gives maximality on every jointly named list but introduces
a new class of possible competitors. An old maximality witness at a
point Y has a finite Lipschitz bound, which can depend on Y arbitrarily.
A sequence of such witnesses along a convergent sequence Y_j does not
establish the lower price inequality at the limit without controlling
that dependence. I do not identify these two extensions.

## Actual finite-height cuts

Write C_(a,b) for the clip of X to [a,b] and U_t for its indicator at t.
Augmented submodularity with reference zero gives ordinary
submodularity. Splitting at s and using subadditivity for the reverse
inequality shows additivity of h_*(C_(a,b)) over adjacent bands.
A tempting sampling method would need to produce a numerical threshold
of finite price out of a statement about almost every real threshold.
A countable set of guesses could miss the good set entirely.

Instead add a small positive multiple ρ of the drop in ranks to the
band price. Bisect, always keeping a half with quotient by width no
larger than its parent's. The normalized clips now have bounded price,
and the drop in the endpoint ranks tends to zero with a modulus. This
gives a cut between the starting indicators whose price is at most

    ( h_*(C_(a,b)) + ρ ( |U_a|−|U_b| ) ) / (b−a).

Applying this to successive bands gives nested cuts. The approximation
price is at most the clipping price plus ρ, since rank drops telescope.
The middle third of [0,1] also gives density of finite-price cuts. A
score disagreeing across any of those thresholds with an indicator
costs at least 1/9 in squared distance.

For the full layer identity the functions

    p_n(P) = inf_Y ( h(Y) + n d(P,Y) )

over numerical Y increase to h_*(P). Their oscillation against U_t on
each band is at most n times the square root of the rank drop. Mesh δ
over length L gives integral error ≤ n√(Lδ). This proves one inequality
by normalized clips. For the reverse, compare rational tags to numerical
near minimizers of p_n, keeping the same bracketing in the cone sums.
At δ≤n^(−4) the distance error is at most δ plus the bounded total
penalized cost divided by n. The integral can therefore be defined by
one arithmetic supremum without issuing an unbounded iteration of
measure constructions.

## The finite problem underneath (6.144)

On each history use the restrictions J_f(B)=τ(f restricted to B).
At 0≤f≤1 their increments are in [0, rank increment]. Intersecting a
join with a level of f contains the join of its intersections. Thus
J is supermodular. These are weak affine inequalities in a finite
chart of possible B. It is crucial to list all choices first, including
possible earlier placements. The same vector of actual pairings on a
given flag witnesses every row, at every family length. For an inherited
local graph the entire chart and its defining rows must fit at the same
locality. The box with only abstract constraints contains zero, but zero
does not compute the comparison on a specified test.

At fixed N one can enumerate all multisets by increasing their entry
codes, writing at most floor(N^6/k) positions per block. The real-valued
tests for the bounds on their masses are arithmetic. A plan is therefore
a finite maximization of the weighted sum of successive gains. Ties use
one order on codes. With relative error η in the optimizer applied to
two minus this objective, the additive error is at most 2η. Using the
exact finite comparison avoids this term entirely. Numerical complexity
is irrelevant to existence here. A finite list alone would not justify
the claim if the costs were missing.

The gains have increasing differences under adjoining fresh labels by
independence and supermodularity. In detail, when P≤Q are partial joins
and U belongs to a fresh independent summand, (P∨U)∧Q=P. Couple the
same labels before averaging over all permutations. Replacing one
block by repetitions of its best next marginal gives the required
weighted comparison with a loss of at most 1/(k(k−1)) from the later
blocks, after dividing by its weight.


The full menu at scale s is included in the probe menu at s+1, with
unchanged cost because the previous history and permutation law use
only previous scales and the test uses N alone. Thus the sum of the
within-scale objective differences λ_s is at most one. The error

    6(1/k + k/√N + k^(k+1)(λ_s + 2η))

has vanishing mean over the current scale. There are far too many
histories to demand that every history have small error at one scale.
After ordering the central cells by age, compare each prefix with
one full entry including the younger region. Sum by parts against
the nonincreasing simplex weights. The error of history H has
coefficient bounded by 2(D+1)! times ρ_H divided by the product
of the previous v_i. These ratios sum to at most one and are
independent of the current and future scales. This allows averaging
backwards over the axes without a history count. The final minimizing
permutation is chosen only at the end, after comparing scales.

## Verifying the path law

For a prescribed outcome, give the target cells in all r factors
independent increments. A rejected candidate uses fresh disjoint
increments, and the prescribed candidate uses its indicated target
increments. For each prescribed label the latter lie in cells
whose first noncentral axis is the one now tested. This justifies
independence across axes of the fluctuations left after fixing the
target cell totals. One must reuse a target increment in a final
score if it was used to test the candidate. Redrawing it destroys
the likelihood calculation.

A hit in a retained bin localizes each candidate total at
2I+O(√I log N). A stretch of l=ceil(r ε^(−4)/I) factors has the
same perpendicular fluctuations as under the shifted law. In the
constant direction the standardized mean error is O(ε^(−3)/√I)
and the variance ratio is 1−l/r. The variation error is o(ε) for I>N.
Crucially the starting index of the stretch is decided by earlier
fresh trials, independently of the perpendicular fluctuations of
the candidate. For those earlier trials the expected budget fraction
is at most 1−ε+o(ε²) and its variance is O(ε^(−9)/I). Thus there
is room with probability tending to one. Under the shifted law
the lower stop has probability exp(−ε) up to overshoot and timeout
errors. A correct candidate is selected with probability asymptotic
to ε. Combining across axes and the bin gives ε^(D+1) e^(−z) p_*
per prescribed choice, and the counting factors cancel the ε powers.

The joint Gaussian calculation does not presume a global probability
space of all flags. Use only the common flat of a group or the flat
of chain indicators along one path with one extra flag. A midpoint
restricts above the midpoint of the restrictions. Integrating the
nonnegative trace excess against a cone score gives zero by the Gram
identity. Left continuity then gives zero at every threshold.
This preserves midpoint equality and distances after grading. Apply
the same argument to the upper rectangle excess to retain pair laws.
For each desired positive linear combination append its lift last
to the refining threshold grid. The earlier masses cannot change.
The Gram rule controls the error of its rounded score. Interpolate
moments on the positive integer grid to get signed moments and then
characteristic functions using Gaussian moment bounds. This is a
finite proof at any prescribed error, also for singular covariance.

Along a successful path the witness score equals the prescribed
sum of increments. The grade is full for its high cut. Use a separate
joint law with Gf to compare the common join against [H_f≥b]. The
sum of terminal directed gaps is bounded by the original gap. The
upper score tail is estimated by tilting the laws for one witness
and all its paths together. The shifted observation means are fixed
on each common prefix. Hence the tilted masses sum to at most one
per witness. Paying once per terminal path would have no useful
asymptotic bound. The number of witnesses alone is polynomial for
fixed D.

The lower rank estimate is unconditional on a matching upper estimate.
The transfer to clipped test readings and the two trace inequalities
uses equality of the normalized join rank and the lower bound. There
is no deduction of this equality from the search alone.

