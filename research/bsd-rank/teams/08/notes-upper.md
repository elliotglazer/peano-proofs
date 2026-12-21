# Working notes on the matching high-level rank

The arithmetic lower search in `teams/08/realization.tex`
gave the required one-sided trace estimates once near equality
of the high-level rank was known. The matching problem is in
I (`I.tex`), especially lines 38470–39016. It uses
more local information than the finite chart and one-group law.
I found two ways to avoid prescribing individual Frobenius
classes, one in the upper bound and one upstream in generic
independence.

## Keep the colors

The first replacement is the list of band centers by a single
very high frequency. In the source comparison a chosen new
color asks for a prescribed Frobenius. Each old simplex is
labelled by the identity color of a field of degree $d$. At
each unramified prime the translated color exists. Include
*all* $d$ possibilities in the next list, and keep them
for the remaining replacements. The horizontal torsion labels
are permuted among themselves. Thus the first comparison
integral receives $d$ times the former duration weight.
The replacement coefficient is $K_0/d$ instead of $K_0$.
The terminal rank upper bound becomes $d p_*$ instead of
$p_*$. Their product is unchanged. For later use, near
equality of the whole terminal join implies every subset of
$c$ colors has normalized rank within $o(1)$ of $c/d$
by subtracting the sum of the individual upper estimates on
the complement. No independence assertion on those colors
in the second Gaussian lattice is needed.

The other uses of this trick require care. A generator on
one color of a fixed subfield of degree $d_0$ receives the
larger duration $V_0=h(1-e^{-\ell})/W$. At the terminal
stage only $d/d_0$ of the colors refine that branch. This
restores exactly the missing factor $1/d_0$. If all the
colors were counted at the terminal branch after taking the
larger duration, the resulting lower bound would be wrong.


## Selecting the large points and primes

For the prime weights I need a translated interval after an
arbitrary finite set is dropped. I used the negative
logarithmic derivative and a compact triangular frequency
kernel. Euler's product and the elementary nonnegative
trigonometric polynomial give the nonvanishing on the
line. A compact lower bound on the denominator is obtained
by bisection with arithmetic names. The dyadic binomial
estimate bounds mass on unit log intervals. This allows
both removal of the Abel factor at a fixed translation and
removal of the convolution uniformly in the translation.
The second removal uses the square inverse tail of the
kernel. The limiting weighted length is just the integral
of the compact test function. The exponential test gives
the unweighted sum of log primes divided by the large
frequency, and the plain indicator gives the duration
sum with the factor $1/p$. These are different strengths
of normalization in the two rank arguments.

For the point replacements I initially thought of taking a
subsequence of multiples approaching a favorable point
simultaneously at all omitted places. This requires handling
compact local models and all the moving labels. Instead fix
a positive-height $P$ and try $(2^m+k)P$ for bounded $k$
at each $m$. At a given omitted place at most one offset
can make the difference with a given test point approach
the pole. The chord formula bounds the abscissa of a
translate by any of the finitely many nonzero differences
of offsets when the starting abscissa is large. Include
all archimedean places in the omitted list. One more
offset than there are pairs of omitted place and test
therefore suffices.

The height arithmetic does not need a bilinear Néron–Tate
pairing estimate. The coefficients of the two roots
$x(T+A),x(T-A)$ are of degree two in $x(T)$. Taking
the two-root height gives a uniform upper bound on the
second difference of $H_j=h(x(T+jA))$. Sum the second
differences in both directions to obtain
$|H_1-H_0|\le H_0/l+O_A(l)$. Taking $l$ of order
$\sqrt{H_0+1}$ makes all fixed shifts negligible, and
duplication gives a geometric approximation for the
canonical height.


At an unramified good place the contribution of a negative
abscissa valuation to the absolute height of a difference
is twice the congruence depth times $\log p$ in normalized
units. This follows in the chart at infinity with parameter
$-x/y$. The successful offsets leave only a bounded part
of the height at the omitted places, giving the required
duration weight simultaneously. The order is to choose all
old data of the step, determine the excluded primes from
those data and the local estimates, and only then choose
the common large point for that step. Later steps can
depend on all the preceding choices.

## Row input and height inequalities

For a change in a point, a coefficient of the adapted row
transition from order $l$ to order $k>l$ is divisible by
$p^{j(k-l)}$. Expand a new vanishing ideal of order $k$
inside the old ideal plus $(p^j)$ and take the quotient
through order $l$. This bound subtracts a possible thickness
excess in the kernel. With corner difference $d'$ and
threshold drop $s-t$, positive excess is at most
$h(d'/B_i-(s-t))$, leaving depth at least $jB_i(s-t)$
because $j\ge1$ and $h/B_i\le1$. Alignment errors in the
row order are removed on a fixed grid before refining it.
In the translation case the excess thickness itself is
$h(s-t)$ on the matched cells.

The old slot image is contained in both specialized flags
up to a kernel of length bounded using its old cost, not
the cost of the new labels. This makes the estimate uniform
in a subsequent large point. Project to each suffix, then
grade the join with the target specialization along the
duration axis. The monotone upper sums for the new levels
bound this join by the target's own length. In the whole
window the distance is therefore $O(\sqrt{\alpha C})$,
so enlarging the excluded set gives the desired
$\alpha q^3$ tolerance. The argument uses actual row
maps with the specified reductions and the exact period
or crossing. Upper bounds on heights alone cannot imply
a congruence comparison.


With $h_M=\mathfrak h/(M\Lambda)$ the excess inequality
bounds the saving in cost by a duration-weighted integral
of a difference of three ranks. A single auxiliary ramp
at step zero or a broad one-axis simplex at a later step
has prediction zero on the new small events before the
comparison and almost one after it. This gives
$h_M(V)\ge|V|-O(N^{-c})q$ on every subcut of a new
small level. The normal density gives the reverse upper
estimate on the level itself. Adding one level at a time
above an arbitrary subcut of the whole new join costs
at most the rank increase plus the small errors.
The count of terms times $q$, in the correct units,
has only subpower growth. The normalized estimate on a
join is additive to $o(1)$ despite the number of levels.

Now start from the next join and a test $Z$, and adjoin
individual old levels at descending threshold mesh points.
In the reversed comparison the old level is inside the
current witness throughout the interval. The new witness
is already in the next join, with an exponentially
small missed rank for the off-grid center. The weight
of a rank increment at mesh index $j$ is $j\Delta/K_i'$.
Summing by parts counts the partial joins, so no
derivative of a rank function is required.

## A finite substitute for the iterated tail argument

The normalized ranks are $R_i(z)=e^z|P_i(z)|/A_i$.
The averaging operator has weights $c_j=\Delta e^{-j\Delta}$
for $1\le j\le l$. Its mass $S$ is below one and its
missing mass can be made smaller than any prescribed
positive number. The starting lower estimate propagates
as a lower bound $1-(D+1)(1-S+3\eta)$. A defect in
the upper estimate by $\delta$ gives a whole short
interval of excess by monotonicity of $e^{-z}R_i(z)$.
With $w=\delta/8$, paths of length at most $D$ whose
every step belongs to $[w/(4D),w/(2D)]$ have mass at
least $(w/(16D))^D$. From the left end they stay in
that interval. This contradicts the terminal upper
estimate once the mesh and comparison errors are
sufficiently small.


For a carried test the second averaging operator takes
the next threshold uniformly on $[u,u+1/V_i]$. Uniform
right-endpoint sums are lower bounds because the test
tail decreases. Iteration gives an explicit probability
for a sum of independent finite uniforms. Errors from
their rounding change the answer by at most
$\sum_i1/(bV_i)$ because the first continuous uniform
has density $V_0\le1$. Omitted apertures cost at most
the sum of $R/B$ over those axes. This recovers the
lower tail up to the factor
$\beta=(1-e^{-\ell})/\ell$ for a simplex. Subdivide
the band before applying this comparison. The first
positive calls of the pieces add, and the image calls
sum to at most the call of the whole by the two-chain
sum inequality. This makes $\beta$ arbitrarily close
to one. The possible rank deficit as a function of
the threshold parameter is continuous by nesting.
The same positive-mass paths rule out any deficit.

To recover pair laws I need more than the individual
marginals. Order transfer and the trace inequalities
bound upper calls of the difference and of the sum.
The sum of the two second moments is fixed by the
marginals. Thus both second-moment inequalities are
equalities, and equality of the sum calls follows by
integrating the one-sided continuous discrepancy.
Use positive rational multiples of the second input
and polynomial interpolation to get every mixed
moment. Binomial Bernstein approximation on the
bounded square gives the law. The image join is
below the image of the join and equality of traces
then gives equality by faithfulness. This closes the
induction on shifts, dilations and joins.


## Earlier independence with overlapping colored bands

Averaging over the target color at the first lattice level
does not immediately give joint injectivity. Suppose the
old band mass exceeds $dw$. The sum of the $d$ coefficients
of the one-color large-frequency degree test exceeds $dw$
by a margin. This makes at least one color cheap, but
testing a single color at each band of a period is not
known to be injective. The key was to turn the cheap
images into new kernel conditions on a much longer
interval.

Take $J$ consecutive high test bands, thickness and
length $b$, with $Jb^2\in[B,B+1]$. For a chosen color
on each, $D_c>w+\delta$ implies its image rank is at
most $\tau b^2$ by the single-slot degree bound and
the kernel degree divided by the lower frequency.
Choose $b$ first and then the initial frequency.
Intersect the kernels only after bounding every image
on the same old kernel. The total loss is at most
$(B+1)\tau$, however small $b$ was. The remaining
kernel now vanishes on a family of arbitrarily large
mass, one color per band.

Suppose there are $k$ colors $V_j$ on each band.
For any proposed $k$-set $S$ covering all favorable
colors on a later band, sum the coefficients outside
$S$. A place with $f_v S\ne V_j$ forces one match
outside $S$. If $S\ne V_j$ take identity Frobenius.
If $S=V_j$ take any Frobenius outside the stabilizer
of $S$. This is a proper subgroup because the
action is transitive. Both choices provide at least
fraction $1/d$ on the fixed inner log intervals.
Thus the outside sum exceeds $d(w+1)$ with
$B>16d^2(w+1)$. This contradicts the cover. The next
family can retain $k+1$ colors per band with another
controlled rank loss.


At the last step all colors are favorable. Take a
genuine period at a large unramified prime $l$ with
thickness $w/\log l$ and pieces of length between
half this thickness and the thickness. Their mass,
counting colors, is $dw$. Injectivity now bounds
the retained kernel rank by $\tau dw$. For $d=1$
go directly to this step. The total loss was
chosen less than any prescribed positive number.
Every degree bound is obtained after forming the
kernel that it bounds. The proof avoids a uniform
bound over all possible subkernels.

Only the prime counts for subgroups remain. For
$H\subset G$ the weight over $p$ of $f_v\in H$
is the number of fixed cosets divided by $[G:H]$,
by conjugating a single reduction. Outside finitely
many primes this numerator counts degree-one ideals
of the subfield generated by a tuple with stabilizer
$H$. I wrote out the needed counting argument in
the supplement. Pigeonholing embedding boxes bounds
class representatives and gives a relatively dense
unit log group on the trace-zero hyperplane. Choosing
independent logarithms gives a bounded fundamental
domain up to a finite index, including torsion.
The radial region cut out by this domain has
boundary covered by finitely many Lipschitz faces,
giving the ideal count with power-saving error.
The same frequency argument as for rational primes
then applies to the logarithmic derivative. The
higher norms and powers are bounded by the ordinary
prime-power tail times the field degree. These
calculations use arithmetic field tables, elementary
index arithmetic and induction in PA. A proof for
the whole theorem in bounded induction does not
follow from the finite color comparison alone.

