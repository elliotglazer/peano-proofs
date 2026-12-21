# Additive reduction and the two wild cubics at three

## Residual starting points

A local companion only has to reproduce the first layer. Any two
signs with cyclotomic product have the same unramified factor,
and twisting by the cyclotomic sign puts the stable line first in
ordinary order. With the common sign s on arithmetic Frobenius,
the family y²=x³+s x²+c separates the split and nonsplit unit
classes. For the other classes, choose c so that the inverse of
j has leading unit prescribed modulo nine after division by
three. The second term of the inverse Fourier expansion has
coefficient 744 divisible by three, so this already specifies the
Kummer class. In the absence of a line only two inertia pairs are
possible. Cubing on F₉ exchanges their two entries and the
cyclotomic twist exchanges the pairs. A Frobenius operator is
u times cubing, with norm u determined by the determinant. This
removes any ambiguity in the companion since every norm-one
ratio is a square.

Thus the local conductor exponent of the complex lift only
takes values 1, 2, 3, 5. For the last two compare the action on
the three complementary projective lines with that on the roots
of a Kummer cubic, after subtracting one from the generator in
the unit case. The derivative orders for the Eisenstein
generators are three and five. This conductor belongs to the
complex lift of the residual action. It need not be the exponent
for the original elliptic curve. In particular it cannot specify
the higher local equations for the wild additive cases.

For the latter cases I normalized the short equation allowing
the order of B to be −1. This prevents confusing the two cubic
rows. The first, d=4, becomes good with translation α and scale
π=α−s where s²=−A/3. The second, d=0 and v(B)=−1,
needs translation alone. In the second row α has order −1/3
and π=1/α. On the resulting good equations the orders of the
quadratic coefficient are respectively one and two in units
of π. The residual inertia image is S₃ in both.

## The wild tangent calculation

The special action is translation in the abscissa by ν, with
the three translates lying on a horizontal line. This gives
1+σ+σ²=0 on the formal group including all nilpotents. An
identity on geometric points would be empty here. The model of
the endpoint is forced by the valuation sum for a parameter
and by the analogous sum for a dual generator. In the second
row this needs connectedness on both sides for the strict
inequality. In the first row the dual value 1/6 follows by
evaluating a nontrivial character on a point whose parameter
has valuation one. Interpolation alone has larger losses.

For a self-extension use a torsor parameter t, the quotient
parameter Y, and the defects of multiplication by three,
addition and wild translation. Correcting t by a function g
of Y changes these by [3]g, ∂g and ∇g. The first surviving
term of the multiplication defect is aY³ and the additive
defect can be cleared on that layer once this coefficient
vanishes. At layer zero the equation for degree nine has
coefficient c−c⁹. One is allowed an unramified enlargement to
solve it. At subsequent layers it has coefficient c. The
adjustment by π^(j−3)vY³ at layer j≥4 is legal because the
cube of the formal sum agrees with the sum of cubes modulo
π³ on the product of the two kernels.

There are two traps in counting the small layers.

1. In the first cubic row the πY⁵ term of the wild defect
contributes to the π²Y³ term of the norm. Its first difference
produces 2νπY⁷, and a further difference contributes
2ν²πY⁹. The reduction of Y⁹ carries a factor π. This term
cancels the contribution from [3] applied to the original
defect. The remaining equation is the trace-zero condition on
v/ν. Thus the special coordinate change by cY with c in F₉
removes v, and the same descent equation then removes the
first layer of the multiplication defect.
2. In the second row the relation a₀=ν(β+β³) can hold with
a₀ zero and β nonzero. This occurs for trace-zero β when
ν²=−1. The linear term β records descent on the tangent
space and must be counted separately. Frobenius makes β/ν
a prime-field coefficient. In the β-kernel the potential
remaining layer is two. The allowed changes there form a
Frobenius-stable additive subgroup W. The number of fixed
cosets is at most three because x³−x in W has at most
3|W| solutions. This argument avoids having to classify W.

At exponent nine the multiplication defect is instead the
difference between tripling the parameter and taking the
parameter of the tripled point. The first cubic coefficient
modulo π⁴ gives −νa=L₂v, while the degree-nine norm at t=0
forces v/ν to have trace zero. Here the ninth powers are
visible and this step would fail on the killed-by-three
subgroup alone. A change by cY now removes a. This proves
that a fixed-determinant direction lifting modulo nine and
with zero β is a coboundary on reduction.

## Producing the nonzero mixed direction

The square-zero element given by tangent descent modulo
three gives a quadratic constraint, and the preceding
exponent-nine test gives another constraint with a unit
coefficient on 3X. A possible common factor Y+3s would
survive both constraints. To rule this out it suffices to
adjoin one representation specializing to E[9] with a
nonzero derivative modulo three. Its β cannot vanish, by
the exponent-nine test. The proof of the simultaneous
algebra implication is in the quadratic argument (`working/wild-quadratic.tex`).

The normalized good family is Y²=X³+tX²+A X. Comparing the
cubic coefficient −8t of [3] detects one digit of t whenever
a map of models reduces to identity on a sufficiently large
subgroup. After recovering that digit the congruence on the
map itself gains a digit on the next smaller subgroup. This
shrinking of the subgroup avoids attributing independent
meaning to high coefficients in a finite parameter algebra.
Matching nearby torsion points by their parameters is integral
because the denominator in each interpolation summand has
valuation 3h for exponent 3ʰ. Counting this loss once per
point and adding the losses over the whole group would give
an unnecessary bound.

When ν²=−1 the special centralizer of σ and Frobenius consists
of scalars up to the top degree needed here. A rational change
of b=3B by 3⁹ leaves E[9] unchanged but is detected before
exponent 3³⁸ by this rigidity. For ν²=1 the centralizer also
contains σ itself. A change of b alone gives no such test.
Instead force a change of the Frobenius operator by the
prime-to-three isogeny γ=4+3³⁶(1+2σ) on the reduced curve.
Dividing by four makes γ initially identity, with first
nonidentity term of degree 3⁷³. A scalar discrepancy can only
appear at a power of three with even exponent.

A lift of the kernel of γ gives a quotient, but the target
need not be the Frobenius conjugate of the starting curve.
Normalize after translating the image of the marked two-point.
The integral formulas then depend on the good coefficient t
without precision loss. Comparing the linear and cubic terms
of the quotient map l gives t′=t/l₁²−3l₃/l₁³. The induced
change b↦G(b) preserves a first differing digit. Solving
φ(b)=G(b) to the required precision thus reduces at each step
to z³−z equal to a prescribed residue. Finite unramified
extensions supply all these digits. Match the nearby target
and conjugate curves on torsion, and modify Frobenius using
this matching and the divided isogeny. The inertia centralizer
on E[9] is scalar, so the first two digits are unchanged. A
scalar unramified correction of the determinant has no effect
on the obstruction in degree 3⁷³.

Finally take the last exponent at which the new representation
and E agree after a change of basis. Divide by their common
power of three at that exponent, retaining two further digits.
The resulting infinitesimal representation inherits the
required model because it is a subquotient of the two additive
modules. This is a local construction. It requires no second
global curve or global modularity assertion.

## A marked cusp at arbitrary three-power level

The operator at the inverted quartic prime two must belong
to the actual good trace algebra. Showing that it commutes
with the good operators would leave a gap. The integral
Fourier dual argument in the original comparison (`teams/13/wild-operator.tex`)
uses the tame Legendre field. On adding three-level there is
no general invariance of the valuation under every slash
operator, because different components can have different
valuations. Only the cusps preserving the 3-power line are
needed here.

Adjoin u=j(3ᵃz) to the field with full tame labels. Its
conjugates have expansions j((bz+c)/e), with be=3ᵃ and
the matrices primitive. The marked root alone has leading
pole order 3ᵃ, also on reduction modulo three. This makes
the derivative of the monic polynomial a unit at u even
when some of the other roots become indistinguishable.
The initial value j(z)^(3ᵃ) is congruent to u. Finite
Newton approximants now lie in the full-level field, with
u and every approximant fixed by Γ₀(3ᵃ). Thus the valuation
of a polynomial in u with tame coefficients can be computed
on a tame expression before or after applying one of those
labels. The valuations agree. A separate bounded-denominator
argument is necessary to pass from fractions of series to
actual coefficients.

Each matrix in the word at two has determinant one and
uses only powers of two in its denominator. Choose the
representatives upper triangular modulo the three-power.
The primitive integral direction of the first column gives
the required Γ₀(3ᵃ) factor. All other factors preserve
integrality directly. One can therefore delete at three
as well, increasing its exponent by one, and restore the
original coefficients by the prior extractions U₃. This
works even before fixing an eigenvalue at three. As in the
nodal calculation one includes all diamond translates in
the definition of the Fourier lattice.

## Why both signs at 81 survive the other prime conditions

After the change of variable by nine, diagonal modulo nine
is a normal subgroup of the projective identity group modulo
three. The quotient is the pair of off-diagonal coordinates
over F₃. An order-three quotient has norm kernel equal to
the image of δ−1 on a regular orbit. The two-dimensional
quotient is handled by a flag, identifying coinvariants with
invariants by the norm at each step. A proof of freeness on
individual cyclic subgroups alone would not justify this use
of the elementary abelian quotient. Here the larger group
is free since it lies in the projective three-kernel, and a
single separating prime r₀ supplies all the section corrections.

For the first cubic row the ordinary twist has nonzero
valuation. Restriction of its class from level 3N gives a
vector fixed by the upper shear at the three-marking. If it
were also fixed by the four-group, the section correction
and a prime inverting the shear would give descent to N.
The order over the unramified ring there would force zero
valuation. Thus the three nontrivial characters of the
four-group all occur in the restricted vector, by the
three-cycle of the shear. In the second row the initial
vector already comes from N. It has trivial four-group
character, and both short sums after rotation are zero
on this vector modulo three. Each sum has three equal
terms there. The corresponding characteristic-zero
selection retains the summands on which both eigenvalues
have positive valuation.

The main compatibility issue occurs in this last case.
Starting with a characteristic-zero tame type projected by
a denominator divisible by three, then restricting a
primitive element of that type and applying the short tests
modulo three, could lose the element. Instead make the short
selection first, with the other labels still free. For each
cyclic subgroup Z of order three of those labels, use the
entire product P×Z in the free-group calculation. Applying
the P norm and difference combination to this regular
module leaves a free module on Z.
The short sums transport the old labels by diagonal
conjugation rather than fixing every one. Their stable
kernels and complementary images are nevertheless
invariant under those labels. Hence the simultaneous
short projection is equivariant and preserves freeness
over Z. The same applies to the signs at the three-cover.
After induction to the determinant label group and final
Hecke projection the character still vanishes on all
elements of order divisible by three. This is exactly the
trace condition used for the old tame and inverted
quartic substitutions. The characteristic-zero systems
obtained in this order lie inside the ordinary level
81N as well, so the comparison against the full lower
lattice at the cubic primes is available unchanged.

The modular order at three for these modules uses the
separate cubic chart construction (`teams/26/wild-three.tex`).
The global twist is χ₋₃ for the first row and trivial for
the second. The frame and model tests at three are made
after undoing this twist. This preserves the tangent
coordinates up to multiplication by fixed units. If the
twist is also undone in the simultaneous global matrices,
one must change the Frobenius sign and the specified local
sign together at the changing primes.
