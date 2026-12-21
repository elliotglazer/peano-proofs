# Arithmetic modularity transfer, working notes

The later [wild cubic notes](wild-notes.md) cover additive
reduction, local model tests, the mixed direction, the
marked Fourier valuation and simultaneous level-81 types.


One must pass this last calculation from the plus part
to the whole kernel without assuming that a local involution
commutes with every geometric operator. Use the larger
intersection of the transfer kernel with u₃=±1.
The transfer is a norm in a coefficient-stable field
extension, and u₃ is a Hecke operator. These intersections
are therefore stable under the full Galois action and
matrix units. On the sign opposite the residual unramified
character this forces zero, and on the chosen sign it
forces T=0. The simultaneous trace coordinate V kills
the lower level, hence maps the whole upper space into
the desired signed kernel. On the lower branch the
transfer composite equals T(2−T)/(1+T), an associate
of T. This gives exactly the inputs for the length
comparison b05:cross. A local test point V equal to the
coefficient uniformizer suffices there, without first
exhibiting a characteristic-zero form with nonzero V.


To force vanishing of the Kummer valuation at the lower
level at all precisions, split the unramified characters.
Restrict the extension to a cyclic quotient generator
and project its subline to each cyclic summand μ_m.
The constant quotient has every indicator in its order
by injectivity of reduction. Duality identifies the
order on μ_m. Translation by μ_m grades the functions
on the fiber at one, and translation by a chosen integral
point identifies them with μ_m after base extension.
A generator of weight one therefore has m-th power
a unit already over the original unramified base.
This gives V=0 in the full coefficient algebra.

At a node on the curve the inverse Fourier series for
1/j gives q with valuation n=−v₃(j). Grid functions
at q recover every torsion point. Possible specialization
collisions are ruled out by applying both signs of the
chord identity and the tangent identity, using that the
grid has odd order. The twisting sign is given by −c₆.
The valuation coordinate is n, so T=0 is forced in the
universal ring if three does not divide n. If three
divides n the residual local ring has the intersection
TV=0. A seed on the V=0 branch alone cannot detect V
by reduction.

Use both levels simultaneously. On the lower level
specialization is injective on the plus part of
inertia. The short and long Hecke factors then give
t₃=d+3/d for the ordinary quotient Frobenius d.
On the upper level the norm to the lower is the product
of the first residue and the cube of the second. Cubing
is an isomorphism between these two fields. On the
kernel of transfer, vanishing of the first specialization
therefore forces both to vanish. It forces all slopes to
vanish as well, and the two residue divisor roots match
at the nodes since their cubes agree there. This again
gives injectivity on the plus part. The short Hecke
factors alone now give u₃=d on the signed new kernel.


Removal of 3ᵉ down to 3 uses only finite cohomology.
The permutation coefficients on primitive projective
rows have simple factors trivial, the three-dimensional
sum-zero space, and their determinant twists. This explains
why the ambiguity is precisely a cyclotomic twist.
For an ordinary nonsplit extension the inverted ordering
of its characters excludes this twist by the inertia-line
argument below. In the split case one needs the direct
trace of the product of the theta and weight-one forms.
The combined statement uses b05:cubicsplit for the latter
case and b05:cubicall followed by b02m:lowerthree in the
other cases. The required prime-to-three level has exponent
one at all primes with three-element residual inertia,
including two. The even-level step allows an extra factor
two at an unramified prime, handled separately in
the odd-level argument (`teams/04/odd.tex`).

## Ordinary lines and the branch change

At exponent 3ʰ take the slope map into the node list
modulo 3ʰ. Its quotient is unramified. On the kernel,
ratios of local divisor roots modulo one rational
function and integral local units give a finite flat
model using the normal coordinates of b04:hopf.
At a node include the difference of the two constant
terms in the additive computation. The kernel on
constants reduces the number of these coordinates by
one. This supplies the extra coordinates for the
cycles of the component graph.

The resulting filtration has a stronger consequence
than knowing the additive composition factors. Write
K for the reduction kernel in the finite flat subgroup.
Every stable subquotient of K also has all points
reducing to the origin, by restricting functions and
intersecting with quotient functions. An unramified
simple subquotient would have positive integral coordinate
orders, contradicting the half-order bound. Thus in the
ordinary case K has only the ramified composition factors.
Its character dual is again flat and has only unramified
factors, so its reduction kernel vanishes and its entire
action is unramified. This forces full cyclotomic inertia
on K. In the rank-two representation K equals the minus
line of a lifted inertia involution. Matrix units pass
the calculation to the entire selected cohomology.


A class with inertia orbit of size one or three has a
representative over that ramification index by normalizing
the cube ratios at one unramified ordinary point and then
using Hilbert ninety. Thus after using the index-six field
to compute slopes one goes back to the smaller index to
detect the class in the two residue fields. The reason this
matters is the local divisor-root correction. At depth i
the error of (1+πⁱa)³ starts at min(3i,E+i). For E=3
only i=1 requires special treatment. Subtract an unramified
lift of the first, cubic, coefficient from the rational
error. Modulo π² the unramified chart has no linear term
in π, even at a node where xy=3. The next coefficient
therefore gives a rational correction of a up to a regular
chart element. The linear correction works at every later
depth. Arbitrary precision cube approximations give an
actual rational cube by taking traces against a fixed
basis with bounded poles and applying the polynomial
ideal identity argument to finitely many coefficients.

For irreducible tame inertia of order eight the residues
are automatically cubes. Work with π=3^(1/8). At i<4 the
leading error gives a regular exact differential because
its polar part is a cube. If it is zero one can correct
globally as before. At i=4 multiply the class by its
translate under a primitive inertia element. The fourth
power of the tame character is −1, so the error moves up by
one order and the resulting class is still nonzero. The
remaining corrections are linear, which would force a
cube. Hence there is a nonzero differential at order 3i
for i<4. The characteristic polynomial on inertia must
annihilate the corresponding character θ^(3i), giving
θ and θ³ and excluding the cyclotomic twist.


## Lowering the level at three

Working at 3N₀ leaves two components. A direct comparison
of Gauss valuations admits an unwanted exception when the
ramification index E of the coefficient field is divisible
by three. In that case the edge slopes cease to be determined
modulo three by the difference of the component orders.
This is exactly the situation for a nontrivial unit Kummer
extension. The following calculation resolves it.

On the Legendre equation choose the inverse abscissa x
of a three-line and write y=4(1+λ)−6λx+λ²x³.
The relation is xy=3. One component has ordinary good-level
field. On the other the extra coordinate z=λx satisfies
z³=−λ(1+λ), so its field becomes the first by cubing.
There is an edge at every full-level point over λ=−1.
After making all divisors integral in depth by local
interpolation, let nᵢ be the total horizontal order divided
by three at depth i. At E=6 the missing contribution is
the first moment ∑i nᵢ modulo three.

Take the wild generator with σπ/π=1+cπ+O(π²) and compare
σf/f. On subdividing each edge into six pieces the first
two coefficients are constant on every component and
match at every node, so they can be removed. The next
coefficient on an exceptional line with coordinate t=x/πⁱ
equals (−ic t h′/h)³ up to a constant. Here h is the
product of the horizontal factors of depth i reduced
after division of their exponents by three. Its degree
difference is nᵢ. Consequently the two endpoint values
differ by (−ic nᵢ)³. These differences telescope over the
chain and give the same answer on all edges. This makes
the moment independent of the edge. A non-Eisenstein
prime then kills this common slope because every quotient
by a subgroup of that prime order preserves x up to
a unit at the node.


## Local models at three

For an ordinary residual line choose the unramified quotient
sign a, twisting if needed, and split the unramified character
η of a lift in degree 3ʲ at radical precision j. Over that field
the extension cocycle becomes an ordinary Kummer class. The
unit coordinate is free because the three-adic logarithm divided
by three identifies principal units with the unramified additive
ring, whose Frobenius module is regular. The valuation coordinate
v must satisfy (η(Frob)−1)v=0. There is no inflation problem at
degree divisible by three. An inertia element of sign −1 makes
the coboundary parameter unique, so an invariant class extends
by solving the conjugation differences for this parameter.
Allowing the line slope and this coboundary parameter gives four
relative variables on each branch. Over the intersection, the
dual-number tangent of the union has an extra direction.

To impose finite flatness directly use the lattice of integral
functions on the geometric group, with the Hopf maps integral.
The triple coproduct yields a particularly useful equation.
After putting all arguments equal, the linear term is three
times the original coordinate. Every other term except a pure
cube has coefficient divisible by three because cyclic
permutation orbits have length three. A nonidentity point
therefore has some coordinate of valuation at most 1/2.
This gives a finite lattice bound by indicator interpolation.

For a reducible residual group the unramified quotient point
cannot reduce to the origin. Its field has ramification one or
three. In the latter case only minimum valuation 1/3 is possible,
but the linear term would then have valuation 4/3 and the
pure-cube sum cannot. The wild extension from the valuation
Kummer class also fails the half-order bound by taking
differences with a conjugate. These two facts give the
ordinary tangent with zero valuation on dual numbers.

In the irreducible case inertia has order eight. A nonzero
residual point in the ambient dual-number lift has minimum
valuation exactly 1/8. The alternative 3/8 again gives an
impossible valuation between the leading and next possible
terms of the cubic sum. For each lifted point its translations
over the residual field are an elementary abelian extension
of order at most nine. The different compares the conductor of
each scalar character to the uniformizer differences, giving
last unit index at most eight. Equality forces every nonzero
character at that point to have index eight. This would give
two independent values on the eighth unit layer, whose adjoint
invariant space has dimension only one. The sixth layer is
exhausted by cubes from the second layer. Intersecting the
remaining inertia characters and the Frobenius exchange of
two lines leaves at most one parameter.

A trace algebra acting faithfully on the joint module gives
the rank-two representation inside copies of that module
by matrix units and evaluation at all elements. This is
important for specialization. Reducing the coefficients of
an ambient matrix action could otherwise miss directions
divisible in the ambient matrix ring only.

## Good level with residue characteristic three

A short Weierstrass normalization with fixed coefficient
−1/48 cannot be reduced at three. The denominator disappears
on subtracting one two-torsion abscissa and normalizing by
a second. The third is the Legendre parameter λ whose first
term at infinity is 16 times the square root of the Fourier
variable. At λ=0 and 1 the rotations are shears by two with
independent primitive directions modulo two. At infinity
the transformation of ordinates introduces an additional
minus sign. This rules out invariant lines modulo every odd
prime dividing the level by the scalar character argument.
The two-primary factor uses even shears plus the common sign.
The resulting integral charts have exponents one or d/2 and
avoid the colliding j values.

For the curve itself over an integral good equation at three,
the coordinate t=−x/y near the origin has an integral formal
addition rule from the line through (t,−1,z(t)) and
(u,−1,z(u)) in homogeneous coordinates. Translate a center
lifting each reduced point using this rule. The initial powers
of t on each fiber give a Hopf lattice, because the monic
root polynomial reduces to a pure power and substitution
therefore uses finite truncations at every precision.


## Selmer dimensions at three

A first idea was to pass to the entire three-division field
and average the trace pairing. Its degree can be divisible
by three, so this loses the adjoint information. The three
quaternion axes improve this immediately. The residual group
permutes them with signs and the stabilizer of each has order
dividing sixteen. On each orbit the signed coefficient at
one representative thus has an exact averaging projection.
The global and local adjoint calculations can be made on these
coefficients directly. The restriction isomorphism on global
cocycles uses an explicit lift by averaging the factor set
on the stabilizer and then transporting over its cosets.

The scalar pairing uses only cyclic reciprocity with specified
unramified places allowed outside the modulus. Approximate a
local argument y by a global z that is close to one at all
other modulus places. The negative Frobenius sum of the
outside divisor of z is a local functional. For an unramified
character one obtains valuation times the Frobenius value
by taking the modulus away from that place. This also proves
that the local functional depends only on the local character.
The global sum is zero by multiplying the approximations.
Norm images are in the kernel. If a ramified additive
character had zero functional, adding a nonzero unramified
one would leave its unramified functional unchanged. But the
sum is ramified and its cyclic extension is totally ramified,
so the functional vanishes on the norm of a uniformizer,
of valuation one. This contradicts the unramified formula.
Thus the pairing is perfect by the equality of Kummer dimensions.

Write A and B for the untwisted and twisted global spaces,
u₀ and u₁ for the sums of the corresponding invariant
dimensions over S and infinity. Write c₀,c₁ for the two
class-group multiplicities obtained by the signed projections.
Kummer gives dim A=u₁+c₁ and dim B=u₀+c₀, because passing
from additive characters to cube classes introduces the
cyclotomic twist. The strict kernels have dimensions at most
c₀ and c₁, respectively, by the injection of unramified
characters into class-group characters and finite projection
counts. The dimensions of the two images therefore sum
to at least u₀+u₁. This is the whole local dimension on one
side, the local degree term at three adding three and matching
the two infinite-place dimensions. Orthogonality forces equality.
This argument avoids assuming the existence of every unramified
class field.

For local tangent subspaces of dimensions at most h⁰ₚ away
from three and h⁰₃+1 at three the resulting primal dimension
is bounded by the dual dimension n. Choose n auxiliary primes
identifying the dual subspace. At each such prime both full
local spaces have dimension two, and unramified lines are
mutual annihilators. The identifying trace evaluations are
exactly nonzero multiples of the unramified coordinates,
because residual Frobenius has prime-to-three order and
distinct eigenvalues. Orthogonality now forces every primal
class with the same original conditions to be unramified
at all the auxiliary primes even if ramification is permitted.
It follows that the needed tangent dimension stays at most n.
The unresolved step is placing the first-order maps of the
joint algebra in these conditions.

The proof (`teams/02/modularity.tex`) is local research on uniform transfer.
It does not assert the weight-two modularity theorem over arithmetic.
These notes record the reductions, unsuccessful shortcuts, and the
specific algebra behind the tests.

## Prior FLT and field arithmetic

The fixed-box part of the public FLT transfer starts with the
correctness of a closed finite search in ordinary mathematics. Its
Wiles input provides no proof about all internal curve codes.
Instead use the finite-field, number-field and integral-lattice
calculations of the earlier Dedekind zeta work. The key distinction
is that a chosen field presentation and a residue map have finite
calculation traces. The premise that a weight-two cusp form exists
at every curve does not follow from this observation.

## Frobenius and inertia

For odd torsion I initially considered the quartic three-division
polynomial alone. Its discriminant is −27Δ², useful for identifying
the determinant character, but a uniform proof for odd prime powers
costs little more. On the real cubic take a point of maximal abscissa
and then a point of maximal abscissa outside its cyclic group. With
both ordinates positive their difference has larger abscissa than
the second point. The sign calculation still works in the middle
interval where the cubic derivative is negative. This rules out a
scalar conjugation even when every root of the abscissa polynomial
might a priori be real.

The generic quadratic equation for Frobenius gives the matrix
characteristic polynomial except when the matrix is scalar modulo
the residue prime. Translation by all killed points gives the
missing divisibility of the degree, including in the inseparable
case. At precision ℓᵏ there is an additional near-scalar issue.
Work at precision ℓ²ᵏ first. A matrix entry of valuation below k
leaves at least k digits in the trace comparison. Otherwise the
scalar argument works on the smaller subgroup. The towers consist
of arbitrary finite initial segments.

For the conductor calculation, use the trace dual at a prime and
the integral power basis over the field fixed by inertia. The
order of the derivative of the uniformizer polynomial is at most
e−1+e ordₚ(e), because its nonzero terms have different orders
modulo e. In the permutation formula the relative inertia over
the coset field is the intersection with the conjugate subgroup.
Counting invariants as orbits avoids invoking an Artin conductor
integrality theorem.

## Cyclic detection

Take the reciprocal-norm product over prime ideals of norm at most
2ʰ. The needed estimates are multiplicative within a constant times h.
Upper ideal counts follow by putting a small integer in each ideal
and recording the bounded residual ideal. For the lower bound, use
generators near W·2ʲ with perturbations of size 2ʲ in an integral
basis. The perturbations are small enough that no two generators
at one scale differ by a nontrivial unit. The upper product estimate
uses finite geometric sums with one common exponent cutoff. Taking
the mean of a binary upper bound on the log norm puts at least
half the weight below 2^(16nh). Removing higher-degree primes costs
a factor at most 2ⁿ by the telescoping product of m²/(m²−1).

For a cyclic subgroup of order t, use all its subfields of relative
degree d dividing t. Möbius inversion of the degree-one products
leaves exactly Frobenius generators. After raising to power t the
lower bound is h^φ(t) divided by a constant of exponent at most t².
The elementary argument controls a generator, with no assertion
that it realizes a chosen power of that generator. This distinction
matters for a general class function. Equal-determinant trace tests
and the two cocycle evaluations both survive changing generators.

## Removing simultaneous residual failures

Write r,s for the two abscissas of a five-line. Doubling exchanges
them. The sum T, product Z and d=T²−4Z satisfy

\[
  (4A+3T^2+d)^2+4d^2=36T^2d .
\]

Putting h=(4A+3T²+d)/(2d) gives w=2h−11 and
j=(w²+10w+5)³/w. The extra three-line gives a quartic in h and
its normalized abscissa z. The useful substitution is x=z−1,
y=h x+3. Inverting the circle coordinates by
(S,t)=6(y,x)/(x²+y²) reveals two conjugate singularities at
S=1, t²=−1. The slope u=(1+t²)/(S−1) then leaves a quadratic
in t of discriminant (4u²−1)(4−u²). This gives the auxiliary
curve C with roots 0,−1,−16. The branch z=1 must be kept separately.

The same C reappears when one asks for absolute irreducibility
over the quadratic cyclotomic subfield. A rational quadratic factor
of the three-line quartic forces j=r³ and r²+12r+144 square.
Substitute w=t³ from the rational five-line. Removing a square
leaves (t²+t+5)²−12t², transformed back to C by taking half the
sum of the square root and t²+t+5. This gives two extra fixed
invariants. For a five-line rational only over Q(√5), the ratio
of conjugates yields ord₅(j) congruent to one modulo three.
The remaining three-line case needs C over Q(√5). Its twist
with roots 0,−5,−80 has rank zero by elementary square-class
descent, with no halves of its nontrivial two-torsion. Thus every
point of C over that quadratic field is killed by eight. The two
extra totally negative abscissas give only one rational invariant,
zero, as is checked by reduction at the two primes above 19.

## Switching on five-torsion

The degree-sixty rational function is built from the binary
degree-twelve form F and its Hessian. The normalized perpendicular
gradient of F transforms as a vector under every deck matrix,
including scaling. Thus the projective line v+qV(v) gives a
family over the rationals whose six five-line labels transform
as the original six labels. A matching of six-element sets need
not be projective. Taking q sufficiently small at a selected
finite place gives a unique nearby-point identification, and
the chord formulas make it linear. All such identifications
differ by scalars, so the discrepancy of the two global actions
is a character. Its square is detected by quadratic reciprocity.
The character is trivial on the selected decomposition groups,
so a correcting twist and integral scaling preserve any prescribed
finite coefficient congruences.

The specialization argument avoids an ineffective use of Hilbert
irreducibility. On the reciprocal parameter s the two root tests
have seven simple branches at infinity. A rational root times
the leading coefficient lies within C/s of a degree-sixty
polynomial on its branch. If 1681 consecutive progression terms
all fail, at least 241 failures use the same branch. The
integer Vandermonde determinants on 62 terms have modulus less
than one. Thus the integers lie on a rational polynomial, giving
a rational root identically by the degree bound 240. The poles
of the degree-sixty map all have order five, excluding both a
cube and the section with a triple pole.

## Twisting and residual detection

At an odd prime p at least five with integral j, semistability
would mean good reduction after a twist. Since the twist can
only move the discriminant valuation by a multiple of six,
the obstruction is already visible before trying minimal models.
The family A=45n, B=5 for positive n prime to six exhibits an obstruction simultaneously
at the plausible small lifting primes. Therefore the
congruences in the switch are deliberately one-sided. They
can preserve good reduction and separate extra bad sets,
while they leave a genuine lifting problem at an originally
additive prime.

For the adjoint calculation we need a test invariant under
powers generating the same cyclic subgroup. On elements acting
with distinct eigenvalues the natural trace derivative
tr(c(g)ρ(g)) has this property. If the determinant character
at g is one and its value is nonzero, the order of g is
divisible by ℓ. Replacing g by a generator gʲ multiplies the
test by j times the nonzero linear coefficient in
ρ(g)ʲ=bI+b′ρ(g). Thus the cyclic prime theorem suffices.
Testing at elements over the full ℓ-power cyclotomic kernel
also costs little. The central kernel over the residual
image has cocycle value in the invariant subspace, which
vanishes by the restricted absolute irreducibility hypothesis.

One issue is the failure of averaging on the full groups.
In characteristic three the traceless quaternion axes span,
and averaging on the normal group of order eight suffices.
At five kill the lower-left entry of the cocycle on a Sylow
generator using a diagonal element conjugating the generator
to its square. The remaining two entries are coboundaries.
The cosets of that Sylow subgroup can now be averaged.
For the twisted and untwisted representations the lower-left
scaling factors are 1 and 1/2, both different from 2.

The untwisted tests have a second use. Trace agreement at
these primes determines strict conjugacy of lifts over every
finite local algebra with fixed determinant and the given
residual basis. This uses repeated comparison through square-zero
layers, where the error is a traceless cocycle. The comparison
primes need not depend on the final precision. Their traces
then generate a finite universal local algebra at each radical
cutoff. The subtle part is descent to the trace subalgebra.
In each next radical layer choose a complement to what is
already in that subalgebra. The complement is a square-zero
ideal since the layer action factors through the residue field.
Project the lift along it and use the trace comparison to
conjugate to the projected lift. The remaining ideal
intersection argument uses only a two-ring fiber product.

## A finite patching argument

The target is dimension zero of the kernel up to the precision
actually needed. An inverse limit of auxiliary modules would
require compatibility or compactness with a uniform supply
of inputs. A direct Koszul calculation needs a single module
and spends one digit per variable, counting ℓ as a variable.

Suppose M is free over the truncated auxiliary ring of depth h,
and acted on compatibly by the truncated deformation polynomial
ring of depth L≥h. Write t for the auxiliary variables and ℓ,
x for the deformation variables and ℓ. Assume each tᵢ is a
linear combination of xⱼ with coefficients in that ring.
The vertical Koszul complex for t is exact in positive degrees
up to one degree of precision. Indeed, for each polynomial
monomial times an exterior generator, group by its multidegree
including the exterior indices. Contract by wedging the first
positive-weight index and removing its monomial factor, or by
zero if that index was already in the exterior list. The
anticommutator with the differential is the identity. This
works over small residue fields even in degrees divisible by
the characteristic. A radial derivative contraction would
instead introduce an unwanted integer factor.

A cycle z of horizontal degree one must be a boundary to
precision h−d with d the number of x variables counting ℓ.
To see this, wedge z with all d corrected vertical generators
whose differentials vanish after subtracting combinations
of horizontal generators. In total degree d+1 every component
in the original basis has positive vertical degree. Eliminate
components in descending horizontal degree. Each elimination
loses at most one digit by the vertical contraction, since
the differential in the other direction preserves every
power of the auxiliary ideal. Projecting back to the full
corrected wedge gives the claim about z.

Finally a relation among minimal module generators lies in
the maximal ideal times the free module. Decompose it using
the x variables and project to M. This makes the previous
cycle. Subtracting a lifted Koszul boundary leaves a relation
in the maximal ideal times the relation space, up to degree
h−d+1. Iterate the inclusion through the nilpotence length L.
Thus the module is free at deformation precision k≤h−d+1.
In the paired Hecke application d=n+1, so h=k+n works when
k≥2. The congruence output needs the curve coordinate in the
joint algebra. Small cotangent rank of the Hecke projection
alone leaves room for an extra direction in this coordinate.

## Recovering a missing T₅

Suppose the away-from-five Hecke eigenvalues are already
the desired integers. A congruence at five modulo five
alone does not force equality by the coarse coefficient
bounds. An additional mod-three comparison is available
from the weight-one construction. The issue is to justify
recovering that comparison at five from coefficients outside
five, on the same prime-to-five level. Over the complex
numbers a finite-index group argument suffices for deletion
injectivity. It loses control of the integral structure under
translation and reduction.

In characteristic three take the six determinant-five
transforms Yᵢ of j and Zᵢ of the weight-two form, and
interpolate Zᵢ=C(Yᵢ). The support condition makes the five
finite Zᵢ equal after reduction. A nonconstant C would have
degree five. The ratio of its two top coefficients would
then recover j(q⁵) up to the invariant sum of the Yᵢ.
After clearing the squared Vandermonde and the cusp poles,
take the product of the translated linear factors giving
that ratio. Different translates can have radically different
three-adic denominators, so first scale each factor to have
least coefficient valuation zero. Their product is still a
scalar times a full-level expression, and its reduction is
a nonzero polynomial splitting over series with exponents
in 1/N times the integers. But the polynomial of the six
Yᵢ is irreducible over the reduced j-field. The rotation
cycles five of them, and the remaining one fails the only
possible polynomial identity in j at coefficient q. This
contradicts the exponents of the five rotated terms. A
constant C gives f(q)=25 f(q²⁵), excluding the first
nonzero coefficient.

The same six neighbors coalesce in characteristic five.
For this case I used a prime-to-five N-division grid of
the lattice with E₄ reducing to one. Its coordinates lie on
a curve with fixed coefficient A and variable B=E₆/864.
The two nodal fibers give elementary shears of order N.
A common invariant line at any prime divisor of N would
have a scalar character trivial on both nodal rotations.
It must be nontrivial at infinity, since after the sixth-root
change there the rotation acts without fixed nonzero points
on y²=x³+1. Removing any five-primary part leaves a nontrivial
character of order prime to five. A corresponding eigenfunction
to that power lies in k(B) with all finite orders divisible
by the order of the character. Factoring it into linear
factors makes the character trivial, a contradiction. Thus a
shear in each prime-power factor has a conjugate with independent
fixed direction, generating the determinant-one action.

To pass from grid functions to an arbitrary form, give each
matrix a marker by taking a formal linear combination of all
its grid abscissas. Markers distinguish the matrices modulo
the global sign, even at composite level. Interpolate the
squares of the translated forms, clearing the Vandermonde.
The cleared expressions have full level and reduce to
polynomials in B. This forces all normalized translated
squares into the grid field L and makes them conjugate.
No normalized translate vanishes. The normalization therefore
preserves a given nonzero reduction at the identity.

Support on multiples of five puts the square of the form
in the kernel of the formal Euler derivative on L. That
kernel is L⁵ because [L:L⁵]=5 and the derivative of B is
nonzero. At the smooth sixth-root chart over infinity the
squares have pole orders at most four by the weights of
their elementary symmetric coefficients. A fifth power
cannot have a pole there of order between one and four.
The minimal polynomial is therefore integral at every
finite point and at infinity, with constant coefficients.
A nonzero square of a positive-order series is excluded.
This also proves that in the away-Hecke transfer one may
choose an integral spanning determinant prime to five,
eliminating all additional precision there for 5-power maps.



