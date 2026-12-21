# Working notes on local answers and simultaneous selection

The hard case is a short list of tasks with arbitrarily long rows. In a
nonstandard model even a single row can be much too long to have one
internal answer table. Pointwise existence of a minimum, followed by
finite choice, would already assume something stronger than locality.
Here are the reductions and the obstacles I found while working through
the source argument. The final statements and proofs are in `teams/08/proof.tex`.

## The finite argument

The resource to control is the number of old bundles needed at the
*last* feasibility call. Computation time and internal list lengths can
be vastly larger. For example the barycentric search can run on the
simplex of all joint candidates. Its dimension never enters the final
feasibility call.

If every choice fails, attach to each joint choice x a single failing
list. Projecting the dual contradiction to its new comparisons gives a
probability law on at most r replacements. Its mean improvement is
strict on the old part. Both bounds on each cost count together as one
bundle. Adding self-replacements with total weight η/(8K) puts mass at
least p = η/(8Kn) on each task, preserving improvement by 1 + η/2. The
number of old bundles attached to an atom is at most 4(r+n). This works
even when the background is unbounded.

### Rational stationarity and a support problem

Let A send the chosen mass to the current sites and B to the replacement
sites. An exact real fixed point produces a product P with AP = BP.
An exact rational fixed point is an unjustified extra assumption on a
polynomial self-map. Even on a segment the map x ↦ 1 − x² need not have
a rational fixed point. The map used here has the further structure of
a product of updated marginals, and only an approximate fixed point is
needed.

An initial idea was to run the product recursion with the approximate
P unchanged. The factors of the next random product are divided by
selection probabilities qᵢ(a), which can be as small as p. Its mean
would be a product of the biased marginals (BP)ᵢ(a)/qᵢ(a). The estimate
on the variances then centres at the wrong point. One could try to
choose the initial mesh extremely fine as a function of the entire
iteration. A direct correction avoids tracking those biases.

Couple BP to AP independently within each task, leaving the common
mass on the diagonal. Restoring the mean of Bμ by applying the
transition matrix deterministically may destroy sparsity. For example
a unit at one site can have to distribute among an arbitrary number of
new sites even when only a very small fraction moves. Instead sample
one destination per site, moving the entire realized mass of that site.
Each realization preserves mass and does not increase support. The
expectation is AP and the expected ℓ¹ change is at most ‖AP−BP‖₁.
Zero source rows can be left alone. This is the correction in
equation b08:transport.

### Variance, compression and the final choice of a point

Using n independent groups makes the selected marginals independent.
For a single group the sum of the absolute covariances is at most
3/(bp²). Expand a product of second moment matrices as a product of
mean outer products plus covariance terms. Every mean outer product
has entry sum one. Cancelling the empty covariance subset leaves
(1+3/(bp²))ⁿ−1. This controls every [0,1]-valued integral over any
subproduct without a dimension factor. With z = η/(200K) and
b = ⌈6n³/(p²z²)⌉ it is at most (z/n)². Only the n cyclic assignments of
groups to tasks are needed to hit each group once per task.

Although the products can have enormous support, their A-images are
supported on the union of the sites in the corrected samples. Move a
realized vector in the kernel of A to the first zero in either
direction, choosing the two endpoints with probabilities giving the
old vector as barycentre. This keeps the A-image *exact* and keeps the
conditional expectation of the whole vector. A fixed deterministic
endpoint could change the first moment used at the next step. The
compression tree has depth at most the number of joint candidates.

The point satisfying the designated bundles depends on the final
random path. Independence of that point from the path would be false.
Use the pathwise bound K times the ℓ¹ discrepancy before taking any
expectations. The only cost entries required are in the union of the
two realized supports and their designated replacements. This gives

    v_j ≥ (1+η/2)(v_{j+1}−2Kz) ≥ (1+η/3)v_{j+1}.

The lower bound v ≥ 1 uses expected mass one. Each realized measure
after taking products may have mass different from one. At
t = ⌈4/η⌉⌈log₂(2K)⌉ steps the possible path cost is
D = 4(r+n)(t+1)((r+n)nb)^t old bundles. The contradiction applies at
that single resource bound. For u = 2rnK/η one has b ≤ u^17 and
D ≤ u^(22t).

## Countable constraints and the expansion

A list of scalar constraints can be too long internally or not have
a last index at all. A suitable infinite presentation is one enumerator
of rational half-spaces for each numerical index, with all the
enumerators given by one joint code. A query has uniformly summable
affine approximation errors on the ambient cube. Projection of a
finite prefix by elimination yields necessary inequalities on the
answer coordinates. To prove sufficiency, adjoin successively smaller
rational boxes about the prospective answers. Every finite part has a
rational solution by the projected inequalities and the elimination
certificate. The binary tree gives a point satisfying the exact
answers. Real endpoints need not have rational upper or lower
supporting rows in the original enumeration.

For a table, let h = 2D(r,L,3B,η). If the common scalar projection over
h-bundle sublists cannot prescribe an out-of-range value, then each
bound with arbitrarily small positive slack follows from one such
sublist. In dimension one a contradiction to the contrary bound has a
two-row certificate. Two such sublists per candidate suffice, and
h² covers all the required unions. This is where the quadratic loss
in the request bound enters.

There is a trap in taking a successive limit of finite approximate
choices. The choice set can have nonstandard size, so an external
sequence of increasingly precise solutions may have no constant
subsequence. Reverse the argument. If every choice fails, each has a
finite prefix witnessing failure. Collect those finite certificates by
relative Σ₁ induction over the internally finite set of choices. Now
use one precision m dominating the finite list of precisions and solve
the finite system at cost 2qₘ. The interval [1,3B] works because the
initial error is at most 1/4. Every earlier comparison row follows from
the one at m by the affine tail bound. This contradicts a specific
collected certificate.

For a countable reduct let r₀=L+3 and rⱼ₊₁=(2D(rⱼ,L,3B,η))². It
suffices that S dominates rⱼ for each standard j. At an external stage
choose the largest r whose request cost fits. This invariant survives
the next stage by applying the previous invariant at j+1. Every finite
stage still has an internal code, including the huge collection of
rival comparisons added by one request. A pair of prescriptions
determines a unique answer on overlaps. A comparison and two
prescriptions force the cost inequality. In particular there is no
need to pass to a larger structure to put a graph on a *countable*
model that already has the feasibility data. Countable saturation of
the expansion is an additional external step.

### Why induction with the graph fails

Use the simplex on S+1 vertices and require each individual coordinate
to vanish as a separate bundle. Every S constraints work. Locality for
triples forces equal answers on successive prefix sums, the first
answer is zero and the last one. A bounded formula saying “this prefix
has answer zero” violates induction. An internal answer table for all
the prefix sums would yield the same contradiction. This also explains
why local query lists are collected before telescoping or averaging.

### Witness arrays and the germ argument

For Σ₁ tests on an internally finite set maximize the number of
distinct positions admitting simultaneous witnesses. Existence of a
list with a given size is Σ₁. A maximal list misses no true position.
This proves the existence of truth tables even if the original
predicate is undecidable. It also decides comparisons of rapidly
convergent real names on a *given finite list*, by testing strict
inequalities. There is no uniform decision procedure for all lists.

In the structure of germs modulo any ultrafilter on a local index set
I, a query is represented by a family over I. Its answers are supplied
by one local point. Local lists in the germs concatenate to local lists
on an internal member of the ultrafilter. This yields the weaker
locality needed by the witness lemma. For each finite prefix of tests,
a witness at the varying germ yields a witness family on an internal
member of that ultrafilter. If those internal sets had no finite cover,
their complements would extend to another ultrafilter, a contradiction.
Patch by the first applicable member of the cover and apply saturation
in the original graph language to the successive finite prefixes.

Existence at the old indices is inadequate for this argument. One
needs single-index existence in the germ structures themselves, with
their weak answers. In the weak theory a freely varying graph of an
unbounded total function would require a Π₂ validity test. One repair
is to encode dyadics with a numerical bound at each precision and
use a set of bits. For arithmetic tests with no bound on numerical
quantifier complexity use PA, and definable sets for the two-sorted
argument. Arbitrary quantification over sets has no transfer proof here.

## Tests, scalar rows and precision

Rounding a test position by δ = M^−16 followed by one charge per read
is useless on internally unbounded lists. A convexity row at coefficient
M^−12 extrapolates a whole position vector at once. If two fine grid
vectors differ by at most 4Mδ then the extrapolation changes a position
by at most 4M^−3, well inside the ambient window. The Q box bound M^10
gives 2/M for the change. A single free append of all duplicates is
essential. For two inputs to a convexity comparison and their result,
keep a common occurrence for each distinct triple of rounded depths.
This bounds the number of reads by the menu size times the cube of
the grid size. It puts no bound on the original read count.

The depth B₀ = n e₁₄ in H4 can be off the grid. Two extrapolated raw
positions and two Q1 inequalities per affected read transfer it to
its rounding. Only the coefficients of those convexity rows need be
rational. The H4 weights still have to be provided. Arbitrary scalar
probe types need a separate syntax even when their images are finite.

### Algebraic labels for a Witt rectangle

The useful scalar ring is a finite precision quotient. Its label set
can be infinite. A finite field with a fixed ramification index
would miss coefficients of unbounded denominator in the valuation.
Start instead with a numerical tower splitting the integer polynomials.
To factor a monic polynomial over the current number field, bound
the traces of a putative coefficient against every basis element.
Characteristic polynomials in the free algebra on an ordered list
of formal roots supply integer polynomial bounds. Integer divisors
are bounded by evaluating at sufficiently many small integers where
the polynomial does not vanish and interpolating. This makes the
extension search primitive recursive. The discriminant lattice
bounds the maximal order search. A prime extends by the determinant
trick. An annihilator modulo p proves the strict containment of the
inverse prime ideal over the order. The resulting inverse gives an
element b such that b^r x is a unit at the prime for x of order r.
It both identifies normalized valuations across stages and clears
denominators for integral residues.

Let D be the quotient by normalized valuation at least one. A coherent
tilt is a sequence under Frobenius. To divide x of valuation at least c
by π_c, at component s lift x_(s+l), raise to p^l and divide by
p^(c/p^s), taking l=⌈c⌉+1. Taking a p-th power gains one unit of
precision from lifts already congruent modulo p. Thus the quotient
is well defined modulo valuation one even at a zero component of π_c.

For m Witt coordinates and depth h choose a component s with
p^s ≥ h p^(m−1). The zero test on a Witt vector Z is

    p^s min(1, ν(Z_i)) ≥ h p^i    for 0 ≤ i < m.

Equality must use Z = X − Y in the Witt ring. For a small example
take p=2, m=2, h=1, s=2 and a residue t of valuation 1/4.
The ordinary-coordinate threshold is 1/4 at index zero and 1/2 at
index one. The second coordinate of a Witt difference in characteristic
two is x₁+y₁+y₀(x₀+y₀). The pair X=(1+t,0), Y=(1,0) passes the naive
coordinate tests, but the second Witt difference is t and fails.
For X=(1+t,t) and the same Y the conclusion reverses. The small
test script reproduces both cases in F₂[t]/(t⁴).

The shell depth bound uses a copying origin at −M supplied by the
reads at the input starts. An earlier background history could make
the distance to the origin arbitrarily large in its absence. With
copying and transport valid in the presence of the history, 4pM in
normalized units covers depths through 2pM in logarithmic units.
For radial cuts use one common monotone rounding per comparison.
The mesh has to depend on the sum of the endpoint counts times the
precisions. A uniform fixed displacement would admit unbounded total
error. Angular refinements and the pressure cost bound remain inputs.

## Higher precision and hulls

The generic local optimizer has relative error about 1/e₀.₉. That error
alone cannot yield arbitrary inverse powers of e₉ or e₅₀. The diagram
argument uses a separate boosted one-register inequality. Assign a
distinct slot to each test occurrence, including repeats. Apply all
sign involutions before the cyclic shifts. An invariant subobject
splits because doubling is invertible there by faithful additive
length. Simultaneous positive primitive presentations avoid induction
on external equalities. Every root is obtained by projecting the
leaf and gate equations of the whole tree. Comparing adjacent stages
uses disjoint copies of the two predecessor trees.

Backwards through the shifts align bits of *unreduced* addresses,
from the low bit up. Each marginal increment is uniform in [0,T).
The two addresses agree modulo T at the end. A difference requires
the common residue to be below the number kᵢ of copies. This costs
at most kᵢ/T and gives the error term 8L Σ lᵢ kᵢ²/(TK). Aligning
addresses after reduction modulo kᵢ at intermediate steps would
interfere with already aligned bits when kᵢ is odd.

Q7 has a common history for the whole vector. Separate hulls for
the coordinates are too weak. For instance the two attainable
vectors (1,0),(0,1) force coordinate sum one, while marginal hulls
allow (0,0). With numerical valid labels and arithmetic tests one
can use ACA₀ to list the occupied cells at all precisions. At one
prescribed precision per hull on an internally finite list, Σ₁
open-cell occupancy and recovery of a witnessing label suffice for
the weaker theory. This is a direct use of the finite truth tables.

An alternative for specific applications is to prove only the
scalar affine consequences used later, inside the simultaneous
feasibility proof. A finite catalogue uses raw tolerances W Y^−j
for circuit upper bounds and W Z^−j for activation lower bounds,
where W ≤ V < 2W, Y is comparable to e₅₀ and Z to e₉. For activation
first apply the factor b/k and charge the radix error
|1−b log(2)/n| to the input volume. The standard indices j may be
combined by elementary diagram compactness **only** given the finite
cap assertions inside each arithmetic countermodel of interest.
The needed physical inequalities, simultaneous feasibility and
coverage of the catalogue are further proof obligations.
