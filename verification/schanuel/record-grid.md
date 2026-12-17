# PS-G. Registers, grid and two flags

## PS-G00. Scope and sources

This author record of 16 December 2026 belongs to the
[Schanuel inventory](../schanuel.md). The reviewed section is
*Arithmetic of the register and grid constructions* in the
[manuscript](../../releases/v1.23.0/schanuel.tex). Its SHA-256
with the trailing blank line of the source module is
`4db61462a2e5a14baee6b53b83c85afcb6ac63f968bc336cebd596b86f176217`.
With just one line feed after the closing sentence it is
`129949319bcf7f6bded76d4aaea40bb0b53ccb19c96850312289526634aca1ad`.

The claim under review is the grid reduction lemma and its proof in
`registers.tex`. The conclusions include the fixed-data register
operations, the estimates with the scale varying, finite diagrams for
transport, the two-filtration construction and the local horizontal
energy identity. The word argument, the arithmetic comparison of the
two arrays, the terminal scale argument and the full statement of
Primitive Recursive Schanuel require additional modules. This record
documents author checks of the grid reduction. It is neither a
formalization nor an independent audit of those modules.

The following line numbers refer to these immutable TeX sources.

* [V, Primitive Recursive Schanuel, v30, release 1.0.0](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex)
  has SHA-256 `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7`.
  The v30 proof, including its finite calculations, is the reference for
  the numbered formulas, choices of constants and errors. The
  [source checks and findings](https://github.com/elliotglazer/astra-6-3-math/tree/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/verification)
  were used to locate corrections, in particular B01–04, B08, FC03
  and the C3 changes. They give no premise here by themselves.
* [A, Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex)
  is the source for the register conventions, the F4 crossing argument
  and many of the constructions reworked in V. The references below
  identify where the corresponding mathematical proofs are reconstructed.
  No assertion is discharged merely by citing the preprint or a Lean
  declaration.
* [Peano verification notes](..)
  supply the comparison with AC-1–2, AL-1–3 and the projection and
  uniformity method of SZ-A6 and SZ-A13. The arithmetic conventions
  and the conservation step for the whole paper are handled in the
  arithmetic induction section.

The proof below uses the project's preceding arguments on tensor
prices, centered metric spaces, disks and energy. In particular the
scored determinant inequality is the one proved for the geometric
price here, the chosen thermal family has the joint estimates of
the balanced comparison, and the primitive, holomorphic gauge,
hole, strong limit and heat rules are those proved in the energy
section. Where a proof from V is used, the application and the
arithmetic check of its calculations are recorded below. Classical
matrix elimination, real algebraic sign tests, power series,
integration on boxes and limits of presented sequences are used with
the paper's arithmetic conventions. The numerical inequalities are
symbolic inequalities. No essential computer calculation is being
reported.

## PS-G01. Joint presentations and the zero center

**Locations.** [V, lines 14904–15077](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L14904-L15077). Tables and projections, Readings, caps and grading,
and the closing comprehension paragraph. Compare V X1,
A D1–D2 and the project's simultaneous refinement and
metric product proofs.

**Check.** At fixed $k$, take the block limit before taking the
bottom to negative infinity. Include the needed finite relabelings,
birth levels, repeated products, gates, permutations and polygon
fillings in the countable lists. A pointed map must have bounded
base displacement or carry the base to the indicated other base.
The geometric tests below supply this bound at the actual uses.
To add a scalar test of a varying family, select a strict numerical
failure, refine the subsequence and keep the old points and values.
The old closed subspace embeds by its distances and disks. No claim
of invariance of a minimizer under an ambient enlargement enters
the argument. The counterexample refinement proves inequalities
on old data only.

For convex constraints the infima over strict finite relaxations on
dense points increase. Their nearly minimizing points are Cauchy by
the midpoint inequality. Testing boundedness of the infima also
works when existence is the question. Repeating the resulting
contraction an arbitrary finite number of times only calls the
same dense table to varying accuracy. A fixed number of such
tables can therefore serve nonstandard finite lists. The center
constraint uses the norm of the full Hilbert vector. Its square is computed by
subtracting twice the single-copy squared distance from the two-copy
square and dividing by two. The norm is convex by affinity. Project at
the block stage, before any bottom or replica limit. The templates,
products and the gates with zero offset preserve this condition.
This order of construction also resolves the centering issue for
finite representatives in PS-G14.

## PS-G02. Support, lines, entropy and controls

**Locations.** [V, lines 14904–15285](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L14904-L15285). Readings, caps and grading through Control. V X1, A D1–D4. Consumers include the finite grades,
permutation estimates, crossing, theta masks and the band tests.

**Check.** For finite permutations the orbit barycenter is the
projection by equality of all distances at an invariant point.
Nested projections converge by the squared projection inequality.
Omitting a fixed number of placements costs $O(1/m)$, so the
limit is supported off any given finite part of the reserve.
In a swap with a tensor copy the unused copy averages to within
$d(x,o)/\sqrt m$ of the base before the swap. Afterwards the
two averages are on disjoint lists. This proves the product
test, also with a fresh prescribed anchor. The empty list and the
one-letter alphabet give the base. Refolding inserts one bit
after birth and preserves the normalized square with the stated
factor $1/2$. On fixed approximants later insertion into two
equal copies gives the original point.

The squared speed of the label anchor is $\log |X|/n$ at birth
level $n$, since the raw speed squared is $(\log |X|)/2$
and temperatures are multiplied by $k$ before applying $2/(k^2 n)$.
Typical-word counting uses information variance $O(B)$ at fixed
data and excess $B^{2/3}$. Remainders have vanishing mass.
A decoding flag and exceptional whole word bound the extra
conditional information, permitting a common joint encoding.
Histogram repair costs vanishing rank. The speed difference in the
refinement flat then gives (X.1). Squared-distance comparison and
the two opposite rays give the affine central line and (X.2),
including the shift term $2s(\ell(a)-\ell(b))$.
The velocity sum inequality yields the two coordinate entropy
inequalities. On difference partitions these give composition
and row and column bounds with $D(y,x)=e_1(x\to y)$.
Dualization reverses the label arrow. In particular the sign of
the wire defect is fixed before applying the order arguments.

For the lower control the commutator isolates a three-cycle, and
duplication makes an arbitrary prescribed permutation even. For
the upper control a fresh intermediate anchor implements the four
translations. Conjugating the shear at the fixed state with the
target cooled by $T$ and flowing back gives squared cost
$\le 2T e_f$. The reverse zero test follows from the entropy
speed. This includes equal caps, when the three-shear swap forces
a singleton.

## PS-G03. Projections, grades and simultaneous defect bounds

**Locations.** [V, lines 15255–15448](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L15255-L15448). The two projections and Grades, V X1,
A D4–D6. Used for restrictions, comparison, splitting and the
energy inequality.

**Check.** The projection for the upper cap uses translations
controlled by increasing finite hot pools. Invariance under all
pool exchanges holds at the limit by normalization, and the
parallel-set flow criterion removes the extra anchors. Replicas
permuted past a cutoff give the splitting projection because
late refolding makes the swap cost zero on the common fixed set.
Then let the cutoff increase. The product argument uses the same
permutations on all factors. The energy bound on fields uses the
variance estimate $V/j$ for successive geodesic averages of a
finite orbit. The union bound on a finite net together with the
orbit frequencies gives the Jensen inequality by passage to the
limit with a common Lipschitz bound.

In the grade table $m_s$ decreases and $m_s-m_t$ dominates
the squared displacement between the two trial products at
$t\ge s$. The quotient length is $-h_x(Q)$ by comparison to
its reading, and total length is preserved. At $s\ge T$
controls permit changing the section, with the lifted controller
and quotient determining the correction on the kernel. On uncapped
inputs retain the chosen section. Comparing the sheared product
with the split target reading and subtracting the unchanged
unsheared entropy proves (X.3) with no invertibility assumption
on the arrow. For quotient by the difference, the two lengths
are $\ell(x)-D(x,y)$ and $\ell(y)+D(x,y)$. The factor
property gives the sharper upper and lower caps on the two outputs.

## PS-G04. Localization, matrices and equivariance

**Locations.** [V, lines 15562–16095](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L15562-L16095). Localization and matrices, Finite order estimates
and localization constants. V X2, C3 23406–23655,
A E1–E6. Used by the Maxwell construction, the elliptic orbit and
restriction to the two flags.

**Check.** Restrict first to a kernel then a quotient by the
specified digit sections. An added factor disappears in one grade.
The pad is presented by a countable union of convex systems with
explicit exponential bounds, followed by completion. Canonical
restriction costs at most twice the presentation error. The length
increments have the summable factor $\sqrt{n+1}\exp(-n/q)$.
A high or low tail can be tested by swap on each fixed restriction,
and two complementary grades combine bounds. This avoids assuming
transitivity for arbitrary uncapped restrictions.

For the starting orbit the old integral digits predict the new
high carry except on $O(2^{-n})$, and a carry from the low
extension reaches the statistic on $O(2^{R-n})$. The exceptional
whole-word cost is summable beyond $4(R+1)$. The fixed-difference
matching is made with a fresh bit, then arbitrary support is
routed by paths with bounded occupancy and greedy coloring.
The probabilistic argument gives existence of a finite choice,
which can be made by enumeration. For changes of basis, count
cuts along a coordinate of maximal normal. Complete the predicted
address permutations separately at each buffer. Compose the actual
permutation with the inverse prediction **on the right**, so the
output used to count points near block boundaries is uniform.
High predicted operations use hot controls, within-block ones use
cold controls. The remaining support is exponentially small.
This works also for translations pulled back from hot pools.
Near the identity the mesh gives the continuity estimate.
Dyadic shifts and balancing extend the action, with label length
change $-T\log|\det g|$. A single implementing permutation
on all polygon vertices carries the disk operation through the
limit by contraction and canonical restriction. A constant
partner gives arbitrary determinant. Density then covers the
whole pad and the embedding in the pointed primitive limit.

For slicing it is the **error** in predicting the borrow that
costs the entropy of an event of probability at most $2^{-p}$.
The actual borrow need not be rare. In low tails include the fresh
control bit with zero difference in the matching. No cost grows
with the number of other digits in the register. Subband contraction
gives the lower limit on defects and convergence on canonical
presentations. To remove a balancing partner, the defect change
is constant on the chosen list, and iteration in both directions
forces it to be zero by nonnegativity on localized pairs.


## PS-G05. Maxwell states, defects and primitives

**Locations.** [V, lines 15996–16380](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L15996-L16380). Maxwell projection and Global energy. V X2, C3 23447–23590 and 23637–23655, A E6–E9.
Used in PS-G07–13 and the local horizontal energy calculation.

**Check.** The replica orbit has uniform tails after the band
limit at each fixed prefix. Rounding an integral correction with
exception mass $q$ and second moment $A$ costs at most
$(5+2\sqrt A)\sqrt q$ in entropy by the weights
$(1+j^2)^{-1}$. For high blocks count the boundary cells and
use the second moment beyond $2^{i/2}$. For low blocks split
at displacement $2^{-R-(R+i)/2}$ and charge $2R$ bits only
on a changed word. This gives the two constants 36 and 128 in
the per-coordinate costs. The larger estimates for routing
follow by the finite path bound and summing
$2^{4096}v(n+2)^8e^{-n/(64v)}$, absorbing the polynomial
with half the exponent. The prefix length disappears only after
the radius limit. A bounded orbit has a unique common circumcenter
by the same increasing-minimum argument as in PS-G01.
Projection onto the fixed set lies in the orbit hull. Refolding
and padding imply invariance of every finite power. Rotating the
difference row gives the exact dilation defect. The signed shear
bound and the reciprocal singular values of a shear give the orbit
speed, with phase changes of modulus one allowed.

For integral monodromy trivialize on a finite cover. The cusp
cutoff cost tends to zero by exponential decay of area and the
linear bound in cusp distance. The band costs converge by
contraction followed by lower semicontinuity on each fixed
restriction. Real-frame invariance uses strong convergence of
restricted triangles by the lower bound and contraction of the
Dirichlet integral. First include a dense countable list of
determinant-one changes and reflections. Average remaining scalar
changes by powers $0,\ldots,m-1$ of the first $m$ generators.
The error for each such generator is at most $2/m$ times the
area bound. Balancing shows that the old integral totals are
unchanged. The energy section's strong-limit and orbit formulas
then apply. This supplies a single primitive on the actual
presentation, with no mean over all isometries.

## PS-G06. Holomorphic gates and the small shear

**Locations.** [V, lines 16381–16845](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L16381-L16845). Phase tests and crossing, through the small-parameter
and drift estimates. V X3, C3 23656–23748, A F1–F3.
Used by the activation, theta construction, mask and L2.

**Check.** With finite alphabets and fixed $k$ use local
determinant roots. Apply the energy gauge rule to the transformed
boundary with majorants for relative gates. The required control
for parameters varying with the block follows by testing any
fixed strict failure on the same finite data. The large-power
diagonal inequality uses box smoothing of the boundary step.
The short transition arcs have the independent bound through the
origin, while imaginary powers fix the reading. Integer powers
then identify the matched drift. In raw units the centered log
singular values add independently. The base conversion is
$\sqrt2/(k\sqrt n)$.

For (XP.1) the simultaneous integral raising and lowering
operators have rational type projections by polynomial
interpolation. The highest-weight string gives the norm bound
for the contracted shear on the circle $|z|=\sqrt\epsilon$.
The dimension-weighted type mean is at most twice the mean
absolute weight of a difference of two binomial counts. Rational
damping therefore costs at most $4\sqrt\epsilon$ in raw
volume, up to arbitrarily small rounding. The coefficient of
degree $j$ of the damped power is a rational restriction of
the undamped coefficient. At $\epsilon=e^{-ak}$ the circle
loss leaves $-jp$, $p=ak/(2\sqrt B)$, with the Frobenius
term $\lambda\log(2D)/2$ for $D=4^B$.
On the four determinant columns the selected target count is
$Bb-j$ on $b$ active factors. Residue restrictions make all
cross-port signs constant. Mixed bases contribute
$2h\log 2$ per color by the logistic marginal. The remaining
excess is $(\Delta Z_y-h|Z_x|-p)_+$. The conditional Gaussian
bound uses the first two exponential variables for the inverse
moment and the product bound for the exponential moment. Its
integral is at most $2^{14}k^2e^{-a/32}/(Bh)$ when
$|\Delta|\le4k/\sqrt B$. The hub displacement and subtraction
cancel the $h\log D$ and $R\log D$ terms. Take the power,
hub, then block limits at $h=ke^{-a/64}$. The fourth norm
bound $32k$ and interpolation with the first moment give the
distance estimate. Two conditional three-mode commutators,
using adjacent hot modes and phase conjugation, implement each
coefficient, including zero. The eventual bit bound
$2^{128}e^{-a/4096}$ allows the two disjoint transfers.

For a pair near the identity the three displayed shears
multiply to the required determinant-one matrix. Cauchy on
radius $1/(8D)$ bounds the new coefficients. At each degree,
two phases depending on the frequency index suffice for the
whole list. Nilpotence gives the convergent product, whose
summed displacement is $\le2^{150}e^{-\alpha/8192}$.
The statistic bound uses the actual decoded register and
centering after trimming. For the lower cap the commutator on
$Y,Y+X$ isolates the required value. The bounded convex
displacement along the parallel reading ray is nonincreasing.
These steps account for the order of the limits and remove any
dependence on ghost-list size.

## PS-G07. Crossing, disk records and activation

**Locations.** [V, lines 16846–17424](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L16846-L17424). Cyclic crossing and Disks with records and the
activation square. V X3, E1 20600–20621,
C3 23749–23938. A F4, lines 10665–10723 and F5–F8.
Consumers are the elliptic input, Y1, A5 and L2.

**Check.** For bitwise addition use the elementary abelian
apartment. In the upper cyclic path raise the top of less
significant bits by more, in the lower path lower their bottoms
by more. At the joints these offsets allow the lower bits to
control the carry throughout the relevant intervals. The two
constant-speed pieces are locally straight. A strict triangle
shortening at the joint would remain strict at a common small
fraction by comparison. Let offsets tend to zero, obtaining
both paths with squared speed $\log K$ in base units. This
proves the crossing used here independently of a formal theorem
for a more general operation. For the Fourier test duplicate
interior characters and use both endpoints once. Simultaneous
translation on the fresh and quantum registers fixes the
difference on the second half-ray. Canceling the quantum
translation at the joint costs the previous bound once more.
The resulting hot entropy bound gives the lower distance, the
midpoint bound using its positive part, and the hot residue by
kernel then quotient grading.

The disk construction uses rational compositions and full
algebraic inverse images. The power-series inverse on each
smaller disk follows inductively by nonvanishing square root.
The predicate on the coefficients obtained by reversion and
their Cauchy bounds is arithmetic in the original parameters.
Schwarz bounds the product of derivative factors below by
the initial inradius. Orthogonality and the diverging
$\int dt/(1-t)$ give a good rational test circle. For the
moment estimate use a **finite** stopped tree of root-of-unity
steps. Uniform circle errors per stage are at most $\delta$
by the prescribed Lipschitz and omitted-radius bounds. The
conditional chance of stopping is at least $1/(5k)$.
The exponential secant estimate for the coordinate increments,
the bound on forced exits and exact power cancellation through
degree $N$ give (XD.2) by the displayed Fejér kernels. In
particular orders two and four are bounded by
$2^{40}d_0^j k^{j/2}$. Choose the outer truncation first.
Rational boundary records have finitely many arcs after
clearing denominators, including the identically equal case.
Joining across shrinking arcs has vanishing cost by the
integral disk comparison.

The discrete Gaussian weight sum is at most $16k$.
The moment and failure bounds give additional entropy at most
$r+2^{46}$ and the two phase costs fit $2^{153}$, then
$2^{156}$ after rounding a frequency of bounded second
moment. For rotation, at fixed replica number the affine and
coarse prediction costs at most 36 in entropy per entry and
the centered frequency correction has mean square at most
eight. For the remaining transformed frequency the selected
noise density is bounded by $128\gamma$. Giving the other
127 positions the identical pair with density
$(128\gamma-f)/127$ makes each marginal Gaussian. The
difference sum is exactly the original variable. Dyadic
rounding fills both marginal deficits and preserves symmetry.
The mean-square continuity estimate for the displacement
allows the Gaussian identity by box approximation. This
justifies the uniform $2^{166}$ bound after the band limit
at each fixed prefix. For frames use the inverse row and
count output boxes per piece. The projected point lies above
the marker by the high tails. Saturation follows from the
lower distance and the length bound. The join of the conjugate
activations passes both real tests, and a positive shift in
(N.2) followed by the marker join converts midpoint uniqueness
to order. Valuation gives the meet. For a clip interpolate the
ghost in the upper cut and keep it fixed in the lower cut.
All uses of saturation and the metric formula here refer to
PS-G08.

## PS-G08. Order, shifts, purity and image inequalities

**Locations.** [V, lines 20417–20477](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L20417-L20477). Finite order estimates and localization constants,
the two-grade interval comparisons, V X1 15440–15561, A2 and C3 23224–23405. Compare A D7–D9 and
[Z, Effective Zilber–Pink for mixed Shimura varieties](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex)
6248–6293 for the two image inequalities. Used throughout
the subsequent order argument and the finite array comparison.

**Check.** The comparator inequalities follow from the two
projections, the signed injections, the diagonal and the
difference row. Composition adds errors. Inclusions to a
nested kernel cost at most the sum of the self-defects.
The reverse comparison follows by factoring the direct
inclusion. Quotients are dual, and at one two-cut interchange
the remaining comparison reverses by length conservation.
Adjacent interchanges have quadratic count. For ordinary
wires of log order bounded in units of $Nr$ the size is
$(\ell-l\log|U|)/(TNr)$, and the reading speed in normalized
distance is $\sqrt{\log|U|/(Nr)}$. The cold-target image
is the quotient by $[f,1]$. Its kernel is cold for an
injection, while for a surjection the universal property
identifies the image with the quotient residue. This gives
the kernel loss, the joint-map bound and the graded-image
bound by summing the comparison arrows. All are proved here.

On an unbounded pad no ordinary-wire speed bound is applied.
The signed exchange costs at most $6W(2D(x,y)+D(y,x)+e)$
in squared distance. Replacing an ordered input by the
corresponding sorted output is then controlled on local pairs.
In a shifted square undo the same shift on both representatives
before estimating the error. The common $h^2\log|X|$
cancels. The remaining correction is twice $h$ times the
difference of two length changes. This directly addresses
the potentially unbounded pair $z_{i+1}+h,z_i$.
Comparator contraction gives Monge, equal opposite sides and
splitting with the stated $2^{20},2^{24},2^{28}$ allowances.
Keep the actual higher outputs for (N.2). On the mesh
$z_i=(a-ih)\vee b$, the two directional one-step errors are
at most $4e$. Monge bounds the two pairings from above by
the centrally translated ones. Their telescoping bounds
differ by the two monotone Riemann gaps and the summed
$2^{32}(V+1)\sqrt e$ errors. This yields (N.1), including
the optimized $e^{1/4}$ estimate. Decreasing positive
bounds gives the zero case.

The chord deficit is concave and nonnegative, hence contributes
at least half its maximum times the width to its integral.
Valuation gives modularity. The lower and upper geodesic
interpolants are the clips of a pure point by their order and
lengths. Translation identifies the shifted clips, giving
the one-shift interior sandwich. The two formulas for the
shifted defect of a comparable pair transfer purity on a
saturated side. Purity of the grades forces the whole chord
by (X.3), with equality on clipping by conservation. On an
interval retaining its full increment, use the join with the
lower-shifted input for a label kernel and the meet with the
raised one for a label quotient. The omitted length offsets
are constant. This gives the defect calculation and the
disk-center assertion by submean and harmonicity. Finite
tolerances for the two grades are checked in PS-G13 and
PS-G19.


## PS-G09. Modular surface and theta identities

**Locations.** [V, lines 17425–17592](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L17425-L17592). The modular surface and the theta gate. V X4, E2 20622–20686, C3 23939–24042, A F9.
The level-four coordinate for transport is continued in PS-G15.

**Check.** Minimize the denominator of a primitive bottom row
on the upper half-plane and translate. Height bounds make this
a finite test on compacta, including the overlaps of charts.
Lifting the finite residue matrices by elementary shears gives
indices 6, 12 and 24 in the projective group at levels 2, 3 and
4. The trace formula excludes noncentral elliptic stabilizers.
The translations have widths 2, 3 and 4 and give respectively 3,
4 and 6 cusps. The area integral on one domain is $\pi/3$.
Thus the two area factors used later are $4\pi,8\pi$.

The split at powers of two uses the floor of the shifted multiple
$Mb$ before division by $M$, retaining the fractional part
in $f$. The denominator three survives doubling and any
unimodular change. The gaps are $1/(3M)$ for $2f$ and
$1/N$ for the nonzero frequency. The finite product identity
in the text follows by expanding the geometric factors in order.
The absolute Gaussian tails and the geometric logarithm sums
give the odd product including the sign $-i$ and derivative
$-2\pi\eta^3$. Opposite parity in the determinant gives the
two independent half-integer indices. The determinant factors
are therefore $\theta(2z_f)\theta(2z_w)$ in the displayed row
order. Gaussian integration by parts and periodization, with
Fejér approximation, give the inversion matrix and the odd
factor $-i\sqrt{-i\tau}$. The value at $i$ fixes the eta
root. A lift change adds the common unitary on the right.
A shift by an integral $t$ gives $e([t,\sigma p])$
on the rows, hence output translation by $-t$ for the stated
Fourier convention. At zero frequency use the identity. This
reconstructs the mathematical content of the theta gate used
here without importing the cited formal assertions of V.

The constant bit matrices normalize the finite Pauli group.
The commutant of the Pauli group is scalar, and the determinants and all lift
phases lie in a fixed finite root group at fixed levels.
The finite-action kernel intersected with the indicated
congruence subgroup kills monodromy. For the two cusp columns
the relation $D(t+1/2)=1/2-D(t)$ places minima in opposite
rows. Leading cancellation in the determinant would require
$2f$ or $2w$ integral by the two odd factors. Both are
excluded. Thus after removing the two stated orders the
determinant is a unit. The multiple $24(12NM)^2$ clears
all powers. The bound on each rate is one, and its Lipschitz
constant is at most two from the squared distances. Only a
single common scalar is removed from the whole gate.

## PS-G10. Cusps, knots, masks and the elliptic comparison

**Locations.** [V, lines 17593–18308](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L17593-L18308). Cusp energy and knots through Comparison on the
fixed base. V X4, E2–E3 20622–20706, C3
23939–24284. A F10–F14, especially the mask argument at
11876–12015. Consumers include the heated pair and C3.

**Check.** First reduce real parts on the level-three base.
The finite words give the stated box $B=2^{180}(H_0+8)^2$.
Absorbing the linear term of the Gaussian leaves a summable
quadratic majorant, including two derivatives. Each product
loss is bounded by the sum of $(e^{\pi m/B}-1)^{-1}$.
Isolating $1-X$ and applying the quasi-period gives the
theta and node derivative bounds. Above the grid cutoffs
each one-dimensional fraction is at most $8t$, hence each
log tail is bounded by $64e^{-2s}$. These estimates give
the root mean square $U=(100B)^{20}$ independently of the
cover and the two grid levels.

The two stopped inputs, their translates and the inverse
images of the changed output on the compact pieces use a
single trivialization and compact matrix ranges. The matched
estimate is Lipschitz and (XP.1) gives a fixed positive
Hölder exponent for the other input before the bottom limit.
Comparison preserves the modulus on the closed convex disk
hull. The corrected tail has speed $\le16/k$ and extends
through the cusp by the column orders. Complementary cutoffs
on the unit collar give the bound with the factor
$81(\pi/2)^2$ after dividing by the cover degree. Apply
the gauge **equality of sums** before subtracting costs.
The stopped inputs have zero signed integral on the changed
strip because they vary in one direction. No inverse gauge at
a puncture is needed. Joining over length $L\ge k\log M$
costs a Busemann difference and $\log M/L$. Omitting digit
$j$ changes the velocity by at most $32\,2^{-j}/k$.
The four-point bound on the corresponding end functions gives
a summable loss, uniform in the mesh. This is (E.1), including
the $1/k$ recovery allowance.

For a knot multiply by $\theta^2$ before interpolating the
kernel column. Simple half-lattice zeros and the four kernel
classes give four words of at most eleven shears. The cotangent
interpolator has Gaussian tails in the row index and removable
poles, so Cauchy estimates on small circles compute the divided
column at nodes too. The determinant then is a nonzero constant.
At a success cancel the integral translation and divide the
row difference by $\|w\|$ in both matrices of the quotient.
The zero at $w=0$ cancels in the determinant lower bound.
The new Taylor bounds $e^{20Uj}$ work even for very small
nonzero frequencies. The common scalar depends on the frequency
only through the zero flag. On failure the entire modified
matrix and its inverse have log bounds polynomial in truncation
radius at fixed levels. The outer failure tends to zero by
(XD.2), then the interior tolerance can be decreased. Comparison
through the matched states makes both choices independent of
the lower temperature.

The mask direction is $a-b'$. In each sheet it becomes
$a'-t(f)-Lb'$, which is a permitted common difference for
every boundary record. Crossing moves the quantum knot for
time $1+D$. The opposite end is common by the cyclic
Fourier factorization into individual Hadamards and diagonal
phases. Stagger their meeting times at temperature one and
use common tap control there. The two ends give a parallel
set, so translation commutes with disk centers. For the whole
field use the contraction, take the common pointed bottom with
raw depth $kD$, recover Lipschitz data, then average the
deck transforms. The comparison field may be outside the
embedded band parallel set. The old spectator indices used
in the embedding are common through doubling.

On the core the correction to predict the step has second
moment bounded after division by $P^2\ge k$, by (XD.2)
and the lattice frame estimate. The chain rule leaves
$2\log P$ in the other conditional entropy. The corresponding
phase correction is integral modulo the recorded knot. Compare
by the same moment bound and the $2\pi$ test. A violation
varying with the band has a converging subsequence in a fixed
box. Replace the query by its limiting row using uniform
small-phase control, and use continuity of the canonical
restrictions. This proves uniform comparison without choosing
a continuous family of test disks. For the scalar distance to
the marker use the midpoint energy inequality on the base.
The mean on the indicated rectangle, the multiplicity
bound there, and the integral on vertical lines give variance
at most $2^{4000}$. A fixed height-four core controls the
mean independently of the later truncation height. The
coefficient of $1/H_0$ is therefore absolute.

At $t=kr^{3/5}$ apply integrated heat comparison to the
finite band in the enlarged target. Fix $n,\rho$ first.
The $n$ circle operations see only a neighborhood of radius
$n\rho$. Take the upper limit over bands, then decrease
$\rho$ with $n\rho^2/4\to t$, using the heat section's
bound with horizon $4t+1$ on the common initial fields.
This removes the spectators and gives the motion and energy
bounds by lower semicontinuity. A uniform Lipschitz constant
for the comparison field $G$ across levels is unnecessary.

## PS-G11. First variation and the sweep

**Locations.** [V, lines 18309–18812](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L18309-L18812). First variation and the length sweep. V X5, A3 20478–20523, C3 24285–24466 and A G2–G4.
Consumers are PS-G12 and the edge increments in PS-G18.

**Check.** The plane shears have integral monodromy modulo
the Gaussian lattice, the disk action uses the Cayley frame
of the level-three group, and the sphere uses two charts.
Their local sections and diagonal scaling realize all
coefficient ratios in the form $M$. Pointwise interpolation
of initial states interpolates the fields, giving convexity.
On a diagonal, skew-Hermitian generators vanish and exchange
kills the remaining alternating term. The Hermitian eigenvalues
give $M=(\alpha+\gamma)^2p(a)^2/2$.
The shear estimates lift out of a diagonal by either projection,
into a diagonal by both, and oppositely for a difference quotient.
Normalizing costs at most two per end.

For a strict failure of the directed finite difference choose
rational witnesses $s,t$ with $t\downarrow0$. Retain a
countable generator space, the rescaled segments, translates,
forms and the cylinder triangles in one pointed limit with
primitive. Central dilation commutes with all generators,
so the flat speed form is independent of $s$. Projection
to the flat and endpoint interpolation give the same speed
along the translated orbits. The orthogonal action is the
commutator representation there. The nonnegative difference
between $Q(A,B)$ and $|\pi A+R_Bv_E|^2$ vanishes on
$B=0$, so its mixed term vanishes. For the two alternating
terms use the commuting generators and period $4\pi$.
Apply lower semicontinuity in both orientations to the same
primitive and fixed mesh, with horizontal and vertical weights
$\epsilon^{-1},\epsilon$. Only horizontal speeds must
converge. The other speeds are bounded, so sending $\epsilon$
to zero gives the signed limit. The two line translates of
the caps cancel. Replacing the line coordinate by a constant
does not change the total signed contribution by the product
formula. The horizontal area left on that cylinder is zero.
Expanding the commutator gives $\operatorname{diag}(1,-1)$
on wires. Comparing through the fixed multiple $mt$ of the
segment, then letting $m$ increase, gives the two directed
bounds also when the limiting distance to the other endpoint
is zero. Integration cancels the overlaps and yields (X.9)
without selecting differentiability points.

Smooth by a uniform log dilation on $[0,k]$. Only mass
$|h|/k$ moves under the overlap coupling. Parallel comparison
with the diagonal gives $\eta=2^{16}(H+1/k)$ for the
forward sum and one reverse entry. Minimize the secant
objective plus the quadratic penalty on the *whole* Maxwell
locus. The dyadic secant minima increase and their increments
control the Cauchy errors. The four-point estimate gives
the three-point barycenter recursion. Its geometric kernel
has $2\cosh\alpha=2+h^2/k^2$. Comparing both recursions
on a progression and using the uniform marker-step bound
controls the profile at each sweep end. The two atoms in the
averaging measure exactly replace the missing exponential
half-lines. Thus the profile difference is the constant
$-T/(2A_0+2)$ on the chosen central band.

For $N=t\eta\,\mathrm{Id}-\Delta_t$, the bound at
$(1,-1)$ is $2t\eta$. At the entry with the reverse
bound the midpoint and the penalty give
$2t\eta+4M_1^2t/k$, so the other entry is at most
$8t\eta+8M_1^2t/k$. The trace allowance
$16t(\eta+M_1^2/k)$ suffices. The integrated pairing
is bounded by $8(k\eta+M_1^2)$. After the two profile
substitutions both remaining errors are below one by the
geometric tails. Divide by the constant profile difference,
sum over the two comparisons, and for a shifted defect slice
to the common interval before subtracting the estimates on
the lower outputs. This proves (N.3). The reciprocal of
$T-s$ is included when $s<T$. For larger shifts use
zero.

## PS-G12. Heat recurrence and the finite path

**Locations.** [V, lines 18813–18937](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L18813-L18937). One heat table and a finite antidiagonal.
V X6, A3–A4 20478–20567, C3 24467–24602.
Compare A G5–G6. Used by the oriented square calculation.

**Check.** The two stops are averages of marker dilates,
with threshold beyond $2vk$ on the appropriate side.
The comparison with each distinguished node uses both high
tails on the lower output or both low tails on the higher
one. The two clamps give localization independent of the
input, also after slicing. The self-defects add at most two
to a directed comparison and two diagonal energies add
$256/k$ to a row. Lifting shears through the stops bounds
all pairwise speeds by $\exp((2C+5)k)$. The heat map can
therefore be tabulated on the dense clamped sequence once.
It maps back to its closure by contraction and clamping.
Recursion uses that same table at each step. The scalar
energy tests can be made afterwards on the whole trace.

Isotropy and common phases give independent phases.
Simultaneous unitary mixing on each power, followed by
conjugation of these phases, gives independent unitary mixing.
The swap test gives the two Maxwell factors. Vertical and
horizontal actions commute. The disk submean inequality
therefore controls the sum of column energies, with uniform
vertical speeds for the limit. On wires
$L_\gamma^{-\mathsf t}$ takes the line of $(1,\tau)$
to that of $(1,\gamma\tau)$. Transposing the Cayley columns
on labels gives $\bar q_1=(U-iV)/\sqrt2$ and
$q_2=(U+iV)/\sqrt2$. The initial order is the conjugate
activation first. Area $4\pi$ gives integrated energy
$\pi H$. This fixes the signs and the normalization of the
comparison with PS-G10.

For $p$ extensions of $m$ repetitions the column recurrence
is at most $(m+1)Q+512m/r+Y_*$. In the distinguished slots
the half-sum recurrence costs $Z_*+4/r+\gamma_*$ per use
and the second slot costs two additional replacements.
The shift consumed is $(1+p(m+2))/(64(p+1)(m+4))<1/8$.
Summing the geometric progressions gives
$p2^{-m}A_1+(4p+1)(Z_*+4/r+\gamma_*)$.
A bounded maximum of successful reciprocals at most $k$
replaces a saturation argument. Success for every reciprocal
in the cut implies this maximum is above it. On slicing to
$[1/4,3/4]$, use the one-shift sandwich on the distinguished
pair. The shifted profiles on the remaining edges follow
by adding (N.3) along the actual path on one common mesh.
Monotonicity fills the gaps. At zero shift the same procedure
compares the conjugate reversed path.


## PS-G13. Orientations, squares and resolving bands

**Locations.** [V, lines 18931–19048](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L18931-L19048). Oriented disks and the resolving band. V X6, A5 20568–20599, C3 24603–24816, A G7–G8.
The rank-two input (N.4) is established in PS-G16 for one
edge independently of the grid. The conclusion is used in
PS-G18–20.

**Check.** For a plane shear filling the boundary estimate is
$O(L\delta(1+\log(R/\delta)))$. Hence the exchange cutoff
with slope of order $1/\epsilon$ in the collar costs an
integral tending to zero. Apply minimality on interior disks
before removing the collar. The line integral estimate gives
the bound $2\delta\sqrt{J(F)}$ on the local $L^2$ norm.
Translation submean and averaging bound the interior error by
$12R\sqrt E$. Two comparisons cover the pulled-back disk.
Upper shear on $a\to a\vee b$ is holomorphic, and the side
$a\wedge b\to a$ uses the conjugate parameter after exchange.
Conjugation and reversal supply the other two sides.

For $k^4/2\le q\le k^4$ average the logarithms of distances
to the $q+1$ dyadic centers. The nearest term costs at most
$(k^{3/2}+\log2)/(q+1)$. Sum the remaining lower bounds
$\log(j/(2q))$ on each side. This gives the lower bound
$-6$ on the holes. The outer value is at least $\log(R-1)$.
The construction of PS-G07 with small enough tolerance puts
both parameters within $e^{-k^{3/2}}$ of the same point
except on fraction $\epsilon$. Use the common shear on the
good set and the repeated-node comparison on the bad set.
The integral basis $(0,1),(1,1)$ gives (A.5) at the two
centers. No saturation of the new square is assumed. The two
differences of opposite squared sides are bounded below by
Monge and their sum is bounded above by splitting and (A.5).
Telescope the squares before taking any square roots. The
upper length bound and the converse chord estimate then give
all edge lengths and saturation. The two meet and join
identities for pasting use the adjacent side order. Pasting
rows and then columns fits $2^{64(2P+2)^2}$.

On weights zero and two, split at $-1,0$ in units of
$\log_2 k$. Apply (N.4) along each actual diagonal to
propagate the near-anchor lengths, allowing one rounding bit.
The resulting full gain survives on radius two. For a later
layer use the two omitted grades. Their sum of gains is at
most twice the previous loss, and each is bounded below
by the order tolerance with negative sign. The length
offset calculation of PS-G08 gives $64e$ per grade for
the shifted defects, and submean followed by harmonicity
gives the center comparison. For a dyadic shear both matrices
after multiplication by $2^p$ are integral. The diagonal
entries of its integral normal form divide $2^{2p}$.
Thus shifts cost at most $p$ positions, independently of
the sizes of integral operations. Four cuts and six switches
suffice. The additional comparison error on the enlarged band
is at most $2^{32}(V+1)e^{1/8}$. Use the full and restricted
chord bounds to bound the next loss. Six units per layer over
at most $2P$ enlargements give the radius $2+12P$.

## PS-G14. Recentering and finite realizations

**Locations.** [V, lines 19049–19228](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L19049-L19228). Recentering and finite realizations, V Y1 and Y3 19527–19934, A H2 and H4 14923–15003.
Consumers include the jets, rank-two tests, product baseline
and finite tuples in the array argument.

**Check.** The two rays in the doubled register are opposite
by PS-G07. The error in the scaled Busemann approximation is
at most $d(p,o)^2/(2t)$, so its value on bounded points
passes through the pointed limit. The two shears $U,S$
fix the indicated products by the lower or upper cap and
control. Their signed swap forces $b(z)=TL$.
The unique drop and reverse motion give isometry, with the
old register split at its cold anchor by the swap test.
On a capped disk submean and the same unique drop give
disk compatibility. The motion is a limit of contractions
toward a common reference, giving nonincrease for boundary
fees. For a split step the two readings predict one another
up to a borrow per split coordinate. Comparison from the
common start, then increasing the reference time, leaves
$2T\sqrt{m\log2}$, charged separately from any realization
tolerance.

Choose all finite comparisons and errors first. On compact
parameter families use the projected nets and the continuous
tuple and radius bounds of the energy section. Use already
centered approximants as in PS-G01, first at one dyadic
level $n_0$. An approximant of a joint point may be
entangled with old spectators. Use disjoint reserves for
product occurrences and keep the templates, baselines and
external factors literal. Every lifted hole value is an
actual label permutation of the selected representative.
The needed comparisons between duplicate presentations are
included in the list. Double the *whole* finite diagram with
those placements to each requested higher level $n$. For
the selected $n$ choose the old bottom and auxiliary
representatives for the resulting finite list. Then take
the block limit for that $n$. Largest-index selection
is finite on the common subsequence. No jet is required to
commute with doubling. The raw metric and gap divisor is
$\sqrt n$, the energy divisor $n$, and the new charge
$(nB)^{-1/2}$. Identity amplification cancels the common
factor by the product and sum rules.

## PS-G15. The modular coordinate, frame and jets

**Locations.** [V, lines 19527–19934](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L19527-L19934). One-variable jets and the two sectors, V Y3 and E4 20707–20749, A H4. Internal inputs are
the finite covering lemma and the energy section on pole
fees, mode bounds and changes of variable.

**Check.** The elliptic sum of translated squared cosecants
has a double pole in one cell. The three half-period values
are distinct by symmetry and the logarithmic derivative
integral. Their cross ratio has three cusp values with local
degree one by the first terms in $e^{\pi i\tau}$ and the
permutations modulo two. Its unique simple pole gives the
level-two affine coordinate. For the zero counts a fixed
nonzero derivative has strictly positive rotated real part
on a smaller disk. The divided difference integral bounds
the zero count by the derivative order there. A finite
cover and the compact separated-tuples test yield the full
zero lists with multiplicities. The level-four deck group
over level two is elementary abelian of order four. The
images of the first two meridians generate, so the two
square roots in the text give the same cover. Parametrizing
the conic gives the six-puncture affine description and the
normalization at $i$.

For the permutation frame use the finite-image group cover
and the one-pole construction in the covering lemma. Multiply
a sole pole on a chosen ordinary sheet by the corresponding
power of $z-a$ to separate that sheet. A separator of
one complete fiber has nonzero discriminant, hence only
finitely many exceptional fibers over the open line. Adjoin
separators there and take translates. The algebra is finite
and torsion-free over the puncture localization. Averaging
equivariant columns gives a summand free by principal ideal
elimination. Evaluation is onto by interpolation. The
determinant quotients for a generically independent list
are invariant meromorphic functions, hence rational by
principal parts on the sphere. This gives the matching
rank bound and invertibility at every ordinary fiber. The
finite regular representation, orthogonal complements
and scalar commutants give the group-algebra frame, with
the trivial component fixed as one. The trace pairing on
the ordinary fiber detects relations over the fraction
field. Principal parts and one regular value give its
rational entries. Thus all elimination uses a single
coefficient sign table. The norms and pole divisors are
controlled on fixed charts by the group-algebra coefficients,
independently of multiplicity.

For the affine jet, $F[F^{-1}P]_{p,D}$ agrees with the
given input through the first $D$ coefficients. Dividing
by $(z-p)^D$ introduces no growing pole at infinity.
For $|p-q|\le a/4$, Cauchy on the two nested disks gives
$2K^2(96B_0^2\,2^{-C_1})^D$ as the error. For distant
points use the finite binomial bound. The local flattening
of a field costs at most $2^{16}(K'\rho)^2$, while
the cusp modification tends to zero in the logarithmic
coordinate. Dividing by the degree counts the lifts.
An input Laurent coefficient changes by $\rho^{j-D}$
and the output Taylor coefficient by $\rho^{-i}$.
Hold the affine chart fixed during this block limit.
The two polynomial operations introduce no inverse power
of $p-q$. Positive log norms sum to $32C_1C'kD$ or
less and the largest array has at most $2C_1D$ modes.
Thus per input dimension and mode the raw leakage is at
most $J_*/(2\pi\lambda D)+64C_1^2 C'k\lambda D$.
The three block shears and signed swap have determinant one.
The first absolute moment costs at most twice their summed
leakages. On a short path the sectors approximate mutually
inverse permutations exponentially in $1/\lambda$. Only
the short part of a conjugation uses that assertion.

## PS-G16. Tangent comparison and the rank-two test

**Locations.** [V, lines 19229–19526](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L19229-L19526). Tangent estimates and rank-two transport,
V Y2, E4 20707–20749, C3 24817–25090,
A H3–H4. Used on the first two diagonals in PS-G13 and
in the later sector comparisons.

**Check.** For $V=W^*U$ use the rank-fraction leak estimate
on $V-1$, which can be singular, between $Q[h]$ and
$Q[-h]$ with $2h<c$. The determinant formula applies
to $V$. This fixes the clipped interval, including after
identity amplification. At segment fraction $\tau$
the clipping loss in squared distance is $o(\tau^2)$
by the second moment tail. Thus the actual distance bounds
the ideal tangent distance below. The shared $2D$-mode
label has normalized distribution cost $O(\lambda\log(2D))$
at fixed diagram with $D=O(\sqrt B)$. Both sectors have
equal size and their squared distances average with weights
one half.

Odd-denominator column elimination retains independent
upper bits above each pivot valuation. The loss is the
valuation of the determinant, including pivots beyond the
band. With cold baseline condition on the old external
label, with hot baseline on the main label and retained
external digits. Use the reverse permutation for the
opposite subreading. The four-point inequality for the
nested and independent readings then gives the sum of the
two retained norms squared. The two-tier version discards
only the prescribed low positions, since the image contains
the complete fibers above them. For general balanced readings
the conditional binning estimate follows by summing variances.
The two exact dyadic divisibilities permit correcting both
marginal and conditional histograms at vanishing rank cost.
These corrections are made for the individual comparisons,
without imposing incompatible exact independence on the
original nested pair.

The level-four translation by four has off-diagonal real
determinant valuation two in either direction. On the
horizontal loop the radius-$1/4$ disks embed by the
height estimate. The exterior Laurent area computation
gives $|a_2|\le2$, the omitted-value bound $1/4$
and log derivative bound eight after normalization. These
follow from the boundary integral and the positive outer
radial graph, with no genus or distortion theorem imported.
There are $2^{14}$ steps, and $B_0=2^{2^{16}}$,
$C_1=2^{18}$ give the exponential short-step estimate.
The area $8\pi$ gives raw energy $\pi k^2H$ before
the small modifications. Fix $\xi$ first and choose
$\xi\sqrt r\le\lambda D<2\xi\sqrt r$.
Dividing the leakage by $Tk\sqrt{r/2}$, summing the steps
and both directions and charging the anchor replacement
gives the stated $g$.

For the unknown main state only a second moment is used.
The fourth norm between templates comes from integrating the
two call bounds $2D e^{-s/D}$ and the chain inequality,
the latter proved by splitting thresholds in proportion to
the fourth norms. Take the lower interval of the two squares
to cost $8Lg$. Above $L$ the first rescaling costs at
most $\alpha M^2$ per tail and the complementary link
costs $M^4/(2\alpha^3L^2)$. Interchanging endpoints
and signs, then taking $\alpha=g^{1/3}/4$ and
$L=16M g^{-2/3}$, gives the two squared-distance
differences. At $g=0$ use decreasing positive bounds.
The two real determinant valuations lose at most $4/r$.
The quadrilateral bound and the upper chord estimate yield
(N.4). A band of length zero needs no transport.


## PS-G17. Joint numerical precision of the scalar grid

**Locations.** [V, lines 25091–25411](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L25091-L25411). Simultaneous scalar precision. V A1 20398–20416,
C1 22561–22768 and C3. Inputs are the preceding
entries, with the hierarchy and cut conventions in the scale
section. Used before the flag comparisons and local disk bounds.

**Check.** The estimates are after the fixed-data limits.
They do not bound the time for finding a finite bottom or
an inverse branch. For $b_3\le x\le u$ take
$v=F_1^{[512]}(u)$, $w=F_1^{[6]}(v)$.
A tail update costs six ordinary exponentials, so the two
lists of 32 updates fit 384. The coefficient
$2^{512}(v+1)^{64}$ and power $1/16$ cover the indicated
individual estimates. Iterating at most 256 times from
$2^{-2^v}$ gives less than $2^{-v}$ by the geometric sum
of exponents. In the integrated bound take $H_0=2^v$.
The box exponent is at most $2^{300v}$. Its contribution
times $r^{-1/4}$ and the initial clamp term are at most
$2^{-2v}$, leaving the tail term in the text. This gives
$\rho\le2^{-v/4}$ and $\gamma_*\le2^{-v/8}$.
The bounds on $L_*,Q_*,Z_*$ use $p,m,A_0,A_1\le v$.
For the oriented disks the radius is at most $F_1^{[4]}(v)$,
so its positive powers together with the $1/w$ inputs and
the exponential mesh error fit the claimed $2^{-2^v}$ step.

The path may have more than $x$ edges. The correction in
V 25261–25270 is included. Reserve one ordinary exponentiation
for $64(x+1)+1<2^x$ before charging
$2048(P+1)+1$ exponentiations. The bound
$F_3(x-1)>2049x+2049$ keeps the forward charge at $F_3(x)$.
A common mesh is used at all path locations. Before slicing,
the sweep only needs normalized energies and distances, not a
full zero-shift defect bound along the uncut path. The two
orientations, squares, pastes, band enlargements and forward
and reverse accuracy calculations fit the displayed
$L=2^{40}(x+1)^8$. Thus
$F_3^{[2L+2]}(u)\le F_4^{[2]}(u)\le F_5(u)$.
All iterations count numerical inequalities or computations
relative to already formed tables. The induction predicate
never asserts that a new table exists at the next index.

## PS-G18. A simultaneous exponent and the retained length

**Locations.** [V, lines 20750–20805](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L20750-L20805). The split and the retained length. V Y4
19935–20124, L1–L2 and C4 25412–25567.
Compare Z 6752–6787 and 7304–7586. Used by PS-G19 and the
common assignment of all words.

**Check.** The real determinant adds $T\log|\det_{\mathbb R}g|$
on wires. On a complex scalar the resulting defect in units
$Tr$ is $\log(1+|z|^2)/r$. For a product divide the sum
by $N$ after the losses are added. In the meet against
$s^{-1}A$, insert $B$ by the two projections and the row
test. This yields (L.1) without charging $\log(1/s)$ as an
error. The later-value maximum changes the tested lengths
by at most $4/r$. Summing decreases of the monotone envelopes
over the disjoint trial intervals and all grids gives
$v(4P+1)/m$ after minimization. The original error does not
acquire a factor $m$. The exponent change for $t^p$
is smaller than the half-window for $v^{-1}\le p\le v$.
Thus the images and kernels are common. Valuation at $I_t$
and then on $x\wedge I_t,x\wedge K_t$ gives both directions
of the product decomposition. In particular the increment is
$D(ty,x)$ for $x\le y$. Opposite sides and the zero-shift
sweep after a common dilation identify successive horizontal
increments. Return through row zero, with at most $16(P+1)$
moves, and conjugate for the other orientation.

For the lower bound, replace $t$ by the dyadic $s$ and
pass two tests to the join by addition and cancellation. The
carry errors are one bit, or two bits with one multiplied by
$s$. After removal of deeper digits the logarithm branch on
the small disk has $|w|\le1/(4k)$. The second fresh-anchor
gate is a fixed relabeling of the first, so the common modulus
is independent of the band and flow time. The harmonic barrier
has strictly larger slopes at both ends of the punctured plane.
At the primitive root the extra cost is at most
$64k^{-\delta}$ and the carry is trivial since $B_1\mid M$.
Crossing and split projection give the hot length of the
digit block from the character test. At most $1+2/\delta$
blocks are needed, with one rounding digit charged on each.
This gives the retained fraction at least $1-\beta$ to
the stated accuracy. A separate trial on $[a'/2,a']$ gives
the small-contraction conclusion on the same grid. The
auxiliary midpoints are used solely for that estimate.

## PS-G19. Two filtrations, stability, gauges and reflection

**Locations.** [V, lines 20806–20922](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L20806-L20922). Two flags, gauges and a finite budget. V L3–L4, Y4 19935–19984 and the flag portions of C4
25412–25654 and 25840–25937. Compare Z 6351–6474 and
7588–8025. Consumers include the local word comparisons and
the finite-band extraction.

**Check.** The two corners embed a product interval by
valuation, and the active and dormant meets commute with its
corner projections. Clear a stabilizer by block rows starting
from the bottom, so there are at most $(2P+1)^2$ shears
with norm bounded by the square of the two-sided matrix
bound. The unitary bases for each singular-value calculation
are on the matched source and target, and a scaled source
with a very small nonzero coefficient is handled by the
one-sided scalar bound. There is no uniform lower bound
required on such singular values. Four entries supply the
assignment, and its relative length is
$2(\eta h(F)+(1-\eta)h(G))/N$.

The scaled action $A\vee s^m gx$ is unchanged upon increasing
$m$. Composition and the inverse give preservation of order
and both lattice operations. Diagonal sandwiching and exponents
decreasing by $\lceil2d\rceil+2$ across successive blocks
make the upper triangular change tempered. Charge all the
powers before choosing the midpoint. For dormant flags use
the second action before taking the dormant meet. Stability
uses $\sum E'_iE_i$ on orthogonal layers. The relative
perturbation after the gauge is at most
$h=2(2P+1)k^{2d}\delta$. Leading block inverses have norm
at most two for $h<1/8$, and the Schur error is at most
$h+2h^2$. The two different smallness hypotheses then
give the dormant kernel comparison or an exponentially small
active displacement. Restriction to a resolving band and
the reflection bound transfer the latter to order on the
full interval. Sum coordinate errors before dividing by mass.

A gauge with both norms at most $k^d$ enlarges the required
radius by $d+2$ via the two bracketing dyadic shifts. With
the indicated half-open rounding the endpoint loss is at most
$2\log2/r$ per complex scalar. The determinant correction
is $-2\log\operatorname{covol}(\Lambda)/(Nr)$. It uses the
actual covolume. The line generated by $(k,1)$ has weight
zero and log covolume $\log(1+k^2)/2$, which disproves
a cancellation inferred solely from polynomial basis bounds.
A cancellation in fixed graded lattices uses triangular lifts
and the actual determinant of each fixed form. The word argument
uses its separately calculated determinant and integral lattices.

For a resolving interval with error $e$ the two omitted
gains are each between $-e$ and $2e$. The two-grade
calculation of PS-G13 gives
$|D(x,y)-D(\rho x,\rho y)|\le128e$. On a band the two readings
change by at most $4vd_0$. The stated $2^{12}(v+1)^3d_0$
therefore covers comparison on both pairs. For disk trees
the leaf inequalities propagate by submean with the same
maximum and the length is harmonic. A calculated meet at
the root still requires its own length comparison. The
two incoming arrows alone would give only one inequality.
This explains why no factor equal to the tree depth is
charged.

For integral maps use the triangular shear on the direct
sum, then restrict and apply inclusion and projection.
A subspace can be put in coordinate position and the frame
made block upper triangular. The three switches are across
distinct coordinate blocks. The old quotient $b_-$ is
cold in the first two, and the old subgroup $a_+$ remains
hot for the last. Conservation supplies the other direction.
This does not require a cyclic digit extension to split.
For an isogeny the index and gauge costs bound the size
difference and kernel losses on the two real copies. On
subbands the deficits are nonnegative up to the arrow errors
and their sum is bounded by the large-band estimate. The gauge
reset uses the diagonal subgroup after shifting the first
gauge down, so the result is within $\sqrt2$ of the second
gauge. The frames $(v_i,v_i),(0,v_i)$ apply independently
to the two flags.

At current size and precision $v$ charge $100v^3$ trial
locations in the lower bound on $m$, and the prescribed
exponents and gap reciprocals in the incoming size.
All other operation counts are bounded independently of
the total rank by charging rank divided by mass. Including
the duplication bound and quadratic reorderings gives fewer
than $F_1^{[6]}(v)$ comparisons per list. The backward
and forward passes and the auxiliary powers fit
$F_8^{[b_1]}(u)$ by the scale section's loop rule.
This charge is for L1–L4. The disk and central comparison
beyond those sections have separate costs.

## PS-G20. Local horizontal energy and scope of Y5

**Locations.** [V, lines 20240–20274](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L20240-L20274). Local horizontal energy. V Y5 20125–20169
and the indicated calculation, A G9. Internal inputs
are the invariant primitive and the energy section's local
orbit and disk inequalities. Used on the signed transverse
disks of the local word argument.

**Check.** Holomorphicity places the antiholomorphic derivative
of index $i$ in the same step, and transversality puts the
holomorphic derivative at worst in step $i-1$.
Differentiating the constant signed form forces opposite
off-diagonal entries to be adjoints with plus sign.
The diagonal generators have speed zero, so the area bound
annihilates their alternating terms. Average the resulting
quadratic form over independent fifth roots of unity on
the individual vectors. Only the separate squared moduli
survive because all nonzero entries lower the index.
For a single entry take the target first. The density is
the ordered $H$ for that pair, with constant factors canceled
by the total energy formula on the level-four quotient.
The signal conversion gives $e/T^2$ times the squared
coefficient integral when $kH/r\le e$. The calculation
uses the full pad before restriction. It assumes the stated
local signed Gram bounds. Neither a global Hodge variation
nor the remaining global Schwarz or checkpoint argument
of V Y5 is used in this module.


## PS-G21. Findings, changes and coverage

The [working notes](../../research/primitive-schanuel/notes/grid-notes.md)
are an edited extract of the record of development. The initial
review of the v30 comparison concerned a module with SHA-256
`10af4c5453d57f238f217f0930a5aa0d14ec2114bcc64301a30647ca3e5ce19b`.
The evidence above records the recheck after expanding the proofs.
The following findings distinguish mistakes in drafts from checks
on assumptions that could otherwise be hidden in shorthand.

| ID | Affected argument or draft | Disposition and consumers |
| --- | --- | --- |
| PS-GF01 | Early X1 and Y3 use of a scalar zero center | The two-copy identity tests the Hilbert vector. Projection moved before bottom and replica limits. The corrected spaces are used for all subsequent pointed representatives in PS-G01 and PS-G14. |
| PS-GF02 | X2 permutations, tails and disk compatibility in the early register reduction | The residual uses the inverse prediction on the right. Include the control bit in a boundary matching. Uniformly use a single polygon permutation, then canonical interior restrictions and a constant balancing partner. The construction is checked in PS-G04 and PS-G05 for the actual completed pad. |
| PS-GF03 | Borrow shorthand in the pre-expansion numerical localization estimate | The rare event is misprediction of a borrow. The text now distinguishes the two events throughout. The charge and exponential envelope in PS-G04 and PS-G05 are unchanged. |
| PS-GF04 | X3 cyclic crossing, mask continuation and theta identities previously relying in part on formal result descriptions | The two offset arguments, finite Fourier factorization, Gaussian transform, determinant and cusp proofs are included in the manuscript. PS-G06–10 check their actual uses and frequency conventions. |
| PS-GF05 | X4 use of a difference of gauge costs, the mask target and subsequent heat comparison | Apply equality of sums to establish finiteness first. Include both sets of translates and the stopped ends in one trivialization. Use one common bottom, move along the mask direction before deck averaging, and take the band limit for fixed circle operations first. PS-G10 checks all three changes before the sweep. |
| PS-GF06 | X5 first variation and C3 sweep, possible missing convergence of vertical speeds | Keep both signs on the same primitive. Bound vertical terms by the weight times a common constant and send the weight to zero. PS-G11 checks the trace and pairing constants with this weaker hypothesis. |
| PS-GF07 | A2 use of Monge on squares shifted by a full band | PS-G08 cancels the entire common square before replacing the sorted points. The mesh and both full and restricted comparisons in PS-G13 use this bound. |
| PS-GF08 | Y2 application of a determinant rule to a possibly singular difference and dependence of the unknown state's fourth norm | Only the operator itself uses the determinant rule. The difference uses the rank estimate. The tail split uses fourth moments solely between prescribed templates and their images. PS-G16 checks the resulting rank-two and array comparisons. |
| PS-GF09 | Y3 duplicate representatives, choice of the old bottom and affine mode normalization | PS-G14–15 use common positions, literal templates and prescribed permutations on lifts, then choose the bottom at the requested replica number. The scale changes apply to the Laurent principal part and the ordinary Taylor output separately. |
| PS-GF10 | C3 v21 path arity and change in V v30 | PS-G17 charges the initial exponentiation and checks that the same hierarchy level still covers the corrected count. |
| PS-GF11 | L4 overgeneralized covolume cancellation, interchanging cuts and reflection through centers | Retain the actual covolume on arbitrary subspaces, compare only different-coordinate cuts with the appropriate extreme piece, and require the root length in the meet comparison. PS-G19 checks the implications for the later gauges and disk trees. |

The complete register section, including the later expansions of
the constructions in PS-G02–09, was read with the applications
above in view. The arithmetic operations in this section have
the fixed table order given at the end of the proof. No open
source check or extra conditional theorem is identified for this
section under the stated interfaces. This verdict is limited to
the author check of this argument and those interfaces. The other
project proofs and the assembled result have separate records.

