# Working notes on the assigned elliptic actions

The question was how to obtain the finite graph condition used in
b06:marked on the actual numerical tables. The two applications use
different tensor tables. The restriction system first needs the minimum
over spectator intervals. The Gaussian comparison uses the common table
of both realizations before sending any new graphs to either one.
The relevant common property is the coefficient embedding retaining the
three separating tests, together with the two wall triangles.

## Ordinary sections

For a fixed positive Hermitian matrix \(A\) on \(M^d\), write its line
as the sum of the coordinate powers and the cross terms
\(P(X_i,A_{ij}X_j)\). The tempting identity for multiplication by
\(m+in\) omits \(mnP(X,iX)\). The kernel of \(1+i\) consists of \(O\)
and \((0,0)\), so this extra line is exactly the degree-zero line for
\((0,0)\). Double substitutions remove it on the tower. At a moving
prime an enlargement by a new, potentially odd, multiplicity may put
it back. Keeping the translation parameter throughout the dimension and
base change argument handles this case.

A fixed diagonalization admits a finite list of bad primes. Such a list
does not suffice on matrix widths which themselves depend on the prime.
After dividing the current block by the largest common rational power
of the prime, either a diagonal entry is a unit or a pair of coordinates
has a nonzero real or imaginary cross coefficient modulo the prime.
The vectors \(e_i+e_j,e_i+i e_j\) then give the needed unit norm. This
works at split primes where a nondivisible Gaussian entry need not be
a unit. Orthogonalize with denominator prime to the prime, retain every
translation and repeat. The kernel order of the diagonalizing isogeny
is a unit even when the degree matrix is singular modulo the prime.

I wanted a proof of the rank of the invariant section space without
an alternating cohomology argument or a choice of basis compatible
with all isogenies. Take \(l=N(\det U)\), \(V=lU^{-1}\). The perfect
pairing at level \(l\), restricted to \(\ker U\), supplies every
character by a trivialization of \(P(V^*S,UX)\). Its eigenspace is
identified with the invariants for the line shifted by \(V^*S\).
Translations solve the shift equation since \(A\) is nonsingular as
an integral matrix. This uses surjectivity on geometric points only.
All the eigenspaces have the same size. The total dimension after
diagonalization is \(N(\det U)\det A\), so exactly \(\det A\) dimensions
descend. Averaging by the kernel of \(U\) commutes with reduction at
the chosen place. Now use a unit evaluation on each ordinary diagonal
factor to lift a basis of the special fibre, then average. In particular
there is no division by \(\det A\).

For the two wall triangles a thickened intersection of multiplicities
\(a,b\) has \(ab\) independent coordinates. The kernel of the two
multipliers is found by dividing in the local rings, using that the
second local coordinate is a nonzero divisor modulo powers of the
first. To see that all rectangle jets really occur, filter by the
first vanishing order. In coordinates of the two walls the difference
of successive determinants equals the degree \(A_{22}\) on the other
curve. That is the full length of the leading-coefficient space, and
\(A_{22}>b\) gives every jet needed there. This proves equality with
the kernel of jet restriction globally, so the third multiplier is in
the sum by the single local power calculation.

## Two scalar tests in place of directional selection

For the kernel length \(v\) define \(F(P)=v(A-P)-v(A)\).
The positive mixed differences imply both superadditivity of its
first variation \(\ell\) and convexity on each positive ray.
Homogeneous superadditivity gives concavity, hence the restriction
to \(R+tP\) is affine. The slope is \(\ell(P)\) by scaling and
continuity. More usefully, the residual \(F-\ell\) is superadditive
and nonnegative, so
\[
 0\le F(P)-\ell(P)\le F(hI)-h\ell(I)
                    \quad (0\preceq P\preceq hI).
\]
One scalar check controls every direction at that scale. A projected
kernel subtracts its witness kernel and therefore needs two checks.
An interval subtracts the two endpoint terms. The derivatives belong
to the presentations. Two equal cuts at the current centre need not
agree at the shifted centres.

## Finite calls

At a curve of tangent \(u\) set \(c=CZu\) and
\(s=w(u)+D(Zu)\). At a raised width \(jN\) the length in units
of the face factor is
\[
  m_j(E)=(s+jN)r(E;A-[c]/(s+jN)).
\]
The two-index pencil has kernel and cokernel lengths \(k_N,z_N\).
At every finite index \(k_N-z_N=2m_1-m_2\). This cancels the
linear term before taking any limit. A matrix kernel has constant
\(k_N\), equal to the original curve length, by the injective
lifting property for pencils. An arbitrary interval is a quotient
of such a kernel. Its cokernel is bounded because cokernels on the
pencil are right exact. This permits direct use of upper and lower
limits on bounded quantities.

A subtle point in constructing a competitor is that projection from a
matrix kernel onto a term may involve a costly witness kernel. For a
surjection \(E'\to E\) with kernel \(J\) at both heights, pushing
a competitor \(U'\) to \(U\) costs at most \(z_N(J)\) in
\(k_N-\chi_N\). A direct presentation may have this term bounded away
from zero. Add a free old coordinate with zero old cross column and
large fixed probe coupling \(h\). Resolve the witness condition at
offset one on this coordinate with two separate lifts of the two
wall multiples. The test is slightly weaker at finite heights.
The excess injects into the kernel of the spare pencil column on
the old cokernel. That kernel has length tending to zero by the two
affine terms of the raised-width calculation. Project back and intersect
with the original term. The retained witness kernel has two copies
at a shift \(h^2/2\), whose cokernel defect now tends to zero. A
denominator is handled by the same column into two copies of a cokernel,
pulling the image back to the original numerator. The largest number
of additional old axes in this procedure is three, including the one
for the matrix-kernel competitor.

For that last competitor the correct side of the difference quotient
matters. Take \(a_*=-1/(1+s)\) and
\(a_-=-(m+1)/(m(1+s))\) for \(ms>1\). Adjacent monomial
relations give \((m+1)\chi(K(a_*))-m\chi(K(a_-))\).
The coefficient of the first term vanishes, and the negative sign
of the second gives a lower bound by the old mass at
\(A-(m+1)[c]/(ms-1)\), multiplied by \(s\). The error bound
is \(L(s+1)\|[c]\|_{\max}/(ms-1)\). The old stabilization and
this \(m\) both precede the moving index \(N\).

For actual-width matrix tests the sum of the step kernel lengths
dominates the sum of the original lane kernel lengths already at
finite \(N\). The reason is exactness through the middle for each
refinement of an interval followed by a kernel. Projecting the
whole kernel to a point before comparing the sums could reverse
the inequality. I retain the full kernel and use a fixed completing
point solely to give the lane lower bound.

## One comparison for both directions on a diagonal

At \(hI_P\oplus A\) restrict the \(n\) differences at thickness
\(h\). The two powers of two from the normal Gram determinant and the
tangent basis cancel. Dividing by \(h^n\) gives determinant at
\(A+hI_Q\), and the old object injects. Every required grade \(H\)
uses the same expansion in coordinate and pair squares. For each
basis row \(v\) the two corrections have directions
\(h(v_Q+v_P)\pm h^{-1}(v_Q-v_P)\) with factor \(1/4\). Their
difference is \([v_Q]-[v_P]\), and both restrict to \(h^2[v_Q]\).
Use the equality of the two images in their common target. This is a
partial graph with a domain loss bounded by one determinant difference.
It avoids a choice of actual inverse before passage to rank.

For a composite, the summed positive and negative exponents have
equal excess over their canonical exponents, by cancellation of the
two parts of each signed scalar. Cancel monic products to recover
the relation for the total grade. At the middle of a pencil a pair
in the row kernel lifts to a single face element at index
\(U_{A+H_Q}-H_P\). It suffices to pull its negative correction
back through the positive one on the original source. This costs
one further determinant difference and works also for singular or
indefinite starting widths.

The first application is on three blocks on the minimizing table.
The representatives end at the split tensor products, so when the
last block splits off we literally adjoin that last block to the same
shorter graph. On the original restriction system use a filtration
of the whole spectator. A successful step may have tiny mass, and
its own normalized price has no uniform bound. The sum over all
grades does have the price bound because supermodularity controls the
sum of costs and exactness preserves the ambient degree including the
offsets. To compare large joins adjoin the entire fixed horizontal
factor and use containment in the grade of the old join. Replacing
that horizontal factor by a newly optimized one would lose the
comparison.

At the second diagonal, translated annihilators on the receiving
block need only be preserved before restriction at the split
indices. An intermediate width with a fixed new section increment on
the narrow block can have length diverging after normalization.
Commutation is checked first at that index for fixed \(h\).
The bound is then on the restricted image at the common target,
where the translated determinant is bounded. This order also
explains why a generic rank equation alone does not identify a
local specialization.
