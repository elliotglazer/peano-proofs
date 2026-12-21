# One-step section research

## Replacing the depth estimate

The full-depth sufficient condition measures the cost on an arbitrary
new direction under a random change of masks. It loses a factor of
the high copy count when a given low coordinate is read at many
different primes, each assigned to a different high copy. Keep the
integral image in the determinant lower bound all the way to its
successive pivot ideals. Resample its set of rational pivots. At most
the dimension gained under resampling changes, and each pivot has
its own local read total. This gives b17:pivotresample. For two
identical reads at one prime on the same pivot, simultaneous exclusion
still causes a true loss unless the pivot has disappeared. The direct
reserve in b17:actualreserve counts only the actual jumps.

## Simultaneous evaluation

The initial CRT attempt took high columns indexed by s and low rows
with entry M_i/p_{i,s} times a small multiplier, where M_i is the
product of distinct prime powers of equal cost. At a given prime
the high read is one coordinate. This meets the high and low map
budget separately. Adding arbitrary low pair congruences uses up
the remaining single-factor saving extremely quickly.

Use common polynomial evaluations. Integer nodes x_{iu} for each low
copy, and bounded high nodes r_h. Let the section basis be
prod_{g != h}(x-r_g). At a modulus x_{iu}-r_h the h column is a
unit up to a bounded integer and other columns vanish. The extra
low congruence x_{iu}-x_{jv} is automatic. Choose all nodes as
polynomials in the same large integer X with slightly different
powers and generic additive constants. Pair resultants bound the
conflicting factors. Maximum pair masses and a high credit per
column minus a saving of n_i/t_i are attained, where t_i counts
copies in the slot.

An improvement uses x^{t_i}-a_i as the low polynomial and simple
high nodes. Section degree <t with t divisible by each t_i makes
the largest remainder coefficients grow as a_i^{t/t_i-1}.
This gives a saving of n_i independent of t_i. Low pairs use the
common quotient by the two monic polynomials, with its additive
order measured by the resultant. At finite precision one can
choose a_i as powers of two and rely on multiplicity in the
resultant, but overlapping powers of two then destroy prime
independence. Generic polynomial choices and separate control of
their common factors are needed.

The high metric and low metric must still agree in the determinant
comparison on the actual changing quotients. On the direct label
model, the moving slope contribution can be of order 1/sqrt(S_i),
whereas n_i is only of order R^{-179}/sqrt(S_i) in a typical main
cell. One cannot absorb this by making the exponent precision large.
The contribution correlated with the endpoint shifts is exactly of
the order of the desired gain. This is a substantive remaining
arithmetic condition.

## The moving quotient

For diagonal masks the before kernel at an included lane consists
of multiples of the product F_T for the other excluding slots.
Multiplying by x^s-a has every singular value between a−1 and a+1.
This computes the kernel covolume up to a bounded log loss in
unscaled units. The image at a new slot has index the product of
the corresponding resultants. Its log determinant price drops by
the sum of the smaller of the two directed weights for every
earlier condition. The scalar formula joins these minima with
the simultaneous erasure, which uses the maxima. The high
normalization is crucial at the anchor. Its price per unit of
ordinary dimension is scaled by n_a/m_a. Treating this as the
same scalar as an ordinary slope can erase the entire anchor
contribution.

The signed rather than absolute difference matters. The contribution
from slot i on the interval below the center is q_i d_i times
n_i minus the slope difference, averaged with the actual parameter
choice. The two integrals of min-weight corrections give d_i d_j.
The global slope correction is c minus the ordered weighted
exclusion probabilities. Expanding yields an independent way
to check both the sign and the diagonal term E(bar d_i)^2.
Using E(d_i^2) instead would change the diagonal when the
anchor choice has two different scores.

## A determinant calculation for subspaces

A first approach tried to split each new dual space into vectors
annihilating some of the earlier masks, and apply scalar division
one vector at a time. This loses factors. Three different lines
in a two-dimensional dual can each carry a distinct one-dimensional
condition, without two basis vectors recording all three.

Reversal makes the missing argument elementary. Evaluate reversed
vector polynomials at independent variables, one per reciprocal
root of the new slot. In a block of rows one may change basis
separately for each proof of divisibility. The functions killing
a particular earlier mask give its polynomial factor to exactly
the required lower multiplicity. A common factor argument in the
determinant retains all these multiplicities without a simultaneous
basis. The universal Vandermonde from coinciding blocks cancels
the one in monomial evaluation. Accounting for that cancellation
is what retains the full n_i saving.

I also worked out a root-free version. Multiplication by a formal
variable in the quotient by z^m−1/a is a scaled cyclic shift in
the weighted norm whose monomial lengths are a^(−k/m). These shifts
commute with all their adjoints. Multiplication by the formal
Vandermonde D is therefore normal and its powers do not vanish.
Taking norms of D^r times the determinant of the remainder gives
the same result without extracting a single root.

## Recovering the full determinant

A product of elementary matrix polynomials accounts for several
different preceding conditions. At a root β, project onto the
orthogonal complement of the inverse image of its prescribed
subspace under the preceding partial product. Divide that
projection of the residual by z−β. The norm bound for this
operation uses |β|≤1/2 only. Thus all constraints together
produce a uniform factorization of the reversed before space.
Every residual of degree below the new slot width can be
inserted back because the sum of all widths fits in the section
degree. The resulting compressed determinant has input dimension
t_i times the physical dimension, even for a much larger high band.

This observation led to a second method using rational input
matrices. Reduce the residual problem directly to degree less than
the sum of the widths by division by the full product of reversed
polynomials. The short and long evaluation maps factor through
each other by operators of bounded norm in unscaled units. The
rational Gram determinant is enough to test the price. This method
is convenient when it is preferable to avoid the complex projection
arithmetic.

The actual simultaneous erasure on the images of the projected
masks is exact up to bounded index, without a height bound on those
subspaces. Before restricting, all retained pair differences give
the full congruences up to a bounded index by the joint resultant
determinant. Intersection with the prescribed lattices cannot
increase the index. Projection to one slot is surjective onto the
predicted simultaneous conditions by the prime separation. If a
partner is given by a larger image rather than the image of the
actual intersection, only the lower estimate follows without
controlling the sum index.

## High basis changes

At one repeated high node, descending powers of x read a slot
through a_i-adic levels. Multiplying any column by x^{t_i}
places it in earlier columns. Thus each jump costs at most
log a_i even when the full annihilator has weight t/t_i
times as much. Individual choices of basis in a tied block
can differ from one degree to another.

An attempted escape from the determinant obstruction used a very
large triangular shear aligning several mixed mask kernels with a
physical coordinate order. Projected kernel directions can have
unexpectedly large indices. For instance two graph lines of
different integer slopes at two linear nodes force divisibility
of the second-coordinate evaluations by their common modulus
up to the slope difference. Ignoring the projected index gives
a spurious saving. The exact filtration argument counts it by
passing the cokernel through the same physical prefixes as the
kernel. This gives the mixed obstruction for physical masks
copied across the slot levels, even with nonorthogonal high
metrics. Under grade normalization the only signed correction is
at the missing upper monomial powers.

## Total ordinary erasure

A sum-only comparison can preserve the given scalar score without
representing its individual prime observations. The uncorrelated
common-law erasure differs from HV by the diagonal plus the
min-weight sum. On the exponential layout these terms are small.
A first and last main slot of positive length have an exponentially
large product of masses. Assign one tiny common sign correlation
to that pair, keeping all other signs independent. With the same
center, jitter and clipped magnitude in the two slots the
coefficient is bounded below, so a prescribed aggregate in the
stated interval is attained to any positive accuracy. Every column
scales with the same square h_j^2. The construction leaves the
original numerical score fixed and does not supply a new
elliptic observation theorem. It is useful only where the summed
comparison suffices. The same sign law must then be used for the
high charges and the section determinant. Substituting this
coupling after proving the determinant on another law would
break the comparison.

## Remaining problem

The estimates establish a common model when the prices on
the changing quotients meet the signed bound. They also give
a necessary test on the omitted high columns, using the
mixed-index identity of team 18. On a repeated common scalar
metric the direct gains in the last column conflict with the
small sum of minima. An unrestricted solution therefore needs
a genuine source of negative signed cost in that identity or a
different section geometry outside its hypotheses. Neither the
primitive arithmetic calibration of individual marks nor an
independent change of local wave labels at the synthetic primes
establishes this. No statement of the general rank implication
is inferred from these conditions.
