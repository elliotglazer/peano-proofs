# Research notes on the cost of a single elliptic graph

## Which correlation survives the change of presentation

In the signed argument a large vertical width \(w\) buys small
fixed costs per unit of station mass. The scalar and point
realizations I tried earlier could match the station score and
the prescribed losses on a second Euclidean space. But their
actual graph quotient has the wrong degree even after optimizing
the metric of the source. See the lower bound for those
graphs (`teams/27/record-budget.tex`). Moving an arbitrary term from
one side of a degree inequality to the other did not improve
this test.

A useful variable is the projective height of the image of
the generating matrix inside the containing **split** space.
Suppose the vertical coefficient maps \(L_j\) have small total
exterior cost and the point dependence comes from actual pole
polynomials \(f_j\) on the elliptic curve. There is no map
from the generating space with small cost when one simply
prices the entries \(L_j f_j(P)\). The same horizontal pole
budget is then charged to each chosen column. For total
horizontal degree \(\kappa\sum D_i\), generic rank \(s\) and
rank denominator \(R\), this would charge about
\((s/R)\sum D_i\), of order \(wr\) for the proposed lower and
upper positions. We need \(r+O(1)\) with absolute error below one.

The solution for an ordinary source starts by forgetting the
map to the source and retaining only its span as a rational
function of the horizontal variables. Let \(F\) be the vector
of all minors on one independent set of \(s\) columns. The
common part of their zero divisors costs nothing for this span.
At a single free elliptic coordinate \(i\) with the others
generic, write \(C_{ii}\) for the surviving degree. Taking any
large enough \(m\), the dimension of the image of multiplication
by this matrix from lower allowance \(m-d_i\) to upper allowance
\(m\) is at most \(sm-C_{ii}\). The \(s\) columns already supply
\(s(m-d_i)\) dimensions. Extra dimensions require poles in the
coefficients of this basis and at each place the total number
of available principal-part coefficients is the order of the
common divisor there. This gives
the one-curve bound (`teams/27/graph-ranks.tex`) without a vanishing
theorem for vector bundles.

In particular a single lower rank at \(m=\kappa u\) gives
\(C_{ii}/(\kappa R)\le v_i+w b_i+2u\xi\) if the generic
rank is at most \(w+\xi\) in normalized units. This estimate
can use any fixed affine arguments in the other coordinates
because rank can only decrease at a specialization. The
free coordinates in separate tests need never be compared
in the same mixed degree calculation. The sum of the
\(v_i\) is at most \(r+1/64\) and
\(w\sum b_i\le1/64\) at \(b_i=J^{-2}\) with the chosen
large upper parameter. This is where the large width
disappears.

## Why the sum of the degrees suffices

Ordinary simultaneous evaluation on a box of poles charges
the sum of its side lengths. After cancelling the fixed part
there need not be a pole box of lengths \(C_{ii}\). Already
a section coming from the difference of two coordinates
has cross terms. The group law on the generic elliptic fibre
gives a rational point over the other coordinates. Differentiating
in invariant parameters and using torsion shows that this
point is a translate of an **integer** linear combination of
the other variables. This builds the symmetric matrix \(C\).
On a generic translate of any one-parameter subgroup the
degree is the corresponding quadratic form, hence \(C\) is
positive semidefinite. The calculation is in the degree
matrix proof (`teams/27/graph-divisors.tex`).

Conjugate \(C\) by an integer matrix divided by a fixed
denominator \(L\) approximating an orthogonal diagonalizer.
The finite list of possible matrices is prescribed before
the point multiplier and all dimensions. Take division
points \(Z\) with \(BZ=P\). The degree matrix is now
\(B^{\mathsf T}CB\), while the heights of the \(Z_i\) are
bounded by \(H_*(1+\epsilon)/L^2\). The off-diagonal cost
of a pole box in these new coordinates is less than
\(\epsilon L^2\operatorname{tr} C\). No isometry or change
of basis of the vertical actions is being postulated.

There are two less visible terms in this computation.

* The point \(T_i\) in the constant part of a common divisor
  may have height of order \(d_i(h(F)+C_1N)\), where \(d_i\)
  here is the degree of that divisor. A single added zero
  at \(-T_i\) would lose an unbounded factor. Add
  \(q_i=\max(2,\lceil\theta d_i\rceil)\) equal zeros
  with sum \(-T_i\). Their aggregate canonical height is
  \(\widehat h(T_i)/q_i\). The extra pole degree is at
  most \(\theta d_i+2\). The constant in the height
  estimate can now be fixed independently of \(d_i\).
* The scalar \(S\) with the prescribed zeros need not have
  an easily controlled height. Use \(SH=gF\) and estimate
  the product on the left from below, dropping \(h(S)\).
  An archimedean bound exponential in the pole degrees is
  enough. A bound by a determinant with log cost quadratic
  in those degrees would fail. The product proof (`teams/27/graph-height.tex`)
  uses a branch parameter and a truncation linear in the
  weight. At finite places the leading monomials suffice,
  even if the reduced cubic is singular.

These two repairs give the trace estimate (`teams/27/graph-evaluation.tex`).
At a base point it is important to take the first nonzero
coefficient of the entire exterior vector. Choosing a new
smaller minor at that point might reintroduce the common
divisor. The leading term at \(P+B U(s)\) is rational and
defines an \(s\)-plane containing the specialized image.
Near the infinite section of the cubic one multiplies by
the common power of the local parameter **before** taking
this term. This keeps the height cost independent of the
vanishing order. See the specialization proof (`teams/27/graph-specialization.tex`).
For vertical maps linear over a number field the leading
specialization of the intertwining identity makes the
enlarged plane a subspace over that field. Restrict scalars
before the divisor calculation to keep the integer
multiplier argument over the rational constants.

## Which kind of source must be priced

For a rational matrix the joint polynomial coefficients of
the \(s\)-minor vector are sufficiently small even if none of
the raw entries have small common denominators. Choose a
short integral basis of the lower lattice and a short basis
of the **dual** upper lattice. In the expansion of any minor,
combine all occurrences of the same \(L_j\). Their volume
cost is bounded by one exterior norm of \(L_j\), at that
place. Summing over places charges each map only once.
The logarithms of the remaining archimedean expansion counts
are \(O(s(\log q+\sum d_i))\). In the chosen units
\(\kappa=t/(k^2d_0^2)\), one first fixes the error in the
trace bound, then takes \(k\) large enough for the terms
in \(1/(k^2d_0^2)\), then \(t\) and \(R\) large enough for
the remaining terms. This argument uses the same polynomial
matrix for every one-marker rank and for the final evaluation.

A related mistake would be to pick a cheap nearby graph
independently on each block occurrence. Such choices can
be partial, multivalued or disagree across occurrences.
The restriction argument (`teams/27/graph-relations.tex`) intersects
the domains of the chosen relations and quotients by the
sum of their vertical parts. It produces one exact list of
maps of small exterior cost. To state precisely what the
rank comparison uses, if \(a,b\) are the sums of directed
distances from the given graphs and back, a domain loss
of at most \(a\) gives equality modulo a target loss at
most \(b\). Every one-marker rank loses at most \(a+b\)
in its own units. The extra pullback costs are controlled
by the degrees of the discarded spaces, already included
in the relation calculation.

On ordinary coordinate intervals the inputs can therefore
be one finite price on each pure coefficient graph and
small endpoint fees. The output is an ordinary indicator
with an explicit a priori log norm bound on a unimodular
adapted basis and its inverse. Thus a prescribed bounded
left matrix slot can in principle hold this indicator.
The comparison with a previous mixed source involves only
one cap and an intersection rank. Alternatively the same
comparison can be made on the input graphs by a projected
system on one common lower variable. The integer row of
point evaluations participates in the **rank** comparison.
It has no general small-fee estimate.

## Using the whole upper split locally

A second route uses only the image of the new indicator
on the receiver. Write \(U,D\) for the nominal top and
bottom of the receiver. The uniform loss of
the target calculation (`teams/27/graph-receiver.tex`) is the
length missing from \(\bar U/\bar D\) after intersecting
\(\bar U\) with the sum of \(\bar D\) and the full
projected upper graph. The actual restricted source need
not lift through any lower generating column at this
place. At each upper target step the two pencil entries
send this intersection into a sum of two images. The
forward estimate bounds the loss in this operation by
the length divided by the prolongation and the measured
defects. At the end all composite images are in one
upper image if the coordinate projections have their
specified reductions. Thus the upper split cokernel
supplies the lower bound on the same measured graph.
Only the final sum of error images is charged.

Suppose \(J=D+\Gamma(Z_s)\) generically, where \(Z_s\)
is the chosen indicator and \(\Gamma\) is the actual
relation. Intersecting the generic sum in the determinant
inequality with \(U\) shows that its excess after reduction
is at least the uniform loss minus \(T[U:J]\). This is
stronger for this application than insisting on identifying
the original source and its local evaluation. Only two
directed errors between \(J\) and \(U\) remain with
penalties \(p+T\) and \(p\). This argument is at zero
strike. One can even drop the specialized point rank
lower bound if the receiver incidence can be shown
directly. If the upper graph is available as an ambient
shear, the window argument (`teams/27/graph-window.tex`) additionally
allows intersecting the indicator with a cheap full upper
domain and choosing one station index on a finite list.

Replacing this local calculation merely by generic equality
of images would be incorrect. For \(f(x,y)=y\), the lines
\((1,p^h)\) and \((0,1)\) have equal rational image but
give respectively the zero and the full image modulo
\(p^h\). Even the kernel of \(f\) has zero height here.
The uniform loss is zero, exactly as required.

## Other approaches and outstanding question

I tried to deduce the whole height estimate by projecting
one variable at a time. On a single marker, a kernel
estimate at the ordinary evaluation of a pole space of
length \(m\) could pay a loss of approximately
\(C_{ii}m/(m-1)\) in point-height units. In the presence
of other free markers this calculation is multiplied by
their dimensions. An initial total degree lower bound
does not automatically give all the upper tail estimates
needed after a previous projection. Treating the kernel
of evaluation of the whole product as if only its mean
slope mattered would still give cross costs of order
\((\sum m_i)(\sum C_{ii}/m_i)\) in the usual first
approximation. Roughly equal normalized diagonal
coefficients can make this quadratic in \(r\).
The determinant proof avoids both multipliers for
ordinary matrices.

The remaining realization question in the weak theory
is now quite specific. Can the pure split calculations
on the selected section be made on a single ordinary
coefficient system with the low graph charges above,
and can its bounded indicator be tested against the
same receiving interval with the prescribed local
projections, bottom price and signed station estimate?
Even the target version needs the generic overlap on
**that** system. Comparison of unmarked scalar totals
or availability of bounded flags in a different ordinary
chart does not imply it. No unconditional proof of the
upper rank inequality is claimed here.

## A sufficient input before choosing the ordinary matrices

The completion proof (`teams/27/graph-input.tex`) sharpens the question
above. The vertical endpoints and graph preimages can start
as approximate ordinary **relations** of small fee. Clamp
them to the chosen ordinary intervals, split the projection
onto each domain and extend by zero. A graph need not be
given on the old chart for this completed map. The new maps
are used only in ordinary coordinates. With allowance
\(\delta\) per original indicator or scalar comparison, a
clamp costs \(7\delta\) in distance and completion costs
at most \(24\delta\). A finite rank expression with \(M\)
leaf occurrences then changes by at most
\((31M+1)\delta\). This works even with shared witnesses,
by introducing an independent variable for each quantified
coordinate in the equation system and reusing it exactly.

An obstruction to replacing this condition by the cap alone
is visible in two copies. An operator zero on the first and
identity on the second has fee \(\log(2)/(4t)\), with
dimension divided by the sum of the two input dimensions.
Every subspace repeated identically on both copies has
distance at least one from the graph. Indeed the two graphs
in one copy are disjoint planes of equal dimension.
An input theorem must therefore specify which slots allow
the ordinary matrix to vary, or give a comparison to this
smaller language on the actual terms.
