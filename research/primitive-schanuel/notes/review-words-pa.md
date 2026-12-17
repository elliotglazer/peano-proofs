# PS-WP. Arithmetic induction in the word construction

I checked §§10–11 and 18 in full and traced their use in the two
ambient jet flags of §16. This is a targeted paper review of the
following texts. Line numbers are relative to the named modules.

| Module | SHA-256 |
| --- | --- |
| generation.tex | `348cef10ebe057a2c2dafdd0e636ba040a1927ee9924a22796a41797edf68e47` |
| cover.tex | `dd87bb411299213a6184aec847f2bec76243bb5bf44ff621f207c4642fa8864b` |
| wordcost.tex | `a28afdecc592c8495877fd611d2f8540bdd6f3d8f8df4f29e3a2100c54744026` |
| rank.tex | `3c14ab5e0a5ffdbe84b4103d9f62ada6c575403a3114c440ab0ebec303792c2f` |

The table identifies the first pass. The revisions checked below are
cover.tex `34379402ac103d13c2e6107e2994e692e2d8e5077e1d4050dd3f5eb1ba7a460e`
and the affected rank.tex passages in
`0099da4f3a2dae025ff3ba7a27d0f3de0dfa4d5fae971950c4bfa504d21f6f2e`.

## PS-WP01. Germs and finite requests

In generation 98–215 the dependence test quantifies over a list of
elements of the chart field and Taylor coefficient indices. The field
has a finite power basis over a rational function field. Thus a least
dependent initial segment, if one exists, is a number choice. A
normalized relation differentiates to a shorter one. At one length
below the maximum, the two residues of a rational derivative force
both leading coefficients over each suffix to vanish. Products and
inverses use the shuffle and reversal identities through twice the
truncation. They hold for products of letter exponentials by splitting
words. Testing independent ends allows $h=gx$. A positive top component
of $D(x)x^{-1}$ of degree $j\le m$ can be commuted $m+1-j$ times
without vanishing, since at each step a positive homogeneous component
cannot commute with both letters. Distinct multidegrees remain distinct
under that step. The truncations exceed $m$. Thus only degree zero
survives. The eigenvalue is polynomial and satisfies the characteristic
equation, hence is constant. This argument would fail for a fixed source.

For the straight arcs, multiplication by the regular fundamental
matrix and its inverse preserves the least order of the maximal minors
of the independent derivative rows. At a minor attaining that order
the other columns have constant coordinates, by differentiation and
the next-row dependence. A nonzero scalar combination can replace a
column and loses at most the number of derivative rows minus one in
the order bound. This proves the $4a^2$ single-variable test and the
larger $8(a+1)^3(e+1)$ test for the polynomial rows of wordcost
312–347. The coefficient rectangle for the detector has total degree
at most $8ta^2$. The top slope degree in each order sees only the
constant input. Each scalar subtraction and division by $s$ then
recovers one further order.

In generation 278–419 and wordcost 210–310 first fix $J$, then
$D'=(m'+1)(J+1)+1$ and $M'=D'+m'+1$. The primitive equation
rewrite increases total difference degree or decreases the number
of primitive differences at that degree. There are fewer than
$(m'+2)^2$ passes. Rational dependencies on the separated right
factors are exactly the dependencies after a common denominator and
power-basis expansion. The extra slots for graph approximations end
with divisibility by the uniformizer. The finite shift identity gives
order $M'-m'>D'$ there. No further expansion on those slots is needed.
In operator descent all scalars multiply after differentiation.
Discarding an error never entails differentiating it at the next step.
After $m'+1$ losses of $J$ at least one coefficient remains. Integral
columns of the whole graph suffice, since a least-order pivot gives
a unit graph minor and their reductions span all specializations.
Projecting before reduction could lose this property. These are
inductions on coefficient lists with one fixed input table.

## PS-WP02. Covers and induction on the group order

In cover 27–326 the topology reduces to lifting over finitely many
charts and finite paths in the tree of cut disks. The Poisson argument
uses one simultaneous table of approximants to the gradient supremum.
The parallelogram bound gives a norm modulus. Convolution, then the
mean bound on smaller disks, gives holomorphic names. The periods are a
finite matrix on these names. Distinct pole orders ensure a nonzero
principal part for every nonzero combination killing the periods.
The evaluation determinant squared is polynomial by its pole bound,
so one further simultaneous separator pass suffices at its exceptional
fibers. The sign tests for algebraic descent include disjoint character
boxes on whole path segments and matching witnesses at their vertices.
Every sheet appears since the trace form gives exactly the prescribed
number of characters. The algebraic output certificate can then be
collected by number induction.

For cover 330–481 the universal kernel is preserved because every
homomorphism to $1+J$ is a substitution in the two positive-degree
letters. A conjugate pointed cover has the same index and monodromy
commuting with the regular deck action. This gives equality of the
kernels. The two power covers detect both coordinates on degree one,
including the common cyclotomic factor. The correction sign is fixed by
$b'+\sum a_it_i=\chi b$ modulo $2^q$. For a Smith entry of valuation
$e\le s$, the kernel at width $q+s$ vanishes in that coordinate at
width $q$. The image of that Smith entry contains every multiple
of $2^s$. A zero entry has full kernel and zero image at every
width. These are both saturation rules.

In cover 483–554 replacing lifts by $au,bv$ changes the transport
coordinate to $ahb^{-1}$. Composition in traversal order multiplies
these coordinates in the opposite order from the path notation.
This action on the truncated algebra gives the inverse transpose
action on labels. Averaging commutes with evaluation, so a free
basis of equivariant columns evaluates to a basis on every fiber.
Its determinant is a unit by the norm test. The decomposition of
the group algebra follows from invariant projections and the
multiplicity count in the regular module. The entire calculation
uses finite matrices over the algebraic numbers. In particular the
replicated action is evaluation of the same group-algebra element
in a different representation.

**Finding and recheck.** The first version of cover 648–656 split
the algebra over the fraction field of a completed disk algebra.
I recommended avoiding a possible extra field oracle in this step.
I checked the direct argument now in cover 648–668. Inject
$\mathcal D_{r'}$ into $K_v[[w]]$. The deck transformations and the
chosen lift split the whole central fiber, also for each quotient.
The simple-root recursion gives all the formal branches there.
Their evaluation matrix has invertible constant term. In these
coordinates the trace-dual idempotent selects one quotient coordinate
and two original coordinates exchanged by the involution. The
identities and the minor ranks descend by injectivity. The minus
summand is free by the finite remainder argument of lines 603–630.
The square of a generator is a unit and the binomial series works since
$r/r'<|4|_v$. Only the coefficient tail predicate at rational radii
is carried to the next induction index. This supplies a direct
justification of the split calculation with no iteration of choices.

In the revised cover 578–591 and 711–753 the radius
$\rho_v=\min(1,|c|_v,|c-p|_v)$ is specified at every place.
The archimedean disk avoids the punctures. On the half-radius
circle $|z|,|z^{-1}|,|(z-p)^{-1}|\le2D_v$ and
$\log(2/\rho_v)\le\log 2+\log D_v$. At a finite place the
corresponding disk norms are at most $D_v$ on each smaller
radius and the extra log slope is $\ell\log|4|_v^{-1}$.
The product formula therefore gives the integrated slope bound
$2h(c)+h(c-p)+\ell\log4+\log2$ used in wordcost 689–710.
The added verification has no degree or height cost there.

## PS-WP03. Constants and order of choices

In wordcost 38–190 the generic projection calculation uses all
maximal dense projections. The tensor of squarefree coordinate
algebras splits into the finite grid of root tuples. The product of
pairwise differences has degree below the size of the separating
grid in each coefficient. Norms of the nonzero pivots and elimination
of the symmetric difference remove only hypersurfaces from each
projection. The remainder therefore has strictly smaller maximum
dimension. All chart tests are rational and the primitive coordinate
is an integer linear form. Neither the actual Laurent exponents nor
the higher cover fields enter the initial field degree of rank 882–925.
The marked component still precedes interpolation. Adjoining the
higher cover after sampling retains all lifts of each selected packet.
For the empty path list use the split constant path for the loop and
unit. In rank 1021–1051 and 1109–1129 the later relation line has
coefficient one on the new path and the graph retains its free slots.
These operations need no large Smith loss. A common twist shifts both
indices and the log covolume as in rank 1252–1269. Its character
cancels in each short-grade test.

The array batches must use the updated format before computing minors
of a previously expanded tensor. With that convention the scalar
bound $(8t)^{8^a}$ covers fraction arithmetic, and the indexed loops
through dimension descent fit the levels in wordcost 349–427.
Indeed $F_{i+1}(t)$ exceeds $t+2a(y+2)$ for the stated
$y=F_i^{[a]}(t)$, so its second application pays for both passes.
The later pivot orders never enter $J$. The depth and band bounds
come after these lists and before the high-level cover.

In wordcost 429–828 dividing by the pivot power precedes the Cauchy
bound on the regular graph. Conjugation by the length scale absorbs
$L^{j-i}$ for $L\le k$, including the permitted extra turns.
For $\gamma=1-4\lambda$ the least gap $\beta-\gamma$ is
$9\lambda/4$. Thus the depth term and powers of $\log k$ are
absorbed before paying the active exponential cost. The individual
group has $\ell\le16y\,2^{y+1}\log k$. Only $\ell\log4$ enters
the finite-place radius charge. For a repeated product the common
Taylor orders add before taking coefficients, so the maximum slope
suffices. At infinity the extra unit of slope bounds the convolution
by a product of geometric sums absorbed in the offset. Replication
uses one group-algebra coefficient per group element. In a short
step $20^{D_1}2^{-32D_1}\sqrt{D_1}\le e^{-D_1}$ suffices.
For a gate list of length $l$, the term $1000(l+1)D_1$ gives
scaled cost at most $2000(l+1)\sqrt\rho$ and fixed offsets
disappear at fixed replica number. This explains why the frame
degrees, denominator heights and size of a simultaneous cover
require no bound in the outer scale.

**Disposition.** I found no outstanding source dependency or numerical
circularity in these three arguments for the two stated templates.
The finite proofs here and in the sections supply the applications
suggested by the preprints and formal development. The conclusion
assumes the project's table conventions, sampling law and the
measurement rules at their stated interfaces. This check does not
verify those separate proofs or the full theorem.
