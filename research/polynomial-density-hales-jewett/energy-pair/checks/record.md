# Verification record

The checked module versions are
[purity.tex](../purity.tex)
`8cdd3ee76858f2a96603398112694e68b6fffa78d3ef5352db7b2907075d3a52`
and [radical.tex](../radical.tex)
`76f2378b061d55c346c0de1ce546516ceaae87385437b7f81215bc70fd79fab4`.
Line numbers refer to these components or the named inputs.
These are scoped author checks. The earlier reasoning and source
scope are recorded in [development.md](../development.md).

## EN-01. Sources and logical order

* The earlier article R34 is *Square changes in dense binary arrays
  in Peano arithmetic*, 17 December 2026, source SHA-256
  `8056fc1fd70e2192dc9d3042e2f73b2736c66fee62c737fe45c80aec00130abb`.
  I matched its project assembly and the copy in the R34 handoff.
  The substantive earlier PA input is §15, specifically the
  character and additive energy argument at lines 3006–3067,
  the mixed-matrix overlap lemma at 3069–3167 (Lemma 15.2),
  and the pure-ray calculation at 3169–3194. Its Weyl convention
  and fourth sum are at 2988–3004. No selection theorem from
  that article is imported. The symmetric mixing at 4484–4533
  and calculations (W5)–(W8) at 6320–6340, 6404–6536 are
  methodological antecedents, with direct proofs in this module.
* The shared [wave chapter](../../pair-price/waves.tex)
  `4c7f3d5f558ade09830186673cfaf04f5ee005ba380539f6972fdc7b700f6d5a`
  supplies notation `px:wave`. In the actual application the
  post-selection [restoration](../../pair-price/restore.tex)
  `a3f7cb785523f3285fb77af4140a7a1cfe508a99144e6f26051678195caa96a0`
  supplies that wave with compatible laws, offset invariance
  and permutation invariance. The [partial average](../../pair-price/split.tex)
  `ab689e8b1596f0d90d68166e9b8e4c7e3e6a91bb95f3bf859dd1702c07141672`
  gives the elementary character proof at `px:complete`,
  independence over the mixed charts at `pr:split` and the
  all-active variance at `px:betaflat`, lines 359 onward.
  Only the character count and that final variance are needed here.
* The conclusion expected at [the diffuse calculation](../../diffuse-pair/moments.tex)
  `a0f649417fa9c4dc1f51214bb2716d79d89858c9ec423a874438b5481efa7d50`
  is (`ga:d2`). Given (`ga:d1`), first invoke `en:proper`, then
  `en:purity`. Their printed order allows the preliminary Fourier
  estimates in the first to serve the second. The latter use
  only fixed input notation and the bound on cyclic projections.
  In particular they do not require the purity conclusion.
  The split matrix uses counting norms, with $s_E^2$ the top
  eigenvalue of $\rho_E$. The full Weyl statistic (`ga:d3`) is
  a separate assumption in that application.
* Arithmetic uses [the compact selection lemma](../../arity/compact.tex)
  `7a929bb3f024518bb0118f305304597a201cba2816685cfd76f02d742677dcc9`
  and [probability tables](../../arithmetic/probability.tex)
  `4520286f0928d8eebed0343a035ec6b186003668b8c2a7194db0e148225f91d7`,
  especially `am:compact` and `pa:pointwise`. Standard finite
  norms, trace expansions, Cauchy–Schwarz, Hölder, convexity,
  orthogonality and bounded-vector subsequences here use their
  finite sum or table versions. Fourier orthogonality is translation
  in a finite group. Parseval follows by expanding the square and
  using that orthogonality. The character count in `px:complete`
  ensures the indexing is exhaustive.

## EN-02. Flatness and the missing diagonal

Purity lines 11–99. The orthogonal split makes the phase multiplier
a tensor product. Averaging the $A$-letters kills their unequal
labels, so the surviving matrix is $c_E c_E^*$, without an index
factor. At frequency $r$ in the remaining letters, expansion
of $P_C(x+r)$ gives $P_C(x)+P_C(r)+[x,Cr]$ with no factor of two.
The variance upper bound uses only a proper summand, because
$A=E^\perp$ must be nonzero. At a bad $r$ the Cauchy bound
$|\rho_{x+r,x}|^2\le p_{x+r}p_x$ follows by taking the two row
vectors. A proper subgroup has a nonzero annihilator, hence a
prime-order character after taking a multiple. Using $j$ sampled
positions compares their exceptional mass to the largest
restricted-character mass. In this estimate the maximum **after**
averaging the letters is bounded by the average of the pointwise
maximum. This is the direction needed from the cyclic hypothesis.
The comparison is uniform for $n\ge j$ by exact table restriction.

Purity lines 100–163. Fourier inversion of the law of $Cr$ is
performed relative to uniform measure. Each inconsistent position
meets a representative at least $\alpha n/|E|-1$ times. Counting
the positions and their choices gives the stated binomial bound,
which tends to zero since a geometric decay dominates a fixed
power of $n$. The absence of random loops allows every skew
endomorphism, including diagonal differences of order two.
The approximation is uniform in the image point, so after
summing over $r$ the error is controlled by the sum of squared
diagonals of $\rho$ over all differences, not their number.
At fixed $r$ the second argument of the inner product is a
permutation by $Tr$, validating the bad-difference removal.
For $T=1$ skew we have $2E=0$ and the extra term is
$\operatorname{tr}(\rho\bar\rho)$, real nonnegative as the
trace of a product of positive matrices. Discarding this term
with no argument could have changed the variance conclusion.

## EN-03. Signed contractions

Purity lines 165–260. The relation $L$ has the two free labels
$x,r$. The zero signed sum and the cancellation of the signed
pairing use the two opposite occurrences of $Tr$. The squared
count of the free labels gives self-annihilation. With
$R=\operatorname{tr}\rho$, the Hilbert–Schmidt tail after
threshold $\eta$ costs $\sqrt{\eta R}$, so discarding both
tails costs at most $2R\sqrt{\eta R}$. Choose the maximizing
retained pair from the coefficient array, before sampling any
edge or shift. The contraction against the other singular vector
uses the Fourier sum of its conjugated coefficients with **positive**
edge phases. Inner product with this sum cancels those phases
and produces $c_Ev_0$. A maximum over retained vectors therefore
has the very same cyclic bound with factor $\eta^{-1}$.
The two added shifts live on disjoint complementary slot sets
apart from one slot. Their projections there are uniform by
counting fibers. The two remaining products have squared
averaged product bounded by the sixth moments of their three
factors by Hölder, regardless of any dependence.

Purity lines 262–349. At a minimal two-slot support, the
complementary zero equations either force $r=x=0$ or force
$r$ into one of the three displayed kernels. All are proper
since $T\ne0,1,-1$. Only cuts which have trivial intersections
are used in this step, so the images are nondegenerate and
two-slot support images are controlled by minimality. The
orthogonal complement identity follows from double annihilation
and the size formula. Expansion over a fiber and differencing
the two summation variables gives exactly $|V|^{-n}$ in the trace
product. Character orthogonality gives the same factor for the
sum of squares on each bijective image. Three-slot terms are
bounded by the geometric mean of the three normalized cube sums,
each bounded by the square root of the normalized second and
fourth sums multiplied together. The fourth-sum monotonicity
uses the positive tensor average with the two conjugated
copies, where all projective factors cancel. Entrywise absolute
values of individual Weyl traces would not have the required
monotonicity. The dominating contraction is one for each
rank-one pair by the same permutation estimate. Together these
bounds allow the probability limits to be used in expectation.

## EN-04. Radical moments

Radical lines 12–137. The random matrix is a single common $C$
for all $k$ rows. Its density formula is therefore applied to
$E^k$, with the sum pairing, once. Extending characters gives
the coset of size proportion $|S|^{-k}$. The uniform density error
is multiplied by exactly this proportion. On the good tuples
the expansion survives an average over the whole tuple list.
On the other tuples the whole character sum $M_k$ is nonnegative
and bounded by $|\mathcal T_k|$. This is sufficient since $k$
is fixed first when applying the good-tuple assumption.

The two subsequences use one list of indices over
$\operatorname{End}(E)$ and then one list over pairs of those
maps. Their lengths are independent of $k$. Each high-defect
matrix entry removes one input by a coset test. For the other
matrix entries the domain $S_0$ works simultaneously. The
bounded-index restriction on the two radicals of a bilinear
form is legitimate even if it is asymmetric. The two index
values agree since on the quotient the left and right groups
inject into one another's duals. An unbounded rank index
remains unbounded on restriction to index $J$ by the lower
factor $J^{-2}$. After the final restriction $S_1$, bounded
polar rank leaves at most a character on each diagonal.
Its kernel costs at most the exponent of $E$. For any high
block the full polar rank is at least that of the block by
restricting the two arguments separately. Differencing the
quadratic at a displacement gives zero after averaging in
the base unless the displacement lies in the polar radical.
Thus the surviving high-block contribution tends to zero.
The scalar skew matrices with zero diagonal contribute one
each, with independent choices modulo the group exponent.
Both the two subsequences and the index bound $D_0$ were fixed
before choosing the final moment.

## EN-05. Quadratic overlap and tail contradiction

Radical lines 139–205. In R34 §15 let its $H$ be our $H$ and
its $A$ our $E$. The row group is therefore $E^n$ and each
character is indexed by one $z$ by nondegeneracy. R34 counts
vectors before transforming, as we do. Its argument up to
the ray uses no random loops or quadratic refinement. It
uses the size of the exponent bound, which may be twice the
exponent of $H$. Truncating $R$ first bounds the normalization
constant, and scaling by $1/K$ on coefficients scales the
matrix by $K^{-2}$ and the fourth sum by $K^{-8}$. The
overlap for the original matrix is then the normalized
overlap multiplied by $K^2$.

I rechecked the result at the cited R34 source. At threshold
$\gamma$ the count follows from Weyl orthogonality in §15.2.
The fourth trace of the phase-corrected sum of the large
Weyls is bounded by $|E|^n$ times the number of additive
quadruples. The small-subgroup estimate in §15.1 gives a
coset of comparable size with positive mean square trace.
On a maximal isotropic subgroup of its difference group the
joint eigenspaces are indexed by characters up to phase.
Distinct quotient shifts move a joint eigenspace to distinct
characters. Cauchy–Schwarz summed over these shifts bounds
their count by the reciprocal lower mean. This gives the
bounded-index commutator radical. Passing to one of its cosets
and enlarging the radical to a self-annihilating subgroup
therefore retains a positive mean. The invariant projection
of the eigenvalue-corrected Weyls has trace one. Character
orthogonality and positivity on the coset give a pure ray
with positive overlap with the mixed matrix. The pure
modulations then determine a single support coset. The
translation eigen-equations determine constant modulus and
a quadratic phase on that support.

In the new argument multiplying by the edge phase adds the
restricted bilinear form $[Cx,y]$. Coset shifts only change
a constant and a character. Averaging the squared transformed
sum over differences on $S$ leaves exactly the radical.
Its order $I(C)$ gives squared amplitude there and support
proportion $1/I(C)$ under the uniform letter law. Cauchy
against the transformed direction sees total $K$-mass at
least $\lambda$. For $I>L$ the centered integral on the
support has modulus at least $\lambda/2$, using
$\kappa/I<\lambda/2$. The same argument with Hölder gives
the displayed upper moment bound with exponent $l+1$.
No relation between the growth of different bounds is used.

Radical lines 206–265. At the support coset the total diagonal
mass is at least the overlap, by Cauchy on each column.
A projection to a list of $j$ positions has at most
$|\pi_{P,J}S|$ possible values on the coset. This yields
the prescribed index test without any equivariance of the
chosen ray. The uniformity in $n\ge j$ again uses *only*
permutation symmetry of the original coefficients.
The failure allowances sum to at most
$2\delta\sum_{m\ge1}2^{-m-3}+\delta/4=\delta/2$.
For any fixed $k$ and failing tuple, choose a character
annihilating the frequent values. Over random placements of
$j_m$ positions the chance it annihilates them all is
at least $1-j_m|E|^k\alpha$. In the opposite order a fixed
character's nonzero component determines one fiber on an
independent row, giving the probability bound in the text.
This verifies the sole hypothesis of `en:rad`.
The $k+1$ moment discards the tail using Hölder, giving the
upper bound $L^k$ in the limit. This contradicts the lower
bound once $e^{(k-1)/2}>LD_0$ since $e\ge2$.

## EN-06. Quantifiers, revisions and finite controls

Purity lines 351–370 and radical lines 267–280. A positive
matrix admits an orthonormal diagonalizing matrix via a
single maximum on the compact unitary group. Alternatively
the two-coordinate argument can use the rational rotation
with cosine $(1-t^2)/(1+t^2)$ and sine $2t/(1+t^2)$.
The scalar loss from the cosine term in the diagonal
difference is $O(t^2)$ whereas the nonzero off-diagonal
term is of order $|t|$. The compact maximum and subsequent
thresholding use uniform arithmetic tests even for varying
matrix dimensions. For the group argument the moment and
projection laws are given once. The rational index tests
on the witness subgroup and bilinear tables allow least
numerical witnesses at every $t$. The two compactness
extractions act on reciprocal indices, with one fixed
formula at each of two stages. Minimality over summands in
`en:purity` uses the finite table of all numerical moment
tests, without any choice of a fresh law at the next order.

[Purity D1](../drafts/d1/purity.tex) repeated the raw-to-active
argument, and used a brief singular-vector description.
[D2](../drafts/d2/purity.tex) calls `px:betaflat` directly,
identifies the conjugate in that vector calculation and gives
the R34 section numbers. The standalone display at D2 line 47
was slightly wide. [D3](../drafts/d3/purity.tex) split it,
clarified the additive group convention and the allowed
order-two values. I rechecked the mathematical consumers after
these changes. [The radical module](../drafts/d3/radical.tex)
was appended without changing D3. The command
`tectonic -C --keep-logs test.tex` compiled the two components
with Tectonic 0.17.0 in a [wrapper](../test.tex) using the
shared preamble. Outside references and bibliography are left
for assembly. No overfull display remained.

[The finite diagnostic](test_radical.py) uses Python 3.9+
integers and fractions. In its first draft the row multiply
in the $E=(\mathbb Z/2)^2$ density example used the coordinate
lists in the wrong orientation, so the equality assertion
failed. I retained the [first draft](../drafts/d3/first-test.py)
and changed that multiplication to use the transposed rows.
The [result](observed.txt) checks every output point at the
chosen four positions. The alternating-only prediction is
two where the actual density at zero is eight. The script
also checks all skew contractions on a fixed Gram matrix,
all five-position binary alternating support counts, and
an isotropic example with $I=1$ despite increasing support
dimension. In the latter family take any number of copies of
the line $(1,1)$ in the binary plane with dot pairing and
use the identity pairing in those line coordinates. All
external edge forms vanish there, so the original restricted
pairing stays nondegenerate. The good-column hypothesis fails
already in one row. The numerical examples are not mathematical
inputs.
