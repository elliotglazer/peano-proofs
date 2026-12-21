# Working notes on the finite search

## A step cannot be taken out and inserted again

I first tried to make the optimized chain literally the order of
the measured increments. A two-dimensional example rules this out.
Let the extra test be intersection with the diagonal. Its charge on
the first coordinate line is zero when that line goes first and
one half in normalized units when it goes last. Both orders have
the right ranks of the two lines. This matters at a trial which
wins on the very factor in question.

The usable statement is equality of the cut just before the first
central cell. Keep previously tested pieces, append every missing
other entry through the end of the selected block, including a spare
at a position that tried the winner, then complete just the unfilled
parts of the winner. The new cut is P join I for P the aggregate of
other entries and I the whole initial region. The central prefixes
are taken from there. Future observations fill intervals already
delimited, so the older endpoints do not move. This is exactly the
implementation specified in I lines 39287–39295. In the weighted
bound the initial contribution is already debited by mass. No
charge of that part needs to survive a reordering.

Uniformity requires one permutation convention on the alternative
plans. First determine the menus and their ties as functions of
the earlier block choices, the bin once known, and the scales
through this axis only. Use the same complete finite table at every
scale. Permute after fixing these policies. A repeated physical
label at an alternative plan need not be fresh across incompatible
plans. Freshness is needed through the currently used list. On a
fixed path and factor the other entries and winning label are a
specified ordered sample of distinct indices. The probability of
the path is unaffected by their permutation because the increment
masses and coefficients agree. The same reasoning applies to one
history at a time in the linear trace sum.

## Locations of joint data

For a lower directed-gap test there need only be one chain of leaf
endpoints. Starting with an interval, replacing it by an ordered
list of children keeps a chain on the full space. Nested projections
compose. Hence any assignment of a successful witness to some leaves
can be checked by two separate incidence tables on this chain. A
single test and a single witness never have to be coordinated on
a third basis. The words “joint histogram” must include successive
refinements on the same earlier endpoints. Pairwise marginals of
the observations cannot certify that condition. The binary parity
example uses four equally weighted coordinates on either side.

A more substantial issue is how the appropriate pair tables can be
made on a preassigned coefficient head. On the first space take
one full-spark list of columns for each axis. Distinct columns of
a Vandermonde matrix span the demanded number of coordinates up to
the dimension. Ordinary and reserved flags on a positive axis can
be split in opposite orders, independently on each earlier step.
There is no need to adapt three arbitrary flags together. An
additional score, on the other hand, admits a common basis with the
completed observation chain. This second choice of basis can ignore
the witness. Each choice describes the same original cells, tests
and endpoints.

## Why the lift has two summands

A tensor power with score sums centered by the original mean would
give covariance equal to the original centered covariance. In
particular the constant would disappear. The required Gram matrix
is the uncentered second moment. Giving equal probability to two
copies with scores x and x minus twice its mean recovers that
Gram matrix for all pairs. A fresh common sign in each repetition
adds exactly the missing product of means. The lift is a single
filtration rule, independent of the basis on a chosen path.

For event comparisons it is unnecessary to round all possible
readings and charge every resulting outcome. Grade at the exact
finite values, preserve every previous endpoint, then compare the
event of the original decisions as one intersection of half spaces.
A normalized nonzero combination of first scores on n equal slots
has magnitude at most sqrt(n). For the sign-corrected reading use
three times that bound. Thus the smooth replacement error uses
no lower bound on a nonzero scalar variance. A zero comparison
is decided identically on both laws. This argument is uniform even
as the test denominators vary. It is about finite equal atoms.
The arbitrarily small masses of completely unknown first laws
would require additional estimates.

## Where denominators are paid

It is possible to transport just the chain and its successful
comparisons. A first basis P at one leaf has denominator u given
by the absolute determinant. On the tensor basis its inverse is
cleared by u to the Lth power. In a step, select just the columns
that certify the witness, or the complementary columns for the
additional level. The corresponding inverse rows kill the lower
endpoint and, in the latter case, the additional level itself.
Their composite is scalar multiplication. This is why the relative
error is paid on the step and not on the whole space once per
leaf. Summing over success costs at most twice the scalar loss
fraction times the successful mass. A single common basis
containing all possible future paths was never assumed.

To remove those scalar tests on a concrete family, I replaced a
column with a block over the free ring on s and t with relations
given by the two geometric sums. If z = st and z^i = 1 in a
quotient, the relatively prime orders force s^i=t^i=1. Choosing
the orders also prime to every needed i gives s=t=1 and forces
both relatively prime integers to vanish. Thus 1-z^i is a unit.
Any full selection of blocks has an integral inverse. This permits
a simultaneous integral ordering for a pair of axis flags, even
when arbitrary subsets of named blocks are used for their prefixes.
The powers can be evaluated by integer changes of identical copies.

## Why the reverse inequality needs more data

A first attempt at bounding the high join from group histograms
alone ran into an excess of labels. The ratio of available labels
to the prescribed factor K already exceeds b squared on each axis.
A simultaneous product assignment with independent label ages
would make the different groups nearly disjoint at a high normal
threshold, so its join is much too large. That assignment fails
the original prefix tests. A direct argument based only on this
example would therefore be invalid.

The repair is to use the product assignment solely to witness
nonzero minors. For each old coordinate use a Vandermonde point
z raised to its coordinate number, plus a different multiple of
the old period on every use. At the old root the repetitions
coincide. At a new root of sufficiently large two-factor period,
every full list of distinct points has invertible differences.
Lift each successful old word by choosing one witness. In a
polynomial matrix with separate variables per factor, setting
all variables to the old root gives distinct columns of one
invertible matrix. This gives full rank over the polynomial field
in every characteristic by the maximal-minor expansion. It does
not imply the same assertion at every later specialization.

The remaining step avoids relying on such a specialization claim.
Act on low monomials in each new pair of variables. If the reserved
top strip has the size of the maximum entry degree, multiplication
does not invoke a single defining relation. A nonzero kernel after
reduction at any prime would contradict polynomial rank. Hence
the restricted integer map has a left inverse. Loss is bounded
by the omitted fraction of monomials. Since path and pair atoms
are repeated in whole blocks, the central limit estimate used
before this argument has no dependence on the final block size.
The order is old coordinate counts, repetition length, then new
period. Reversing the last two choices would create a circular
inequality. The same proof uses a tensor of independent factors
if the diagonal is required to be literally the common full lift.

The resulting example separates the upper rank estimate even in
the presence of actual integral changes, path laws, correct group
probabilities and zero costs on the pure coefficient cuts. It says
nothing adverse about the reverse implication under the additional
priced transitions. The separate lower-tail argument uses the
common constant as one more pair comparison and gives a finite
estimate for the clipped call. Carrying through an untouched
spectator does not preserve its conditional variance. The
calculation agrees with the obstruction of b25:phdiagonal.

## Checks and repairs

The small deformation test initially expected 31 successful words.
Independently counting by sign showed that the two 20-word sets
overlap in 11 words. The script checks the resulting counts 15, 7
and 7 by sign pattern before using any matrix. An initial field
of order 71 had a root of order 35 but lacked room for the second
choice of eight different powers. The tests use 281, 421 and 631
with both specializations verified in each. These are finite
tests of the computations. The proof for all primes uses the
free monomial ring and the integer left inverse.

## Freezing the characteristic-zero chart

After the integral construction I looked again at the order of
the accuracy choice. One can remove even the dependence of the
first assignment on repetition length over the rationals. Take
a power of two w at least the number of slots. Let p be any
prime dividing 2 raised to w/2 plus one, with the plus one
outside the power. The order of two modulo p is exactly w.
Use integer points $2^{k_j+jw}$ for the columns. Distinct
integer points give the independent prefixes over the rationals.
Modulo p all the labels are now permutations of the desired
old coordinate basis. One high column per high old word is
independent modulo p and therefore independent over the
rationals, at every repetition length and every strike. This
uses that prime only as a certificate for the final rank.
The test suite includes the w=4, p=5 instance. In contrast
with the block argument, this specialization does not supply
integral prefix independence on arbitrary tapes.
