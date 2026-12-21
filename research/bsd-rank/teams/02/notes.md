# Rational points, working arguments and revisions

These are the mathematical working notes for the local article (`teams/02/proof.tex`).
The review (`teams/02/review.md`) gives the claim inventory and source pins. The
objective is uniform arithmetic over integral short Weierstrass equations.
The length of a tuple, its entries and the curve are all inputs.

## 1. Group identities without an associativity case tree

The initial target was the test in [the draft, Section 2](../../../../releases/bsd-rank-v1.0.0/rank-arithmetic.tex).
It quantifies over all integer coefficient vectors on a variable tuple.
To replace a relation by the word read from its digits, the point
operation must be associative on every branch, including when a partial
sum or an input is at infinity. A computation with generic slopes has
denominators that vanish precisely in several of these branches.

An efficient certificate uses the coordinate ring of the affine cubic.
An affine point gives the two generators $X-u,Y-v$. Their norm under
the involution gives the vertical divisor via elementary product
identities. Multiplying the three pairs belonging to a line gives a
product contained in the one-generator list $(Y-l)$. Its product with
its conjugate gives $(f-l^2)$ exactly by the vertical calculation. Thus
the first containment reverses by scalar cancellation. This handles
a triple contact by the same polynomial identity as three distinct
roots.

The remaining issue was injectivity. An element of
$\mathbb Q[X]+Y\mathbb Q[X]$ has norm $a^2-fb^2$. The two possible
degrees have opposite parities. Hence a nonconstant element has norm
degree at least two. If a point ideal were principal its generator
would divide $X-u$ of norm degree two, and so would be a scalar
multiple of $X-u$. But that cannot divide $Y-v$. This is enough
to certify the injection using only the generators of the lists.
No general assertion about class groups is needed.

## 2. The original height estimates and a sharper pair inequality

For the draft estimate $H(Q+R)\le C_{E,R}H(Q)^6$, the only potentially
misleading step is the fifth power in the slope estimate. If
$Q=(x,y)$ and $R=(u,v)$, then

$$
H((y-v)/(x-u))^2
\le 16 H(y)^2 H(v)^2 H(x)^2 H(u)^2
\le 16(1+|A|+|B|)H(x)^5H(v)^2H(u)^2.
$$

Subtracting $x+u$ costs at most $4H(x)H(u)$. If $x=u$ the answer is
$O$ or $2R$. The remaining exceptions are $O$ in one of the two
slots. Thus the draft constant does work. Applying the duplication
lower bound twice costs $C_E^5$, since the first
inequality is raised to the fourth power. With base four the power
$16$ exceeds $6$. A single doubling with this same estimate gives
only a fourth power against a sixth power and does not give an escape
criterion.

For the duplication determinant, dehomogenize and remove the leading
row. The three residual columns from $F$ are multiplication by
$(3X^2+A)^2$ modulo the cubic. The other four columns are multiplication
by $4$ on the quotient terms. This gives $|\det|=\Delta^2$ directly.
The adjugate controls both the common factor and the archimedean
growth. Dropping the common factor before bounding it would invalidate
the lower estimate.

For binary digits the repair is to retain both outputs $x(P+Q)$ and
$x(P-Q)$. The symmetric sum and product have polynomial numerators
of bidegree $(2,2)$, with the same square denominator. The two
primitive output pairs give a primitive quadratic polynomial. If
its coefficients are bounded by $M$, each mixed product satisfies
a monic quadratic with other coefficients bounded by $M,M^2$.
Hence the product of the two heights is at most $2M$. This proves

$$H(P+Q)H(P-Q)\le K H(P)^2H(Q)^2.$$

It simultaneously gives binary escape, the quadratic upper growth
of multiples by ratios, and a two-sided parallelogram bound by
using the inequality again on the two outputs. The digit proof
needs a bit recording whether a nonzero digit occurred. For example,
with $P_1=O$ the one-step path carrying digit one returns to $O$.
Deleting that loop without the bit would leave the all-zero relation.

## 3. Replacing word lengths by a period

A path count bounds the number of digits. Exponentiating that count
is expensive and loses the expected square-root dependence on bit
lengths. The first improvement came from a relation
$[m]Q=\sum_i[n_i]P_i$ with signed $n_i$ and $m>0$. Form

$$Y_t=[t]Q-\sum_i[\lfloor tn_i/m\rfloor]P_i.$$

These points are periodic. Doubling moves to the residue at $2t$
after adding a sum of negative binary digits. A maximum over the
period bounds every height by the same escape threshold. For a
coordinatewise minimal relation with the coefficient of $Q$ positive,
all $m$ residues are distinct. A repetition would supply a shorter
relation in the same signed coordinate intervals. This alone gives
$m\le\nu(D)$ instead of an exponential in $\nu(D)$.

The first version used $m=\max_i|v_i|$ for a relation of least
maximum norm. Taking any coordinate works if minimality is imposed
coordinatewise, and then its own height disappears from its bound.
For a negative input coefficient use the floor. Truncation towards
zero would give the wrong residue. For example
$\lfloor-2/3\rfloor=-1$, so subtracting
that multiple produces the positive residue $1/3$.

The next improvement is to keep the fractions $\alpha_i$ of each
residue in $[0,1)$. If they are in one common dyadic cell, simultaneous
dilation by its reciprocal cancels the integer parts of their
difference. A common denominator in all directions gives a power
of the largest input bit length. Better, use different cell counts
$q_i$ and dilate by a single large power of two $h$. This leaves
carry differences of size at most $h/q_i+1$. It is enough to bound

$$
 N\sum_i \ell(KH(P_i)) (h/q_i+1)^2
$$

by $25h^2/16$, since at most another $h^2/4$ in the exponent is
spent on the two residue heights and the pairwise summation constants.
Taking $q_i=\lceil\sqrt{(r+1)N\ell(KH(P_i))}\rceil$ and
$h\ge4q_i$ does this. The lower doubling bound then puts differences
in one cell inside $H\le4\lceil C^{1/3}\rceil$. This gives the
product of square roots. The dilation may be arbitrarily large
relative to the cell counts, but a single explicit choice works
before the list of presentations is examined.

The product scale is sharp up to the constants for each fixed
independent sequence $S_1,\ldots,S_r$. The tuple
$S_1,[m]S_1+S_2,\ldots,[m]S_{r-1}+S_r,[m]S_r$ has primitive
relation with first coordinate $m^r$, and each input after the
first has bit length $O(m^2)$. The proof uses no assertion that
arbitrarily large ranks occur. The $r=1$ case is realized on
$y^2=x^3-2$ by $S_1=(3,5)$ with increasing powers of two in
the reduced denominators of the doubled points.

## 4. Saturation, finite generation, and the role of maximality

For an independent tuple the presentations define unique rational
coordinates, although distinct points can have the same coordinates
because of torsion. Keeping the point after subtracting the floors
gives exactly one point per coset.
An integer coordinate vector alone does not imply membership in the
integral span. With the empty tuple every torsion point has the same
empty coordinate vector, and only $O$ belongs to that span.

The same test decides membership in the saturation because any
nonzero relation in the enlarged tuple must involve the new point.
The height bound now gives a complete finite enumeration of cosets.
Clearing denominators and reducing coordinate columns by determinant-one
integer operations produces the free basis and torsion list from an
independent tuple that admits no extension.

A length bound supplies such a tuple by $\Sigma_1$ induction on
existence of accepted tuples of length $i$. The move from this
existence statement to a primitive recursive bound on the heights of
a maximal tuple is unavailable from that argument. A simultaneous
success of the point and coefficient tests, under exclusion, resolves
maximality for the given tuple.

## 5. Descent without a class group or a fundamental system of units

The first approach to a rank bound used the square classes of
$x-\theta$ in the cubic algebra, but the rational two-torsion points
present a zero coordinate. On $y^2=x^3-x$ the point $(0,0)$ has
zero in the factor with $\theta=0$. For a bound on rank we may group
all of $E(\mathbb Q)[2]$ together. It suffices to force a difference
in $2E(\mathbb Q)+E(\mathbb Q)[2]$ because the tuple can first be
replaced by a basis of its saturation.

Taking a small vector in the full reducible algebra would risk a
zero divisor. Instead split into the irreducible factors, each of
degree $d\le3$. In a factor use $\alpha=X-Z\theta$ and write
$|\mathrm N(\alpha)|=e m^2$. Each prime in the squarefree part
$e$ must divide another factor's norm and hence one of the explicitly
bounded pairwise resultants. This includes primes dividing the
discriminant, without requiring a maximal order or local ideal
factorization.

The order $R_g$ with power basis suffices. Pigeonhole in the
coefficient cube of side $\lfloor m^{1/d}\rfloor+1$ under
evaluation at $X/Z$ modulo $m$. A nonzero difference $\beta$ lies
in $(m,\alpha)$ and has $|\mathrm N(\beta)|\le6M^6m$. Then

$$
 b=e\beta^2/\alpha\in R_g,\qquad
 |\mathrm N(b)|\le 36M^{12} e^{d-1}.
$$

This is the useful bounded quantity. Norm alone does not bound
coefficients. In $\mathbb Z[\sqrt2]$ the powers of $3+2\sqrt2$
have norm one with unbounded coefficients. To classify ratios,
record the coefficients modulo $|\mathrm N(b)|$ and the absolute
norm. Equal records give a quotient in the order by adjugate
division, and it has unit norm in absolute value. This reduces
the problem to counting unit square classes.

## 6. The four coordinates of a unit

An elementary growth argument can replace a structural unit theorem.
For the cubic, order the field by one real root using rational
bisection. The polynomial Bezout identity gives a stabilization
test for every sign by excluding small values on any sufficiently
short retained interval. This supplies exact ordered arithmetic with
no other root choices.

The other two dimensions are controlled by one quadratic determinant.
In the notation of the proof,

$$4\mathrm N(u)=\rho (A'^2-\delta B'^2)=\rho W.$$

If $\delta>0$, the quadratic expression may have severe cancellation,
so locating $A',B'$ separately in narrow relative intervals would
not control the determinant of a difference. Including $W$ resolves
this. When $A'_v=(1+x)A'_u$, $B'_v=(1+y)B'_u$, expansion gives

$$
(2+x+y)W_{v-u}=(x+y)(W_v-W_u)-2xyW_u.
$$

Thus one quarter relative widths on $\rho,A',B',W$, with signs and
zero distinguished, imply $|\mathrm N(v-u)|<1$ for units. This
works for either sign of $\delta$ and does not adjoin a square root.
A determinant with integral entries cannot have a nonzero absolute
value below one. Size-bounded units therefore admit at most a fourth
power of a logarithmic count.

To use this upper bound, products in a box of exponents on five
positive units have a fifth power as their count with multiplicity
and only a fourth power as their possible distinct values. Choose
$n=J^4+1$ as in the proof to force equality. Taking positive units
first matters, since removing a common power of two from exponents
can otherwise leave a product $-1$. A collision supplies an explicit
square relation with some odd exponent. Eliminate one unit at a time,
carrying parity vectors and square witnesses. At most four positive
generators and one sign survive, hence at most $32$ labels. Imaginary
quadratic units have a direct $25$-pair bound, avoiding an order on
that field. No choice of a basis of the entire unit group is needed.

## 7. Recovering a half and the unconditional rank bound

The line through $P,-Q$ turns a common square class into a square
for the difference, outside the separately treated two-torsion.
For a point $(x,y)$ with square roots in all factors, combine them
into $z$ in the product algebra and choose sign so
$\det M_z=-y$. If the characteristic polynomial is
$T^3-aT^2+bT-c$, then

$$
 f(x+u)-(c-au)^2=u(u-b)^2 .
$$

This is the tangent identity itself. It avoids naming any of the
three geometric roots or choosing their signs in an external field.
The repeated root gives the rational half, including $b=0$.

For any independent tuple, use the basis of its saturation modulo
torsion. The $2^r$ binary sums cannot have a difference $2H+T$
with $2T=O$. Indeed $H$ would be in the saturation and the coordinates
of the difference there would be even. The label bound therefore
gives $2^r\le S$, and in particular
$r<241+189\ell(2+|A|+|B|)$. This rank bound depends only on the
equation. No information about the analytic order was used.

## 8. Regulator comparisons by rational calculations

To interpret the regulator without induction on real-valued
assertions use $h(P)=\ell(H(P))-1$ and
$q_n(P)=4^{-n}h([2^n]P)\sum_{k=1}^{2n+1}1/(k2^k)$. The polarization
of $q_n$ satisfies additive identities up to error
$\kappa4^{-n}/2$. Expanding both variables on a signed list of
length $L$ therefore costs at most $(1+L^2)\kappa4^{-n}$.

A finite approximate Gram matrix need not be positive. For
$y^2=x^3+1$ at $P=(0,1),T=(2,3)$ we have $P=2T$ and $P+T=(-1,0)$.
The two diagonal entries at $n=0$ vanish and the off-diagonal
entry is $-1/8$, yielding determinant $-1/64$. This example warns
against assuming positive semidefiniteness solely from nonnegative
individual height approximants.

For an independent tuple, height counting gives a positive lower
bound on the approximant of every nontorsion point once $n$ is
large enough, uniformly in that point. Convert it into a bound on
the finite Gram matrix on a fixed integer box. Rounding a rational
unit vector to the scaled grid loses at most $2r^2 M/N$. Adding
$\epsilon I$ with that loss at most $\epsilon/2$ gives positivity
on every rational vector and a uniform lower bound for nonzero
integer vectors both inside and outside the box.

To pass from a determinant to small vectors, use integral column
rounding and exchanges, tracking the product of the integral
prefix Gram determinants. Its initial value explicitly bounds the
number of exchanges. The final squared orthogonal lengths decrease
by at most a factor two per step, so their product bounds every
length using the uniform lower bound on the first. The grid size
was chosen to contain the resulting integer basis vectors as well.
This order of choices removes the dependence of the answer on the
initial basis coordinates. The *precision* still depends on that
basis.

The numerical comparison in [the draft, Section 8](../../../../releases/bsd-rank-v1.0.0/rank-arithmetic.tex)
now follows internally from rational coefficient error bounds. An
external proof of a regulator inequality, its uniform arithmetical
proof, and the proof of exclusion are separate issues. The arithmetic
here does not supply the estimate on the first nonzero coefficient.
