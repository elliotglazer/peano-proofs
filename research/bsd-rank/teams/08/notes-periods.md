# Working notes on simultaneous length tests for periods

The calculations are in `teams/08/periods.tex`.

## What goes wrong with a free module of the right length

The quotient by $(X^d,(X^b-\pi)^q)$ has length $dq$ in
uniformizer units. A replacement by $d$ copies of $O/\pi^q$
has the right total length, but already at $d=q=2$, $b=1$
the relation matrix is
\[
   \begin{pmatrix}\pi^2&0\\-2\pi&\pi^2\end{pmatrix}.
\]
For odd residue characteristic the elementary orders are
$1,3$. Over the dyadic integers they are $2,2$. Thus both
the free guess and the generic odd-order formula can fail
at finite level. The needed arithmetic comparison concerns
all lengths of images, potentially for matrices whose ranks
also grow.

Separating the monomial indices modulo $b$ gives independent
pieces $V(t,q)$ with $t=d/b+O(1)$. Each piece has a
triangular binomial relation matrix. The first $k$ Smith
orders have sum at least $k(q-t+k)_+$ because the row
sum minus the column sum of a $k$-minor is at most
$k(t-k)$. The minor maximizing that difference has a
binomial determinant which contributes a small valuation
in addition to the power of the uniformizer.

The explicit determinant used in b08:pascal is
\[
   \det_{i,j<k}\binom{q}{h+i-j}
     =\prod_{j<k}\frac{(q+j)!\,j!}{(h+j)!(q-h+j)!}.
\]
The two-by-two condensation identity proves this with no
appeal to an asymptotic determinant theorem. The four
factorials have cancelling linear terms in every floor sum
for the valuation. The total additional order is at most
$2e k\lceil\log_2(2+t+q)\rceil$. For $k\le t-q$ use
the triangular minor with unit diagonal instead. In the
small checks of `teams/08/check-periods.py`,
567 of 2,016 minimal-order calculations strictly exceeded
the leading lower bound.


## From sums of orders to a common length formula

The ordered list whose partial sums are the leading
polynomial consists of $t-\min(t,q)$ zeros followed by
$|q-t|+1,|q-t|+3,\ldots,q+t-1$. A bound on partial sums
does not directly give the right error after taking
successive differences. In the worst case subtracting
two bounds at each index would cost $O(n^2\log n)$.
Consecutive blocks of length $\lceil\sqrt n\rceil$ fix
this. Replacing each ordered list by its block averages
costs at most the block length times its total range.
Comparing block sums then uses only $O(\sqrt n)$
partial-sum comparisons. The combined error divided by
$n^2$ tends to zero. The bound is independent of any
coefficient matrix.

For a positive primitive system write the equations
$C_Ax+C_By=0$ with $x$ observed, and eliminate $y$
only by subtracting kernel lengths. Its normalized
length function on $O/\pi^i$ is piecewise affine with
a common Lipschitz constant controlled by the number
of coordinates divided by the rank denominator.
Consequently the previous estimate works for an entire
list of systems at every duration. The input coefficient
maps may have wildly different determinants. Each one
is evaluated on the same cyclic decomposition.

In the station $t/n$ tends to $z=eD/(P\exp x)$, where
$P=\log p$. For a single color the normalized elementary
length parameter runs from $P|h-z|/e$ to $P(h+z)/e$
with the spacing $2P/(en)$. Changing variables from
the active cell uses
$p^{-j}|dr|/r^2=\exp(x)|dx|$.
The test $F(s)=s$ then gives $Dh|I|$, which is an
independent normalization check. The cokernel test
$F(s')=\min(s,s')$ gives zero image at short durations
and the full long loss $sh\int_I\exp(x)\,dx$ beyond the
upper bound. The occurrence of $hP/e$ in the single-color
cutoffs follows from the valuation of a uniformizer.


## Color restrictions and polynomial comparison

At ramification, summing the single-color profiles would
replace the product of ideals by the direct sum of the
individual quotients. The contact terms in
b19r:branches (`teams/19/realization.tex`) show that the map
can have a defect on bounded intervals. For the complete
set of extensions of one unramified coefficient embedding,
the product is the scalar generator. I compute the
elementary orders first over the unramified ring. Each
cyclic factor of order $j$ becomes one of order $ej$
over the ramified ring. For a proper subset of a ramified
component I retain the actual elementary orders of the
finite polynomial presentation. There are $O(n)$ of them,
each $O(n)$ at bounded duration. This suffices for
polynomial substitution even without an explicit profile.

A rational basis chosen informally for all widths would
hide a set-existence problem. For a fixed list, positivity
on its vectors gives an open dual cone. Place a small
rational simplex around the normalized evaluation
functional inside the cone. The basis dual to its vertices
is positive, rationally independent and expresses all
the original widths with positive rational coefficients.
Clear these coefficients by shrinking the basis vectors.
This avoids negative exponents in the integral local
equations. For a growing family include also all positive
rational combinations needed as auxiliaries on any fixed
list. Rounding at successive stages may change the
coordinates used but preserves all previous linear
relations as soon as the corresponding names occur.

The simultaneous polynomial replacement uses the Smith
and saturated-cut comparison of
the specialization argument (`teams/12/specialization.tex`).
Local lengths there are normalized by $1/e$ and indexed
on powers of $p$. Uniformizer indices between those
powers introduce only $O((\log p)/n)$ after interpolation.
The positive-projection comparison then only integrates
a bounded error. An unrestricted algebraic coefficient of
exponential size need not fit the slow-polynomial class of
the prime-rate argument (`teams/09/feasibility.tex`). The
direct elementary-order calculation applies independently
of this extra comparison.


## The comparison with actual reduced predicates

I kept all variables on their lifted neutral tapes.
A quotient equation is one membership in the target
kernel, with a clear coefficient graph. Free variables
and direct summands add no price. Taking the intersection
of the equations and projecting to the observed variables
uses each target kernel once in
b20b:ppcost (`teams/20/bridge.tex`). The output contains
the entire sum of the observed source kernels, as does
the calculated local solution. Passing to these quotients
preserves the distance. The resulting bound charges the
sum of the prices of the target kernels less the price
of the lifted result.

If all intermediate values of a directed acyclic list
are retained, the map sending the label list to its
equation differences is a clear surjection with an explicit
right inverse. Its pullback preserves the target price,
so the error vanishes. Forgetting variables is more
delicate. The actual projected solution need not equal
the specialization of the generic projected solution at
a finite duration. The bound controls that discrepancy.
For one fixed list the kernel costs are bounded independently
of duration, which is what the long-interval rank argument
needs. Taking this limit does not justify equality on
a previously fixed short interval.

