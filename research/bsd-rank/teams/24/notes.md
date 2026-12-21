# Research notes on finite quaternionic alignment

These notes record the derivations behind the arithmetic version of the last part of Chapter 12. The numerical statements and the degree lemmas are in `teams/24/proof.tex`. The source comparison and limits of the claims are in `teams/24/review.md`.

## What needs to be fixed before taking products

Take a spanning list on the auxiliary curve with a \(d=4r\) column minor. The selected list must be used for the vertical and the horizontal realizations, with the same changes of coordinates on every repetition. In particular a unit vector chosen after seeing just one product does not address the application. The problem splits into three questions.

1. Can the old marks be represented by numerical vectors, and can the same old mark be recognized in two different products?
2. Can both quaternion actions be enforced with a controlled loss at a finite precision?
3. Can the numerical vectors be implemented by section diagrams on the right curve with a fixed choice of maps?

The cleanest order is to answer the second question using a small reference table, decide all the coefficient and width budgets, and then specify what the answers to the other two must supply. The full extended table can be much larger than the initial table used in selecting the rows.

For the specialization, the effective event belongs to the split labels \(C=UY\). Coarse coordinates suffice. A cell giving positive mass is only useful if its powers retain enough mass. The error of an unnormalized integral over a rectangle must be divided by that rectangle's mass. A lower bound \(a_0\) on the selected unary cell gives a loss \(2a_0^{-k}\) on \(k\) factors if the product mass is correct to half its lower bound. This dependence can be enormous. A favorable average over the full label space cannot replace a conditional test on that one cell.

## Why four phase units suffice

One might try to continue an approximate representation of a dense phase group to all quaternions. The main difficulty is that an arbitrarily small error on generators might be multiplied by the length of a word representing a desired phase. A second difficulty appears for CM. In
\[
 V=\mathbb C^{2r}\subset \mathbb H^{2r}
\]
the \(4r\) old real vectors \(1,i\) in the respective summands span \(V\), yet \(Vj\) is orthogonal to \(V\). There can be no proof that the old span itself is stable under the extra component.

Instead introduce formal symbols \(e_a x_\ell e_b\) before quotienting the Gram form by its radical. The old right multiplication is encoded only by basis units. The formal left and right actions commute exactly. On the finite signed basis orbit, average the form over simultaneous right translation. This enforces right invariance as an identity of rational matrices without a limit or a compact representation theorem.

To check the comparison to the original table, take any effective coordinate \(a=e_t s_p\). In the CM case, \(a\) has support either on \(1,i\) or on \(j,ij\). In the second case multiply all entries of this particular comparison by \(j\) on the right. This puts them into the first component. Every term in
\[
 U_{\ell t p}-\sum_u a_u U_{\ell u o}
\]
is now tested with the same original index \(\ell\) and the same component. The expected squared norm is zero, so if the entries have tolerance \(\delta^2\), the norm of the difference is at most \(4S\delta\). This is exactly where one loses a square root. The resulting estimate applies to quaternionic mixed entries by Cauchy–Schwarz in the expanded real matrix. No mixed-component identity for the connected model is needed.

The reference orbit can be fixed first. On a later product only agreement to \(\delta\) on the original horizontal entries is needed, in addition to the new table's own tests. Reoptimizing the determinant for each new product would forfeit the common basis required in Chapter 13.

## Central projection and the conditioning problem

The projection
\[
 P(w)=\frac14\sum_{g=1,i,j,ij}g w\bar g
\]
averages the conjugation action and selects the center \(C\). On \(C\), the left Hermitian form is real since it is invariant under all four conjugations. The identity
\[
 x=\sum_{t=1}^4 e_t P(\bar e_t x)
\]
decomposes every vector into four orthogonal components. This gives four times the dimension of \(C\) for the full space. The formal space may have many null vectors, but the original \(4r\) columns retain a Gram lower bound \(\lambda/2\). Thus \(\dim C\ge r\).

A greedy construction gives a pivot of squared size \(\lambda/(2d)\) at each step. It is tempting to use triangular inversion from these pivots. That yields a bound exponential in \(r\) on the coefficients. There is a simpler bound. Among all \(r\)-subsets of \(P(\bar e_t x_\ell)\) maximize the Gram determinant. For **each** index, fix the other \(r-1\) and use the pivot estimate again. Replacing this index maximizes precisely its residual distance to all the other chosen vectors. Consequently every chosen vector has the same lower bound on distance to the span of all others. Projecting a unit vector away from the other \(r-1\) columns bounds its corresponding coefficient by \(\sqrt{2d/\lambda}\). The paper uses the coarser integer \(K=1+\lceil2d/\lambda\rceil\) for convenience.

The pivot estimate follows by taking the trace on the kernel of the projection of the old \(d\) columns to the four translates of the chosen central span. After \(k<r\) choices the kernel has dimension at least \(d-4k\), including when \(r\) is an arithmetic parameter. A relative \(o(1)\) control on dimension would lose the last direction.

## Rational substitutions instead of scalar phase sums

The source uses a finite sum of circle phases to implement an arbitrary real coefficient. Restricting that construction to rational unit phases does not give exact rational scalars. In a primitive Pythagorean triple the hypotenuse is odd, so the real part of any rational phase in the circle has odd reduced denominator. Sums still have odd denominator and can never equal \(1/2\).

On the division tower of the source the allowed forms already have rational coefficients. Gram–Schmidt without normalization is rational. For a residual of squared norm \(q\) the largest \(a\) with \(a^2q\le M^2\) gives the rational approximate normalization \(a/M\). Round the coefficients towards zero to the grid \(1/M\), then expand the four terms of the central projection. Every resulting coefficient has denominator dividing \(4M\). No further phase choice occurs.

A finite family of rows can be pulled back on one product of \(16d\) lifts. At output level \(n\) the input coordinates at level \(4Mn\) admit the integral row \(4M c\). This gives exactly \(c x/n\). The same rule works for negative coefficients and non-surjective substitutions. Availability of all the required sections and identifications at the common level is a separate geometric condition. The coefficient calculation is compatible with common shifts because the whole product is formed before restricting to an output row.

## Avoiding an assumption of exact measured Euler polynomials

The determinant argument for the quaternionic contractions has a small formal core. For five row pairs and five column pairs, the joint determinant of the products of brackets vanishes by the three-term relation on perfect matchings. The two sets of ten endpoints contribute the same crossing signs. The independent check in `teams/24/checks.py` resolves each of the 120 common permutations directly into noncrossing matchings, then takes the signed tensor square. All \(42^2\) coefficients cancel.

A first attempt to repair measured polynomials by linear algebra seemed to require known exact rank polynomials for all lists of disjoint tests. Splitting the polynomial of a large test list into the product of two smaller but unknown polynomials is nonlinear. The determinant calculation actually needs far less. It only deletes isolated cycles of lengths one, two or three, and deletes an isolated single test with zero, one or two diagonal derivatives. Each such operation multiplies the remaining polynomial by a known scalar. Thus the whole list of constraints on the degree polynomials is homogeneous and linear. In particular there is no issue of solving a general perturbed semialgebraic system. A full-rank minor of the constraint matrix gives an explicit correction norm.

One can build the preliminary polynomials on actual interior values. A single rectangular grid in the square coordinates may fail to cover all desired mixed widths while staying in the positive domain. Instead raise the diagonal coordinates far enough so that the lower corner of the box is positive definite. Interpolate by the endpoints on that box and extrapolate back in diagonal directions only, from values reached by positive increments of each requested width. Control of the second differences along a finite grid of other square directions forces the corrected polynomial to be affine along every square direction. The same positive grids read the isolated cycle identities without evaluating the geometric functors at zero test rank.

The ordering of the scales matters. First bound corrected coefficients by the coarse measurements at the fixed \(\{1,2\}\) grids plus a unit margin. Use those bounds to choose the positivity grid and the large scale. Include all the resulting interior evaluations before computing the fine interpolation error. The final pencil tolerance is chosen last. This avoids defining the required grid from a polynomial whose accuracy already depends on the grid.

## Positivity before the geometric lift

Checking positive semidefiniteness on every two-mark restriction is insufficient. The real matrix with diagonal one and three off-diagonal pairs \(-3/4\) passes those checks and is negative on \((1,1,1)\).

For a list of \(m\) old marks use \(4m\) formal links into marks \(b_i\) of one curve type. A rational grid row \(y\) tests the expanded quaternionic matrix. Adding all \(4m\) link directions and \((\sum y_i b_i)^2\) with the same coefficient \(Z\) gives the desired quadratic form as the top coefficient of the sign-averaged degree polynomial. An initial diagonal width \(1/Z\) keeps the test block in its domain and contributes only lower powers after normalization. If the remaining coefficient sum is at most \(C\), taking \(Z\ge4C/\omega\) leaves room for the evaluation error. A finite grid then proves positivity of \(H+\omega I\). This stage uses positive-width lower degree estimates, without needing an exact saturated cokernel for each test. The diagonal perturbation must still be charged in the later comparisons.

## The kernel and its quotient

The period and convexity argument on the ray has an asymmetric finite version. To compare \(k_{i+M}\) to \(k_i\), intersect the kernel in the middle of the pencil with the second summand. Only \(k_{i+M}\le k_i+\tau\) is needed. On the finer grid a square with middle defect and commutation losses \(\tau\) gives
\[
 2k_{i+1}\le k_i+k_{i+2}+4\tau.
\]
Subtract \(2\tau(i-1)(MT+1-i)\) and use the endpoint chord. This avoids all standardness assumptions on \(T\). The input at the first grid point is controlled by its rank \(2L_0/M\). Tiny normalized rank is not exact vanishing.

There is a second obstacle. A generic monomorphism can have positive loss on saturation. For example take lines with a filtration of slopes \(-1\) and \(0\). The identity on the underlying vector spaces is filtration-preserving from the first to the second. Its graph has degree \(-1\), but the saturated image in the second has degree zero. Thus rank tests and a one-sided graph degree test alone do not prove that the quotient degree is a first difference.

The cancellation estimate compares a general square of relations to a cofinal pencil on which both spaces are almost semistable of the same slope. For \(F:X\to Y\) and the embedding \(E:X\to A\), the extra pieces of the inverse image of a cut above \(I_F\) must be paid for in \(A/I_E\). A bound on the slope tails of this last quotient is essential. In addition the embedding itself must have a measured upper bound on the degree of its saturated image. The calculation allows a relation in each corner, so a generic choice of a nearby graph is needed only to check ranks. It need not be integral. Keeping an arbitrary cut \(Z\) containing \(I_F\) in the proof, as opposed to evaluating only at \(I_F\), gives the upper slope tail of \(Y/I_F\) as well. This is needed for iterating the construction.

For the normalized degree calculations at several links I used a full cube of shifts. The two objects in each quotient must be neighboring vertices of the same cube after the previous quotients. Without that identification the first differences cannot be added with alternating signs. The cost per mixed coordinate is 126 times the scalar error, from nine products of square derivatives, four evaluations each, the three test shifts with absolute interpolation weight seven, and the factor \(1/2\).

## Horizontal representatives and restricted slots

The horizontal marks enter the slot calculation through the sections from width zero to width four. The two opposite pencils realize the kernels of width \(-2(x+y)^2\) and \(-2(x-y)^2\). The norms and both base degree terms cancel between the slot and its integral over the translated labels. The opposite signs convert the upper bounds to a two-sided pairing estimate. On a grade, subtraction is done in unnormalized units. The sum of the two endpoint errors must be divided by the grade mass. This can be much worse than the relative error on either large slot.

There is an independent issue of degree recovery for the horizontal graphs. For instance in the rational plane of rank \(2/M\) give the plane degree zero and one line degree \(-1\), all other lines degree zero. This is supermodular, every subspace has degree at most zero and every quotient degree at least zero. Two distinct lines have rank distance \(2/M\), yet a replacement can lose one full unit of degree even for arbitrarily large \(M\). A bound on ambient tails is therefore insufficient for the lower bound on a replacement.

The finite analogue of the inner relaxation is to record maximal actual degrees on small balls around the clear generic centers. A good middle graph in the ball supplies the lower bound. The projection to the source bounds the maximum from above. To use a common radius for sums, intersections and projections, take a geometric sequence of radii. If all the maxima admit common initial and final bounds, only a bounded number of the steps can have a specified positive jump. At a common good step the operations are compatible up to additive errors. This supplies comparisons of finite relaxed values. It does not construct the clear generic presentation or the arithmetic restriction systems.

## Status of the reduction

The numerical criterion is uniform in the rank, the coefficient bounds and every finite demand list. Its most substantial unproved input is the common geometric diagram satisfying the measurements. In particular, separate realizations of the connected and disconnected tests do not give the required simultaneous right invariance. A proof of the full arithmetic rank assertion must supply the same reference system across the later choices of widths and local restrictions and justify the precision of the geometric estimates at those choices.
