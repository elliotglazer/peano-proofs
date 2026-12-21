# Working notes on the PA lower comparison

The manuscript fragment for these calculations is `census-audit.tex`.
CE denotes the local `census.tex` and LW denotes `returns.tex`.

## What actually has to be chosen

For a fixed successful least positive index, the signed words, candidate
list, widths, strike grids and placements are common numerical requests.
The proof of one-axis existence uses auxiliary geometric objects. An
external proof for each ground index need not give one ground code for
all the outputs. I separated three versions of the last step.

1. If the numerical goal is the original frame, optimize nothing new.
   Read the three norm values of a reference, an ordinary candidate
   and their sum. Their coefficients in the squared distance for
   center c are c²+c, 1+c, −c. Thus the old table alone suffices.
   Choose the least pair with approximated distance at most
   1024 β R + 1/2. The true distance squared is at most 1025 β R.
   The rounding is paid out of 33 − √1025 − 1/√32. In particular
   no hypothesis that the least selected pair itself arises from
   the return proof is necessary.
2. For literal cuts, XIV §212 already builds a joint family of
   greatest modified optimizers and one-sided readings of two ranks.
   The source chooses slack for a finite rank precision and gets
   κm/2. PA allows the two weak inequalities directly on these
   arithmetic names. Test the same table used by the terminal
   proof. An intermediate trace can erase an infinitesimal violation.
   If one works in a higher sort, finish the arithmetic frame test
   there and descend the numerical statement. This retains κm.
   The half-rank alternative also works. Its intermediate coefficient
   is about 0.00001704, so one has to change the 0.00001 line.
   The final coefficient still exceeds 0.39 even at two exceptional
   fractions 1/128.
3. For the lower inequality on m(E) alone, I first considered a
   longest tuple with all successors at canonical height distance
   at least 100R from the preceding span. Ground PA maximization
   would suffice, but one would then need a separate argument
   converting this tuple to a computable binary test. A single
   scaled rational Gram calculation does both jobs. The threshold
   λ_j = (32(1+B_c)²)^(-j) leaves room to append a returned point
   at each length. At the end, the points doubled l times in the
   very same matrix pass the binary test. The scale loss has log
   order r log B_c, far below the tower allowance. The geometry
   is called just once under the supposition that the maximal
   length is short.

## How little information suffices

A left null vector of the mixed r by e block need not annihilate the
true block exactly. Normalize it in sup norm, use an index attaining
that norm, and apply Cauchy–Schwarz to the approximate left kernel.
If the point combination is within 1 of that reference, its
coefficient norm is at most 6/√λ_e. This excludes sensitivity to
arbitrarily ill-conditioned rational bases. The mixed accuracy
λ_r/(256r²) is enough. The threshold was fixed before the old rows.

I tried obtaining the sharp simultaneous frame from just the
four-label pair matrices on two axes. Direct summation loses √r,
and the example with normalized reference vectors e_i and
prospective point rows e_i + z e_j on each pair shows that this
loss is real. Independent pair tests can all pass without one
global Gram realization. Include instead a bounded list of partial
sums Q_j of actual ordinary points. Positivity on one axis and three
point rows forces additivity against the reference, via their null
difference. Now the sum of cross terms costs H times the norm of
the entire point sum. The resulting error is H + H²/a where a is
the reference norm, and H²/a costs less than 0.01 √(βR) times
the coefficient 1-norm. Rounding toward zero on a grid with
denominator 1000rB_c leaves the constant 33. The graded comparison
still needs the common selected system. Enlarging the point row
menu adds no mixed point measurement on a vertical slot.

## Algebra of the degree

Signed widths initially seemed to require an arbitrary long
backward column bound at each mixed target. A simpler argument
suffices for positivity on squares. Interpolate separately in
the basis e_i² and (e_i+e_j)², using the two-sided midpoint
identities. Restrict the resulting polynomial to the line t v².
Its degree-one coefficient at zero is the actual p(v²), and
the integral column from −v² into the neutral object proves the
sign. A determinant term on two markings is an example where
square-line affinity alone permits a nonlinear degree. To exclude
all such terms use additivity on each split product. The t²
identity in the preceding line first kills products of a loop
and an incident edge, then all products with a loop by splitting
off the corresponding vertex. Repeated edges or edges sharing
one endpoint then reduce to the same identity. Disjoint edges
are excluded by splitting off one pair. This works in every
dimension with a finite grid and uses no derivative on a limiting
real-valued function. The rank-one product hypothesis for degree
additivity is separate.

## Checks on parameter dependence

The geometric shift scale in the separator is √(2s log 2).
Its contribution to the numerator in XIII §191 is bounded by
4s+8001 before the first prime. The analytic error constant in
the opposite-interval calculation has a different role, despite
the same printed letter. The smallest active weight determines
an accuracy on an already fixed node. The matching diagonal
uses both original placements and the same blank before the
inner displacement. Event-grid convergence alone gives rank
control only. In the degree reading the penalty infimum and
strict images at the actual limiting split are needed.

The lower formula on a shorter positive scalar prefix is taken
at the original mass width. A field's aggregate discriminant
refund uses all its discriminant places before those tests can be
discarded. Neither the maximum number of labels in a later
field nor the reciprocal of a chosen angular mass multiplies the
initial scalar coefficient.

Finally the precision-cut implication allows arbitrary ambient
witnesses for geometric tests with bounded numerical supports.
It cannot, by itself, be run as PA inside the cut. A uniform
primitive recursive bound on all the wave lengths and all the
amplifications inside that cut remains an additional issue.
