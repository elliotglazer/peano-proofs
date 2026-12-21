# Research notes on the positive tests and the plane cubic

Article (`teams/16/mixed-section-proof.tex`) · Author review (`teams/16/mixed-section-review.md`) · Exact examples (`teams/16/mixed-section-checks.py`)

## The signed target

In the selected numerical comparison the local observation is
\(\Xi=wM_{\rm freq}-m\) to arbitrary accuracy. For each orientation
put \(b_i=-\epsilon I_i\). One wants
\(2\sum b_i\le m+r+\text{small error}\) on average. The pure
normalization gives a Gram matrix \(G\) very close to the identity.
Either \(\mathbf1^\top G\mathbf1\) or \({\rm tr}\,G\) can take the
place of \(r\).

A determinant argument on a critical evaluation can get the sign
right only if the receiving cost goes down by twice the desired
linear reading while the section cost goes down by the quadratic
cost. In the previous ordinary construction (`teams/16/ordinary-sections.tex`)
that was exactly the missing implication b16:oscope. Independent
polynomial multipliers for point labels do not encode a sum of
points. The measured slack is a better object to follow. For an
actual integral small-norm evaluation with matched ranks this is

\[
  H(z)=d_Y(z)-d_X(z)-\text{observed local length}.
\]

The ideal value is \(m-2b^\top z+z^\top Gz\). Positivity for all
\(z\) imposes \(m\ge b^\top G^{-1}b\). The article gives a converse
for this aggregate request by an ordinary elliptic construction.

## Why a large positive test

At a point \(P_i\) with coordinate insertion \(D_i\), the positive
reading \(H(LD_i)\) may have a large harmless leading term
\(L^2 q(D_i)\). We lose only \(C_i/L\) in recovering the linear
coefficient if we know
\(H(LD_i)\le L^2 q(D_i)-2L b_i+C_i\). This matters when an absolute
price error or a nonoptimal fixed intercept can be bounded before
the large shift is chosen. An error proportional to \(L^2\) cannot
be hidden here. The relative error on that term must be much smaller
than \(1/L\) at the actual terminal precision.

The first approach was to transfer to a negative displacement by
a single symmetric law at each point. Its lower bound is
\(H(LD_i)+H(-LD_i)\ge2L^2 q(D_i)-a_i\). The unshifted output
height can be dropped. A forward pencil inequality makes \(H-q\)
midpoint concave in that column, so a negative lower test propagates
to the mean and then gives an upper bound at the opposite end of
a short progression. This is b16:mixpositive.

The stronger result b16:mixtree uses a symmetric two-point law
directly at each midpoint. Both children have positive input
readings. If \(X,Y\) are their labels, the inserted vector is
\((X-Y)/2\) and the parent label is \((X+Y)/2\). The quarter
squared norm of the difference provides exactly the correction in
averaging \(q\). One needs a coordinate lower estimate for the
new flag, which is obtained at a reference with a distance penalty.
The extra output distances in the law absorb that penalty, and the
next law absorbs the small movement of the preceding flag. Times
must be chosen from the root backwards. With a single fixed time,
the error from the child separation divided by that time may stay
of order one at every step.

An easy source of an unnecessary zero test is padding the number
of labels to a power of two. If the intercepts are already at most
\(m\), repeat some inputs as pairs of siblings, at half amplitude,
so every point has the right total coefficient. A sibling pair
can be collapsed. Every other node then has increment coefficients
of magnitude \(R/n\ge1\) on a nonempty subset of the points.
The near-identity Gram estimates give a lower bound \(1/2\)
independent of the number of leaves. This removes a false dependence
on an unknown small nonzero increment.

## Which calibrated geometry can fit the positive tests

There is a distinction between the coordinate envelope at a
reference \(F\) and the full shifted supports at the unshifted
calibration family. Suppose \(D_*=Y[\lambda G_l]\) and
\(u_*=d(Y,D_*)\). The shifted model for \(L z_i l^\top\) has
gradient \(L^2|z_i|^2G_l\), so one must use time
\(\lambda/(L^2|z_i|^2)\) at the same center. A competitor within
squared radius \(u_*^2+2\lambda\Delta\) then cannot improve the
model height by more than \(L^2|z_i|^2\Delta\), up to the support
error. This precludes getting a fixed strict linear gain by taking
a point sufficiently close to that unshifted family.

The coordinate lower test needed in the argument can instead
come from a price at a different reference via b28:rfmesh, or by
transporting a coordinate envelope through an isometry preserving
that coordinate. These options need their joint presentations and
the lower reading for the coordinate. They give no automatic upper
estimate for a shifted height.

A second issue is that the point rows may occupy distinct columns.
It is tempting to let the same binary tree add diagonal insertions.
This is impossible in general. Every two-by-two minor is affine
along every allowed rank-one change. A tree all of whose leaves have
rank one and whose merges change only by rank one can only reach
rank at most one. The repair b16:mixcolumns uses an insertion law
in each separate column to transfer its positive upper witness to
a negative lower reading at one flag. The pointwise quadratic form
of b28:rqcal and the common linear functional at that flag then
suffice. That route can have the diagonal cost \({\rm tr}\,G\).
It needs the separate pointwise calibration hypotheses.

## From a scalar tape to a genuine elliptic translation

A first attempted repair of the scalar parameter was to pass to a
quadratic cover with an additional square root of the cubic. This
gets past b16:ocubic but introduces two sheets of opposite sign.
Choosing unequal sheet weights requires a new base-degree calculation
and simultaneous local reassembly. An alternative uses the elliptic
curve directly. The variable \(Z\) on \(E\) has elliptic translations,
and the pole center can be moved from \(O\) to \(T\).
The class \([T]-[O]\) is additive under tensor product by the chord
and vertical line identity. On a target center \(S\) the translated
evaluation sees \(S-T\). Subtracting the height of \(T\) leaves the
linear response under the exact quadratic identity for the canonical
height.

For a possible thick-jet generalization I noticed a useful upper
bound on the Pluecker coordinates. In a jet of length \(a\) in the
series at \(N[O]\), differentiate in the invariant direction
\(2y\,\partial_x+(3x^2+A)\partial_y\). This increases pole order
by at most one per derivative. The sum of the largest \(a\) distinct
pole orders is at most \(aN-a(a-1)/2\). The derivative orders in a
Wronskian of these columns add back only \(a(a-1)/2\). Thus every
minor has pole order at most \(aN\), avoiding the extra quadratic
height error of a row-by-row estimate. This observation by itself
does not give the lower height bound or the simultaneous local
Smith calculation. The final construction avoids those problems
by setting \(N=3\).

## The triple and its determinant

A common translation of all target points leaves their differences
unchanged. A free pair \(S+R,S-R\) with \(x(R)=1/M\) has trace
\(2S\), so its odd interaction with the pole \(T\) is controlled
by \(S\) alone. The row at the first point \(U=S-T\) is the
primitive vector \((Z^3,XZ,Y)\). The other two target points cut out
a single rational chord in the translated monomial section. As a
function of \(x(R)\), this is a pencil of lines through the fixed
third intersection \(-2U\). Computing the slope and intercept
gives b16:mixchord. The two main facts are

\[
 \log\|c(U,M)\|=6\widehat h(U)+\log M+O_E(1),\qquad
 v_U C(U,M)=-M Z\Psi_3(X,Z).
\]

The first uses the two extremal minors and the fixed gcd identities
on the abscissa line. The second follows from the cancellation of
the term linear in \(x(R)\) when the line is evaluated at \(U\).
It is important to choose \(x(R)=1/M\). A large integer abscissa
moves the wrong coefficient into the determinant. In particular
we never need a rational square root of \(f(1/M)\).

The factor \(Z\Psi_3\) is the abscissa denominator of \(3U\)
before cancellation, in square-root units. A single spaced
doubling of the whole finite list of triples keeps its contribution
at the specified primes negligible, and also gives its size outside
the specified primes. This is why splitting the observation among
arbitrarily many finite places does not destroy the total error
estimate. It is also why prescribing the observed prime exponents
first is legitimate.

Tensoring by the primitive line of \(v_T\) accounts for the
quadratic section term on each of the three dimensions. The genuine
cubic geometry supplies both signs of the mixed term simultaneously.
The model is still aggregate. Choosing the integer \(M\) to fund
the observed index does not identify any Frobenius action on a
specific earlier labeled quotient.

## Physical matching and an obstruction

The separate witness for point \(i\) can be taken at center
\(c_i=(b_i/G_{ii})e_i\). It has intercept \(b_i^2/G_{ii}\) and
the prescribed linear coefficient. The displacements of the
section are common to all these constructions. On the graded
triples the unshifted line determines the actual rational point
uniquely. Match this line to a proposed reference on any subset of
positions, separately for each \(i\). Discard the unmatched positive
height contributions. This gives b16:mixmatch with an error \(L\)
times the unmatched displacement energy. Since the masked Gram
entries are the old entries multiplied by overlap fractions in
\([0,1]\), their sum stays at most \(r+1/64\) even without a
large common intersection. This argument fails for unrelated
basis changes at the retained positions.

I also tested a weaker identification by actual flag readings.
The point line in a neutral lattice with score gap three gives the
needed height. It can be indexed by a finite additive action using
one unimodular completion per label. This is enough to test
additivity, rank isometry and a nonzero coordinate charge. It
is insufficient to identify the packet law at translated centers.
In the two-coordinate example choose the first unit center on
all directions with first coordinate nonzero and the second
unit center on the other axis. Every line through zero sees one
quadratic, and all centered laws at the origin give equality.
At \((1,1)\) with increment \((1,-1)\) both leaves have height
one. The cost of the increment alone is two. A sufficiently short
time makes the coordinate lower test rule out all outputs, even
with the stated slack. This example locates a genuine obstruction
to patching individual point tests by the weaker flag rules.

The outstanding step is a common physical constraint on the
assigned labels. Either the shifted two-atom laws must be
available on the resulting nearby flags or the actual unshifted
point lines must match on enough of the same monomial frames
at the original low energy. The aggregate cubic realization proves
neither from the signed prime data.
