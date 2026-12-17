# Independent reading of the additive companion

I checked the single 3,287-line assembly `paired.tex`, SHA-256
`6c6c86c6c168895caab5bd5e8aa46bdcd6e55a4a3ba890cbecffd2fcc22771dd`.
The component map `paired.tsv` has SHA-256
`675e9465889ce134f9a90b0c49cddbaa3b8012a380a6bced0f6e8183f8b2d7ee`.
Its first hash `ccaa2553…` identifies the input wrapper. The review
below uses joined line numbers, including the separator comments.
This is a mathematical author review under Protocol A. The binary
arguments and their separate diagnostics are outside this check.
I used the stated ideas as motivation and checked the internal proofs.
No theorem in either cited preprint, or software result, is an input to
this reading.

## PAIR-E01. The group, parity and the order filter

Lines 65–187 and 781–873. The desired shift for the paired problem
generates a proper subgroup at even modulus. For example at modulus 2
the diagonal and the vector must change together. Averaging the
Fourier multiplier over a larger group without accounting for this
would give nonconstant characters identically one on the allowed
shifts. The restriction to the subgroup at 817–830 deals with this
obstruction, and taking one dense coset preserves the hypothesis.

The generated subgroup description works also at modulus 4. Adding
the shifts of $e_i$ and $-e_i$ generates $2E_{ii}$ with zero vector.
Differences using $e_i+e_j$ give the symmetric off-diagonals. Thus an
order-one descending character, which vanishes on every shift, is
trivial. Differencing the Gauss sum uses additivity on the radical
and gives zero on every nondescending character, regardless of its
pairing order. The projection interpolation has tail ratio
$D/L_p$ in $L^2$ and growth factor $D$ in the sup norm. Interpolating
a successive difference costs a factor at most
$D/L_p^{2/p}=1/(4D)$ per step. Stopping at $2eN^2$ absorbs the
square root of the entire paired space size, so there is no passage
to an infinite-dimensional $L^p$ estimate.

## PAIR-E02. Restriction, maximization and marking

Lines 189–485 and 858–951. The maximum runs over all avoiding
indicators, which matters since a translated restriction can have
small density. For fixed $J$ with left inverse the polarization pulls
back on both inputs. Every lower-order part therefore stays below its
threshold. Subtracting the squared norm of the residual and restoring
its lower-order projection gives the equality at 237–241. On inserting
the weight, the two possibly signed terms have errors controlled by
$\epsilon$ times their fourth-norm squares because the weight is
constant on the orbit. There is no bound needed on $\sup w$. The
same estimate applies to translated residuals by translating the
weight and test oppositely. In particular no selected window has to
work simultaneously for all translates. The order cutoff in the
second term of $\Phi$ is available before taking a small balance
tolerance. The drop argument is valid because $0\le M_N\le D-1$
and the drop size is then fixed.

The Fourier lower bound uses the density of a maximizer, at least
$\delta^2$ from the constant component and Parseval upper bound.
The large-order tail costs at most $D^{-1/2}\le\delta^4/4$, and
unimodular failure costs at most $e2^{-N}$. For marking, count
surjectivity by assigning the $d$ quotient elements in any prescribed
order to the first $d$ independent ambient draws, with probability
$d^{-d}$. Subtract the probability of no left inverse before
conditioning. Completion prime power by prime power identifies the
conditioned columns with the first columns of a uniform basis.
Apply this estimate to each character separately and average their
masses. A single basis witnessing that average suffices. This is
weaker than any assertion that the basis generates every quotient.

At 899–912 the required halving is in a group of characters.
For $2x=0$, $2q(x)=-B(x,x)$ with $2B(x,x)=0$, so the discrepancy
annihilates $H[2]$ and is represented by an element of $2H$.
Subtract $B(s,\cdot)$ and use
$Q(jx)=jQ(x)+\binom j2 B(x,x)$ to get homogeneity, also for
negative $j$. The cross block $W$ supplies independent uniform
$\pi W$ conditional on both paired diagonal blocks. This yields
precisely the homogeneous wave after shifting by $s y$.
The factor $e^{dm}$ in the lift cancels the probability of the
forced rows. On the paired edit group restriction to $v=sz$
adds a character with zero polarization. Coalescing characters
can only remove terms.

## PAIR-E03. Unconditional and conditional atoms

Lines 562–779 and 953–961. One may choose $2m$ identical entries
of a prescribed long tuple of labels by pigeonhole. Taking consecutive
pair differences of the corresponding coordinate vectors gives a
left-invertible $J$ and support in $D^\perp$ after projection. The
point mass on $J$ is balanced exactly. This kills the largest
unconditional cell by testing the cell projection against the wave.

For the fourth-power estimate, after grouping a difference string by
the subgroup $S$ its entries generate, the image of $Xx$ has
index at most $|S|^{|S|}$ by keeping at most $|S|$ generating
positions and varying the off-diagonal rectangle with those positions.
Use positivity of the squared sum for the comparison with the uniform
law. After extending the $x$-sum, the rectangle shifts are in
$S^n$ and $T^n$ with $T=W\cap S^\perp$.
In the intersection $C=S\cap T$ the four entries are constrained by
the additive rectangle relation. Fourier summation over that relation
uses three free entries per coordinate. For each frequency and
$S+T$ coset the remaining expression is the squared Hilbert–Schmidt
norm of the matrix times its adjoint, bounded by the fourth power
of its Hilbert–Schmidt norm. With the unnormalized Fourier sums on
$C^n$ this leaves a single frequency average. The zero intersection
costs the squared unconditional masses, a nontrivial intersection
costs $I_C$. The $X,h$ expectation realizing the latter uses a uniform
$z_r$ for each fixed $r$ separately. The different $z_r$ need
not be independent.

A minimal recurring isotropic $C$ has all proper nonzero tests
vanishing on the chosen subsequence. The hit-probability estimate
requires the eighth moment, since $(\sum A_r)^4$ is bounded
in mean by that moment by conditioning. This bound is available
uniformly. Later averaging over $C^\perp$ kills the cross terms
between distinct restrictions because surviving differences lie
in $C\subseteq C^\perp$. This verifies the hypothesis used again at
1739–1802.

## PAIR-E04. Weyl concentration, including mixed states

Lines 965–1223. Weyl orthogonality on a space of dimension $M$
gives $\sum|\operatorname{tr}\rho W|^2=M\operatorname{tr}\rho^2$.
The large fourth sum therefore puts at least $\tau M/2$ indices
above modulus $\sqrt{\tau/2}$. Choosing scalar phases before summing
the corresponding Weyls divides out complex cancellation. Testing on
the positive matrix of trace at most one lower bounds the operator
norm, then the fourth trace power counts at most $M$ per additive
quadruple. The graph and small sumset argument consequently applies
at constant density. Its paths use distinct choices of intermediate
vertices as counted representations of the fixed difference.
The subgroup bound uses bounded exponent to bound the span of the
finite covering set independently of ambient dimension.

A potential obstruction here is concentration on a noncommuting
subgroup of Weyls. A maximal isotropic subgroup of the selected
subgroup pairs perfectly, modulo the radical, with the quotient by
that maximal isotropic subgroup. Translation by representatives of
different cosets gives different joint eigenspace characters. The
sum of the corresponding diagonal masses is bounded by the total
trace. This bounds the quotient size before restricting to one
radical coset. A full isotropic extension gives mutually orthogonal
one-dimensional lines by Fourier orthogonality and dimension count.
The phase ratios of a pure state on its support coset are quadratic
because translation in the support multiplies its entries by one
character times a scalar. These steps permit a mixed input and do
not require the original array to factor as a pure tensor.

## PAIR-E05. Generic weights and their two applications

Lines 1225–1678 and 1882–1998. I tested the asymmetry between
success at the root and success after editing. The low characters
are a subgroup because $T>L^2$, with transposition preserving the
index. Modulo $\pi K$ the unary term on $W_1$ is additive. Its
kernel gives the claimed second bounded-index subgroup. For a
nontrivial joint character of the unary and cross table, restrict
the polar to the two distinct copies in any nontrivial cross
component, or to one diagonal copy if only a unary component is
nontrivial. Other terms disappear on that restriction. Restriction
of a scalar form to index $s$ costs at most $s^2$.
The resulting $s/\sqrt T$ error concerns the probability of the
zero event. The surjectivity error concerns a union over characters
of $K^m$, with no conditioning on the zero event. Subtracting these
errors and the unconditional left-inverse failure gives the
relative lower bound.

The contact rows are unchanged along a successful orbit. Surjectivity
on the initial $W_2$ lets one replace a second argument by a member
of $W_2$ of identical contact. This proves $W_2'\subseteq W_1$.
Each contact fiber then meets
at most one old $W_2$ coset. Summing gives $|W_2'|\le|W_2|$, in
the direction needed for the minimum of the reciprocal probabilities.
The relaxed gaps absorb the rank factor $|\mathcal B|^m$.
No surjectivity on every edited state is needed.

For the pure ray, a successful slice through its support is a
character in the slice variable. At the selected support root the
character is trivial. The quadratic phase under a matrix edit
and linear phase under translation thus fix the root, preserve
support and satisfy the contact update. Slices outside the support
remain zero. Averaging the rooted weight preserves invariance
because whenever it is positive the same support is retained.
The surviving complementary labels have order at most
$|A^\perp|<d$. The fourth moment pays for discarding excessively
small supports.

For the high-energy affine case the projected mass estimate at
1781–1795 pays for thin intersections over every proper nonzero
$F$. Alternating characters at 1850–1869 include the diagonal
condition, which matters at even modulus. Counting $Xr$ in the group
generated by the entries of $r$ now bounds the expected kernel size,
also for the zero subgroup. In the relation $A:P\to E^n/T$ no
splitting is needed because $J^\top T=0$. The map $JDJ^\top A$
squares to zero by $J^\top AJ=0$, so its inverse correction has
the indicated positive sign. The affine translation has to include
$\pi_C v$ on paired edits. If an empty system acquired a solution,
subtracting a member with $s=J(DJ^\top r'+\operatorname{diag}(D)
\beta+\pi_C v)$ would produce an old one. This is the contradiction
at 1980–1984 read together with 2322–2329.

## PAIR-E06. Small energy, alternating forms and shared marks

Lines 2001–2369. Repeated labels at different shifts are controlled
by their difference group. When it is proper one groups rows before
squaring to use the projected estimate. A minimal failure of affine
generation has all single-coordinate maps onto the deficiency
quotient. A quotient of full size forces at least three entries
for distinct labels, so the convolution bound uses two factors
for energy and one for the remaining square norm. The loss from
discarding this event in a moment of order $k$ is tested against
$V^{2k}$, supplied by the $4k$ moment of the original wave.
Once affine generation is imposed, ordinary generation failure
is small under the product measure by a single annihilating
character and then under the true hit law by the bounded density.

For generating tuples the diagonal quotient absorbs the common
$\operatorname{diag}(X)\beta$. On fixing the marks the correction
for the shifts depends only on those marks. Every nonzero alternating
form annihilating the diagonal has a nonzero off-diagonal block.
The resulting skew pairing has two-component Fourier matrix norm
$|F|^n$, matched by two projected norms at most
$\sigma|F|^{-n/2}$. For a surjective block the Fourier fourth
power costs $N\Gamma$, canceled in dimension by the $N^{-1/4}$
in the other factor. These two bounds also allow nontrivial diagonal
blocks since these are absorbed into the single-slot phases.
Thus the factorial asymptotic applies to every prescribed mark
tuple.

At 2219–2245 the alternating truncation error is bounded by
the next unsigned term. The factorial denominator dominates all
powers for fixed cutoffs, uniformly over $\lambda\le L$.
The two-list check uses one hit at the shared zero shift carrying
two independent mark coordinates. Treating the unmarked tables
as independent would be unjustified. The mark comparison alone
gives the upper bound of one in the limit, and deletion of the
non-left-invertible matrices costs a vanishing error after the cap
is fixed. In the restricted test $2\beta=0$ makes the
$\operatorname{diag}(D)\beta$ shift have zero polar order contribution
even when it is a nontrivial character.

## PAIR-E07. Small Weyl moment and the Gaussian test

Lines 2371–3129. A smallest nondegenerate summand with positive
limsup operator norm exists because the full cut is available.
Taking a top singular vector across this cut is valid on an entire
subsequence. Contraction in the complement gives the cyclic estimates
by integration and the smaller operator norms by inserting the same
unit vector in a product test. For the fourth Weyl sum one needs
monotonicity in the positive matrix order. Termwise monotonicity
would fail for general Weyls. In the fourfold tensor the phases cancel,
and the sum pairs with a positive multiple of an orthogonal projection.
This proves the required monotonicity. Modulation filters preserve
it by convexity and the matrix Cauchy–Schwarz inequality.

The moment subgroup expansion uses homogeneity on the diagonal,
$B(a,a)=2Q(a)$. If the two projections of an annihilator at one
slot intersect nontrivially, independent shifts from the two sides
and Fourier expansion on one common cyclic group kill the term.
If all intersections vanish, the annihilator counting formula
forces complementary orthogonal summands at every cut. Prefix
and suffix cardinalities give self-duality. In a minimal support
all projections are injective. The normalized Weyl sums in (M8)
therefore range over an entire nondegenerate subgroup in each slot.
For at least three slots the fourth moment and the second moment
suffice, using Cauchy–Schwarz at exponent three. For two slots with
a proper projection the second moment tends to zero by the operator
norm. Only whole matched pairs remain. Proper subgroups of a
self-dual group cannot also be self-dual, so finite inversion has
no extra multiplicities. Same-sign matches require $2Q=0$, implying
$2A=0$ by nondegeneracy. This is precisely the case allowing
a noncircular or even singular Gaussian limit.

The random-window replacement uses collision probabilities of cyclic
projections. It is uniform even for the signed weight $u_a^2$, by
domination by $|u_a|^2$. It requires only a single converging scalar
subsequence. For moment convergence of continuous measurements,
a growing Taylor order controls each characteristic function, the
polynomial-growth tail is cut off using a higher moment, and finite
products of Fejér kernels handle the periodized box. This also gives
the covariance rule for singular Gaussian laws without assuming
a nonsingular density in the target space.

The variance change is made in a full-column factor of the covariance.
For the concatenation, row deviations and column deviations from
their shared total divided by $p$ are uncorrelated with each other
and with the total. Independence holds by the proved Gaussian
comparison. The one-sided bounded-test estimate (M13) therefore
controls the expectation of the two capped weights without a
square-integrability assumption on the unbounded likelihood ratio.
The edit multiplies each projected component by a rotation, or
a sign whenever the left inverse is anisotropic. The zero component
remains fixed. The fixed positive lower bound then comes from the
single singular value, before choosing $m$ or a balance precision.

## PAIR-E08. Uniformity and status

Lines 486–560, 772–778, 2338–2369, 3012–3107, 3131–3272.
A failure of the assertion gives an arithmetic unbounded-occurrence
predicate. Maxima are rational finite searches and real comparisons
of supplied arrays are number predicates. I checked three potential
sources of unbounded iteration of comprehension.

* Subgroup choices use one table for all candidates. The finite
  inversion in a variable moment order has at most
  $2^{|A|^k}$ entries and one uniform error estimate from the input
  moments through $2k$. It does not recursively select subsequences.
* Spectral problems have simultaneous finite grid minimizers. A
  single table of unbounded visits to boxes supplies their limits,
  and the two-coordinate diagonalization argument proves that
  each limit gives the entire eigenbasis. Commuting Weyl projections
  can alternatively be taken by finite root sums.
* Gaussian integrals use one rectangular mesh at the requested
  total precision. Marked table probabilities use finite factorial
  truncations chosen before the dimension tends to infinity.
  Both kinds of limits have fixed formulas with dimension and order
  as parameters.

One can thus apply the lower-order estimate to the supplied tests
by substitution. A common bound away from zero comes first on the
chosen subsequence, the balance tolerance and window width next,
then a sufficiently late index. Finally the many-pair statement
uses the uniform choice of the starting point before restricting.
Given each eligible $v$, the image $Jv$ is uniform among unimodular
columns by basis completion, and the ambient starting point is
uniform independently of it. This verifies the stated factor with
$|\mathcal T_m|e^m$ in the denominator. The result is a PA
existence theorem with variable modulus, with no rate inferred here.

I found no unresolved mathematical objection in this scope. I flagged
the local reference to `PROJECT.md` at 1031–1032 for replacement
by the existing bibliography keys. It is an attribution and plays no
role in these deductions.
