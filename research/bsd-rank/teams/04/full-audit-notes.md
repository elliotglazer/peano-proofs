# Full projective image and the parabolic Kummer test

## Locate the actual witness

The goal here is MI (45.3). MR starts with an integral curve Z in the full-image domain, normalizes the action and the conductor, chooses one integer combination of the full Euler series and its reflection multiplied by a theta series, and subtracts a Hecke operator at a central prime. The proposed integral vector h is chosen by the prefix inverse before numerical comparison. A passing trace supplies the integral equalities, the local projections on that same vector and the residual Euler system. The input to the three-adic calculation at that point is an ordinary cusp vector with the traces off the support of the actual upper level. The projection at the inverted prime is retained or restored on the other side of the calculation. There is no request for a fresh analytic witness at an auxiliary level.

I initially looked at the signed kernel and the order argument. Both are also used in later lifting steps that do need extra precision. For the residual input alone, two smaller questions arise.

1. Can an order-three elliptic stabilizer interfere with the sign ambiguity when the highest level at three is reduced to its first power?
2. Does an approximate cube in the two-component field really need an order of a whole group of points?

The two independent answers in the new sources use the same finite actions as the paper. They make the scope of the weaker induction explicit.

## The temporary prime

At odd N with all prime factors one modulo three the torsion problem is real. First cohomology may contain a class taking nonzero values on the elliptic elements even when the integral parabolic lattice is zero. At a prime s congruent to minus one modulo three the elliptic element permutes the s+1 kernel lines in triples. Evaluating the transfer on it kills that restriction. The eigenvalue of s is nonzero in both sign choices. We can therefore work on the full cohomology composition series and impose the missing condition on the output.

The second use of s needs separate care. A differential invariant on the full good-level cover need not be in the norm image on an order-three cover with fixed points. The argument using one representative of each orbit breaks at a fixed point. Pulling that differential to the auxiliary s-line level gives the free action needed in ML 17.1–17.2. A scalar division by the number of lines would lose the result modulo three. In fact the identity pullback and trace have composite s+1, zero. Insert the determinant-s normalizer before tracing. The translated cusp charts on the lifted auxiliary form have a common reduction under the entire lower group. The short and long representatives therefore give exactly the Hecke operator on the original differential. This is an invertible scalar on the selected vector. The auxiliary prime is needed only inside the lift of the differential. It never enters the initial cohomology, so there is no signed-new complement to exclude at s.

The two uses concern the same nonzero prime. The separator r used for cusps, label pullback and constant slopes has a different purpose. Neither the operator nor the congruence conditions on r are freely interchangeable with those on s.

## Wild classes and two endpoints

An original annulus has coordinates xy=3. With vertical orders m1 and m0 at its ends write f as pi^m1 times x^b times L^3 times a full unit. Here L accounts for all horizontal factors with the exponents divided by three. It can have poles as well as zeros. Its endpoint orders are zero and d. The latter is an integer by grouping the actual conjugates, even for fractional depths. The elementary equation m0−m1 = 6b+3d at index six does not recover b modulo three.

For a nontrivial unit class adjoining the wild cubic root and the cube roots of unity gives a generator with sigma(pi)/pi = 1 + c pi modulo pi squared, c a unit. At a puncture first divide L by pi to its actual endpoint order. The remaining Laurent unit is fixed modulo pi squared. Only the scalar contributes to the third digit of the cubed quotient. The contribution at the far end is c^3 d^3. The difference of the other third digits is shared by the two branches because they come from one node unit. Thus d modulo three is constant on the edge list, giving b. This avoids moving fractional-depth factors and any requirement on how the automorphism acts on each individual horizontal root. With valuation-one Kummer parameter the corresponding c vanishes. That missing conclusion is essential in the row whose output still has level divisible by three.

## A linear separation in place of an approximate-root search

The first approach was to check orders of a bounded approximate function at all its horizontal zeros. That needs a loss for each parameter expansion, including the points in the open annuli. It is simpler to differentiate after compressing to the polynomial table. For an approximate root Z of F of exponent m the difference mF Z' − Z F' is linear in Z. Its exact kernel is the power condition up to a scalar since in characteristic zero a rational function with zero derivative is constant. The differential matrix on a bounded basis is computed before the desired precision. If it is injective any left inverse bounds the loss. At a separating residue base the matrix has integral entries and one Smith exponent suffices. At the original Legendre variable the second component is inseparable. There the trace-dual loss c and derivative loss a are read from the characteristic-zero field, yielding b = 2c+a+h+1.

There is no inference from a single arbitrary approximation to an exact solution. First compress with fixed pole bounds by taking traces of the integral chart factors. The denominator can be chosen from the characteristic polynomials of B_j^3 f. Only then use the linear map. When the local cube ratios are already one beyond half the ramification index, truncate the binomial series at twice the sum of the required digits and the ramification index. The extra digits recover equality of the factors after cubing. This avoids a lifting recursion with a growing support.

The same linear test simplifies the algebraic good-prime separation and the high-exponent graph calculation. The ordinary residual field at the lifting prime is the only use here where the second residue component does not separate over the original base.

## Why the first digit suffices

At current ratio h = 1+pi^i a, normalize to depth 3i and read the linear term from digit r = e−2i after dividing by pi^(3i). For (e,i) = (3,1),(8,2),(8,3), the indices r are 1,4,2. They lie below both e and 3i, so the ring used to read this digit is in characteristic three, even at a node. The cube of a series has no term at any of those indices. Its missing term permits a global linear correction in every case. At (8,1) the putative index is six. The coefficient of pi squared in a can contribute to its cube there. Thus the same correction cannot be asserted. The obstruction at that first step is exactly a regular differential from the third digit. If it too vanishes, reach depth four and multiply by an inertia translate to cancel the fourth digit. Depth five then contradicts the linear separation. This recovers the inertia exponents 1,3 directly.

For the opposite nonsplit orientation the stable line is unramified. A lift of the negative quotient can be made negative for one inertia involution. The maps to normalized component classes have trivial inertia targets. They annihilate that lift and every inertia difference, hence the unramified line. The line has an index-one representative with common slopes, forced zero by r. Index-one cube detection now contradicts the vanishing of its component residues. This argument needs neither a smooth lower model of the twist nor a Hopf order on the slope kernel.

## Global representative array

The assumption that every order is divisible by m could hide a variable family of lift tests at named complex values in MI 15. A precomputed exceptional set suffices. Put the discriminant alongside 0,1728 and infinity before choosing any representative. For all other support take the squarefree part of the norm with the exceptional factors removed. In the finite algebra on those base values and sheets, order i is excluded by putting the i-th derivative in the ideal generated by the preceding derivatives. The derivatives must be taken before reduction by the support polynomial. For example, at u=0 the functions x−1 and x−1+u on x^2=1+u^3 have identical values but orders three and one at x=1. A failed linear membership gives one named root of the squarefree base polynomial and one simple point above it. Apply the analytic input at that one place. Computing all successful memberships uses finite sign tables on the original names. Nonpowers have a linear left inverse as well. The remaining algebraization is the simultaneous one for the whole array over fixed constants. The analytic construction of that array has not been replaced here.

## Scope

The estimates giving a passing graph and the upper integral recovery are independent inputs. The new argument begins from the upper systems specified in MR, or supplies a smaller proof of their Kummer-table input. It gives no general graph sign from local geometry, no separate analytic continuation theorem, and no removal of the order or signed modules used for higher congruences after MI (45.3).
